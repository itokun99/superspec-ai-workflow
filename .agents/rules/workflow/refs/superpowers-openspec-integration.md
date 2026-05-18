# 🔗 Superpowers + OpenSpec Integration Strategy

## Three-Layer Architecture

```
┌───────────────────────────────────────────────────────────────┐
│              SISYPHUS (Orchestrator)                          │
│  Intent Gate → Classify → Route → Plan → Delegate → Verify   │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│   ┌────────────────────────┐   ┌────────────────────────┐    │
│   │  OpenSpec (WHAT)       │   │  Superpowers (HOW)     │    │
│   │                        │   │                        │    │
│   │  - proposal.md         │   │  - brainstorming       │    │
│   │  - specs/ (delta)      │   │  - writing-plans       │    │
│   │  - design.md           │   │  - TDD                 │    │
│   │  - tasks.md            │   │  - code review         │    │
│   │  - sync → archive      │   │  - finishing branch    │    │
│   └────────────────────────┘   └────────────────────────┘    │
└───────────────────────────────────────────────────────────────┘
```

## Role Definitions

| Layer | Role | Responsibility |
|-------|------|----------------|
| **Sisyphus** | Orchestrator | Intent classification, routing decisions, delegation, quality verification gate |
| **OpenSpec** | Artifact Governance | Spec management, change tracking, delta specs, archive/audit trail |
| **Superpowers** | Execution Methodology | Brainstorming, TDD discipline, code review, branch finishing |

## Integration Workflow

### 1. Research / Investigate Intent

```
User: "Find out why X is error"
↓ Sisyphus: Research intent detected
├──→ Superpowers: systematic-debugging (4-phase root cause)
├──→ OR OpenSpec: /opsx:explore (investigation + bandwidth)
└→→ Sisyphus: synthesize → report → ask user
```

### 2. Design / Brainstorm Intent

```
User: "How do I implement feature Y?"
↓ Sisyphus: Design intent detected
├──→ Superpowers: brainstorming (Socratic refinement)
├──→ Sisyphus: explore agents (existing patterns)
├──→ Superpowers: writing-plans (task breakdown)
└→→ Document in .sisyphus/plans/*.md
```

### 3. Implementation Intent (RECOMMENDED PATH)

```
User: "Create feature Z"
↓ Sisyphus: Implementation intent detected → check ambiguity
│
├──→ [Phase 1: SPEC]
│   OpenSpec: /opsx:propose add-feature-z
│   → Create proposal.md (why + scope)
│   → Create specs/ with ADDED/MODIFIED/REMOVED deltas
│   → Create design.md (technical approach)
│   → Create tasks.md (implementation checklist)
│
├──→ [Phase 2: PLAN]
│   Sisyphus: Plan Agent with OpenSpec artifacts as input
│   → Read proposal.md, design.md, tasks.md
│   → Create structured execution plan
│   → Save to .sisyphus/plans/feature-z.md
│
├──→ [Phase 3: IMPLEMENT]
│   Sisyphus: Decompose → Delegate
│   → task(category="unspecified-high", load_skills=["golang-gin-api"], ...)
│   → task(category="visual-engineering", load_skills=["academyhub-screen"], ...)
│   → Superpowers: TDD cycle (RED → GREEN → REFACTOR)
│
└──→ [Phase 4: FINISH]
    Superpowers: requesting-code-review
    → Verify against spec
    → Fix issues
    OpenSpec: /opsx:verify → /opsx:sync → /opsx:archive
    → Merge delta specs
    → Archive change
```

### 4. Bug Fix Intent

```
User: "Fix bug on page Y"
↓ Sisyphus: Fix intent detected
├──→ Superpowers: systematic-debugging
├──→ Sisyphus: diagnose → fix minimally
└→→ Superpowers: verification-before-completion
```

## Command Mapping

| Purpose | Sisyphus Action | OpenSpec | Superpowers Skill |
|---------|----------------|----------|-------------------|
| Investigation | `explore` agents | `/opsx:explore` | `systematic-debugging` |
| Brainstorm ideas | Plan Agent | — | `brainstorming` |
| Create formal spec | — | `/opsx:propose` | — |
| Task breakdown | Plan Agent | `tasks.md` | `writing-plans` |
| Implementation | `task()` delegation | `/opsx:apply` | `test-driven-development` |
| Code review | `review-work` skill | — | `requesting-code-review` |
| Complete & archive | — | `/opsx:archive` | `finishing-a-development-branch` |

## Rules of Thumb

### When to Use OpenSpec (`/opsx:propose`):
- **New feature** requiring >1 file changes
- **API changes** that need documented spec
- **Cross-layer changes** (backend + mobile + frontend)
- **Needs approval/alignment** before coding

### When to Skip OpenSpec (implement directly):
- **Trivial fix** (typo, rename, 1-file change)
- **Hotfix** (urgent production bug)
- **Refactor** without behavior changes (use Superpowers TDD)

### When to Use Superpowers Skills:
- **Needs root cause analysis** → `systematic-debugging`
- **Needs design exploration** → `brainstorming`
- **Needs task breakdown** → `writing-plans`
- **Needs disciplined coding** → TDD skills
- **Needs verification** → `requesting-code-review`, `verification-before-completion`

### Priority System (Conflict Resolution)

```
User instructions > AcademyHub AGENTS.md rules > OpenSpec artifacts > Superpowers skills > Default behavior
```

If there is a conflict, AcademyHub architectural rules ALWAYS win (per SUPREME LAW in workflow/main.md).

## Current Setup Status

| Component | Status | Notes |
|-----------|--------|-------|
| **Sisyphus** | ✅ Active | Current orchestrator in OpenCode |
| **OpenSpec CLI** | ✅ v1.3.1 | Installed globally |
| **OpenSpec commands** | ✅ 4 commands | `.opencode/commands/opsx-*` |
| **OpenSpec skills** | ✅ 4 skills | `.opencode/skills/openspec-*` |
| **OpenSpec config** | ✅ Configured | `openspec/config.yaml` with AcademyHub context |
| **Superpowers plugin** | ✅ Added | `opencode.json` now has plugin entry |
| **Superpowers bridge schema** | ⏳ Optional | Community schema `superpowers-bridge` |
