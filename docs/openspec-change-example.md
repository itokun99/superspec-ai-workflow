# Change: Student Attendance Module

**ID:** `change-001`
**Status:** `proposed` → `specs` → `tasks` → `completed` → `archived`
**Proposed:** 2026-01-15
**Completed:** 2026-01-18
**Agent:** Sisyphus (OpenCode + OMO)

---

## 1. Proposal

### Overview
Implement a complete student attendance tracking module across backend API, mobile app, and web dashboard. This allows teachers to record daily attendance, students to view their records, and guardians to monitor attendance via mobile notifications.

### Affected Layers
- **Backend** (Go): New handlers, services, repositories, DTOs
- **Mobile** (React Native): New screens, hooks, services, query atoms
- **Frontend** (Next.js): Read-only dashboard view (reference implementation)

### RBAC Implications
| Role | Permission Key | Access Level |
|------|---------------|--------------|
| Teacher | `attendance.record` | Full (CRUD own class) |
| Teacher | `attendance.view_class` | Full (view class records) |
| Student | `attendance.view_own` | View (own records only) |
| Guardian | `attendance.view_child` | View (child records only) |
| Admin | `attendance.manage` | Full (all records) |

### API Version
- Web: `/api/v1/attendance/*`
- Mobile: `/api/mobile/v1/attendance/*`

---

## 2. Specification

### ADDED Requirements

#### Backend (Go)
- **ADDED** `POST /api/v1/attendance/record` — Record daily attendance for a class
  - Request DTO: `RecordAttendanceRequest` (class_id, date, []StudentAttendance)
  - Response: `AttendanceRecordResponse`
  - RBAC: `attendance.record` (teacher only, scoped to assigned class)
  - Error cases: Invalid class (404), Unauthorized (403), Already recorded (409)

- **ADDED** `GET /api/v1/attendance/class/:class_id` — View attendance records for a class
  - Query params: date_from, date_to, page, limit
  - Response: `PaginatedAttendanceResponse`
  - RBAC: `attendance.view_class` (teacher/admin) or `attendance.view_own` (student, filtered)

- **ADDED** `GET /api/v1/attendance/student/:student_id` — View individual student attendance
  - Query params: date_from, date_to
  - Response: `StudentAttendanceHistoryResponse`
  - RBAC: `attendance.view_child` (guardian of this student) or `attendance.view_own` (self)

- **ADDED** `PUT /api/v1/attendance/:record_id` — Update attendance record
  - Request DTO: `UpdateAttendanceRequest` (status: present|absent|sick|permission)
  - RBAC: `attendance.record` (teacher only, within 24h of creation)
  - Error cases: Record not found (404), Edit window expired (403)

#### Mobile (React Native)
- **ADDED** `AttendanceScreen` — Teacher interface to record attendance
  - FlashList of students with radio buttons (Present/Absent/Sick/Permission)
  - Submit batch via `useRecordAttendance` hook
  - Pull-to-refresh for class roster
  - Uses `StandardListItem` for student list

- **ADDED** `AttendanceHistoryScreen` — View attendance history
  - Tab view: By Date / By Student
  - Uses `atomWithQuery` for data fetching (staleTime: 5min)
  - Calendar picker for date range
  - Uses `GlobalDetailScreen` wrapper for detail view

- **ADDED** `useAttendanceQuery` hook — TanStack Query atom for attendance data
  - Keys: `['attendance', 'class', classId]`, `['attendance', 'student', studentId]`
  - Returns `{ data, isLoading, error, refetch }`

- **ADDED** `attendanceService.ts` — API service layer
  - Functions: `recordAttendance()`, `getClassAttendance()`, `getStudentAttendance()`, `updateAttendance()`
  - Base URL: `/api/mobile/v1/attendance`
  - Error handling via `utils.HandleResponse` pattern

#### Frontend (Next.js) — Reference Only
- **ADDED** `/dashboard/attendance/page.tsx` — Admin attendance dashboard
  - Read-only view with filters
  - Export to CSV functionality
  - Uses shadcn/ui `DataTable` component

---

### MODIFIED Requirements

- **MODIFIED** `role_permissions` table — Added `attendance.*` permission keys to seed data
- **MODIFIED** `academyhub-mobile/src/features/_root/components/navigation/UnifiedNavigation.tsx` — Added attendance menu item for teacher/guardian roles
- **MODIFIED** `.agents/rules/backend/refs/clean-architecture.md` — Added attendance module as example in DTO patterns

---

### REMOVED Requirements
- None

---

## 3. Design

### Backend Clean Architecture
```
internal/
├── handler/
│   └── attendance_handler.go      # HTTP handlers (gin.Context)
├── dto/
│   └── attendance.go              # Request/Response DTOs
├── service/
│   └── attendance_service.go      # Business logic (context.Context)
├── repository/
│   └── attendance_repository.go   # Data access (GORM)
└── domain/
    └── attendance.go              # Domain models
```

### DTO Pattern (per Clean Architecture)
```go
// dto/attendance.go
type RecordAttendanceRequest struct {
    ClassID int64                        `json:"class_id" validate:"required"`
    Date    string                       `json:"date" validate:"required,datetime=2006-01-02"`
    Records []StudentAttendanceRecordDTO `json:"records" validate:"required,dive"`
}

type StudentAttendanceRecordDTO struct {
    StudentID int64  `json:"student_id" validate:"required"`
    Status    string `json:"status" validate:"required,oneof=present absent sick permission"`
    Note      string `json:"note,omitempty"`
}
```

### Mobile Screen Architecture
```
src/features/attendance/
├── screens/
│   ├── AttendanceScreen.tsx        # <300 lines, logic in useAttendanceScreen hook
│   └── AttendanceHistoryScreen.tsx # <300 lines
├── hooks/
│   ├── useAttendanceScreen.ts      # Form state, submit logic
│   └── useAttendanceHistory.ts     # Filter state, date handling
├── components/
│   ├── AttendanceList.tsx          # FlashList wrapper
│   └── AttendanceStatusBadge.tsx   # Present/Absent/Sick/Permission badge
├── services/
│   └── attendanceService.ts        # API calls
└── states/
    └── queries/
        ├── keys.ts                 # Query key constants
        ├── query.ts                # atomWithQuery definitions
        └── index.ts                # Barrel export
```

---

## 4. Task Breakdown

### Task 1: Backend Foundation
- [ ] Create domain model (`domain/attendance.go`)
- [ ] Create DTOs (`dto/attendance.go`)
- [ ] Create repository interface + implementation (`repository/attendance_repository.go`)
- [ ] Create service (`service/attendance_service.go`)
- [ ] Create handler (`handler/attendance_handler.go`)
- [ ] Register routes in router
- [ ] Add RBAC seed data
- **Verification:** `go build ./...` passes, `go test ./...` passes

### Task 2: Mobile Screens
- [ ] Create `useAttendanceQuery` hook with atomWithQuery
- [ ] Create `attendanceService.ts`
- [ ] Create `AttendanceScreen` with StandardListItem
- [ ] Create `AttendanceHistoryScreen` with tabs
- [ ] Add navigation entries (teacher/guardian only)
- [ ] Add i18n strings (EN + ID)
- **Verification:** `yarn tsc --noEmit` passes, manual QA on iOS + Android

### Task 3: Frontend Dashboard
- [ ] Create attendance dashboard page
- [ ] Add DataTable with filters
- [ ] Add CSV export
- **Verification:** `pnpm run build` passes

### Task 4: Bruno Collection Update
- [ ] Add attendance endpoints to Bruno collection
- [ ] Include example requests/responses
- **Verification:** Collection opens without errors

---

## 5. Verification Evidence

| Task | Evidence File | Status |
|------|--------------|--------|
| Task 1 | `.sisyphus/evidence/change-001-task-1-backend.md` | ✅ Pass |
| Task 2 | `.sisyphus/evidence/change-001-task-2-mobile.md` | ✅ Pass |
| Task 3 | `.sisyphus/evidence/change-001-task-3-frontend.md` | ✅ Pass |
| Task 4 | `.sisyphus/evidence/change-001-task-4-bruno.md` | ✅ Pass |

### QA Scenarios Automated
1. Teacher records attendance → all students marked present → submit → 200 OK
2. Guardian opens app → sees child's attendance → correct dates shown
3. Admin views dashboard → filters by class → CSV export contains correct data
4. Unauthorized teacher tries accessing other class → 403 Forbidden
5. Update attendance within 24h → success; after 24h → 403 Edit window expired

---

## 6. Agent Execution Log

### Phase 1: Propose
- **Tool:** `/opsx:propose` (OpenSpec)
- **Input:** "Implement student attendance tracking module"
- **Output:** This change document + spec artifacts
- **Duration:** 2m 34s

### Phase 2: Explore
- **Tool:** `task(subagent_type="explore", ...)`
- **Goal:** Find existing attendance patterns, query structures, RBAC implementations
- **Output:** 3 parallel searches → identified `StandardListItem` pattern, `atomWithQuery` structure, existing RBAC middleware
- **Duration:** 1m 48s

### Phase 3: Plan
- **Tool:** `task(subagent_type="plan", ...)`
- **Goal:** Create parallel task graph with dependencies
- **Output:** 4 independent tasks (backend, mobile, frontend, bruno) with skill loading per task
- **Duration:** 1m 12s

### Phase 4: Apply
- **Tool:** `/opsx:apply` (OpenSpec)
- **Delegation:** 4 parallel `task()` calls with category + skills
  - Backend: `category="unspecified-high", load_skills=["golang-gin-api", "golang-error-handling"]`
  - Mobile: `category="visual-engineering", load_skills=["academyhub-screen", "react-native-standard-list"]`
  - Frontend: `category="visual-engineering", load_skills=["frontend-design"]`
  - Bruno: `category="quick", load_skills=["bruno-api-testing"]`
- **Duration:** 18m 22s

### Phase 5: Verify
- **Tool:** `verification-before-completion` skill
- **Evidence:** Build outputs, test results, manual QA screenshots
- **Duration:** 5m 10s

### Phase 6: Archive
- **Tool:** `/opsx:archive` (OpenSpec)
- **Final State:** All tasks completed, evidence recorded, change archived
- **Duration:** 0m 45s

---

## 7. References

- **Backend Rules:** `.agents/rules/backend/main.md`
- **Mobile Rules:** `.agents/rules/mobile/main.md`
- **Clean Architecture:** `.agents/rules/backend/refs/clean-architecture.md`
- **UI Purity:** `.agents/rules/mobile/refs/ui-purity.md`
- **Query Structure:** `.agents/rules/mobile/refs/query-structure.md`
- **Skills Integration:** `.agents/rules/workflow/refs/skills-integration.md`
- **Superpowers Integration:** `.agents/rules/workflow/refs/superpowers-openspec-integration.md`

---

*This is an EXAMPLE output demonstrating the OpenSpec + Superpowers workflow. It is NOT a real change — it is provided as a reference for understanding the AI-driven development process.*
