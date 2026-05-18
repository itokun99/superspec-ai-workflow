## 🔥 DIRECTIVE 4: API MAPPING & TYPE SAFETY

### ATOMWITHQUERY PATTERN ENFORCEMENT (MANDATORY)

**Use `atomWithQuery` for TanStack Query + Jotai integration instead of direct `useQuery` calls in components.**

MUST: Use `atomWithQuery` for shared server state
MUST: Use `useQuery` only for component-local data
MUST NOT: Call services directly from screens
MUST NOT: Dump raw API responses into UI without formatting
NEVER: Use `any` type - EVER

---

### 🚨 MANDATORY: NO DATA TRANSLATION MAPPING (CRITICAL)

**The Mobile App MUST follow Native Alignment with Backend Indonesian naming.**

**RULE: 1:1 Mapping Only - NO English Translation**

If the backend API returns Indonesian field names, the Mobile App MUST use them directly with camelCase conversion.

| Backend Returns | Mobile MUST Use | Mobile MUST NOT Use |
|----------------|-----------------|-------------------|
| `nama` | `nama` | `name`, `studentName`, `fullName` |
| `nama_student` | `namastudent` | `studentName` |
| `status_pembayaran` | `statusPembayaran` | `paymentStatus` |
| `id_guardian` | `idOrangTua` | `parentId` |
| `tanggal_lahir` | `tanggalLahir` | `birthDate`, `dateOfBirth` |
| `no_telepon` | `noTelepon` | `phoneNumber`, `phone` |
| `alamat_rumah` | `alamatRumah` | `homeAddress`, `address` |

**WHY THIS MATTERS:**
- Backend is source of truth for field naming
- Eliminates transformation bugs
- Simplifies debugging (API keys = Model keys)
- Reduces maintenance overhead

**VIOLATION EXAMPLES (STRICTLY FORBIDDEN):**

```typescript
// ❌ WRONG - English translation mapping
interface StudentResponse {
  id: number;
  fullName: string;           // VIOLATION - translated from "nama"
  birthDate: string;          // VIOLATION - translated from "tanggal_lahir"
  phoneNumber: string;         // VIOLATION - translated from "no_telepon"
  homeAddress: string;         // VIOLATION - translated from "alamat_rumah"
}

// ❌ WRONG - Transformation functions
const toStudentDisplay = (apiResponse) => ({
  fullName: apiResponse.nama,     // VIOLATION - translation
  birthDate: apiResponse.tanggal_lahir, // VIOLATION - translation
});

// ❌ WRONG - Response mapping in service
const getStudents = async () => {
  const response = await apiClient.get('/students');
  return response.data.map(s => ({
    fullName: s.nama,  // VIOLATION - translation mapping
    studentId: s.id_student, // VIOLATION - translation
  }));
};
```

**CORRECT PATTERN (1:1 Native Mapping):**

```typescript
// ✅ CORRECT - Direct 1:1 mapping with camelCase
interface StudentResponse {
  id: number;
  nama: string;
  nama_student: string;
  tanggal_lahir: string;
  no_telepon: string;
  alamat_rumah: string;
  status: string;
}

// ✅ CORRECT - Service returns raw API data without transformation
const getStudents = async (): Promise<StudentResponse[]> => {
  const response = await apiClient.get<StudentResponse[]>('/api/mobile/v1/student');
  return response.data; // Direct passthrough
};

// ✅ CORRECT - Display formatting ONLY (UI presentation, not field renaming)
const useStudentList = () => {
  const [students] = useAtom(studentListAtom);

  // Display formatting - UI presentation only, NOT field renaming
  const displayStudents = useMemo(() =>
    students.map(s => ({
      ...s,
      formattedDate: formatDate(s.tanggal_lahir), // Display only
      statusLabel: s.status === 'active' ? 'Aktif' : 'Tidak Aktif', // Display only
    })), [students]);

  return { students: displayStudents };
};
```

---

### Key Differences: Display Formatting vs Field Translation

**ALLOWED (Display Formatting - UI presentation):**
- `formatDate(s.tanggal_lahir)` → "15 Januari 2026" (date formatting)
- `s.status === 'active' ? 'Aktif' : 'Tidak Aktif'` (label mapping)
- `s.nama.toUpperCase()` (text transformation)

**FORBIDDEN (Field Translation - renaming API fields):**
- `fullName: s.nama` (renaming "nama" to "fullName")
- `birthDate: s.tanggal_lahir` (renaming "tanggal_lahir" to "birthDate")
- `phone: s.no_telepon` (renaming "no_telepon" to "phone")  

### ✅ CORRECT PATTERN EXAMPLE

```typescript
// ✅ CORRECT - atomWithQuery for shared state
import { atomWithQuery } from 'jotai/query';
import { studentService } from '@core/services';

export const studentListAtom = atomWithQuery(() => ({
  queryKey: ['students', 'list'],
  queryFn: () => studentService.getList(),
  staleTime: 5 * 60 * 1000,
}));

// Feature Hook with data formatting
export const useStudentList = () => {
  const [students] = useAtom(studentListAtom);
  
  const formattedStudents = useMemo(() => 
    students.map(student => ({
      ...student,
      formattedDate: formatDate(student.createdAt),
      statusText: getStatusText(student.status),
      fullName: `${student.firstName} ${student.lastName}`
    })), [students]);
  
  return { students: formattedStudents, isLoading: !students };
};
```

```typescript
// ✅ CORRECT - Proper type safety
interface RawStudentResponse {
  id: number;
  firstName: string;
  lastName: string;
  status: string;
  createdAt: string;
}

interface StudentModel {
  id: number;
  fullName: string;
  statusText: string;
  formattedDate: string;
}

const isRawStudentResponse = (data: unknown): data is RawStudentResponse => {
  return typeof data === 'object' && data !== null && 
         'id' in data && typeof (data as any).id === 'number' &&
         'firstName' in data && typeof (data as any).firstName === 'string';
};

export const studentService = {
  getList: async (): Promise<StudentModel[]> => {
    const response = await apiClient.get<ApiResponse<RawStudentResponse[]>>('/students');
    
    if (!Array.isArray(response.data)) throw new Error('Invalid response format');
    
    return response.data.map(rawStudent => {
      if (!isRawStudentResponse(rawStudent)) throw new Error('Invalid student data');
      
      return {
        id: rawStudent.id,
        fullName: `${rawStudent.firstName} ${rawStudent.lastName}`,
        statusText: mapStatusToText(rawStudent.status),
        formattedDate: formatDate(rawStudent.createdAt)
      };
    });
  }
};
```

### ❌ INCORRECT PATTERN EXAMPLE

```typescript
// ❌ WRONG - Direct service calls + any type
export const StudentListScreen = () => {
  const [students, setStudents] = useState<any[]>([]);
  
  useEffect(() => {
    studentService.getList().then(data => setStudents(data));
  }, []);
  
  return students.map(student => (
    <Text key={student.id}>
      {student.firstName} {student.lastName} - {student.status}
    </Text>
  ));
};
```

### API FORMATTING REQUIREMENTS

**Format ALL API responses in Feature Hooks before passing to Screens:**
- ✅ Format dates using i18n-aware functions
- ✅ Map enums to user-friendly text  
- ✅ Combine fields into display-ready formats
- ✅ Validate response structure before processing

### STRICT ANY BAN (NON-NEGOTIABLE)

**The use of `any` is STRICTLY FORBIDDEN.**

```typescript
// ✅ CORRECT alternatives:
// 1. Specific model types
const handleStudents = (students: StudentModel[]) => { /* ... */ };

// 2. Unknown with type guards
const handleDynamicData = (data: unknown) => {
  if (isStudentArray(data)) { /* Process safely */ }
};
```

**VIOLATIONS**: `any` usage, direct service calls from screens, unformatted API data in UI, missing type validation.