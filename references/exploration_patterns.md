# Exploration & Discovery Traversal Patterns

Use these patterns during **Phase 2 (Exploration & Traversal)** to systematically collect knowledge and map complex topics or codebases.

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
