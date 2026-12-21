"""OpenAI Responses API transport, source selection and validated structured output."""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
QUESTIONS = json.loads((ROOT / "data/questions.json").read_text(encoding="utf-8"))["questions"]
KNOWLEDGE = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
BY_ID = {q["id"]: q for q in QUESTIONS}
STR = {"type": "string"}
INT = {"type": "integer"}
ARR = {"type": "array", "items": STR}
QUESTION_SCHEMA = {
    "type": "object", "properties": {"question": STR},
    "required": ["question"], "additionalProperties": False,
}
GRADE_PROPERTIES = {
    "concept_scores": {"type": "array", "items": INT},
    "application": INT, "clarity": INT,
    "strengths": ARR, "gaps": ARR, "errors": ARR,
    "improved_answer": STR, "review_reason": STR,
}
GRADE_SCHEMA = {
    "type": "object", "properties": GRADE_PROPERTIES,
    "required": list(GRADE_PROPERTIES), "additionalProperties": False,
}


class InterviewError(Exception):
    """Safe, candidate-facing error; does not expose secrets or raw API bodies."""


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def skipped(answer: str) -> bool:
    return bool(re.fullmatch(r"(?:skip|i (?:do not|don't|don’t) know|not sure|no idea)[.!]?", answer.strip(), re.I))


def source_context(seed: dict) -> str:
    return "\n\n".join(KNOWLEDGE[id_] for id_ in seed["source_ids"])


def total_score(grade: dict) -> int:
    return sum(grade["concept_scores"]) + grade["application"] + grade["clarity"]


def check_grade(grade: dict) -> None:
    def valid_score(value, maximum):
        return type(value) is int and 0 <= value <= maximum
    if not isinstance(grade, dict) or set(grade) != set(GRADE_PROPERTIES):
        raise InterviewError("The model returned unexpected feedback. Please retry.")
    scores = grade["concept_scores"]
    if not (isinstance(scores, list) and len(scores) == 3 and all(valid_score(v, 2) for v in scores)
            and valid_score(grade["application"], 3) and valid_score(grade["clarity"], 1)
            and all(isinstance(grade[k], list) and all(isinstance(v, str) for v in grade[k])
                    for k in ("strengths", "gaps", "errors"))
            and all(isinstance(grade[k], str) for k in ("improved_answer", "review_reason"))):
        raise InterviewError("The model returned invalid scores. Please retry.")


class OpenAIResponses:
    """Direct OpenAI Responses API over HTTPS; the secret stays server-side."""
    def __init__(self, key: str, model: str):
        self.key = key.strip()
        self.model = model.strip() or "gpt-4.1-mini"

    def __call__(self, name: str, schema: dict, instructions: str, data: dict) -> dict:
        if not self.key:
            raise InterviewError("OpenAI API key is missing. Add it to .env and restart.")
        payload = {
            "model": self.model,
            "store": False,
            "instructions": instructions,
            "input": json.dumps(data, ensure_ascii=False),
            "max_output_tokens": 2000,
            "text": {"format": {"type": "json_schema", "name": name, "schema": schema, "strict": True}},
        }
        request = Request(
            "https://api.openai.com/v1/responses",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Authorization": "Bearer " + self.key, "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=60) as response:
                result = json.load(response)
        except HTTPError as exc:
            messages = {
                401: "OpenAI rejected the API key. Check your .env file.",
                403: "Your OpenAI project does not have permission for this request.",
                404: "The configured OpenAI model is unavailable to your project.",
                429: "OpenAI rate limit or API quota reached. Check your billing and retry.",
            }
            raise InterviewError(messages.get(exc.code, f"OpenAI API request failed (HTTP {exc.code}). Please retry.")) from None
        except (URLError, TimeoutError, OSError, ValueError):
            raise InterviewError("Could not reach OpenAI. Check your connection and retry.") from None
        try:
            if result.get("status") != "completed":
                raise ValueError
            content = next(c["text"] for item in result["output"] for c in item.get("content", [])
                           if c.get("type") == "output_text")
            parsed = json.loads(content)
            if not isinstance(parsed, dict):
                raise ValueError
            return parsed
        except (KeyError, StopIteration, TypeError, ValueError):
            raise InterviewError("The AI did not return a complete valid response. Please retry.") from None

