# Deep Research & HITL Agent Skill (`deep-research-hitl`)

[![AgentSkills Standard](https://img.shields.io/badge/AgentSkills-Compliant-blue.svg)](https://skills.sh)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

`deep-research-hitl` is an open-source agent skill designed for LLM CLI agents (such as Google Antigravity / AGY, Claude Code, Cline, OpenHands, and AgentSkills-compliant runners).

It equips agents with an **adaptive, conversational research wheel** — Multi-Hop **Exploration**, **Diagnostic Review**, and **Human-in-the-Loop (HITL)** steering — whose length and depth scale to the subject instead of following a fixed pipeline.

---

## ⚡ Quick Start & Installation

Install globally using `npx skills` (from [skills.sh](https://skills.sh)):

```bash
# Global installation across all CLI agents
npx skills add arthur486928/deep-research-hitl --global

# Local workspace installation
npx skills add arthur486928/deep-research-hitl
```

### Manual Installation (Antigravity / AGY CLI)

```bash
# Global AGY installation
mkdir -p ~/.gemini/config/skills
git clone https://github.com/arthur486928/deep-research-hitl.git ~/.gemini/config/skills/deep-research-hitl

# Local project installation
mkdir -p .agents/skills
git clone https://github.com/arthur486928/deep-research-hitl.git .agents/skills/deep-research-hitl
```

---

## 🚀 Architectural Workflow (Conversational Research Wheel)

Research is **adaptive**, not a fixed pipeline: exploration effort scales with the subject's real complexity, review acts as diagnostics, and the human steers at every meaningful milestone. There is no fixed step count, no preset depth mode, and no budget cap.

```
 Scope (brief, collaborative)
   ▼
 ┌─────────────────────────────────────────────────────────────┐
 │  THE RESEARCH WHEEL (repeat until the human says "synthesize"): │
 │                                                              │
 │  1. EXPLORE   — gather evidence; effort = agent JUDGMENT.     │
 │  2. UPDATE    — refresh research_notes.md claims DAG +        │
 │                  open-questions queue + steering log.         │
 │  3. REVIEW    — rubric + audit script as diagnostics,         │
 │                  surfacing weak claims as options.            │
 │  4. CHECKPOINT — present findings, offer where to go next,    │
 │                  let the human steer (deep-dive / widen /     │
 │                  pivot / "in depth" / synthesize).            │
 └──────────────────────────┬────────────────────────────────────┘
                            ▼
                  Final Synthesis (only once the human agrees)
```

### 1. Scope
Verify goals, boundaries, and output expectations with the human only where it blocks progress. Open the living `research_notes.md` artifact.

### 2. Adaptive Exploration
Construct a **Claims DAG** of evidence, file references, confidence scores, and open assumptions. Depth-adapt via judgment: a narrow question saturates fast; a contested, multi-domain subject gets more hops and subagents. **Saturation** (no new claims/confidence/actionable questions) marks a branch exhausted.

### 3. Diagnostic Review
Run a 5-dimension rubric and `verify_claims.py` as diagnostics, not gates:
1. *Empirical Grounding*
2. *Falsifiability & Testability*
3. *Methodological Coherence*
4. *Counter-Hypothesis Evaluation*
5. *Reproducibility*

Low scores become steering *options*, surfaced to the human at the next checkpoint.

### 4. Human-in-the-Loop Steering
At each checkpoint the agent **presents** findings and confidence flags, then **offers** where to go next. The human steers conversationally — proceed to synthesis, deep-dive a branch, widen/narrow scope, or request more depth. The agent obeys and never overrides.

### 5. Artifact Delivery
When the human agrees to proceed, deliver a clean, publication-ready markdown report with verified `file://` references, clearly separating confirmed claims from open/speculative ones.

---

## 🛠️ Repository Contents

```
deep-research-hitl/
├── SKILL.md                          # Primary agent instruction runbook
├── README.md                         # Project documentation & installation guide
├── LICENSE                           # MIT License
├── references/
│   ├── review_rubric.md              # 5-point adversarial review rubric
│   └── exploration_patterns.md       # AST traversal, multi-hop search & DAG patterns
└── scripts/
    └── verify_claims.py              # Claim verification & evidence grounding CLI audit script
```

---

## 🧪 Testing the Claims Audit Script

```bash
python3 scripts/verify_claims.py SKILL.md
```

---

## 📄 License

MIT License. Free for commercial and non-commercial research use.
