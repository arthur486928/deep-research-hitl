# Adversarial Research Review Rubric

Use this rubric during **Phase 3 (Adversarial Review)** of the `deep-research-hitl` skill. Every claim made in the research synthesis must be evaluated against these 5 dimensions before presenting recommendations to the human user.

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

## Overall Evaluation Thresholds
- **Pass Threshold (80/100):** Ready for Human-in-the-Loop review checkpoint.
- **Revision Required (<80/100):** Re-enter **Phase 2 (Exploration)** to gather missing evidence or address counter-hypotheses before engaging the user.
