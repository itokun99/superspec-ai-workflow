---
name: academyhub-screen
description: Create list, detail, and camera screens for entities in the AcademyHub mobile app.
---

# academyhub-screen

Create list, detail, and camera screens for entities in the AcademyHub mobile app.

## When to Use
- User requests "Create [list/detail/camera] screen for [Entity]"
- User asks for specific screen implementation
- Need to create screens with proper navigation and states
- Need to implement camera/photo/barcode scanning functionality

## What It Creates
- List screen with search, FlashList, pull-to-refresh
- Detail screen with view/edit/delete functionality
- Camera screen for photo capture and barcode/QR scanning
- Proper loading/error/empty states
- Navigation integration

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

---

## Camera Screen Implementation

### When to Create a Camera Screen

Create a dedicated camera screen when you need:
- Full-screen photo capture with review
- Barcode/QR code scanning in isolation
- Camera functionality as a separate navigation flow
- Consistent camera behavior across multiple features

### GlobalCameraScreen Pattern

The `GlobalCameraScreen` provides a reusable camera screen implementation that wraps `CommonCamera` with navigation integration.

#### GlobalCameraParams Interface

Navigation parameters for camera screens:

```typescript
export interface GlobalCameraParams {
  // Camera configuration (extends CommonCameraProps)
  mode?: 'photo' | 'barcode' | 'both';
  codeTypes?: BarcodeType[];
  barcodeDebounceMs?: number;
  enableAutoFocus?: boolean;
  torchEnabled?: boolean;
  onTorchToggle?: (enabled: boolean) => void;
  showScannerFrame?: boolean;
  
  // Navigation callbacks
  onValueChange?: (photo: PhotoFile | null) => void;
  onCodesScanned?: (code?: string) => void;
  onCancel?: () => void;
  cameraType?: 'front' | 'back';
}
```

#### Camera Screen Structure

Camera screens follow this layout pattern:

```typescript
import { appStyles } from "@core/styles";
import { AppHeader, CommonCamera, useAppNavigation } from "@features/_global";
import { SafeAreaView } from "react-native-safe-area-context";
import type { PhotoFile } from "react-native-vision-camera";

export const YourCameraScreen = () => {
  const { goBack, routeParams } = useAppNavigation();
  const params = routeParams as YourCameraParams | undefined;
  const [photo, setPhoto] = useState<PhotoFile | null>(null);

  const handleValueChange = (v: PhotoFile | null) => {
    setPhoto(v);
    params?.onValueChange?.(v);
    goBack();
  };

  const handleCodeScanned = (code?: string) => {
    goBack();
    params?.onCodesScanned?.(code);
  };

  useEffect(() => {
    return () => {
      if (!photo?.path) {
        params?.onCancel?.();
      }
    };
  }, [params?.onCancel, photo?.path]);

  return (
    <SafeAreaView style={appStyles.flexFill}>
      <AppHeader backButton bgWhite />
      <CommonCamera
        cameraType={params?.cameraType || "back"}
        onValueChange={handleValueChange}
        onCodesScanned={handleCodeScanned}
        mode={params?.mode}
        codeTypes={params?.codeTypes}
        barcodeDebounceMs={params?.barcodeDebounceMs}
        enableAutoFocus={params?.enableAutoFocus}
        torchEnabled={params?.torchEnabled}
        onTorchToggle={params?.onTorchToggle}
        showScannerFrame={params?.showScannerFrame}
      />
    </SafeAreaView>
  );
};
```

### CommonCamera Props

The `CommonCamera` component accepts these properties:

| Prop | Type | Default | Description |
|------|------|---------|-------------|
| `cameraType` | `'front' \| 'back'` | `'back'` | Which camera to use |
| `mode` | `'photo' \| 'barcode' \| 'both'` | `'both'` | Camera operating mode |
| `codeTypes` | `BarcodeType[]` | `['qr']` | Barcode formats to scan |
| `barcodeDebounceMs` | `number` | `2000` | Debounce interval for scanning |
| `photoQualityBalance` | `'quality' \| 'speed' \| 'balanced'` | `'speed'` | Photo quality vs speed preference |
| `torchEnabled` | `boolean` | - | External torch control state |
| `onTorchToggle` | `(enabled: boolean) => void` | - | Torch toggle callback |
| `showScannerFrame` | `boolean` | `true` | Show scanner frame overlay |
| `onCodesScanned` | `(code?: string) => void` | - | Barcode scan callback |
| `onValueChange` | `(photo: PhotoFile \| null) => void` | - | Photo capture callback |

#### Barcode Types

Supported barcode formats:

```typescript
type BarcodeType = 
  | 'qr'
  | 'ean-13'
  | 'ean-8'
  | 'code-128'
  | 'code-39'
  | 'upc-a'
  | 'upc-e'
  | 'aztec'
  | 'data-matrix'
  | 'pdf-417'
  | 'itf';
```

### Navigation Integration

Navigate to the camera screen with parameters:

```typescript
import { useNavigation } from '@react-navigation/native';

const navigation = useNavigation();

// Navigate to camera for photo capture
navigation.navigate('globalCamera', {
  mode: 'photo',
  cameraType: 'back',
  onValueChange: (photo) => {
    if (photo) {
      // Handle captured photo
      console.log('Photo saved at:', photo.path);
    }
  },
  onCancel: () => {
    console.log('User cancelled');
  },
});

// Navigate to camera for barcode scanning
navigation.navigate('globalCamera', {
  mode: 'barcode',
  codeTypes: ['qr', 'ean-13'],
  barcodeDebounceMs: 1500,
  onCodesScanned: (code) => {
    if (code) {
      // Handle scanned barcode
      console.log('Scanned code:', code);
    }
  },
});

// Navigate to camera with both photo and barcode
navigation.navigate('globalCamera', {
  mode: 'both',
  codeTypes: ['qr'],
  showScannerFrame: true,
  onValueChange: (photo) => {
    // Handle photo
  },
  onCodesScanned: (code) => {
    // Handle barcode
  },
});
```

### Screen Layout Guidelines

Camera screens MUST use this structure:

1. **SafeAreaView** as the root container with `appStyles.flexFill`
2. **AppHeader** with `backButton` and `bgWhite` props for consistent navigation
3. **CommonCamera** as the main content filling remaining space

```typescript
<SafeAreaView style={appStyles.flexFill}>
  <AppHeader backButton bgWhite />
  <CommonCamera {...cameraProps} />
</SafeAreaView>
```

### Accessibility Requirements

- Camera screens must handle permission states gracefully
- Provide clear visual feedback during barcode scanning
- Show processing states when scanning (2-second debounce)
- Display instruction text for users
- Support torch control for low-light environments

### Design System Compliance

- Use `colors.surface` for permission denied background
- Use `colors.primary` for scanner frame corners
- Use i18n keys for all user-facing text:
  - `common.barcodeScanned` - Success message
  - `common.scanBarcodeInstruction` - Scanning instructions
  - `common.cameraPermissionRequired` - Permission request
  - `common.processing` - Processing state

### Error Handling Patterns

Handle camera errors consistently:

```typescript
import { showMessage } from 'react-native-flash-message';

// Permission denied
if (hasPermission === false) {
  showMessage({
    type: 'danger',
    message: t('common.cameraPermissionRequired'),
  });
}

// Scanning error
try {
  // Process scanned code
} catch (err) {
  showMessage({
    type: 'danger',
    message: t('common.barcodeError'),
    description: err instanceof Error ? err.message : t('common.unknownError'),
  });
}
```

### File Naming Conventions

- Screen files: `[feature]-camera-screen.tsx` for feature-specific cameras
- Global screen: `global-camera-screen.tsx`
- Param interfaces: `[Feature]CameraParams` or `GlobalCameraParams`