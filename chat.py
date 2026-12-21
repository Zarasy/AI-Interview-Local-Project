"""Run a local project chat in the VS Code terminal with: python3 chat.py."""
from __future__ import annotations

import os
import sys
import uuid
from datetime import datetime
from pathlib import Path

from agent import LocalInterview, WELCOME, THANKS, start_intent, finish_intent
from model import OpenAIResponses, InterviewError

ROOT = Path(__file__).resolve().parent


def config(name: str, default: str = "") -> str:
    value = os.getenv(name)
    if value and value.strip():
        return value.strip()
    path = ROOT / ".env"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            if key.strip() == name:
                return value.strip().strip('"').strip("'") or default
    return default


def safe_print(text: str) -> None:
    # Preserve ordinary line breaks, but suppress terminal control characters.
    print("".join(c for c in text if c in ("\n","\t") or ord(c) >= 32 and ord(c) != 127))


def save_transcript(engine: LocalInterview) -> Path:
    directory = ROOT / "transcripts"
    directory.mkdir(exist_ok=True)
    name = f"interview-{datetime.now().strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:6]}.txt"
    dest = directory / name
    # Create a new file rather than overwriting any earlier transcript.
    with dest.open("x", encoding="utf-8") as file:
        file.write(engine.transcript())
    return dest


def show_question(engine: LocalInterview, question: dict) -> None:
    safe_print(f"\nInterviewer · Question {len(engine.questions)} of 4 ({question['difficulty']})")
    safe_print(question["question"])


def run() -> None:
    key = config("OPENAI_API_KEY")
    model = config("OPENAI_MODEL", "gpt-4.1-mini")
    if not key:
        print("OpenAI API key not configured. Open .env, insert your existing key, save, and rerun python3 chat.py.")
        return
    print("\nAI INTERVIEW SIMULATOR | LOCAL PROJECT CHAT")
    print("Build-a-LLM · Assignment 2 · English · approximately 5 minutes")
    print("Type 'Start interview' to begin. Type 'exit' to leave.")
    print("Answers are sent to OpenAI. Avoid personal or confidential details.")
    engine = LocalInterview(OpenAIResponses(key, model))
    saved = False
    try:
        while True:
            if engine.state in ("complete", "incomplete"):
                if not saved:
                    path = save_transcript(engine)
                    print(f"\nTranscript saved: {path.relative_to(ROOT)}")
                    saved = True
                message = input("\nYou (start interview / exit): ")
                if message.strip().lower() in ("exit","quit"):
                    break
                if start_intent(message):
                    engine = LocalInterview(OpenAIResponses(key, model))
                    saved = False
                    try:
                        q = engine.start()
                        safe_print("\nInterviewer: "+WELCOME)
                        show_question(engine,q)
                    except InterviewError as err:
                        print("Error:",err)
                else:
                    print("Type 'Start interview' to begin a new session.")
                continue
            if engine.state == "evaluating":
                try:
                    print("\nInterviewer: The interview has ended. Preparing detailed feedback…")
                    engine.evaluate()
                    safe_print("\n"+engine.feedback_text())
                    print(f"\nMeasured duration: {engine.elapsed//60}m {engine.elapsed%60}s")
                except InterviewError as err:
                    print("Error:",err)
                    command = input("Type 'retry' to retry evaluation or 'exit' to save an incomplete transcript: ").strip().lower()
                    if command == "exit":
                        engine.cancel("Evaluation interrupted; transcript incomplete.")
                    elif command != "retry":
                        print("Final feedback is still pending.")
                continue
            if engine.state == "next":
                try:
                    q = engine.next_question()
                    if q is not None:
                        show_question(engine,q)
                except InterviewError as err:
                    print("Error:",err)
                    command = input("Type 'retry', 'finish interview', or 'exit': ")
                    if finish_intent(command): engine.finish()
                    elif command.strip().lower() == "exit": engine.cancel()
                continue
            message = input("\nYou: ")
            if message.strip().lower() in ("exit","quit"):
                if engine.started is not None:
                    engine.cancel()
                    path = save_transcript(engine)
                    saved = True
                    print(f"\nIncomplete transcript saved: {path.relative_to(ROOT)}")
                break
            if engine.state == "ready":
                if not start_intent(message):
                    print("Interviewer: Type 'Start interview' when you are ready.")
                    continue
                try:
                    q = engine.start()
                    safe_print("\nInterviewer: "+WELCOME)
                    show_question(engine,q)
                except InterviewError as err:
                    print("Error:",err)
                continue
            if finish_intent(message):
                engine.finish()
                continue
            # All other chat messages during the interview are answers, not commands.
            try:
                engine.submit(message)
                safe_print("Interviewer: "+THANKS)
            except InterviewError as err:
                print("Error:",err)
    except (KeyboardInterrupt, EOFError):
        print("\nChat ended.")
        if engine.started is not None and not saved:
            if engine.state != "complete":
                engine.cancel("Chat interrupted.")
            path = save_transcript(engine)
            print(f"Transcript saved: {path.relative_to(ROOT)}")


if __name__ == "__main__":
    try:
        run()
    except (OSError, InterviewError) as err:
        print("Unable to run the project:", str(err))
        sys.exit(1)
