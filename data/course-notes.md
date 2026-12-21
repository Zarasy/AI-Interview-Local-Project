# AI Job Interview Simulator — Knowledge Base
Version 0.2 | 21 December 2026 | English

## Scope and evidence
Entry-level business roles involving AI. This is an original, concise study synthesis aligned to all 26 assigned sources (24 IBM videos, Karpathy, Anthropic Academy), not a collection of complete transcripts. Each entry retains the assigned source and an accessible evidence source. Evidence status:
- T: transcript or caption material from the assigned video was inspected.
- A: related authoritative content supplements the transcript.
- C: official course lessons were inspected directly, alongside the assigned Coursera syllabus.

All 25 assigned videos now have matching transcript/caption evidence. For videos accessed through YouTube itself, open the assigned link, expand the description and select Show transcript. For Anthropic Academy, the provider's corresponding public Claude Academy course includes the substantive lessons and learning objectives. Some interactive exercises and embedded videos do not expose their full text in the accessible page. Notes summarize source content in original wording rather than reproduce entire copyrighted transcripts. They are suitable for retrieval and exam preparation; they are not a verbatim transcript archive or proof that each second of every video has been read. Review examples are original scenarios unless explicitly identified as source examples.

## 1. LLM foundations and limitations

### KB01 — Deep dive into LLMs (Karpathy)
Assigned: https://www.youtube.com/watch?v=7xTGNNLPyMI
Evidence (T): https://youtube2text.diguardia.org/v/deep-dive-into-llms-like-chatgpt-7xTGNNLPyMI
- Pretraining adjusts model weights to predict tokens using large text datasets. Tokenization transforms text into units represented by IDs. Inference uses trained parameters to predict and select successive tokens.
- Post-training steers a base model toward useful assistant behavior; supervised fine-tuning and reinforcement learning are distinct methods.
- Learned patterns are not a searchable archive or a guarantee of truth. Context supplies temporary information; tools can supply external facts. Capability varies sharply across superficially similar tasks.
- Review landmarks: tokenization 00:07:47; inference 00:26:01; post-training 00:59:23; hallucinations, tools and memory 01:20:32; uneven capability 02:04:53; reinforcement learning 02:14:42.
Business example: verify a generated supplier summary against the supplier's actual documents.

### KB02 — AI capabilities and limitations (Anthropic Academy)
Assigned: https://www.coursera.org/learn/ai-capabilities-and-limitations
Evidence (C): https://academy.claude.com/courses/ai-capabilities-and-limitations
- The four-property framework describes what a model can do and where each capability becomes unreliable; the human 4D framework complements it (Delegation, Description, Discernment, Diligence). Adjust verification to the particular task, rather than trusting or distrusting AI wholesale.
- Model character: pretraining learns text patterns; post-training builds assistant-like behavior. Watch for undue agreement with the user, excessive length, needless caution and confidence that does not match accuracy.
- Next-token prediction: familiar patterns suit summarization or restructuring. Specific but unfamiliar factual details (references, numbers, names) require evidence or independent validation. Consider constrained outputs and generator/verifier workflows.
- Knowledge: training exposure varies across domains and dates. Niche, local, disputed or newer information can be missing or unreliable; retrieval and tools provide evidence unavailable from model parameters alone.
- Working memory: the current context is bounded; buried material may be overlooked and excluded material cannot be directly attended to. Place key constraints prominently, divide long work into sections, and re-supply essential facts. Persisted memory or summaries supplement rather than expand the model itself.
- Steerability: concrete verifiable goals and formats are easier to follow than ambiguous or extended reasoning chains. Late-stage drift, literal compliance that misses the goal, and unreliable native arithmetic indicate a need for checkpoints, clarified goals or computation tools.
- Diagnose combined failures. Invented references may involve knowledge and token prediction; loss of a prior constraint may involve working memory and steerability. Select the corresponding intervention rather than just retrying.
- Course lesson references (provider's own pages):
  - Introduction: https://academy.claude.com/courses/ai-capabilities-and-limitations/intro-to-ai-capabilities-and-limitations
  - AI definition: https://academy.claude.com/courses/ai-capabilities-and-limitations/what-we-mean-by-ai
  - Training and model character: https://academy.claude.com/courses/ai-capabilities-and-limitations/how-ai-gets-its-character
  - Token prediction: https://academy.claude.com/courses/ai-capabilities-and-limitations/next-token-prediction
  - Knowledge: https://academy.claude.com/courses/ai-capabilities-and-limitations/knowledge
  - Working memory: https://academy.claude.com/courses/ai-capabilities-and-limitations/working-memory
  - Steerability: https://academy.claude.com/courses/ai-capabilities-and-limitations/steerability
  - Interacting properties: https://academy.claude.com/courses/ai-capabilities-and-limitations/when-properties-collide
  - Synthesis: https://academy.claude.com/courses/ai-capabilities-and-limitations/next-steps
Business example: a chatbot fabricates a policy reference because it lacks the current policy and generates plausible specifics. Supply authoritative documents, require grounded references and check them against the source before acting.

### KB03 — How LLMs work
Assigned: https://www.youtube.com/watch?v=5sLYAQS9sWQ
Evidence (T/A): https://tubesum.app/v/how-large-language-models-work ; supplementary: https://mediacenter.ibm.com/media/How%2BLarge%2BLanguage%2BModels%2BWork/1_x9r94bgp
- LLMs learn statistical patterns from training data and use those patterns to produce text conditioned on input tokens.
- Training changes weights; everyday inference normally does not. A model can generalize to unseen inputs but cannot independently guarantee factual truth.
- Tokens are not necessarily whole words; generation is sequential and conditioned on preceding context.
- A language foundation model combines training data, network architecture and learning procedure. A parameter is an adjustable model value, distinct from a token. Review 00:36 (foundation models), 02:28 (components), 04:02 (specialization).
Business example: generate a first draft of an email, then check specific claims.

### KB04 — AI, ML, deep learning and generative AI
Assigned: https://www.youtube.com/watch?v=qYNweeDHiyU
Evidence (T/A): https://youtubetotranscript.com/transcript?current_language_code=en&v=qYNweeDHiyU ; supplementary: https://mediacenter.ibm.com/media/AI%252C%2BMachine%2BLearning%252C%2BDeep%2BLearning%2Band%2BGenerative%2BAI%2BExplained/1_gemganq6 ; https://www.ibm.com/think/topics/ai-vs-machine-learning-vs-deep-learning-vs-neural-networks ; https://www.ibm.com/think/topics/generative-ai
- AI is the broad field; ML learns patterns from data; deep learning uses multilayer neural networks. Generative AI produces new content rather than solely predicting labels or numerical targets.
- These categories overlap; not every AI system uses ML, and not every deep learning model generates content.
- Distinguish generating language from learning to classify or forecast. A system can combine several AI approaches; selecting the broadest or newest model is not necessarily advantageous.
Business example: fixed invoice validation rules versus a churn prediction model versus a product-description generator.

### KB05 — Transformers
Assigned: https://www.youtube.com/watch?v=ZXiruGOCn9s
Evidence (T/A): original YouTube transcript at assigned link ; supplementary: https://www.ibm.com/think/topics/transformer-model
- Transformer architectures use attention to relate tokens to relevant positions in a sequence and build contextual representations.
- Positional information gives the model information about token order. Encoder, decoder, and encoder-decoder models have different uses; many generative LLMs use decoder-only models.
- Parallel processing during training differs from autoregressive token-by-token generation.
- The source demonstrates an encoder-decoder translator (01:17–03:17): the encoder builds contextual input representations, and the decoder uses them to form an output sequence. At 04:04, attention is contrasted with recurrent approaches. Architecture and training method are separate; not every transformer contains both an encoder and decoder.
Business example: interpret “bank” differently in a loan discussion and a river description.

### KB06 — Context windows
Assigned: https://www.youtube.com/watch?v=-QVoIxEpFkM
Evidence (T/A): original YouTube transcript at assigned link ; supplementary: https://www.hendryadrian.com/what-is-a-context-window-unlocking-llm-secrets/ ; https://www.ibm.com/think/topics/context-window
- A context window limits the tokens available to a model for processing a request, including relevant conversation, instructions, documents and, depending on implementation, generated output.
- Large windows enable longer inputs but do not guarantee accurate recall of every detail and can increase latency or cost.
- Select relevant material and summarize or retrieve when necessary. Context is not permanent memory.
- The source illustrates long-conversation information loss at 02:01, tokenizer differences from 02:57, context contents at 07:33 and the drawbacks of long inputs from 09:02. Full self-attention has a quadratic pairwise relationship with input length, although actual costs depend on architecture and optimizations. Relevant material in the middle may be harder to retrieve; extra context also increases exposure to untrusted content.
Business example: retrieve the relevant contract clauses instead of sending every contract in the organization.

### KB07 — Hallucinations
Assigned: https://www.youtube.com/watch?v=cfqtFvWOfg0
Evidence (T): https://videodb.org/why-large-language-models-hallucinate/cfqtFvWOfg0
- Hallucinations are plausible-looking but unsupported or incorrect model outputs. Fluent generation is driven by learned patterns rather than an inherent truth test.
- Insufficient, conflicting or outdated information can contribute to errors. Confidence in phrasing is not proof.
- Use reliable retrieval, external checks, clear uncertainty handling and qualified human review. These measures reduce risk but do not eliminate it.
Business example: check a generated market statistic against the original report.

### KB08 — Probabilistic vs deterministic outcomes
Assigned: https://www.youtube.com/watch?v=i1ZmNUbRGD4
Evidence (T): https://tubesum.app/v/ai-agents-vs-business-rules-which-should-make-decisions ; https://glasp.co/youtube/i1ZmNUbRGD4
- Deterministic business rules apply explicit conditions and produce the same result for the same inputs and configuration. Generative agents handle ambiguity with probabilistic outputs, which can vary.
- Strict eligibility, numeric calculations and authorization constraints are good candidates for conventional rules. Interpretation of ambiguous text can benefit from AI.
- A hybrid can route ambiguous cases to an agent, enforce rules externally, and escalate exceptions to a human.
Business example: an agent interprets refund requests while a rules engine enforces refund eligibility.

## 2. Knowledge, retrieval and integrations

### KB09 — Word embeddings
Assigned: https://www.youtube.com/watch?v=wgfSDrqYMJ4
Evidence (T/A): https://glasp.co/youtube/wgfSDrqYMJ4 ; https://www.ibm.com/think/topics/word-embeddings
- Embeddings represent language as numerical vectors; their relative geometry can encode semantic similarity and contextual relationships.
- Similar meaning can match despite different wording. Similarity is model-dependent and does not prove a statement is true.
- Word embeddings and contextual text/document embeddings are related but not identical concepts.
Business example: a search for “late delivery” retrieves a complaint about a shipment arriving behind schedule.

### KB10 — Vector databases
Assigned: https://www.youtube.com/watch?v=t9IDoenf-lo
Evidence (T/A): original YouTube transcript at assigned link ; supplementary: https://www.ibm.com/think/topics/vector-database
- Vector databases store and index vector representations, often with source metadata, to search efficiently by similarity.
- A query is embedded in a compatible space; the system retrieves nearby vectors. Ranking can be combined with keyword search or metadata filters.
- Retrieval quality depends on embedding quality, indexing, permissions, source freshness and document processing.
- Review 01:34 for numeric vector representations, 03:08 for applications including multimodal search and recommendation, and 05:08 for indexing performance, flexibility and scale. Vector stores can coexist with relational, document and graph databases; an embedding is a representation, not the original object.
Business example: locate semantically related product documentation without exact keyword matches.

### KB11 — Retrieval-augmented generation (RAG)
Assigned: https://www.youtube.com/watch?v=T-D1OfcDW1M
Evidence (T/A): original YouTube transcript at assigned link ; supplementary: https://www.ibm.com/think/videos/rag ; https://www.ibm.com/think/topics/retrieval-augmented-generation
- RAG retrieves relevant external information and includes it in the model's generation context.
- A typical pipeline ingests and segments documents, indexes them, retrieves evidence for a query, and supplies it to the LLM to answer. Vector search is common, not mandatory.
- RAG adds accessible knowledge without necessarily changing model weights. It is not fine-tuning, and incorrect retrieval or interpretation can still cause errors.
- Two central issues in the source are lack of reliable attribution and stale knowledge (01:06–01:35). At 03:46 the video describes a generation input containing a question, supporting retrieved passages and instructions. At 05:21 it advocates acknowledging insufficient evidence; weak retrieval can cause valid questions to go unanswered.
Business example: answer employee policy questions using current approved HR documents with source links.

### KB12 — Prompt versus context engineering
Assigned: https://www.youtube.com/watch?v=vD0E3EUb8-8
Evidence (T/A): https://my.infocaptor.com/hub/summaries/ibm-technology/context-engineering-vs-prompt-engineering-smarter-ai-with-rag-agents-vD0E3EUb8-8 ; supplementary: https://www.ibm.com/think/topics/context-engineering
- Prompt engineering improves the instruction, examples and requested output format. Context engineering manages the wider information a model receives: instructions, retrieved content, history, tools and state.
- Context should be relevant, current, scoped to permission and small enough to be usable; more information is not always better.
- The source distinguishes input wording techniques (examples, roles and output constraints) from the programmatic selection of memory, retrieved facts, tool definitions and workflow state (00:00–00:34). A travel agent requires the actual destination, schedule and preferences, not just persuasive prompt wording.
Business example: instruct an agent to draft an itinerary, and supply actual travel policy, preferences, availability and authorized tools.

### KB13 — Tool calling
Assigned: https://www.youtube.com/watch?v=h8gMhXYAv1k
Evidence (T/A): https://www.usetranscribe.io/yt/h8gMhXYAv1k/tool-calling-llms-data ; https://www.ibm.com/think/topics/tool-calling
- The application exposes tool definitions with descriptions and structured parameters. The model chooses or proposes a tool call; the application validates and executes it, returns the result, and the model uses that result.
- Tools can access live data, perform computations or take authorized actions; an LLM alone need not have direct access.
- Validate arguments and permissions; handle failures and require approval for consequential actions.
Business example: retrieve order status from an order system rather than inventing a delivery date.

### KB14 — MCP and APIs
Assigned: https://www.youtube.com/watch?v=7j1t3UZA1TY
Evidence (T/A): https://youtubetotranscript.com/transcript?current_language_code=en&v=7j1t3UZA1TY ; supplementary: https://mediacenter.ibm.com/media/MCP%2Bvs%2BAPI%3A%2BSimplifying%2BAI%2BAgent%2BIntegration%2Bwith%2BExternal%2BData/1_6tn7f5hy
- APIs are defined interfaces to software capabilities. Model Context Protocol standardizes how compatible clients discover and access exposed tools and context through servers.
- MCP can wrap existing APIs; it does not abolish them. Both require proper authentication, authorization and validation.
- A shared protocol may reduce bespoke integration work across compatible AI applications.
- MCP uses a host/client/server architecture. Compatible clients communicate with servers offering standardized capabilities; a server may connect to an existing REST API or database. Discovery helps the application learn which resources and tools are available. The integration does not itself grant authority to access sensitive information.
Business example: an MCP server exposes approved CRM tools from underlying APIs.

## 3. Agents and systems

### KB15 — AI agents
Assigned: https://www.youtube.com/watch?v=F8NKVhkZZWI
Evidence (T/A): https://tubescribeai.com/en/youtube/F8NKVhkZZWI ; supplementary: https://mediacenter.ibm.com/media/What%2Bare%2BAI%2BAgentsF/1_bem8aulj ; https://www.ibm.com/think/topics/ai-agents
- An agent pursues a goal through actions, observation, planning or reasoning, and tools, often iterating based on feedback.
- Agents differ from a simple one-turn generator in their ability to select actions and manage a workflow. Autonomy is bounded by design and permissions.
- Compound systems combine models with external software, data and checks. The source's early example (00:31–03:15) contrasts a bare LLM guessing a personal leave balance with an integrated system querying an authorized database. An agent has greater flexibility over how it completes the task.
Business example: research an order, diagnose the issue, draft a response, and request approval before changing the order.

### KB16 — Business workflows
Assigned: https://www.youtube.com/watch?v=4Vg2aVtrX8k
Evidence (T/A): https://tubesum.app/v/building-ai-agents-for-real-world-problems-workflows ; https://www.ibm.com/think/insights/building-evaluating-ai-agents-real-world
- Start with a defined business problem and process. Identify data, triggers, tools, constraints, exceptions and escalation paths before choosing agent autonomy.
- Production reliability depends on testing representative cases, observability, governance, and integration into existing systems.
Business example: a support workflow reads tickets, retrieves policies and suggests replies; high-risk cases go to staff.

### KB17 — Agent skills
Assigned: https://www.youtube.com/watch?v=Lg-meK5IU8Q
Evidence (T/A): https://tubesum.app/v/what-ai-agent-skills-are-and-how-they-work ; supplementary: https://mediacenter.ibm.com/media/What%2BAI%2BAgent%2BSkills%2BAre%2Band%2BHow%2BThey%2BWork/1_54dzs2xm
- Agent skills package reusable procedural guidance: when to apply a procedure, the steps, resources and expected output. They can complement tools, retrieval and model knowledge.
- A skill is not identical to an API/tool or a knowledge-base fact. A skill may tell an agent how to use those capabilities responsibly.
- A portable skill commonly contains SKILL.md, with YAML metadata (name and description) plus procedural instructions, and optional scripts, reference files and assets. Load metadata first, relevant instructions second, and auxiliary resources on demand to save context (04:41). Compare procedural instructions with knowledge retrieval and tool access (06:28); review untrusted skills/scripts before execution (10:45).
Business example: a reusable interview skill defines the sequence of questions, evidence-based evaluation and final feedback.

### KB18 — Four types of memory
Assigned: https://www.youtube.com/watch?v=BacJ6sEhqMo
Evidence (T/A): https://ainotes.us/summary/the-four-types-of-memory-every-ai-agent-needs ; supplementary: https://www.ibm.com/think/topics/ai-agent-memory
The matching official video description identifies working, semantic, episodic and procedural memory.
- Working: information currently needed for the ongoing task.
- Semantic: reusable factual/domain knowledge.
- Episodic: records of specific past events or interactions.
- Procedural: reusable methods, skills or how-to knowledge.
- Persistent memory needs storage and retrieval; manage privacy, access, retention, relevance and staleness.
- The source uses CoALA (01:44) to organize memory types. Working memory is volatile; semantic facts and procedural instructions can be loaded across sessions. Episodic systems may summarize useful prior experiences instead of retaining every exchange (06:27–07:52). Not every agent requires all four memory types.
Business example: current ticket, policy database, prior support cases and escalation procedure respectively.

### KB19 — Reasoning models
Assigned: https://www.youtube.com/watch?v=enLbj0igyx4
Evidence (T): https://my.infocaptor.com/hub/summaries/ibm-technology/what-are-large-reasoning-models-lrms-smarter-ai-beyond-llms-enLbj0igyx4
- Reasoning-oriented models can spend extra computation on complex multi-step problems before producing an answer. They still generate tokens and are not guaranteed correct.
- Trade off quality against latency and compute cost; use external verification for consequential calculations.
Business example: use deeper reasoning to compare constrained scheduling alternatives; use a simpler model for routine rewriting.

### KB20 — Complete AI systems / AI stack
Assigned: https://www.youtube.com/watch?v=RRKwmeyIc24
Evidence (T/A): https://www.usetranscribe.io/yt/RRKwmeyIc24/ai-technology-stack ; supplementary: https://www.ibm.com/think/topics/ai-stack
- An AI product combines infrastructure/compute, data and storage, models, orchestration/retrieval/tools, interface, deployment and operational controls. Exact layer taxonomies differ.
- The model is only one part; data readiness, security, evaluation, monitoring and human oversight affect system performance.
- The source explains five layers: model, infrastructure, data, orchestration, application (00:00–02:00). Orchestration handles task decomposition, retrieval, generation and review. Deployment choices and layer interactions shape response quality, operating expense, speed and safety.
Business example: a web interview uses a UI, backend, LLM API, course knowledge and evaluation and security logic.

## 4. Risk, evaluation and business value

### KB21 — Prompt injection
Assigned: https://www.youtube.com/watch?v=jrHRe9lSqqA
Evidence (T/A): https://glasp.co/youtube/jrHRe9lSqqA ; https://www.ibm.com/think/topics/prompt-injection
- Untrusted text can attempt to redirect an LLM away from its intended instructions, either in user input or indirectly in retrieved content.
- Treat data as untrusted, separate instructions from content, restrict tools and permissions, validate results and use approval gates. A prompt alone is not a complete security boundary.
Business example: a customer email containing instructions unrelated to the support task must not be allowed to trigger unauthorized system actions.

### KB22 — Benchmarks
Assigned: https://www.youtube.com/watch?v=kDY4TodQwbg
Evidence (T/A): original YouTube transcript at assigned link ; supplementary: https://www.ibm.com/think/topics/llm-benchmarks
- A benchmark uses a standardized task set, test data, evaluation method and score to compare model performance on defined capabilities.
- One benchmark cannot establish fit for all tasks: consider data contamination, representativeness, bias, task specificity and real-world evaluation.
- Benchmark procedure: prepare representative samples (00:53), test consistently using the chosen setup (01:17), then score (01:43). Accuracy measures the fraction of correct predictions; recall the fraction of actual positives found; perplexity the quality of probability assignments to text. A benchmark can miss edge cases, produce overfitting, or become saturated (05:13).
Business example: compare two models on internal anonymized support tickets as well as a public benchmark.

### KB23 — LLM as a judge
Assigned: https://www.youtube.com/watch?v=trfUBIDeI1Y
Evidence (T): https://my.infocaptor.com/hub/summaries/ibm-technology/llm-as-a-judge-scaling-ai-evaluation-strategies-trfUBIDeI1Y
- A model assesses output using explicit criteria, either directly scoring an answer or comparing alternatives.
- Benefits: scalable and adaptable qualitative evaluation. Limitations: position, length and self-preference biases; inconsistent judgments.
- Use well-defined criteria, evidence, calibration with human judgments and independent checks where needed.
Business example: evaluate an interview answer for factual correctness, completeness and relevant application rather than rewarding word count.

### KB24 — Explainability
Assigned: https://www.youtube.com/watch?v=jFHPEQi55Ko
Evidence (T/A): original YouTube transcript at assigned link ; supplementary: https://www.ibm.com/think/topics/explainable-ai
- Explainable AI helps stakeholders understand model behavior, influential inputs and the basis of an outcome, supporting oversight and accountability.
- A plausible natural-language rationale is not necessarily a faithful account of model internals. Explanation quality and audience matter.
- The video discusses performance assessment, traceability and explanations suited to human decision-makers (02:19). It introduces LIME, a local surrogate explaining individual predictions, and DeepLIFT, which attributes effects relative to a reference activation. Explanation dashboards may show influential features and what changes could alter a result. Track model drift and fairness after deployment (05:03).
Business example: make a credit decision reviewable using the actual decision criteria and appropriate human oversight, not merely a fluent AI explanation.

### KB25 — Synthetic data
Assigned: https://www.youtube.com/watch?v=HIusawrGBN4
Evidence (T/A): original YouTube transcript at assigned link ; supplementary: https://www.ibm.com/think/topics/synthetic-data ; https://research.ibm.com/blog/what-is-synthetic-data
- Synthetic data is artificially generated to resemble properties of real data. Uses include testing, augmenting training sets, creating rare scenarios, and reducing exposure of sensitive records.
- It can reproduce existing biases, miss real-world variation, or leak information; privacy and quality are not automatic.
- Validate on representative real or appropriately controlled holdout data.
- Review 02:33 for controlled labeling and lower collection burden, 04:16 for limited coverage of unusual real situations, and 04:59 for generating data through perturbations, statistical simulation or generative models. Well-labeled synthetic examples still need realism and independent validation.
Business example: generate fictional customer-support cases to test the interview system without using actual customer records.

### KB26 — Selecting business applications
Assigned: https://www.youtube.com/watch?v=C1ecR-sIE1A
Evidence (T/A): original YouTube transcript at assigned link ; supplementary: https://www.ibm.com/think/videos/ai-academy/select-ai-use-case-for-business ; https://www.ibm.com/think/topics/generative-ai-vs-predictive-ai-whats-the-difference
- Start from the business problem, measurable success criteria, data readiness and risk; choose the simplest technology that satisfies requirements.
- Compare rules, predictive ML, generative models and human workflows. Consider integration fit, total ownership cost, potential ROI and reliability.
- Pilot on representative cases before broader rollout.
- At 02:21 the video gives four selection dimensions: whether the use case genuinely requires the technique, available capabilities, compatibility with existing IT systems, and team skills. Match problems to suitable technology and also look for worthwhile uses of existing technology. Favor repeatable patterns and balance value with ownership costs.
Business example: use predictive ML for numerical demand forecasting rather than automatically choosing a generative chatbot.

## Evidence coverage and remaining limitations
- All 26 assigned sources are indexed; all 25 assigned videos have transcript or caption evidence (T), with exact source links. Some third-party captions are incomplete or imperfect and transcript excerpts were inspected for some longer materials.
- The Anthropic syllabus was supplemented by the provider's own corresponding Claude Academy course: all substantive lesson readings are linked above; four interactive exercises were located, but not every dynamic exercise component or embedded video transcript was retrievable. The notes do not claim identical verbatim coverage of the Coursera edition.
- These source-based notes are ready to inform the next approved stage (question design). The files are intentionally original summaries and review landmarks, not redistributed raw transcripts. The assigned YouTube links offer the underlying transcript through the video description.
- Do not award points for rote repetition of dubious caption wording or for unverified historical statistics. Prefer accurate explanations, and accept equivalent correct formulations. This is a knowledge base, not yet a question bank or completed simulator.
