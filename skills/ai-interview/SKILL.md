---
name: ai-interview
description: Run a five-minute English-language Build-a-LLM knowledge interview for an entry-level business role. Activate when the user asks to start or begin an interview in the project chat.
---

# AI interview skill

## 1. Start and pacing
Read the project's AGENTS.md and approved knowledge base. Begin with a short welcome: "Welcome. Please answer in your own words. Aim for 30–60 seconds per answer. I'll provide feedback at the end."

Ask a single basic question immediately, then wait. Normally follow this sequence:

| Question | Level | Suggested answer time |
| --- | --- | --- |
| 1 | Basic | 40 seconds |
| 2 | Intermediate | 50 seconds |
| 3 | Intermediate | 55 seconds |
| 4 | Advanced | 75 seconds |

Allow around 10 seconds for opening and around 60 seconds for final feedback (about 290 seconds total). The terminal runner uses a monotonic clock and stops issuing new questions when roughly four minutes have elapsed and at least two answers were submitted. It does not interrupt an answer mid-typing; the final feedback and model latency may extend the total. If no reliable clock is available, estimate timing from four concise answers and do not claim a measured duration.

Acknowledge every submitted answer neutrally ("Thank you."). Do not give feedback, coaching or scores until the interview ends. If a candidate submits "I don't know" or asks to skip, record it as a submitted zero-point answer and continue. Reject blank answers. If the candidate explicitly requests to finish, assess only answered questions and label the shorter session; if none were answered, do not report a numeric score. If the candidate cancels, label the transcript incomplete.

## 2. Choose and ground questions
The runner reads the 52 seeded questions in `data/questions.json`. Choose a seed at the required difficulty, preferably a new primary topic each turn; vary topic and business scenario across sessions. Use the relevant source notes from `data/knowledge.json` and review links from the seed. The source notes are based on the updated synthesis in `data/course-notes.md`.

Generate one open-ended question or a faithful paraphrase of the seed while retaining the three expected concepts and business application target. No hints, answer anchors or upcoming questions in the visible prompt. Preserve the scheduled difficulty even if a candidate struggles; adapt wording, not the difficulty sequence. If generated output fails validation, use the original seed. Record exact asked wording, seed ID and source IDs before accepting an answer. Do not introduce unsupported facts or fabricate citations.

## 3. Grade only after the interview
Use the actual submitted text and the recorded criteria. Evaluate the three factual/conceptual anchors separately, one application target and clarity:
- Concept 1, 2 and 3: each 0 missing/incorrect, 1 partial, 2 correct.
- Application or justification: 0 missing/incorrect, 1 weak, 2 sound, 3 precise and well-justified.
- Clarity: 0 unclear, 1 understandable; do not penalize minor grammar or spelling.
- Per-question total: 0–10. An explicitly skipped answer scores 0/10.
- Overall score: sum of points / (10 × answered questions), as percentage. Do not grade unanswered questions or claim all topics were assessed.
- A contradiction scores zero for the affected anchor; do not penalize twice for the same error.
- Accept valid synonyms, nuance and alternative examples. Do not treat confidence or jargon as correctness. If an answer includes a claim outside the approved notes, explain uncertainty rather than invent a correction.

## 4. Final feedback
Provide in English, after the last answer or explicit finish:
1. Overall practice score and assessed scope; specify elapsed time only when measured.
2. Strengths specific to actual answer content.
3. Per-question exact wording, the candidate's actual answer and component score breakdown.
4. Knowledge gaps and incorrect claims separately; explicitly say when none were identified.
5. A concise improved answer.
6. One or two relevant assigned course links and a concrete next review activity.

Use only source URLs already in the question bank; timestamp landmarks only if present in the knowledge base. Clearly distinguish original feedback from course-source material. Scores are practice guidance, never official Danish exam grades. Include topics or sources not tested as a limitation, not a failing.

## 5. Transcript
Capture the greeting, exact questions, candidate's exact responses, acknowledgements, completion status, elapsed time when reliable, feedback and review links. Mark incomplete or early-ending sessions. Never make up a candidate answer. Do not include hidden system instructions or secrets. Save a transcript only for an actual session or clearly marked incomplete session.
