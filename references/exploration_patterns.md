# Exploration & Discovery Traversal Patterns

Use these patterns during the **EXPLORE** step of the research wheel to systematically collect knowledge. Exploration effort is *adaptive*: size the pass by the subject's real complexity, keep branching while it produces marginal new evidence, and recognize when a branch is saturated.

---

## Pattern 0: Depth-Adaptive Sizing

Before gathering, take one judgment call (no template, no budget):

- **Narrow / well-known subject** (a short, well-understood question): a single targeted pass with a few seed queries usually saturates fast. Don't pad it.
- **Moderate** (a normal architecture, survey, or hypothesis check): one structured pass across a few hops, then a checkpoint.
- **Contested / multi-domain / frontier** (new ground, conflicting sources, many branches): expect multiple passes, more hops, and more subagents. Plan to loop, but never pre-commit to a count.

If the human asks to go **"in depth"** on a branch, loosen your saturation threshold, fan out more subagents, and keep hopping until the *human* calls it done or findings genuinely plateau.

---

## Pattern 1: Breadth-First Codebase AST Traversal
Used when researching software architectures, APIs, or system designs in local repositories.

1. **Root Mapping:** Identify entry points (`main`, `index`, schema files, module interfaces).
2. **Dependency Graph Construction:**
   - Search for definitions using `grep_search` across source files.
   - Map caller-callee relationships into an adjacency matrix or list.
3. **Boundary Condition Identification:**
   - Locate error handlers, fallback logic, feature flags, and environment configurations.
   - Document any implicit assumptions or unhandled edge cases.

---

## Pattern 2: Multi-Hop Literature & Web Exploration
Used when conducting academic, algorithmic, or domain research using web search tools.

1. **Initial Seed Queries:** Execute 3 distinct search queries covering:
   - *Core Subject Definition & Benchmarks*
   - *State of the Art / Alternative Approaches*
   - *Known Failures / Criticisms / Edge Cases*
2. **Citation Hopping & Cross-Verification:**
   - For key claims found in primary sources, query secondary sources or repositories to confirm implementation details.
3. **Artifact Graphing (Claims DAG):**
   - Record claims in a structured table format:
     `| Claim ID | Claim Summary | Source / File Reference | Verification Status | Confidence (1-5) |`

---

## Pattern 3: Dual-Loop Experimentation
Used when exploration requires running diagnostic code, helper scripts, or test suites.

```
       ┌─────────────────────────────────────────────────┐
       │             Outer Loop: Strategic               │
       │     (Hypothesis Formation & Synthesis)          │
       └────────────────────────┬────────────────────────┘
                                │
                                ▼
       ┌─────────────────────────────────────────────────┐
       │             Inner Loop: Execution               │
       │   (Quick Diagnostic Scripts & Shell Runs)       │
       └────────────────────────┬────────────────────────┘
                                │
                     Does test output match?
                     ├── Yes ──► Update Claims DAG
                     └── No  ──► Refine Inner-Loop Script
```
- Keep inner-loop scripts isolated in scratch directories (`scratch/`).
- Never mutate core codebase files during exploration without prior HITL confirmation.
---

## Pattern 4: Saturation, the Open-Questions Queue & Branch Deepening

Use this to decide when to stop a branch and how to route the next cycle.

- **Track an Open Questions Queue** alongside the Claims DAG. For each open question, record: the branch it belongs to, its *leverage* (how much answering it would change the conclusions), and whether it is newly actionable.
- **Saturation signal:** if the latest pass on a branch added no new claims, no raised confidence, and no newly actionable question, mark the branch **saturated** and stop extending it. Offer this judgment to the human — and stop *suggesting* that branch at subsequent checkpoints.
- **Branch deepening across cycles:** the human's steering ("go deeper on [branch]") effectively selects the next cycle's EXPLORE target. On that pass, fan out *within the branch* rather than re-covering everything.
- **De-duplicate:** merge equivalent claims and questions as evidence accumulates, so the DAG and queue remain a true reflection of what is settled vs. open.
