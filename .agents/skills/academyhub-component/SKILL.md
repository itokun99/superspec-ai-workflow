---
name: academyhub-component
description: Create reusable UI components for the AcademyHub mobile app.
---

# academyhub-component

Create reusable UI components for the AcademyHub mobile app.

## When to Use
- User requests "Create [type] component for [Entity]"
- User asks for specific UI element implementation
- Need to create consistent, reusable components

## What It Creates
- List items with React.memo
- Forms with React Hook Form + Zod
- Cards with React Native Paper
- Bottom sheets with Gorhom
- Other reusable UI components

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

## Camera Components

### When to Use Camera Components
- User needs to capture photos for profiles, documents, or evidence
- Feature requires barcode/QR code scanning for identification or lookup
- Point-of-sale or inventory scanning workflows
- Multi-purpose camera that supports both photo and barcode scanning

### What Camera Components Create
- `CommonCamera` - Unified camera component with photo capture and barcode scanning
- `InputCamera` - Form input wrapper for camera photo capture
- Scanner overlays with frame guides and corner markers
- Processing overlays with loading indicators
- Permission denied handling with retry UI

### CommonCamera Props Interface

```typescript
export interface CommonCameraProps {
  /** Callback when barcode codes are scanned */
  onCodesScanned?: (code?: string) => void;
  /** Callback when photo is captured or selected */
  onValueChange?: (photo: PhotoFile | null) => void;
  /** Camera type: 'front' or 'back' @default 'back' */
  cameraType?: 'front' | 'back';
  /** Photo quality balance: 'quality', 'speed', or 'balanced' @default 'speed' */
  photoQualityBalance?: 'quality' | 'speed' | 'balanced';
  /** Photo resolution @default window dimensions */
  photoResolution?: { width: number; height: number };
  /** Camera mode: 'photo', 'barcode', or 'both' @default 'both' */
  mode?: CameraMode;
  /** Barcode types to scan @default ['qr'] */
  codeTypes?: BarcodeType[];
  /** Debounce interval for barcode scanning in ms @default 2000 */
  barcodeDebounceMs?: number;
  /** External torch state (controlled mode) */
  torchEnabled?: boolean;
  /** Callback when torch is toggled */
  onTorchToggle?: (enabled: boolean) => void;
  /** Show scanner frame overlay @default true */
  showScannerFrame?: boolean;
}

export type CameraMode = 'photo' | 'barcode' | 'both';

export type BarcodeType =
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

### Camera Mode Usage Patterns

**Photo Only Mode** - For profile pictures, document uploads:
```typescript
<CommonCamera
  mode="photo"
  cameraType="back"
  photoQualityBalance="quality"
  onValueChange={(photo) => setProfilePhoto(photo)}
/>
```

**Barcode Only Mode** - For POS scanning, inventory lookup:
```typescript
<CommonCamera
  mode="barcode"
  codeTypes={['qr', 'ean-13', 'code-128']}
  barcodeDebounceMs={2000}
  onCodesScanned={(code) => handleBarcodeScan(code)}
/>
```

**Both Mode** - For flexible workflows (scan or capture):
```typescript
<CommonCamera
  mode="both"
  codeTypes={['qr']}
  onCodesScanned={(code) => handleBarcodeScan(code)}
  onValueChange={(photo) => setEvidencePhoto(photo)}
/>
```

### Camera Component Guidelines

**Import Requirements**:
```typescript
import { CommonCamera, CameraMode, BarcodeType } from '@features/_global/components/CommonCamera';
import { PhotoFile } from 'react-native-vision-camera';
```

**Design Token Requirements**:
- Use `@core/styles` tokens: `colors`, `spacing`, `mainColors`
- Scanner frame uses `colors.primary` for corner markers
- Background uses `mainColors.black` for camera view
- Text instructions use `colors.surface` with text shadow for visibility
- Processing overlay uses `rgba(0, 0, 0, 0.7)` with `colors.primary` indicator

**i18n Requirements**:
All user-facing text must use i18n keys:
- `common.barcodeScanned` - Success message for scanned code
- `common.barcodeError` - Error processing barcode
- `common.cantTakePhoto` - Photo capture error
- `common.cameraPermissionRequired` - Permission denied message
- `common.cameraNotAvailable` - Camera hardware not available
- `common.scanBarcodeInstruction` - Barcode-only mode instruction
- `common.scanQrOrTakePhoto` - Both mode instruction
- `common.processing` - Processing overlay text

**Barcode Scanning Best Practices**:
- Default debounce is 2000ms (2 seconds) to prevent duplicate scans
- POS-style scanning: keep debounce at 2000ms for single-scan workflows
- Rapid scanning: reduce debounce to 500ms for inventory batch scanning
- Always validate scanned codes before processing
- Show success feedback via `showMessage` from `react-native-flash-message`

**Photo Capture Best Practices**:
- Use `photoQualityBalance: 'speed'` for quick captures
- Use `photoQualityBalance: 'quality'` for profile photos
- Enable auto-distortion correction and red-eye reduction
- Preview captured photo before submission with retake/submit buttons
- Use `NitroImage` for photo preview with `file://` path prefix

**Torch Control Patterns**:
- Uncontrolled mode: Component manages torch state internally
- Controlled mode: Parent manages torch via `torchEnabled` and `onTorchToggle`
- Use controlled mode when torch state needs to persist across screens

**Scanner Frame Styling**:
```typescript
// Corner markers use 4px border width with colors.primary
// Frame size: 250x250dp centered on screen
// Instructions positioned below frame with text shadow for visibility
corner: {
  position: 'absolute',
  width: 50,
  height: 50,
  borderColor: colors.primary,
  borderWidth: 4,
},
instructionText: {
  color: colors.surface,
  textAlign: 'center',
  textShadowColor: 'rgba(0, 0, 0, 0.75)',
  textShadowOffset: { width: -1, height: 1 },
  textShadowRadius: 10,
}
```

**Error Handling**:
- Wrap callbacks in try-catch blocks
- Show user-friendly error messages via `showMessage`
- Handle permission denied with retry button
- Handle camera not available with informative message
- Reset processing state with 500ms delay to prevent rapid re-scans