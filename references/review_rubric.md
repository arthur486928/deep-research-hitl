# Adversarial Research Review Rubric

Use this rubric during the **REVIEW** step of the research wheel. It is a *diagnostic checklist*, not a hard pass/fail gate. The goal is to surface weaknesses — unsupported claims, blind spots, confirmation bias, missing counter-hypotheses — so the agent can present them to the human as steering *options* ("this claim is currently unsupported — want me to firm it up?"). There is no fixed score threshold that forces re-entry into exploration; review simply tells you where the evidence is fragile.

---

## 1. Empirical Grounding & Evidence Quality (Weight: 30%)
- **Score 5 (Extremely Rigorous):** Every key claim is supported by direct code inspection, verified execution logs, or reputable academic citations. No uncited or speculative assertions.
- **Score 3 (Acceptable):** Most claims are grounded; minor logical steps rely on standard domain defaults, clearly marked as assumptions.
- **Score 1 (Flawed):** Contains unverified assertions, hallucinated links/imports, or unsubstantiated extrapolation.

---

## 2. Falsifiability & Testability (Weight: 20%)
- **Score 5 (Extremely Rigorous):** Hypotheses are framed with explicit failure criteria and concrete experiments or verification tests that can disprove them.
- **Score 3 (Acceptable):** Hypotheses are clear but rely partially on qualitative judgment for verification.
- **Score 1 (Flawed):** Vague, tautological, or unfalsifiable statements that cannot be proven wrong.

---

## 3. Methodological & Architectural Coherence (Weight: 20%)
- **Score 5 (Extremely Rigorous):** Logical flow from problem formulation → evidence traversal → synthesis → conclusions is seamless. Trade-offs and boundary conditions are explicitly detailed.
- **Score 3 (Acceptable):** Clear structure with minor gaps in secondary logical branches.
- **Score 1 (Flawed):** Contradictory arguments, missing prerequisite assumptions, or fragmented logic.

---

## 4. Counter-Hypothesis & Debiasing (Weight: 15%)
- **Score 5 (Extremely Rigorous):** At least 2 plausible alternative hypotheses or counter-arguments were explicitly investigated and evaluated against evidence.
- **Score 3 (Acceptable):** One alternative scenario was considered and briefly addressed.
- **Score 1 (Flawed):** Confirmation bias; only evidence supporting the initial hypothesis was reported.

---

## 5. Reproducibility & Actionability (Weight: 15%)
- **Score 5 (Extremely Rigorous):** Provides exact executable commands, code snippets, search paths, or reproducible test scripts to verify all findings.
- **Score 3 (Acceptable):** Provides sufficient detail for a competent developer/researcher to replicate findings with minor manual effort.
- **Score 1 (Flawed):** Abstract recommendations without concrete paths, commands, or execution details.

---

## Using Review Findings Diagnostically

- **Surface, don't sentence.** Low scores on any dimension identify *candidates* for the next cycle — the agent should name them at the next CHECKPOINT and let the human decide whether to firm them up, adjust scope, or proceed.
- **Saturation read across cycles:** if a branch under review adds no new claims, no raised confidence, and no newly actionable questions, treat it as exhausted; stop recommending it. Distinguish that from "the human wants this in depth," which loosens the threshold and keeps the branch open.
- **Confidence flags in the brief:** when presenting progress, call out low-confidence or unsupported claims explicitly, and offer the adjacent option ("want me to firm this up, widen, or proceed?").
