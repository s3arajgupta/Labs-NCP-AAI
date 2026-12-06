This repository contains the curriculum, lab specs, setup guides, and rubrics under [course/](file:///e:/Learning/Labs-NCP-AAI/course) — there is no starter code or pre-built solution folder here. You create your own working folders (e.g., `labs/lab_01_agent_loop/`, `capstones/`, etc.) and build the artifacts yourself as you progress.

Here is the best way to approach all 12 labs and 2 capstones without spoiling any solutions.

---

### 1. Do Platform Setup First (Before Lab 1)

Work through the four prerequisite guides in [course/platform_setup/](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup) in order so your environment and credentials are verified before you touch Lab 1:

1. [build_nvidia_account_and_api_key.md](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup/build_nvidia_account_and_api_key.md) — create your `build.nvidia.com` account and `NVIDIA_API_KEY`.
2. [first_nim_api_call.md](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup/first_nim_api_call.md) — verify hosted NIM API access (satisfies **Milestone 1**).
3. [first_nat_workflow.md](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup/first_nat_workflow.md) — install `nvidia-nat` and verify a minimal NAT workflow.
4. [first_guardrails_run.md](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup/first_guardrails_run.md) — verify `nemoguardrails` + `langchain-nvidia-ai-endpoints` in library mode.

Install packages **phase by phase** using [feature_to_install_matrix.md](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup/feature_to_install_matrix.md) rather than trying to install everything upfront (especially since `nvidia-nat` extras like `[langchain]`, `[eval]`, `[profiling]`, `[observability]`, and `[server]` vary by version and lab).

**Hardware & Docker expectations:**

- **CPU laptop + internet** is enough for almost everything (hosted NIM APIs handle inference).
- **Docker** becomes required starting in **Lab 3** (Redis), optionally **Lab 4** (Milvus; FAISS works CPU-only), **Lab 6** (Redis), and **Labs 10–12** (FastAPI/Compose deployment + Phoenix).
- **Local GPU** is **optional** throughout — only needed if you choose self-hosted NIMs ([optional_self_hosted_nim.md](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup/optional_self_hosted_nim.md)), Milvus cuVS, or full Blueprint deployment.

---

### 2. Pick Your Pacing Track

Choose one of two structures depending on your schedule:

- **Full Curriculum (6 or 10 weeks):** Follow [01_learning_path.md](file:///e:/Learning/Labs-NCP-AAI/course/01_learning_path.md). Pair each module in [course/modules/](file:///e:/Learning/Labs-NCP-AAI/course/modules) with its matching lab, then finish both capstones.
- **Accelerated Hands-On (3 / 7 / 14 days):** Follow [minimum_nvidia_path.md](file:///e:/Learning/Labs-NCP-AAI/course/minimum_nvidia_path.md) if you want artifact-driven checkpoints fast (the 14-day path covers all 8 mandatory milestones in [milestones.md](file:///e:/Learning/Labs-NCP-AAI/course/milestones.md)).

---

### 3. How the 12 Labs + 2 Capstones Chain Together

Labs are cumulative — keep a clean repo structure (as shown in [01_learning_path.md](file:///e:/Learning/Labs-NCP-AAI/course/01_learning_path.md#L87-L109)) because later labs directly import or wrap earlier artifacts:

#### Phase 1: Foundations (Labs 1–3)

- **Lab 1 — [lab_01_agent_loop.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_01_agent_loop.md):** Build a raw Python Perceive→Reason→Act→Observe loop against hosted NIM, then rebuild it in NAT and compare them. *(Milestones 1 & 2)*
- **Lab 2 — [lab_02_architecture_patterns.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_02_architecture_patterns.md):** Benchmark multiple NAT agent types (`Tool Calling`, `ReAct`, `Reasoning`, `ReWOO`) on the same task using the NAT Profiler. *(Milestone 3)*
- **Lab 3 — [lab_03_planning_memory.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_03_planning_memory.md):** Integrate NAT memory with an in-memory store first, then swap to Redis (Docker) for persistence. *(Milestone 2 cont.)*

#### Phase 2: Core Development (Labs 4–7)

- **Lab 4 — [lab_04_rag_pipeline.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_04_rag_pipeline.md):** Build a corpus, test chunking strategies, embed/rerank/generate via NIM endpoints, and index into FAISS (or Milvus via Docker). *(Milestone 4)*
- **Lab 5 — [lab_05_tool_agent.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_05_tool_agent.md):** Wrap your Lab 4 RAG pipeline + custom Python functions + SQLite + MCP client into NAT functions/function groups. *(Requires Labs 3 & 4)*
- **Lab 6 — [lab_06_nat_pipeline.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_06_nat_pipeline.md):** Unify memory (Lab 3), RAG (Lab 4), and tools (Lab 5) into one production-style NAT YAML pipeline with middleware, auth, profiling, and observability. *(Requires Labs 3–5)*
- **Lab 7 — [lab_07_multi_agent.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_07_multi_agent.md):** Split capabilities into specialist agents and coordinate them via NAT Router Agent and A2A servers. *(Requires Lab 6)*

#### Phase 3: Quality & Safety (Labs 8–9)

- **Lab 8 — [lab_08_evaluation.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_08_evaluation.md):** Build a multi-category JSONL eval set and run NAT RAG eval, trajectory eval, custom LLM-as-Judge evaluators, red teaming, and the Sizing Calculator. *(Requires Labs 4–6)*
- **Lab 9 — [lab_09_guardrails.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_09_guardrails.md):** Layer NeMo Guardrails (Colang 2.0 input/output/execution/topical/dialog rails + Content Safety & Jailbreak Detection NIMs) and NAT defense/red-teaming middleware onto your Lab 6 agent. *(Milestone 5; requires Lab 6)*

#### Phase 4: Production & Oversight (Labs 10–12)

- **Lab 10 — [lab_10_deployment.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_10_deployment.md):** Package the Lab 6 + Lab 9 pipeline into a NAT FastAPI server, containerize with Docker Compose, and load-test it. *(Requires Labs 6 & 9)*
- **Lab 11 — [lab_11_monitoring.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_11_monitoring.md):** Wire OpenTelemetry traces from NAT + Guardrails into Phoenix (or Langfuse), add redaction, and debug injected failures. *(Milestone 7; requires Lab 10)*
- **Lab 12 — [lab_12_human_loop.md](file:///e:/Learning/Labs-NCP-AAI/course/labs/lab_12_human_loop.md):** Add interactive WebSocket approval gates, execution rails, and audit-trail logging to your deployed stack. *(Requires Labs 9–11)*

#### Capstones & Reference Architecture

- Also work through [blueprint_walkthrough.md](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup/blueprint_walkthrough.md) (**Milestone 6**) alongside Labs 4–7 so you see how NVIDIA's AI-Q Blueprint compares to your build.
- **Capstones (**[capstone_01.md](file:///e:/Learning/Labs-NCP-AAI/course/capstones/capstone_01.md)**& **[capstone_02.md](file:///e:/Learning/Labs-NCP-AAI/course/capstones/capstone_02.md)**):** Capstone 1 integrates Labs 4–6 and 8–9 (production RAG + eval + safety); Capstone 2 integrates Labs 7 and 10–12 (multi-agent A2A + deployment + monitoring + human oversight). *(Milestone 8)*

---

### 4. Repeatable Method for Every Lab (To Actually Learn)

For each lab, follow this loop rather than jumping straight to code snippets:

1. **Read the paired module first** (plus its entries in [reading_track.md](file:///e:/Learning/Labs-NCP-AAI/course/readings/reading_track.md)) so you understand *why* the architecture/tool choice exists.
2. **Read only the lab's Objective, Prerequisites, and Deliverables first.** Try sketching the file layout and flow from the spec before reading the step-by-step code blocks inside the lab `.md`.
3. **Implement and run in small increments** (e.g., verify the raw API call or single tool before wiring the full pipeline). Never commit `.env` files with `NVIDIA_API_KEY`.
4. **Keep logs and write the comparison/analysis markdowns.** Every lab's **Evaluation Rubric** weights written trade-off analyses (LOC, latency, token counts, error handling, failure debugging) alongside working code.
5. **Treat "Likely Bugs and Failure Cases" as test cases.** Each lab ends with a list of common pitfalls — deliberately verify your code handles them (e.g., malformed tool JSON, rate-limit `429`s, `MAX_TURNS` loop guards, non-SELECT SQL rejection).
6. **Attempt the Extension Ideas** on labs where you want deeper mastery before moving on.
7. **Check off Milestones & Quality Gate.** Track progress in [milestones.md](file:///e:/Learning/Labs-NCP-AAI/course/milestones.md), and once done, validate against [quality_gate.md](file:///e:/Learning/Labs-NCP-AAI/course/quality_gate.md) before touching [mock_exam_prep.md](file:///e:/Learning/Labs-NCP-AAI/course/final_review/mock_exam_prep.md).

If you hit environment, import, or API errors during setup or any lab, check [troubleshooting_matrix.md](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup/troubleshooting_matrix.md) first (note especially that `nvidia-nat` YAML env-var substitution requires variables exported in the shell or loaded via `load_dotenv()` prior to loading the YAML).

When you're ready to start, begin with [build_nvidia_account_and_api_key.md](file:///e:/Learning/Labs-NCP-AAI/course/platform_setup/build_nvidia_account_and_api_key.md) or tell me which lab you're starting and how you want me to coach you (e.g., hints only, code review of your attempts, or architecture questioning).
