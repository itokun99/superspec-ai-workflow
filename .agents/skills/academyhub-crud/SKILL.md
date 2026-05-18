---
name: academyhub-crud
description: Create complete CRUD features for entities in the AcademyHub mobile app.
---

# academyhub-crud

Create complete CRUD features for entities in the AcademyHub mobile app.

## When to Use
- User requests "Create CRUD for [Entity]"
- User asks for full entity management (create, read, update, delete)
- Need to generate complete feature set for a new entity

## What It Creates
- Model: `src/core/models/[entity].model.ts`
- Service: `src/core/services/[entity].service.ts`
- Queries: `src/core/states/queries/[entity]/` (keys.ts + query.ts + index.ts)
- Components: `src/features/[entity]/components/`
- Screens: `src/features/[entity]/screens/`
- Hooks: `src/features/[entity]/hooks/`
- Navigation: Updates route types
- Translations: `src/core/libs/multilang/translations/en|id/[entity].json`

## MANDATORY PATTERNS

### 1. File Structure (<300 lines each)
```
src/features/[entity]/
├── components/
│   └── [entity]-filter.tsx        # Filter component
├── hooks/
│   └── use-[entity]-list.ts       # Feature hook (logic)
│   └── use-[entity]-detail.ts     # Detail hook
├── screens/
│   ├── [entity]-list-screen.tsx   # List screen (UI only, <300 lines)
│   ├── [entity]-detail-screen.tsx # Detail screen (UI only, <300 lines)
│   └── [entity]-form-screen.tsx   # Form screen (UI only, <300 lines)
└── index.ts                       # Barrel exports
```

### 2. List Screen Pattern
```typescript
// src/features/student/screens/student-list-screen.tsx
export const StudentListScreen = () => {
  const { students, isLoading, onSearch, onLoadMore } = useStudentList();
  
  if (isLoading) return <LoadingIndicator />;
  
  return (
    <FlashList
      data={students}
      renderItem={renderStudentItem}
      estimatedItemSize={80}
      onEndReached={onLoadMore}
    />
  );
};

const renderStudentItem = React.memo(({ item }: { item: Student }) => (
  <StandardListItem
    title={item.nama}
    avatarUri={item.photo_url}
    studentInfo={{ classLevel, className, dormitory, room }}
    onPress={() => navigateToDetail(item.id)}
  />
));
```

### 3. Detail Screen Pattern
```typescript
// Use GlobalDetailScreen for all detail views
export const ProductDetailScreen = () => {
  return (
    <GlobalDetailScreen
      headerTitle={product.name}
      detailSections={[
        {
          title: t('sectionAvailability'),
          items: [
            { label: t('labelStatus'), value: statusText, icon: 'check-circle' }
          ]
        }
      ]}
      actionButtons={[
        { label: t('common.edit'), icon: 'pencil', mode: 'contained', onPress: handleEdit },
        { label: t('common.delete'), icon: 'delete', mode: 'outlined', onPress: handleDelete }
      ]}
    />
  );
};
```

### 4. Form Screen Pattern
```typescript
// Use FormLayout for forms
export const ProductFormScreen = () => {
  const { control, handleSubmit } = useForm<ProductFormData>();
  
  return (
    <FormLayout
      title={t('productFormTitle')}
      showBackButton
      footer={{
        mode: 'single',
        label: t('common.save'),
        onPress: handleSubmit(onSubmit),
        loading: isSubmitting,
      }}
    >
      {/* Form fields */}
    </FormLayout>
  );
};
```

### 5. 2-Step Upload Protocol
**For ANY file upload, follow this exact protocol:**

```typescript
// Step 1: Upload file via multipart/form-data
const uploadResult = await mediaService.uploadFile({
  uri: imageUri,
  name: 'photo.jpg',
  type: 'image/jpeg',
});

// Step 2: Use URL in JSON payload
const productData = {
  name: 'Product Name',
  imageUrl: uploadResult.url, // URL from Step 1
};
await productService.create(productData);
```

### 6. Bilingual Translations
**ALL UI strings MUST have translations in BOTH languages:**
```json
// en/student.json
{
  "student": {
    "listTitle": "Students",
    "detailTitle": "Student Detail"
  }
}

// id/student.json
{
  "student": {
    "listTitle": "Data Student",
    "detailTitle": "Detail Student"
  }
}
```

## Implementation Guidelines
- Follow mobile critical rules from AGENTS.md
- Use design tokens only - never hardcode colors/spacing/fonts
- Use NitroImage for all images
- Use FlashList with estimatedItemSize for lists
- Implement proper loading/error/empty states
- Use React.memo for list items
- Follow compact typography & spacing guidelines
- Use i18n for all user-facing text
- No `any` type - use proper TypeScript typing
- **MUST use StandardListItem for all lists**
- **MUST use GlobalDetailScreen for detail views**
- **MUST use FormLayout for forms**
- **MUST follow 2-Step Upload Protocol for files**
- **MUST add bilingual translations for ALL UI strings**
- **MUST extract logic to separate hook files**
- **ALL files MUST be <300 lines**

## References
- UI purity rules: `.agents/rules/mobile/refs/ui-purity.md`
- StandardListItem usage: `.agents/rules/mobile/refs/standard-list-item.md`
- Upload protocol: `.agents/rules/mobile/refs/upload-protocol.md`
- Global components: `.agents/rules/mobile/refs/global-components-bilingual.md`
- Separation of concerns: `.agents/rules/mobile/refs/separation-of-concerns.md`
