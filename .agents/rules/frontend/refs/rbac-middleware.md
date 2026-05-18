# RBAC Middleware Reference

Auth + RBAC patterns for academyhub-frontend. File: `academyhub-frontend/middleware.ts`.

---

## Middleware Flow

```
Request → Mock Check → Static Skip → Public Check → Token → JWT Decode → Role Map → Route Check
```

1. **Mock Bypass** — `NEXT_PUBLIC_USE_MOCK=true` skips all auth
2. **Static Skip** — `/_next`, `/images`, `/api`, files with `.ext` bypass middleware
3. **Public Route** — Routes in `publicRoutes.json` allow unauthenticated access
4. **Cookie Token** — Read `access_token` + `user` cookies
5. **Bearer Fallback** — JWT from `Authorization` header if cookies missing
6. **JWT Decode** — `decodeJwtPayload()` extracts claims (base64url, no signature verification)
7. **Role Mapping** — Map backend role to frontend canonical role
8. **Route Permission** — Check user's role has access via `sidebar.json`

### JWT Claims

```typescript
{ id, sub?, email, name, role, role_value, academyhub_id, academyhubId? }
```

No signature verification — middleware only reads claims.

---

## Role Mapping

| Backend | Frontend | Notes |
|---------|----------|-------|
| `super_admin`, `administrator` | `admin` | Admin variants |
| `guardian` | `guardian` | Parent/guardian |
| `teacher` | `teacher` | Teacher |
| `canteen_partner`, `canteen-partner` | `partner` | Canteen partner |
| `doctor` | `doctor` | Medical |
| `security` | `security` | Security |

Normalization: lowercase → alias map → `admin` if contains `'admin'`. Supports both `role` and `role_value` fields.

---

## Public Routes

From `data/publicRoutes.json`:

| Route | Purpose |
|-------|---------|
| `/login`, `/register`, `/forgot-password`, `/reset-password` | Auth pages |
| `/new-student-admission/informasi`, `/form-new-student-admission` | New Student Admission forms |
| `/berita`, `/tentang`, `/kontak` | Public info |
| `/scan`, `/nilai-ujian` | QR and scores |
| `/kegiatan/agenda`, `/kegiatan/galeri` | Events/gallery |

---

## Protected Routes

### Admin-Path Routes

Prefixes requiring admin role OR explicit sidebar.json permission:

- `/management-*` — All management modules
- `/new-student-admission` — New student admission
- `/dewan-kemakmuran-masjid` — Mosque management
- `/biaya-operasional` — Operational costs
- `/users`, `/access-management` — User/access management
- `/marketplace`, `/laporan-whistleblow` — Marketplace + reports
- `/data-kelulusan-alumni` — Graduation/alumni data

Check logic: admin gets full access, other roles checked against `sidebar.json` allowed paths.

### Student Route Restriction

`/student` routes restricted to `admin`, `guardian`, `teacher` only.

---

## Mock Bypass

```typescript
if (process.env.NEXT_PUBLIC_USE_MOCK === 'true') {
  return NextResponse.next()
}
```

Bypasses all auth in development.

---

## sidebar.json Structure

```json
{
  "role": [{
    "name": "Module Name",
    "href": "/route/path",
    "icon": "LucideIcon",
    "children": [{ "href": "/sub/path" }],
    "chart_access": { "widget": true }
  }]
}
```

### 6 Roles

| Role | Modules | Primary Access |
|------|---------|----------------|
| `admin` | 15+ | Full system |
| `teacher` | 4 | Academic, communication, DKM |
| `guardian` | 13 | Student, finances, visits, health |
| `partner` | 3 | Canteen operations |
| `doctor` | 3 | Health clinic |
| `security` | 3 | Security permits |

### Allowed Paths Extraction

Middleware extracts all `href` values (parent + children) from `sidebar.json` for per-role route checking.

---

## Notes

- Edge Runtime only — no Node.js APIs
- JWT signature NOT verified — trust via HTTPS + backend
- Role mapping handles both `role` and `role_value` fields
- Admin check uses `.includes('admin')` for all admin variants
