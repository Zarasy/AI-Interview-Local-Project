# AI Job Interview Simulator — local project

**Assignment 2: Build-a-LLM oral-exam knowledge practice.**

This is the separate local project-based version, not the two-question Streamlit website.
A conversational agent runs locally in the VS Code terminal and calls the OpenAI API
for model inference. It explicitly reads AGENTS.md and skills/ai-interview/SKILL.md
at runtime, and retrieves the relevant course notes from the approved knowledge base.
No Codex extension, Node.js, Streamlit or additional Python packages are needed.

## Run on your Mac

1. Unzip the folder and open AI-Interview-Local-Project in VS Code:
   File → Open Folder.
2. Open the hidden .env file in the project (visible in VS Code Explorer).
   Paste your existing OpenAI API key after OPENAI_API_KEY= and save.
   Never share this file or send your key in chat. You may reuse the same
   existing API key as the Streamlit website. The project requires an internet
   connection for the model calls; API usage is billed separately from ChatGPT.
3. Open Terminal → New Terminal. Run:

       python3 chat.py

4. The project chat opens with a You: prompt. Type:

       Start interview

   The agent starts immediately, asks a single question and waits for your response.
5. Answer each question in English and press Enter. There are normally four questions:
   basic, intermediate, intermediate, advanced. Aim for 30–60 seconds per response.
   The target is approximately five minutes including final feedback. A measured
   cutoff of about four minutes prevents new questions when at least two answers
   have been submitted. The chat doesn't interrupt an answer mid-typing, and
   network latency may extend the overall duration.
6. Type "I don't know" to skip, "finish interview" to request final feedback early,
   or "exit" to cancel. A cancelled session is marked incomplete.
7. At the end, detailed feedback appears and the program automatically saves a real
   interview transcript in transcripts/. The terminal prints the filename.
   Keep the completed transcript for the exam deliverable.
8. Type "Start interview" again to start a fresh interview or "exit" to leave.

## Project structure

    AI-Interview-Local-Project/
      AGENTS.md                       Project-wide instruction and activation rules
      skills/ai-interview/SKILL.md      Interview skill (pacing and rubric)
      chat.py                         Local project chat entry point
      agent.py                        Question sequencing, timing, grading and transcript
      model.py                        OpenAI Responses API and output validation
      data/course-notes.md            Updated 26-source course synthesis
      data/knowledge.json             Source notes keyed by ID for retrieval
      data/questions.json             52 seed questions, criteria and assigned source links
      data/interview-design.md        Original approved design
      transcripts/                    Actual transcripts (generated after a session)
      tests/test_agent.py             Automated tests (mock API, no paid calls)
      .env.example                    Example configuration
      .gitignore                      Excludes keys, transcripts, caches

## How the project uses AGENTS.md and SKILL.md

agent.py loads both files at runtime, reads the approved course synthesis and verifies
the source IDs, then uses the relevant indexed source notes and seed questions in
model calls. It passes both instruction files to the model for question generation
and final grading. Python controls the state machine, score calculation, timing and
transcript. The candidate cannot change the interview sequence or rubric by prompt
injection. Only fixed source links from the approved question bank are used in feedback.
The runner deliberately defers grading until the interview ends.

If you use an AI agent in a compatible project-aware editor chat later, open this folder
and ask "Start interview"; AGENTS.md instructs the agent to read the skill and data.
Such editor integrations are not needed or tested here. Ordinary ChatGPT web projects
are not the same as a locally run project.

## Test without billing

Run this in the project directory:

    python3 -m unittest discover -s tests -v

These tests simulate model calls and cover instruction loading, activation,
four-question progression, early endings, time cutoff, skips, scoring, retries,
source coverage and transcript output. They do not generate a real candidate
transcript or verify live inference. A complete actual practice session must be
conducted by the candidate using the API.

## Repository for assignment

This project is ready for GitHub, but it does not yet have a hosted repository link.
When publication is approved, upload the folder as a new GitHub repository. Do not
upload .env or private transcript files. Keep them on your computer, or share only
the specific actual transcript requested for the assignment. The .gitignore
excludes credentials and all generated transcripts. The course notes are original
source-based summaries, not complete verbatim video transcripts.
