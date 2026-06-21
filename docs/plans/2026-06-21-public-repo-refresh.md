# Superspec AI Workflow — Public Repo Refresh Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Transform AcademyHub-specific configuration into a generic, shareable AI workflow blueprint ready for public GitHub.

**Architecture:** Purge all AcademyHub project-specific content, replace README + AGENTS.md + rules with generic AI workflow content, retain generic skills and example docs.

**Tech Stack:** OpenCode, OMO Agent Framework, OpenSpec, Superpowers Skills, RTK/OMNI/Caveman token optimization

---

## Files to Clean (Purge AcademyHub Data)

### Files/Dirs to DELETE entirely:
- `.sisyphus/plans/academyhub-mobile-architecture-upgrade.md`
- `.sisyphus/plans/canteen-product-crud.md`
- `.sisyphus/notepads/academyhub-mobile-architecture-upgrade/`
- `.agents/knowledge/doku/` (19 files - DOKU payment gateway integration)
- `openspec/changes/change-001-student-attendance-module.md`
- `openspec/changes/archive/`

### AcademyHub-specific skills to DELETE:
- `.agents/skills/academyhub-component/`
- `.agents/skills/academyhub-crud/`
- `.agents/skills/academyhub-debug/`
- `.agents/skills/academyhub-mobile-cards/`
- `.agents/skills/academyhub-mobile-input/`
- `.agents/skills/academyhub-mobile-navigation/`
- `.agents/skills/academyhub-mobile-styling/`
- `.agents/skills/academyhub-screen/`
- `.agents/skills/academyhub-service/`
- `.agents/skills/bruno-api-testing/`
- `.agents/skills/react-native-paper-skill/`
- `.agents/skills/react-native-standard-list/`

### AcademyHub-specific rules to DELETE:
- `.agents/rules/backend/` (entire directory tree)
- `.agents/rules/mobile/` (entire directory tree)
- `.agents/rules/frontend/` (entire directory tree)
- `.agents/rules/bruno/` (entire directory tree)
- `.agents/rules/workflow/` (keep - it's cross-cutting workflow rules, but strip AcademyHub refs)

### Files to REWRITE completely:
- `README.md`
- `AGENTS.md`
- `.agents/rules/index.md`
- `openspec/config.yaml`
- `skills-lock.json` (remove AcademyHub-specific skill entries)

### Files to MODIFY (remove AcademyHub mentions):
- `docs/openspec-change-example.md` — change AcademyHub references to generic placeholders
- `docs/superpowers-workflow-example.md` — change AcademyHub references to generic placeholders

### Files to KEEP AS-IS:
- `opencode.json` (already generic)
- `.git/`, `.opencode/`

---

## Task 1: Purge AcademyHub-Specific Data

**Files:**
- Delete: `.sisyphus/plans/academyhub-mobile-architecture-upgrade.md`
- Delete: `.sisyphus/plans/canteen-product-crud.md`
- Delete: `.sisyphus/notepads/academyhub-mobile-architecture-upgrade/` (dir)
- Delete: `.agents/knowledge/doku/` (dir)
- Delete: `openspec/changes/change-001-student-attendance-module.md`
- Delete: `openspec/changes/archive/` (dir)
- Ensure: `.sisyphus/insights/`, `.sisyphus/drafts/`, `.sisyphus/requirements/`, `.sisyphus/sessions/`, `openspec/specs/` are empty

- [ ] **Step 1: Remove plan files**

Run:
```bash
rm -f .sisyphus/plans/academyhub-mobile-architecture-upgrade.md
rm -f .sisyphus/plans/canteen-product-crud.md
```

- [ ] **Step 2: Remove notepads**

Run:
```bash
rm -rf .sisyphus/notepads/academyhub-mobile-architecture-upgrade
```

- [ ] **Step 3: Remove knowledge base (DOKU integration)**

Run:
```bash
rm -rf .agents/knowledge/doku
```

- [ ] **Step 4: Remove OpenSpec change artifacts**

Run:
```bash
rm -f openspec/changes/change-001-student-attendance-module.md
rm -rf openspec/changes/archive
```

- [ ] **Step 5: Verify purge clean**

Run:
```bash
echo "=== Plans ===" && ls .sisyphus/plans/ && echo "=== Notepads ===" && ls .sisyphus/notepads/ && echo "=== Knowledge ===" && ls .agents/knowledge/ && echo "=== Changes ===" && ls openspec/changes/ && echo "=== Specs ===" && ls openspec/specs/
```

Expected: Only `.sisyphus/plans/` and `.sisyphus/notepads/` and `.agents/knowledge/` should show empty listings (`.gitkeep` or nothing). `openspec/changes/` should be empty. `openspec/specs/` should be empty.

---

## Task 2: Remove AcademyHub-Specific Skills

**Files:**
- Delete: 12 AcademyHub-specific skill directories from `.agents/skills/`

**Skill directories to remove:**
- `academyhub-component/`
- `academyhub-crud/`
- `academyhub-debug/`
- `academyhub-mobile-cards/`
- `academyhub-mobile-input/`
- `academyhub-mobile-navigation/`
- `academyhub-mobile-styling/`
- `academyhub-screen/`
- `academyhub-service/`
- `bruno-api-testing/`
- `react-native-paper-skill/`
- `react-native-standard-list/`

- [ ] **Step 1: Remove all AcademyHub-specific skill directories**

Run:
```bash
cd .agents/skills
for dir in academyhub-component academyhub-crud academyhub-debug academyhub-mobile-cards academyhub-mobile-input academyhub-mobile-navigation academyhub-mobile-styling academyhub-screen academyhub-service bruno-api-testing react-native-paper-skill react-native-standard-list; do
  rm -rf "$dir"
  echo "Deleted: $dir"
done
```

- [ ] **Step 2: Verify remaining skills**

Run:
```bash
ls .agents/skills/ | sort
```

Expected: Only generic skills remain (golang-*, postgresql-*, react-native-best-practices, vercel-react-native-skills, documentation-writer, enhance-prompt, find-skills, frontend-design, prompt-builder, refactor, database-migrations, etc.)

---

## Task 3: Remove AcademyHub-Specific Rules & Rewrite rules/index.md

**Files:**
- Delete: `.agents/rules/backend/`, `.agents/rules/mobile/`, `.agents/rules/frontend/`, `.agents/rules/bruno/`
- Rewrite: `.agents/rules/index.md`
- Keep: `.agents/rules/workflow/` but strip AcademyHub references

### Step A: Remove project-specific rule directories

- [ ] **Step 1: Clean rules directories**

Run:
```bash
rm -rf .agents/rules/backend .agents/rules/mobile .agents/rules/frontend .agents/rules/bruno
```

### Step B: Rewrite .agents/rules/index.md

- [ ] **Step 2: Write new generic rules/index.md**

Write `.agents/rules/index.md` with this content:

```markdown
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
```

### Step C: Clean workflow rules

- [ ] **Step 3: Check workflow/main.md for AcademyHub references**

Read `.agents/rules/workflow/main.md` first to check for AcademyHub references.

If found, replace with generic equivalents.

---

## Task 4: Rewrite README.md

**File:** `README.md`

Complete rewrite from AcademyHub project description → AI Workflow Blueprint.

- [ ] **Step 1: Write new README.md**

Write the following content to `README.md`:

```markdown
# Superspec AI Workflow

<p align="center">
  <strong>Production AI Agent Development Workflow</strong><br>
  <em>OpenCode + OMO + OpenSpec + Superpowers — A complete blueprint for AI-driven software development</em>
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#stack">Stack</a> •
  <a href="#workflow">Workflow</a> •
  <a href="#structure">Structure</a> •
  <a href="#getting-started">Getting Started</a> •
  <a href="#examples">Examples</a>
</p>

---

## Overview

This repository is a **reference blueprint** for a production-grade AI agent development workflow. It demonstrates how to orchestrate AI coding agents effectively using:

- **OpenCode** — AI-native coding terminal
- **OMO (Oh My OpenAgent)** — Agent role framework (Sisyphus, Prometheus, Atlas, Oracle, etc.)
- **OpenSpec** — Structured change management with specs, tasks, and evidence
- **Superpowers Skills** — Reusable skill library for Go, React Native, PostgreSQL, and general development
- **Token Optimization Stack** — RTK/OMNI/Caveman for cost-efficient AI operation

> This is NOT a product or library. It's a **workflow template** you can adapt to any project.

---

## Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Orchestration** | OpenCode + OMO | Agent role management, task routing |
| **Planning** | OpenSpec | Change proposal, spec, task breakdown |
| **Execution** | Sisyphus-Junior + categories | Domain-optimized sub-agents |
| **Skills** | Superpowers (36+ skills) | Language/framework-specific guidance |
| **Token Optimization** | RTK → OMNI → Caveman | 60-90% CLI, ~75% prose savings |
| **Verification** | Evidence-based | Build + test + manual QA gates |

---

## Workflow

```
┌─────────────────────────────────────────────────────────────┐
│                    AI WORKFLOW STACK                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │   User      │───→│  Sisyphus   │───→│   Plan      │     │
│  │  Request    │    │  (Orchestrator)   │  Agent      │     │
│  └─────────────┘    └─────────────┘    └──────┬──────┘     │
│                              │                  │            │
│                              ▼                  ▼            │
│                    ┌───────────────────────────────────┐     │
│                    │    Intent Classification          │     │
│                    │    Skill Loading (mandatory)      │     │
│                    └───────────────────────────────────┘     │
│                              │                               │
│              ┌───────────────┼───────────────┐               │
│              ▼               ▼               ▼               │
│      ┌──────────┐   ┌──────────┐   ┌──────────┐            │
│      │ Research │   │  Plan    │   │ Execute  │            │
│      │ (explore)│   │ (Prometheus)│  │(Sisyphus-│            │
│      │(librarian)│  │          │   │  Junior) │            │
│      └──────────┘   └────┬─────┘   └────┬─────┘            │
│                          │              │                   │
│                          ▼              ▼                   │
│              ┌──────────────────────────────────────┐       │
│              │    Parallel Task Delegation          │       │
│              │    category + skills per task        │       │
│              └──────────────────────────────────────┘       │
│                              │                               │
│                              ▼                               │
│              ┌──────────────────────────────────────┐       │
│              │    Evidence-Based Verification       │       │
│              │    Build → Test → Manual QA          │       │
│              └──────────────────────────────────────┘       │
│                              │                               │
│                              ▼                               │
│              ┌──────────────────────────────────────┐       │
│              │    OpenSpec Archive                  │       │
│              │    Change finalized & documented     │       │
│              └──────────────────────────────────────┘       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Workflow Steps

| Step | Tool | Purpose |
|------|------|---------|
| **1. Propose** | OpenSpec (propose) | Structured change proposal with specs, RBAC, API design |
| **2. Explore** | `explore` agents (background) | Parallel codebase research (3-5 agents) |
| **3. Plan** | `plan` agent (Prometheus) | Task decomposition with dependency graph |
| **4. Execute** | `task()` with category + skills | Delegated execution via domain-optimized sub-agents |
| **5. Verify** | `verification-before-completion` | Build + test + manual QA evidence |
| **6. Archive** | OpenSpec (archive) | Change finalized with audit trail |

### Intent Classification

Every request goes through intent classification before any work:

| Surface Form | True Intent | Routing |
|---|---|---|
| "explain X", "how does Y work" | Research | explore/librarian → synthesize |
| "implement X", "add Y" | Implementation | plan → delegate |
| "I'm seeing error X" | Fix | diagnose → fix minimally |
| "refactor", "improve" | Open-ended | assess codebase → propose approach |

### Skill Loading (MANDATORY)

Before any response or action, the agent MUST check if a skill applies:

```typescript
task(category="unspecified-high", load_skills=["golang-gin-api", "golang-error-handling"], ...)
task(category="visual-engineering", load_skills=["frontend-design"], ...)
```

Rules override skills — project architectural rules ALWAYS take precedence.

---

## Repo Structure

```
superspec-ai-workflow/
├── AGENTS.md              # AI agent directives (template)
├── opencode.json          # OpenCode platform config
├── skills-lock.json       # Skill dependency manifest
├── README.md              # This file
│
├── .agents/
│   ├── rules/
│   │   ├── index.md       # Rules entry point
│   │   └── workflow/      # Cross-cutting workflow protocols
│   └── skills/            # Reusable skill library (36+ skills)
│
├── openspec/
│   ├── config.yaml        # OpenSpec configuration
│   ├── changes/           # Change proposals (active + archive)
│   ├── schemas/           # Specification schemas
│   └── specs/             # Specification artifacts
│
├── .sisyphus/
│   ├── plans/             # Implementation plans (READ-ONLY)
│   ├── sessions/          # Session logs (append-only)
│   ├── notepads/          # Learning accumulation
│   ├── insights/          # Rule enhancement proposals
│   ├── requirements/      # Requirement artifacts
│   └── evidence/          # Verification artifacts
│
└── docs/
    ├── openspec-change-example.md       # Full workflow example
    └── superpowers-workflow-example.md  # Complete workflow demo
```

---

## Getting Started

### Prerequisites

- **OpenCode** — AI-native coding terminal
- **OMO (Oh My OpenAgent)** — Agent role framework plugin

### 1. Clone and Adapt

```bash
git clone <repo-url>
cd superspec-ai-workflow

# Remove `.git` to start fresh in your own repo
rm -rf .git
git init
```

### 2. Configure Your Project

1. Edit `AGENTS.md` — replace placeholder project info with your stack
2. Edit `.agents/rules/` — add your project-specific coding rules
3. Edit `openspec/config.yaml` — set your project context
4. Edit `opencode.json` — configure MCP servers for your stack

### 3. Install Dependencies

```bash
# Install OpenCode plugin
opencode plugin add oh-my-openagent
opencode plugin add openspec
opencode plugin add superpowers

# Or configure via opencode.json:
# "plugin": ["superpowers@git+https://github.com/obra/superpowers.git"]
```

### 4. Install Skills

Skills are loaded on-demand via `load_skills=[]` in task delegation. The `skills-lock.json` file tracks sources for 25+ skills covering:

| Domain | Skills Available |
|--------|-----------------|
| **Go** | code-style, concurrency, context, error-handling, testing, naming, security, performance, dependency-injection, gin-api |
| **React Native** | best-practices, design |
| **PostgreSQL** | optimization, expert, code-review |
| **General** | TDD, debugging, refactoring, documentation, brainstorming, planning |

### 5. Start Working

```bash
# Propose a change
/opsx:propose

# Or just start coding — the workflow handles the rest
```

---

## Token Optimization Stack

Three-layer optimization keeps AI operation costs efficient:

| Layer | Mechanism | Savings | How |
|-------|-----------|---------|-----|
| **RTK** | CLI command proxy | 60-90% | Transparent rewriting (`git status` → `rtk git status`) |
| **OMNI** | Output noise filter | Variable | Strips progress bars, keeps errors/signals |
| **Caveman** | Compressed communication | ~75% | Terse prose, drops filler, full accuracy |

---

## Examples

| Document | Description |
|----------|-------------|
| [OpenSpec Change Example](docs/openspec-change-example.md) | Full change proposal from spec → tasks → verification → archive |
| [Superpowers Workflow Demo](docs/superpowers-workflow-example.md) | Complete workflow output with parallel delegation and evidence |

---

## Adapting This Workflow

This blueprint is designed for **multi-platform projects** (mobile + backend + frontend), but adapts to any stack:

- **Single service (Go only)** → Remove frontend/mobile rules and skills
- **Full-stack JS/TS** → Add Node.js/Next.js skills, remove Go skills
- **Data/AI project** → Add Python skills (pandas, pytorch), SQL optimization skills

The key is the **workflow pattern** — intent gate → skill loading → parallel delegation → evidence verification — not the specific technologies.

---

## License

MIT — Free to use, modify, and distribute. See [LICENSE](LICENSE).

---

<p align="center">
  <strong>Built with OpenCode + OMO + OpenSpec + Superpowers</strong><br>
  <em>AI workflow for engineers who ship</em>
</p>
```

---

## Task 5: Rewrite AGENTS.md

**File:** `AGENTS.md`

Complete rewrite from AcademyHub-specific → generic reusable AI agent directives template.

- [ ] **Step 1: Write new AGENTS.md**

Write the following content to `AGENTS.md`:

```markdown
# AI Agent Guidelines

> **Template for AI-driven development with OpenCode + OMO + OpenSpec + Superpowers.**
> Replace the placeholder sections below with your actual project context.

---

## Project Context

<!-- Replace with your project description -->
**Project:** [Your Project Name]
**Type:** [e.g., Monorepo: mobile + backend + frontend | Single service | Data pipeline]

| Subproject | Stack |
|------------|-------|
| [service-1] | [tech stack] |
| [service-2] | [tech stack] |

---

## 🤖 AGENT DIRECTIVES

AI agent operating in this repository. Primary directive: write high-quality, production-ready code following established patterns.

### 🧱 1. FIREWALL PROTOCOL

Jurisdiction STRICTLY LIMITED to:
- ✅ `@[your-project-dir-1]/`
- ✅ `@[your-project-dir-2]/`

**❌ STRICTLY PROHIBITED:**
- ❌ `.github/` (CI/CD workflows)

### 🎯 2. SUB-AGENT DELEGATION

When delegating tasks to sub-agents:
1. **Synchronous execution:** Use `run_in_background: false` for task delegation
2. **Context passing:** Always pass core rules from AGENTS.md as initial instruction
3. **Atomic tasks:** Break into single-file micro-tasks before delegating
4. **Skill loading:** Always specify `load_skills=[...]` matching the task domain

### 🛠️ 3. CORE REFERENCES

- Project rules: `.agents/rules/index.md`
- Workflow protocols: `.agents/rules/workflow/main.md`
- Skills available: `.agents/skills/` (on-demand)

---

## Session Protocol

1. Wait for user instruction before proceeding
2. Plan files are READ-ONLY: `.sisyphus/plans/*.md`
3. Notepad files use append-only updates: `.sisyphus/notepads/*/learnings.md`
4. Config hierarchy: `.agents/rules/` > `AGENTS.md` > `.agents/skills/`

---

## 📝 SESSION LOGGING

**Mandatory for multi-step tasks:**
- Create session file at start: `.sisyphus/sessions/session-{topic}-{date}.md`
- Structure:
```markdown
# Session: [Topic]
**Date:** YYYY-MM-DD HH:mm
**Status:** in_progress | completed

## Context
[2-3 sentences on what we're working on]

## Progress
### Completed
- What was done

## Files Modified
- file1.ts
- file2.go

## Decisions Made
- Decision 1

## Next Steps
- Next action
```
- **Append-only**: Never overwrite, only append new progress

---

## 🛠️ SKILLS USAGE

**Skills location:** `.agents/skills/` — loaded on-demand per task.

### Invocation Principle

**Rules > Skills** — skills MUST adapt to project rules, never the reverse.

Before loading any skill:
1. Check `.agents/rules/` for project-specific overrides
2. Verify the skill's output against existing codebase patterns
3. Override skill suggestions if they conflict with architectural rules

### Sub-Agent Skill Loading Examples

```typescript
// Go backend task
task(category="unspecified-high", load_skills=["golang-gin-api", "golang-error-handling"], ...)

// Frontend/UI task
task(category="visual-engineering", load_skills=["frontend-design"], ...)

// Debug issue
task(category="quick", load_skills=["debugging"], ...)
```

---

## 📊 TOKEN OPTIMIZATION STACK

3-layer optimization: RTK → OMNI → Caveman.
- **RTK**: Prefix all supported commands with `rtk` (e.g., `rtk git status`)
- **OMNI**: Output filtering (strips noise, keeps signal)
- **Caveman**: Compressed AI communication (~75% token savings)

Full rules in global `~/.config/opencode/AGENTS.md` (or your OpenCode config).

---

## Verification Before Completion

Before marking any task complete, run:
```bash
# For Go projects
go build ./...

# For TypeScript projects
tsc --noEmit

# For Node.js/Next.js
npm run build
```

**Evidence requirements:**
- ✅ Build exit code 0
- ✅ LSP diagnostics clean on changed files
- ✅ Tests pass (or documented pre-existing failures)
- ✅ Manual QA for UI changes

---

## 🔄 File Locations

- Rules: `.agents/rules/` (auto-loaded)
- Skills: `.agents/skills/` (on-demand)
- Plans: `.sisyphus/plans/` (READ-ONLY)
- Sessions: `.sisyphus/sessions/` (append-only)
- Evidence: `.sisyphus/evidence/`
```

---

## Task 6: Update openspec/config.yaml

**File:** `openspec/config.yaml`

Replace AcademyHub-specific context with generic template.

- [ ] **Step 1: Write new config.yaml**

```yaml
schema: spec-driven

context: |
  [Your Project Name] — [brief description]
  Monorepo: [subproject-1 (Stack)], [subproject-2 (Stack)]

  Key Rules Hierarchy:
  1. User instructions > AGENTS.md > .agents/rules/* > .agents/skills/*
  2. RULES > SKILLS — Project architectural rules ALWAYS override skill suggestions

rules:
  proposal:
    - Specify affected layers
    - Include RBAC/auth implications (if applicable)
    - Reference AGENTS.md for project overview
    - Reference .agents/rules/index.md for project rules

  specs:
    - Use ADDED/MODIFIED/REMOVED delta format for requirements
    - Cover success AND error scenarios
    - Reference project-specific rules from .agents/rules/

  design:
    - Follow project architectural patterns
    - Reference .agents/rules/ for code style and conventions

  tasks:
    - Break into atomic chunks per layer
    - Each task must have verification criteria
    - Reference build commands from project rules

  verification:
    - Evidence files required in .sisyphus/evidence/ for each task
    - Build + test + manual QA gates

  skills:
    - Map task types to skills from .agents/skills/
    - Reference .agents/rules/workflow/ for skill integration patterns
```

---

## Task 7: Update skills-lock.json

**File:** `skills-lock.json`

Remove AcademyHub-specific entries that were deleted.

- [ ] **Step 1: Edit skills-lock.json**

Remove these entries:
- `academyhub-component`
- `academyhub-crud`
- `academyhub-debug`
- `academyhub-mobile-cards`
- `academyhub-mobile-input`
- `academyhub-mobile-navigation`
- `academyhub-mobile-styling`
- `academyhub-screen`
- `academyhub-service`
- `bruno-api-testing`
- `react-native-paper-skill`
- `react-native-standard-list`

Keep all other entries unchanged.

---

## Task 8: Clean AcademyHub References from Docs

**Files:**
- `docs/openspec-change-example.md` — Replace AcademyHub refs with generic placeholders
- `docs/superpowers-workflow-example.md` — Replace AcademyHub refs with generic placeholders

### Step A: Clean openspec-change-example.md

- [ ] **Step 1: Edit docs/openspec-change-example.md — remove AcademyHub refs**

Replace these strings:
- `academyhub-mobile` → `mobile-app`
- `academyhub-frontend` → `web-dashboard`
- `academyhub-backend` → `backend-api`
- `academyhub-bruno` → `api-testing`
- `.agents/rules/backend/refs/clean-architecture.md` → `.agents/rules/`
- `.agents/rules/mobile/refs/ui-purity.md` → `.agents/rules/`
- AcademyHub-specific skills: `academyhub-screen` → `frontend-screen`, `academyhub-service` → `api-service`
- Change any "academyhub" path references to generic equivalents

### Step B: Clean superpowers-workflow-example.md

- [ ] **Step 2: Edit docs/superpowers-workflow-example.md — remove AcademyHub refs**

Same pattern as Step 1. Replace:
- All `academyhub-` path references with generic equivalents
- AcademyHub-specific skill names with generic equivalents
- AcademyHub-specific screens/routes with generic placeholders

---

## Post-Cleanup Verification

After all tasks complete:

- [ ] **Step 1: Verify no AcademyHub references remain**

Run:
```bash
rg -i "academyhub" --type md --type json --type yaml . 2>/dev/null || echo "No AcademyHub references found"
```

Expected output: No matches, or only false positives in `.git/`.

- [ ] **Step 2: Verify file structure is clean**

Run:
```bash
find . -not -path './.git/*' -not -path './.opencode/*' -not -path './node_modules/*' -type f | sort
```

Review output — no AcademyHub-specific paths should remain.

- [ ] **Step 3: Verify git status**

Run:
```bash
git status
```

Expected: Clean working tree with only the intended changes.

---

## Execution Handoff

**Plan complete and saved to `docs/plans/2026-06-21-public-repo-refresh.md`.**

Two execution options:

1. **Subagent-Driven (recommended)** — I dispatch a fresh subagent per task, review between tasks, fast iteration
2. **Inline Execution** — Execute tasks in this session with checkpoints

**Which approach?**
