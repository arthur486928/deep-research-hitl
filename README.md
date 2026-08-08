# Deep Research & HITL Agent Skill (`deep-research-hitl`)

[![AgentSkills Standard](https://img.shields.io/badge/AgentSkills-Compliant-blue.svg)](https://skills.sh)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

`deep-research-hitl` is an open-source agent skill designed for LLM CLI agents (such as Google Antigravity / AGY, Claude Code, Cline, OpenHands, and AgentSkills-compliant runners).

It equips agents with a 5-phase protocol for **Multi-Hop Exploration**, **5-Point Adversarial Peer Review**, and **Human-in-the-Loop (HITL)** decision gatekeeping.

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

## 🚀 Architectural Workflow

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

### 1. Scope Alignment (HITL Phase 0)
The agent verifies research goals, constraints, and non-goals with the human user using interactive tools (e.g. `ask_question`).

### 2. Multi-Hop Exploration & Traversal
Constructs a **Claims Directed Acyclic Graph (DAG)** mapping evidence, file references, confidence scores, and unverified assumptions.

### 3. Adversarial Peer Review & Audit
Spawns a critic pass to score research quality against a 5-point rubric:
1. *Empirical Grounding* (30%)
2. *Falsifiability & Testability* (20%)
3. *Methodological Coherence* (20%)
4. *Counter-Hypothesis Evaluation* (15%)
5. *Reproducibility* (15%)

Runs `verify_claims.py` to audit file links and evidence grounding score.

### 4. Human-in-the-Loop Gatekeeping
Presents a progress brief with key trade-offs and halts execution for explicit user steering before final synthesis.

### 5. Artifact Delivery
Delivers a publication-ready markdown report with verified `file://` references.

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
