---
name: deep-research-hitl
description: >-
  Executes systematic literature and codebase research using multi-hop exploration,
  adversarial peer-review verification, and structured human-in-the-loop (HITL) steering checkpoints.
  Use when conducting deep research, technical audits, literature surveys, or hypothesis evaluation
  that requires rigorous verification and human alignment.
---

# Deep Research, Adversarial Review & Human-in-the-Loop Skill

This skill provides a standardized, multi-phase methodology for an LLM CLI agent to perform deep, verifiable research while keeping the human user in control at key decision milestones.

---

## Workflow Overview

```
 ┌────────────────────────┐     ┌────────────────────────┐     ┌────────────────────────┐
 │ Phase 1: HITL Scope    │────►│ Phase 2: Exploration   │────►│ Phase 3: Adversarial   │
 │ Alignment              │     │ & Traversal            │     │ Peer Review            │
 └────────────────────────┘     └────────────────────────┘     └────────────────────────┘
                                                                            │
 ┌────────────────────────┐     ┌────────────────────────┐                  │
 │ Phase 5: Final Delivery│◄────│ Phase 4: HITL Steering │◄─────────────────┘
 │ & Synthesis            │     │ Checkpoint             │
 └────────────────────────┘     └────────────────────────┘
```

---

## Phase 1: HITL Scope Alignment & Initialization

1. **Inspect Research Request:** Examine the user's prompt, existing workspace files, and context.
2. **Clarify Constraints:** If the research target, search boundaries, or output expectations are underspecified, engage the user immediately using the `ask_question` tool (or terminal prompt).
3. **Establish Research Goal Artifact:** Create a initial research tracking document in your artifact directory or workspace:
   `research_notes.md` with sections:
   - **Objective & Scope**
   - **Boundary Conditions & Non-Goals**
   - **Hypotheses to Test**
   - **Claims Directed Acyclic Graph (DAG)**

---

## Phase 2: Exploration & Traversal

Read [exploration_patterns.md](./references/exploration_patterns.md) before executing this phase.

1. **Multi-Source Gathering:**
   - **Codebase Research:** Use `grep_search` and `view_file` to construct symbol definitions, call hierarchies, and API boundaries.
   - **External/Literature Research:** Use `search_web` to collect documentation, paper citations, benchmarks, and known edge cases.
2. **Construct Claims DAG:** Populate a structured table in `research_notes.md`:

| Claim ID | Claim Summary | Source / File Reference | Verification Status | Confidence (1-5) |
| :--- | :--- | :--- | :--- | :--- |
| C-01 | [Summary of claim 1] | [file:///path/to/file#L10] | Unverified | 3 |
| C-02 | [Summary of claim 2] | [URL or paper ref] | Verified | 5 |

3. **Inner-Loop Diagnostics:** If code snippets or diagnostic scripts are needed to verify behavior, write temporary scripts in `scratch/` and execute them via `run_command`.

---

## Phase 3: Adversarial Peer Review

Read [review_rubric.md](./references/review_rubric.md) before executing this phase.

1. **Self-Critique / Subagent Review:**
   - Either invoke a specialized subagent (e.g. `invoke_subagent` with a critic role) or execute an internal review pass using the 5-point rubric in `references/review_rubric.md`.
   - Evaluate: Empirical Grounding, Falsifiability, Methodological Coherence, Counter-Hypotheses, and Reproducibility.
2. **Run Evidence Audit Script:**
   - Execute the claims verification script to check link validity and evidence coverage:
     ```bash
     python3 .agents/skills/deep-research-hitl/scripts/verify_claims.py <path_to_research_notes.md>
     ```
3. **Threshold Gate:** If the evidence score is **< 80%**, return to Phase 2 to collect missing evidence or refine unverified claims.

---

## Phase 4: Human-in-the-Loop (HITL) Steering Checkpoint

Do **NOT** proceed to final synthesis without completing this checkpoint.

1. **Prepare Progress Brief:** Summarize key findings, verified claims, and top 2–3 open trade-offs or ambiguous branches.
2. **Present HITL Decision Point:** Use `ask_question` (or interactive CLI prompt) with clear, actionable options:
   - **Option A (Recommended):** Proceed to final synthesis with current verified findings.
   - **Option B (Deep Dive):** Explore specific branch/hypothesis `[Name]` further.
   - **Option C (Pivot):** Adjust research scope based on unexpected findings.
3. **Await User Decision:** Respect the user's selected choice and adjust execution accordingly.

---

## Phase 5: Final Delivery & Synthesis

1. **Produce Final Artifact:** Generate a clean, publication-ready research report artifact (e.g., `research_report.md`).
2. **Include Clickable Links:** Ensure all local code references use valid `file://` markdown links (e.g., [`main.py`](file:///path/to/main.py#L45)).
3. **Summarize Work:** Provide a concise natural language summary highlighting key decisions, evidence scores, and next steps.

---

## Mandatory Safety Rules
- **No Ungrounded Claims:** Never present hallucinated or unverified facts as definitive conclusions.
- **Isolate Test Execution:** Run all diagnostic scripts in scratch directories (`scratch/`). Never mutate production files without explicit approval.
- **Respect User Selection:** Never override or ignore user choices provided during HITL checkpoints.
