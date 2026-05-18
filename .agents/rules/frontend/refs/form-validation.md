# Form Validation — React Hook Form + Zod

## Overview

Form validation uses React Hook Form + Zod for type-safe forms with runtime validation.

**Stack:** React Hook Form v7, Zod v4, @hookform/resolvers

---

## Schema Definition (`schemas.ts`)

Schemas live in `components/forms/schemas.ts`. Export both schema and TypeScript type.

```typescript
import { z } from 'zod';

export const loginSchema = z.object({
  email: z.string().email('Email tidak valid'),
  password: z.string().min(1, 'Password wajib diisi'),
});

export type LoginFormData = z.infer<typeof loginSchema>;
```

### Available Schemas

| Schema | Fields |
|--------|--------|
| `loginSchema` | email, password |
| `registerSchema` | nama, email, password, confirmPassword |
| `forgotPasswordSchema` | email |
| `resetPasswordSchema` | token, password, confirmPassword |

---

## Validation Rules

### Required / Min Length

```typescript
z.string().min(1, 'Password wajib diisi')
z.string().min(2, 'Nama minimal 2 karakter')
z.string().min(6, 'Password minimal 6 karakter')
```

### Email

```typescript
z.string().email('Email tidak valid')
```

### Cross-Field (refine)

```typescript
export const registerSchema = z.object({
  password: z.string().min(6, 'Password minimal 6 karakter'),
  confirmPassword: z.string().min(6, 'Konfirmasi password minimal 6 karakter'),
}).refine((data) => data.password === data.confirmPassword, {
  message: 'Password tidak cocok',
  path: ['confirmPassword'],  // Error displays on this field
});
```

---

## Indonesian Error Messages

| Validation | Message |
|------------|---------|
| Required | `Password wajib diisi` |
| Email invalid | `Email tidak valid` |
| Min length | `Nama minimal 2 karakter` |
| Password min | `Password minimal 6 karakter` |
| Mismatch | `Password tidak cocok` |
| Token required | `Token reset wajib` |

---

## FormField Component

```typescript
interface FormFieldProps {
  label: string;
  htmlFor?: string;
  required?: boolean;
  hint?: string;
  error?: string;
  children: React.ReactNode;
}
```

### Usage

```tsx
<FormField
  label="Email"
  htmlFor="email"
  required
  hint="Gunakan email aktif"
  error={errors.email?.message}
>
  <Input id="email" type="email" {...register('email')} />
</FormField>
```

### Rendered

```tsx
<div className="space-y-2">
  <Label htmlFor="email">Email<span className="text-red-500">*</span></Label>
  <Input id="email" ... />
  <p className="text-xs text-gray-400">hint text</p>
  <p className="text-xs text-red-500 font-medium">error message</p>
</div>
```

---

## Type Inference

```typescript
// Export in schemas.ts
export type LoginFormData = z.infer<typeof loginSchema>;

// Use in component
const { register, handleSubmit } = useForm<LoginFormData>({
  resolver: zodResolver(loginSchema),
});
```

---

## Complete Example

```tsx
"use client";

import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { loginSchema, type LoginFormData } from '@/components/forms/schemas';
import { FormField } from '@/components/forms/FormField';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';

export function LoginForm() {
  const { register, handleSubmit, formState: { errors, isSubmitting } } = useForm<LoginFormData>({
    resolver: zodResolver(loginSchema),
  });

  function onSubmit(data: LoginFormData) { console.log(data); }

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
      <FormField label="Email" htmlFor="email" required error={errors.email?.message}>
        <Input id="email" type="email" placeholder="admin@academyhub.com" {...register('email')} />
      </FormField>
      <FormField label="Password" htmlFor="password" required error={errors.password?.message}>
        <Input id="password" type="password" placeholder="••••••••" {...register('password')} />
      </FormField>
      <Button type="submit" disabled={isSubmitting}>
        {isSubmitting ? 'Memuat...' : 'Masuk'}
      </Button>
    </form>
  );
}
```

---

## Validation Flow

1. User fills form → RHF captures values
2. On submit, Zod schema validates
3. `zodResolver` maps Zod errors → RHF `errors` object
4. `errors.fieldName?.message` → `FormField.error` prop
5. Error displays inline below field

---

## Best Practices

- Define schemas in `components/forms/schemas.ts` only
- Export types: `z.infer<typeof schema>`
- All error messages in Indonesian
- Use `required` prop for mandatory field asterisk
- Use `hint` for supplementary information
