# AcademyHub — Educational Institution Management System

<p align="center">
  <strong>Management Information System for Educational Institutions</strong><br>
  <em>Complete management solution for educational institutions with mobile app, web dashboard, and REST API</em>
</p>

<p align="center">
  <a href="#projects">Projects</a> •
  <a href="#tech-stack">Tech Stack</a> •
  <a href="#features">Features</a> •
  <a href="#quick-start">Quick Start</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#documentation">Documentation</a>
</p>

---

## Overview

**AcademyHub** is a comprehensive management system for educational institutions built as a monorepo containing:

- **Mobile App** — Cross-platform React Native app for students, parents, teachers, and staff
- **Web Dashboard** — Next.js admin panel with 31 modules and 50+ pages
- **REST API** — Go backend with Clean Architecture, supporting 30+ feature modules
- **API Collection** — Bruno API testing collection (YAML-based, git-friendly)

---

## Projects

| Project | Technology | Description |
|---------|------------|-------------|
| [`academyhub-mobile`](./academyhub-mobile) | React Native 0.80 + TypeScript | Mobile app for iOS/Android with role-based access |
| [`academyhub-frontend`](./academyhub-frontend) | Next.js 16 + Tailwind CSS | Web admin dashboard with 31 modules |
| [`academyhub-backend`](./academyhub-backend) | Go 1.25 + Gin + GORM | REST API with Clean Architecture |
| [`academyhub-bruno`](./academyhub-bruno) | Bruno (YAML) | API testing collection |
| [`academyhub-regional`](./academyhub-regional) | Go | Regional data service |

---

## Tech Stack

### Backend
| Component | Technology |
|-----------|------------|
| Language | Go 1.25.0 |
| Framework | Gin v1.11.0 |
| ORM | GORM v1.31.1 |
| Database | PostgreSQL 14+ |
| Cache | Redis 7+ |
| Search | Typesense 27+ |
| Auth | JWT (golang-jwt) |
| Push | Firebase FCM |
| Storage | AWS S3 / DigitalOcean Spaces / SeaweedFS |

### Mobile
| Component | Technology |
|-----------|------------|
| Framework | React Native CLI 0.80.2 |
| Language | TypeScript 5.0.4 |
| UI | React Native Paper v5 |
| State | Jotai (client) + TanStack Query (server) |
| Navigation | React Navigation v7 |
| Forms | React Hook Form + Zod |
| Storage | MMKV |
| Maps | React Native Maps |
| Camera | Vision Camera |

### Frontend
| Component | Technology |
|-----------|------------|
| Framework | Next.js 16.1.6 |
| Language | TypeScript 5.9.3 |
| Styling | Tailwind CSS 3.4.0 |
| Components | shadcn/ui (Radix UI) |
| State | Redux Toolkit + RTK Query |
| Forms | React Hook Form + Zod |
| Charts | Chart.js |
| Testing | Jest + Playwright |

---

## Features

### Core Modules

| Module | Mobile | Web | API |
|--------|--------|-----|-----|
| **Authentication** | ✅ | ✅ | ✅ |
| **Student Management** | ✅ | ✅ | ✅ |
| **Academic** | ✅ | ✅ | ✅ |
| **Finance** | ✅ | ✅ | ✅ |
| **Canteen/Cooperative** | ✅ | ✅ | ✅ |
| **Attendance** | ✅ | ✅ | ✅ |
| **Violation** | ✅ | ✅ | ✅ |
| **Permissions** | ✅ | ✅ | ✅ |
| **Health** | ✅ | ✅ | ✅ |
| **New Student Admission** | ✅ | ✅ | ✅ |
| **Communication** | ✅ | ✅ | ✅ |
| **HR Management** | ✅ | ✅ | ✅ |
| **Role-Based Access Control** | ✅ | ✅ | ✅ |
| **Push Notifications** | ✅ | - | ✅ |
| **Media Upload** | ✅ | ✅ | ✅ |
| **Export Reports** | - | ✅ | ✅ |

### User Roles

- **Admin** — Full system access (16+ modules)
- **Teacher** — Academic, attendance, grades
- **Guardian** (Parent) — Student info, finance (read-only), visits
- **Student** — Personal data, schedules, grades
- **Partner** — Canteen operations
- **Doctor** — Health clinic management
- **Security** — Exit permits, security

---

## Quick Start

### Prerequisites

- **Node.js** >= 18
- **Go** >= 1.25.0
- **PostgreSQL** >= 14
- **Redis** >= 7
- **Docker** (optional, for local services)

### 1. Clone Repository

```bash
git clone <repository-url>
cd academyhub
```

### 2. Setup Backend

```bash
cd academyhub-backend

# Copy environment
cp env.example .env

# Install dependencies
go mod download

# Run with Docker Compose (PostgreSQL + Redis + Typesense + SeaweedFS)
docker-compose -f docker-compose.local.yml up -d

# Run migrations
./scripts/migrate-local.sh

# Run seeders
./scripts/seeder-local.sh

# Start server
./scripts/run-local.sh
```

### 3. Setup Mobile

```bash
cd academyhub-mobile

# Install dependencies
yarn install

# iOS setup (macOS only)
cd ios && bundle exec pod install && cd ..

# Create environment
cp .env.example .env
# Edit .env with API_BASE_URL=http://localhost:8080

# Start Metro
yarn start

# Run on Android
yarn android

# Run on iOS
yarn ios
```

### 4. Setup Frontend

```bash
cd academyhub-frontend

# Install dependencies
npm install

# Create environment
cp .env.development .env.local

# Run development server
npm run dev
```

### 5. API Testing (Bruno)

```bash
# Install Bruno
brew install --cask bruno  # macOS

# Open collection
bruno open academyhub-bruno
```

---

## Architecture

### Backend (Clean Architecture)

```
┌─────────────────────────────────────────────────────────────┐
│                      cmd/                                   │
│  ├── server/     # Main API server                          │
│  ├── migrator/   # Database migrations                      │
│  └── seeder/     # Database seeders                         │
└─────────────────────────────────────────────────────────────┘
                            │
┌─────────────────────────────────────────────────────────────┐
│                    internal/                                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │  handler/   │  │  service/   │  │ repository/ │         │
│  │  (HTTP)     │──│  (Business) │──│  (Data)     │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│         │                │                │                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   dto/      │  │   domain/   │  │ middleware/ │         │
│  │ (Requests)  │  │  (Models)   │  │  (Auth/RBAC)│         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
```

### Mobile (Feature-Based)

```
src/
├── core/                    # Infrastructure & shared code
│   ├── libs/               # Third-party setups
│   ├── services/           # API services
│   ├── states/             # Jotai + TanStack Query
│   └── styles/             # Design tokens
│
└── features/               # Domain modules
    ├── auth/              # Authentication
    ├── student/           # Student management
    ├── billing/           # Finance
    └── ...                # 20+ feature modules
```

### Frontend (App Router)

```
app/
├── (auth)/                # Auth routes (no sidebar)
├── dashboard/            # Role-based dashboard
├── student-management/     # Student management
├── academic/   # Academic
├── finance/   # Finance
└── ...                   # 31 modules total
```

---

## API Documentation

### Swagger UI

Interactive API docs available at:
```
http://localhost:8080/swagger/index.html
```

### API Versions

| Version | Base Path | Purpose |
|---------|-----------|---------|
| v1 | `/api/v1/*` | Web dashboard endpoints |
| Mobile v1 | `/api/mobile/v1/*` | Mobile-optimized endpoints |

### Demo Credentials

**ROOT AcademyHub:**
| Role | Email | Password |
|------|-------|----------|
| Admin | admin1.root@example.com | Admin123! |
| Teacher | teacher1.root@example.com | Teacher123! |
| Parent | parent1.root@example.com | Parent123! |

---

## Documentation

### Project Documentation

| Document | Location | Description |
|----------|----------|-------------|
| Backend README | [`academyhub-backend/README.md`](./academyhub-backend/README.md) | Complete backend guide |
| Mobile README | [`academyhub-mobile/README.md`](./academyhub-mobile/README.md) | Mobile development guide |
| Frontend README | [`academyhub-frontend/README.md`](./academyhub-frontend/README.md) | Web dashboard guide |
| Bruno README | [`academyhub-bruno/README.md`](./academyhub-bruno/README.md) | API testing guide |

### AI Development Guidelines

- **[`AGENTS.md`](./AGENTS.md)** — Main AI agent guidelines
- **[`.agents/rules/`](./.agents/rules/)** — Coding rules and constraints
- **[`.agents/skills/`](./.agents/skills/)** — Specialized development skills

### AI Workflow Architecture

This project uses an **AI-driven development workflow** powered by OpenCode + OMO + OpenSpec + Superpowers:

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

#### Workflow Steps

| Step | Tool | Purpose |
|------|------|---------|
| **1. Propose** | `/opsx:propose` (OpenSpec) | Structured change proposal with specs, RBAC, API design |
| **2. Explore** | `task(subagent_type="explore")` | Parallel codebase research (3-5 agents) |
| **3. Plan** | `task(subagent_type="plan")` (Prometheus) | Task decomposition with dependency graph |
| **4. Apply** | `/opsx:apply` (OpenSpec) | Delegated execution via category + skills |
| **5. Verify** | `verification-before-completion` | Build + test + manual QA evidence |
| **6. Archive** | `/opsx:archive` (OpenSpec) | Change finalized with audit trail |

#### Example Outputs

- **[OpenSpec Example](docs/openspec-change-example.md)** — Full change proposal with specs, design, tasks, and execution log
- **[Superpowers Example](docs/superpowers-workflow-example.md)** — Complete workflow output from proposal to archive

#### Token Optimization Stack

Three-layer optimization keeps context efficient:

| Layer | Tool | Savings |
|-------|------|---------|
| **RTK** | `rtk <cmd>` | 60-90% on CLI I/O |
| **OMNI** | Output filtering | Strips noise, keeps signal |
| **Caveman** | Compressed prose | ~75% on AI communication |

---

## Development Commands

### Backend

```bash
cd academyhub-backend

# Run server
./scripts/run-local.sh

# Run migrations
./scripts/migrate-local.sh

# Run seeders
./scripts/seeder-local.sh

# Build binary
go build -o server ./cmd/server
```

### Mobile

```bash
cd academyhub-mobile

# Start Metro
yarn start

# Run Android
yarn android

# Run iOS
yarn ios

# Build APK
yarn build:apk

# Lint
yarn lint
```

### Frontend

```bash
cd academyhub-frontend

# Dev server
npm run dev

# Build
npm run build

# Lint
npm run lint

# Test
npm test
```

---

## Project Structure

```
academyhub/
├── academyhub-backend/           # Go REST API
│   ├── cmd/                 # Entry points
│   ├── internal/            # Application code
│   ├── migrations/          # SQL migrations
│   ├── scripts/             # Dev scripts
│   └── docs/                # API docs
│
├── academyhub-mobile/           # React Native app
│   ├── src/
│   │   ├── core/           # Infrastructure
│   │   └── features/       # Domain modules
│   ├── ios/                # iOS native
│   └── android/            # Android native
│
├── academyhub-frontend/         # Next.js web dashboard
│   ├── app/                # App Router
│   ├── components/         # React components
│   ├── lib/                # Utilities
│   └── data/               # Configurations
│
├── academyhub-bruno/            # Bruno API collection
│   ├── environments/       # API environments
│   ├── auth/               # Auth endpoints
│   └── Mobile App/         # Mobile endpoints
│
├── academyhub-regional/  # Regional data service
│
├── .agents/                 # AI development rules & skills
│   ├── rules/              # Coding constraints
│   └── skills/             # Task templates
│
├── notes/                   # Project documentation
│   ├── docs/               # Reference docs
│   └── archives/           # Legacy docs
│
└── README.md               # This file
```

---

## Docker Services

### Local Development

```bash
cd academyhub-backend

# Start all services
docker-compose -f docker-compose.local.yml up -d

# Services started:
# - PostgreSQL (port 5432)
# - Redis (port 6379)
# - Typesense (port 8108)
# - SeaweedFS (port 8333)
```

### Production

```bash
# Backend
docker-compose up -d

# Frontend
cd academyhub-frontend
docker-compose -f docker-compose-prd.yml up -d
```

---

## Contributing

1. Create feature branch from `development`
2. Follow coding standards in [`.agents/rules/`](./.agents/rules/)
3. Test your changes
4. Submit PR to `master`
5. Commits must follow [Conventional Commits](https://www.conventionalcommits.org/)

---

## License

Proprietary — All rights reserved.

---

<p align="center">
  <strong>AcademyHub</strong> — Empowering educational institutions with modern technology
</p>
