# 📜 ACADEMYHUB AGENT RULES INDEX

**Entry point for all AcademyHub AI agent rules.**

---

## 🎯 CONFIG HIERARCHY

```
.agents/rules/*/      →  Source of truth (auto-loaded)
AGENTS.md             →  Project-level overrides
.agents/skills/       →  Task-specific skills (on-demand)
.github/              →  CI/CD (NEVER touch)
```

---

## 📁 RULES STRUCTURE

```
.agents/rules/
├── index.md          ← YOU ARE HERE (entry point)
├── backend/          @academyhub-backend/ directives
│   ├── main.md       Main backend rules
│   └── refs/         Backend reference documents
├── mobile/           @academyhub-mobile/ directives
│   ├── main.md       Main mobile rules
│   └── refs/         Mobile reference documents
├── frontend/         @academyhub-frontend/ directives (READ-WRITE - full-stack)
│   ├── main.md       Main frontend rules
│   └── refs/         Frontend reference documents
├── workflow/         Cross-cutting execution protocols
│   ├── main.md       Workflow directives
│   └── refs/
│       └── skills-integration.md  Skill integration rules
└── bruno/            @academyhub-bruno/ API collection directives
    └── main.md       Bruno collection rules
```

---

## 🔥 PRIMARY RULE FILES

### Backend (`@academyhub-backend/`)
| File | Purpose |
|------|---------|
| [main.md](backend/main.md) | Core backend directives - Clean Architecture, context cancellation, validation |
| [refs/clean-architecture.md](backend/refs/clean-architecture.md) | DTO→Service→Repo layer rules |
| [refs/anti-patterns.md](backend/refs/anti-patterns.md) | Forbidden patterns |
| [refs/database-guardrails.md](backend/refs/database-guardrails.md) | DB access rules |
| [refs/database-migrations.md](backend/refs/database-migrations.md) | Migration standards |

### Mobile (`@academyhub-mobile/`)
| File | Purpose |
|------|---------|
| [main.md](mobile/main.md) | Core mobile directives - UI purity, 300-line limit, design tokens |
| [refs/separation-of-concerns.md](mobile/refs/separation-of-concerns.md) | Presentation vs business logic |
| [refs/ui-purity.md](mobile/refs/ui-purity.md) | No inline styles, elevated MD3 |
| [refs/performance.md](mobile/refs/performance.md) | FlashList, re-render shields |
| [refs/standard-list-item.md](mobile/refs/standard-list-item.md) | Standardized list items |
| [refs/debounce-pattern.md](mobile/refs/debounce-pattern.md) | Correct useEffect debounce implementation |
| [refs/typescript-tolerance.md](mobile/refs/typescript-tolerance.md) | Handling pre-existing TypeScript errors |

### Workflow (Cross-cutting)
| File | Purpose |
|------|---------|
| [main.md](workflow/main.md) | Token optimization, CLI tools, circuit breaker, plan tracking |
| [refs/skills-integration.md](workflow/refs/skills-integration.md) | When/how to invoke skills |
| [refs/evidence-based-verification.md](workflow/refs/evidence-based-verification.md) | Required evidence files for task completion |

### Bruno (`@academyhub-bruno/`)
| File | Purpose |
|------|---------|
| [main.md](bruno/main.md) | API collection synchronization rules |

### Frontend (`@academyhub-frontend/`) - READ-WRITE (full-stack context)
| File | Purpose |
|------|---------|
| [main.md](frontend/main.md) | Core frontend directives - Next.js App Router, Redux, shadcn/ui |
| [refs/component-architecture.md](frontend/refs/component-architecture.md) | shadcn/ui patterns, composition, cn() utility |
| [refs/state-management.md](frontend/refs/state-management.md) | Redux store, RTK Query, typed hooks |
| [refs/api-integration.md](frontend/refs/api-integration.md) | RTK Query endpoints, auth flow, caching |
| [refs/form-validation.md](frontend/refs/form-validation.md) | React Hook Form + Zod, Indonesian errors |
| [refs/rbac-middleware.md](frontend/refs/rbac-middleware.md) | JWT auth, role mapping, route protection |
| [refs/module-structure.md](frontend/refs/module-structure.md) | CRUD patterns, module conventions |
| [refs/performance.md](frontend/refs/performance.md) | Server/client boundaries, caching |

---

## ⚡ KEY ENFORCEMENT RULES

1. **RULES > SKILLS**: AcademyHub rules ALWAYS override skill suggestions
2. **CLEAN ARCHITECTURE**: Handler → DTO → Service → Repository
3. **NO GIN.CONTEXT TO SERVICES**: Services receive only `context.Context`
4. **300-LINE FILE LIMIT**: Extract to utils packages
5. **DESIGN TOKENS ONLY**: No hardcoded colors/spacing in mobile
6. **CIRCUIT BREAKER**: Max 2 retries on failing commands
7. **PORT CLEANUP**: 2-5s sleep after port-using tests
8. **ZERO-TRASH**: Delete temp files, no dead code

---

## 🔗 AGENTS.md INTEGRATION

AGENTS.md references these rules:
- **Line 49-51**: Backend/Mobile/Workflow constraints
- **Line 104**: Config hierarchy
- **Line 111**: Skills integration mapping
- **Line 128**: Skills conflict resolution
- **Line 177**: Mobile critical rules
- **Line 199**: Rules directory

---

## 🚫 ABSOLUTE Bans

- **NEVER** modify `.github/` CI/CD workflows
- **NEVER** commit without running linters
- **NEVER** pass domain models directly to services
- **NEVER** use `find` command (use `fd` instead)
- **NEVER** use inline styles in mobile (use design tokens)