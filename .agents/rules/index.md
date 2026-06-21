# AI Workflow Rules Index

**Entry point for all AI agent workflow rules.**

> This is a **generic template** — adapt these rules to your specific project.

---

## Config Hierarchy

```
.agents/rules/workflow/  →  Cross-cutting workflow protocols (auto-loaded)
AGENTS.md                →  Project-level AI agent directives
.agents/skills/          →  Task-specific skills (on-demand)
opencode.json            →  OpenCode platform config
```

---

## Rules Structure

```
.agents/rules/
├── index.md          ← YOU ARE HERE (entry point)
└── workflow/         Cross-cutting execution protocols
    ├── main.md       Workflow directives
    └── refs/         Reference documents
```

---

## Workflow Rules

| File | Purpose |
|------|---------|
| [main.md](workflow/main.md) | Token optimization, CLI tools, circuit breaker, plan tracking |

---

## Key Workflow Principles

1. **Token Optimization 3-Layer Stack**: RTK (60-90% CLI I/O) → OMNI (noise filtering) → Caveman (~75% prose)
2. **Evidence-Based Verification**: Build output (exit 0) + test results + manual QA before "done"
3. **Sub-Agent Delegation**: Decompose → delegate with `category` + `load_skills` → verify output
4. **Session Continuity**: Preserve sub-agent context via session IDs (ses_...) for follow-ups
5. **Background Recovery**: Store continuation IDs, handle missed notifications via `background_output()`

---

## .sisyphus/ Directives

| Directory | Purpose |
|-----------|---------|
| `plans/` | Implementation plans (READ-ONLY source of truth) |
| `sessions/` | Session logs (append-only) |
| `notepads/` | Learning accumulation (append-only) |
| `insights/` | Rule enhancement proposals |
| `evidence/` | Verification artifacts |

**Rules:**
- Plan files are READ-ONLY — never edit directly
- Notepad files use append-only updates — never overwrite
- Evidence files required for every completed task

---

## Quick Reference

| Workflow Step | Tool | Purpose |
|---------------|------|---------|
| Propose | OpenSpec (`/opsx:propose`) | Structured change proposal |
| Explore | `explore` agents (background) | Parallel codebase research |
| Plan | `plan` agent (Prometheus) | Task decomposition |
| Execute | `task()` with category + skills | Delegated implementation |
| Verify | `verification-before-completion` | Build + test + manual QA |
| Archive | OpenSpec (`/opsx:archive`) | Change finalized |

---

## Workflow Rules (full details)

| File | Purpose |
|------|---------|
| [main.md](workflow/main.md) | Wave execution, token optimization, circuit breaker, parallel delegation |
| [refs/skills-integration.md](workflow/refs/skills-integration.md) | When/how to invoke skills per task type |
| [refs/evidence-based-verification.md](workflow/refs/evidence-based-verification.md) | Required evidence files for task completion |
| [refs/superpowers-openspec-integration.md](workflow/refs/superpowers-openspec-integration.md) | OpenSpec + Superpowers workflow integration |
