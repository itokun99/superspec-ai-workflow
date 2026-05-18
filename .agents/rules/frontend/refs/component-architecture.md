# Component Architecture

Documentation for shadcn/ui component usage in academyhub-frontend.

## Overview

academyhub-frontend uses shadcn/ui components built on Radix UI primitives with Tailwind CSS styling. Components are located in `components/ui/` and use the `cn()` utility for class merging.

## Available Components

**14 standard shadcn/ui components:**
Button, Card, Input, Label, Checkbox, Dialog, DropdownMenu, Select, Table, Pagination, Avatar, Badge, Calendar, Textarea

**9 custom components:**
DetailField, Loading, LoadingPage, OTPInput, PageHeader, SectionHeader, StatsCard, ToastProvider, toastManager

**Layout components:**
Sidebar, Header, AppLayout, DashboardLayout, PublicLayout

## cn() Utility

The `cn()` utility (from `lib/utils.ts`) merges Tailwind classes using clsx + tailwind-merge:

```typescript
import { cn } from "@/lib/utils"

// Basic merging
cn("px-2 py-1", "bg-red-500") // "px-2 py-1 bg-red-500"

// Conditional classes
cn("px-4", isActive && "bg-blue-500", !isDisabled && "opacity-50")

// With config
buttonVariants({ variant: "default", size: "sm" })
```

## Button Component

Button uses CVA (class-variance-authority) for variant management.

**Variants:**

```typescript
import { Button } from "@/components/ui/button"

// Default (primary action)
<Button>Save</Button>

// Destructive (dangerous action)
<Button variant="destructive">Delete</Button>

// Outline (secondary action)
<Button variant="outline">Cancel</Button>

// Secondary
<Button variant="secondary">Edit</Button>

// Ghost (minimal styling)
<Button variant="ghost">Back</Button>

// Link (inline text button)
<Button variant="link">View Details</Button>
```

**Sizes:**

```typescript
<Button size="default">Default</Button>
<Button size="sm">Small</Button>
<Button size="lg">Large</Button>
<Button size="icon">Icon</Button>
```

**Export pattern:**

```typescript
export { Button, buttonVariants }
```

## Card Composition

Card uses subcomponents for flexible composition:

```typescript
import { Card, CardHeader, CardTitle, CardDescription, CardContent, CardFooter } from "@/components/ui/card"

// Basic card
<Card>
  <CardHeader>
    <CardTitle>Title</CardTitle>
    <CardDescription>Description text</CardDescription>
  </CardHeader>
  <CardContent>
    <p>Card content goes here</p>
  </CardContent>
  <CardFooter>
    <Button>Action</Button>
  </CardFooter>
</Card>
```

**Card structure:**

```typescript
Card         // Main container (rounded-lg border bg-card shadow-sm)
CardHeader   // Header section (flex flex-col space-y-1.5 p-6)
CardTitle    // Title (text-2xl font-semibold)
CardDescription // Subtitle (text-sm text-muted-foreground)
CardContent  // Body content (p-6 pt-0)
CardFooter   // Footer actions (flex items-center p-6 pt-0)
```

## Badge Variants

Badge uses CVA with semantic color variants:

```typescript
import { Badge } from "@/components/ui/badge"

// Default (primary)
<Badge variant="default">Active</Badge>

// Secondary
<Badge variant="secondary">Pending</Badge>

// Destructive (error/danger)
<Badge variant="destructive">Rejected</Badge>

// Outline
<Badge variant="outline">Draft</Badge>

// Success (custom - green)
<Badge variant="success">Completed</Badge>

// Warning (custom - yellow)
<Badge variant="warning">Warning</Badge>
```

## Input Component

Input wraps native input with consistent styling:

```typescript
import { Input } from "@/components/ui/input"

// Basic usage
<Input placeholder="Enter name" />

// With type
<Input type="email" placeholder="email@example.com" />

// Disabled
<Input disabled placeholder="Disabled" />

// With ref (forwardRef pattern supported)
const Input = React.forwardRef<HTMLInputElement, InputHTMLAttributes>(...)
```

## Dialog Component

Dialog uses Radix UI primitives with subcomponents:

```typescript
import {
  Dialog, DialogContent, DialogHeader, DialogFooter,
  DialogTitle, DialogDescription, DialogTrigger
} from "@/components/ui/dialog"

// Basic dialog
<Dialog open={isOpen} onOpenChange={setIsOpen}>
  <DialogTrigger asChild>
    <Button>Open</Button>
  </DialogTrigger>
  <DialogContent>
    <DialogHeader>
      <DialogTitle>Title</DialogTitle>
      <DialogDescription>Description</DialogDescription>
    </DialogHeader>
    <div>Content here</div>
    <DialogFooter>
      <Button variant="outline">Cancel</Button>
      <Button>Confirm</Button>
    </DialogFooter>
  </DialogContent>
</Dialog>
```

**Dialog structure:**

```typescript
Dialog          // Root provider (DialogPrimitive.Root)
DialogTrigger   // Trigger button
DialogContent   // Modal content with overlay
DialogHeader    // Title + description wrapper
DialogTitle     // Modal title
DialogDescription // Modal subtitle
DialogFooter    // Action buttons wrapper
DialogClose     // Close button (included in Content)
```

## Table Component

Table uses wrapper pattern with subcomponents:

```typescript
import { Table, TableHeader, TableBody, TableRow, TableHead, TableCell } from "@/components/ui/table"

<Table>
  <TableHeader>
    <TableRow>
      <TableHead>Name</TableHead>
      <TableHead>Email</TableHead>
    </TableRow>
  </TableHeader>
  <TableBody>
    <TableRow>
      <TableCell>John Doe</TableCell>
      <TableCell>john@example.com</TableCell>
    </TableRow>
  </TableBody>
</Table>
```

**Table structure:**

```typescript
Table         // Wrapper div with overflow-auto
TableHeader   // thead with border-b
TableBody     // tbody with last-child border-0
TableRow      // tr with hover + selected states
TableHead     // th with muted-foreground styling
TableCell     // td with alignment helpers
```

## Pagination Component

Custom Pagination component (not shadcn standard):

```typescript
import { Pagination } from "@/components/ui/pagination"

<Pagination
  page={currentPage}
  totalPages={totalPages}
  onPageChange={handlePageChange}
/>
```

## Select Component

Select uses Radix UI under the hood:

```typescript
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"

<Select value={value} onValueChange={setValue}>
  <SelectTrigger>
    <SelectValue placeholder="Select option" />
  </SelectTrigger>
  <SelectContent>
    <SelectItem value="1">Option 1</SelectItem>
    <SelectItem value="2">Option 2</SelectItem>
  </SelectContent>
</Select>
```

## Label and Checkbox

```typescript
import { Label } from "@/components/ui/label"
import { Checkbox } from "@/components/ui/checkbox"

<Label htmlFor="field">Label Text</Label>
<Checkbox id="field" checked={checked} onCheckedChange={setChecked} />
```

## Custom Components

### PageHeader

Page-level header with title, description, back link, and actions:

```typescript
import { PageHeader } from "@/components/ui/page-header"
import { PlusIcon } from "lucide-react"

<PageHeader
  title="Student Management"
  description="Kelola data student aktif"
  backHref="/dashboard"
  icon={UsersIcon}
  actions={<Button><PlusIcon /> Tambah</Button>}
/>
```

### DetailField

Form field for detail views with label and value/input:

```typescript
import DetailField from "@/components/ui/DetailField"

<DetailField
  label="Nama Student"
  value={student.name}
  onChange={handleNameChange}
  isInput={false}  // true for input, false for display
  type="text"
  placeholder="Masukkan nama"
  description="Nama sesuai akta kelahiran"
  error={errors.name}
  required
/>
```

### Loading and LoadingPage

```typescript
import { Loading, LoadingPage } from "@/components/ui/loading"

// Spinner only
<Loading size="sm" />

// Full page loading
<LoadingPage message="Memuat data..." />
```

### StatsCard

Display statistics with icon and value:

```typescript
import { StatsCard } from "@/components/ui/stats-card"

<StatsCard
  title="Total Student"
  value={150}
  icon={UsersIcon}
  trend={{ value: 5, isPositive: true }}
/>
```

## Layout Components

### Sidebar

Role-based navigation sidebar with collapse functionality:

```typescript
import { Sidebar } from "@/components/layout/sidebar"

<Sidebar collapsed={isCollapsed} onToggle={toggleSidebar} />
```

Features:
- Dynamic menu from `sidebar.json`
- AcademyHub selector dropdown
- Role-based visibility
- Scroll position persistence

### Header

Top header with user menu, notifications, and academic year selector:

```typescript
import { Header } from "@/components/layout/header"

<Header onMenuClick={handleMobileMenu} />
```

Features:
- User avatar dropdown
- Notification bell with badge
- Academic year Select
- Mobile menu trigger

## Component Index Export

All UI components are exported from `components/ui/index.ts`:

```typescript
import {
  Button, Card, Input, Badge, Loading, LoadingPage,
  Dialog, Label, Select, Pagination, Calendar
} from "@/components/ui"
```

## Class Merging Pattern

When creating variants or extending components, always use `cn()`:

```typescript
import { cn } from "@/lib/utils"

// Extending base styles
<div className={cn("base-classes", className)} />

// Conditional variants
<button className={cn(
  "px-4 py-2",
  variant === "primary" && "bg-blue-500",
  variant === "secondary" && "bg-gray-200"
)} />

// With disabled state
<div className={cn("opacity-50", isDisabled && "pointer-events-none")} />
```

## Best Practices

1. Always use `cn()` for conditional classes
2. Use composition over modification (Card.Header, not CardHeader modifier)
3. Use `asChild` prop with Slot for polymorphic components
4. Prefer variant props over conditional rendering
5. Use forwardRef for all custom components that wrap primitives
6. Export both component and variant function (Button, buttonVariants)