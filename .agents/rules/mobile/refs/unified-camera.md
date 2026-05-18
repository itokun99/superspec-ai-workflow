## 🔥 DIRECTIVE: UNIFIED CAMERA COMPONENT USAGE (MANDATORY)

This directive establishes strict guidelines for camera usage across the AcademyHub mobile application using the enhanced `CommonCamera` component and `openCamera` helper function.

---

## Overview

The Unified Camera System provides a single, consistent interface for all camera operations including photo capture, barcode scanning, and combined functionality. It consists of:

- **CommonCamera Component**: `@features/_global/components/CommonCamera` - The core camera UI component
- **openCamera Helper**: `@core/utils/helper.ts` - Promise-based navigation helper
- **GlobalCameraScreen**: `@features/_global/screens/global-camera-screen.tsx` - Full-screen camera wrapper

---

## Supported Barcode Types

**MUST**: Use only supported barcode types from the `BarcodeType` union
**MUST NOT**: Pass unsupported barcode types to the component

```typescript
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

---

## Camera Modes

**MUST**: Select appropriate mode based on use case
**MUST NOT**: Use `both` mode when only one functionality is needed

| Mode | Description | Use Case |
|------|-------------|----------|
| `photo` | Photo capture only | Profile pictures, document uploads |
| `barcode` | Barcode scanning only | Product scanning, QR code reading |
| `both` | Combined functionality | Flexible input requiring either photo or barcode |

---

## CommonCamera Props Interface

**MUST**: Follow the exact TypeScript interface for all props
**MUST NOT**: Omit required type definitions

```typescript
export interface CommonCameraProps {
  /** Callback when barcode codes are scanned */
  onCodesScanned?: (code?: string) => void;
  
  /** Callback when photo is captured or selected */
  onValueChange?: (photo: PhotoFile | null) => void;
  
  /** Camera type: 'front' or 'back' */
  cameraType?: 'front' | 'back';
  
  /** Photo quality balance: 'quality', 'speed', or 'balanced' */
  photoQualityBalance?: 'quality' | 'speed' | 'balanced';
  
  /** Photo resolution - defaults to window dimensions */
  photoResolution?: { width: number; height: number };
  
  /** Camera mode: 'photo', 'barcode', or 'both' */
  mode?: CameraMode;
  
  /** Barcode types to scan - defaults to ['qr'] */
  codeTypes?: BarcodeType[];
  
  /** Debounce interval for barcode scanning in ms - defaults to 2000ms */
  barcodeDebounceMs?: number;
  
  /** External torch state (controlled mode) */
  torchEnabled?: boolean;
  
  /** Callback when torch is toggled */
  onTorchToggle?: (enabled: boolean) => void;
  
  /** Show scanner frame overlay - defaults to true */
  showScannerFrame?: boolean;
}
```

---

## Usage Pattern 1: Direct Component Usage

**Use when**: Camera needs to be embedded within another screen or requires custom layout

### ✅ CORRECT - Barcode Only Mode

```typescript
import { CommonCamera, type BarcodeType } from '@features/_global/components/CommonCamera';
import { useCallback } from 'react';

const CODE_TYPES: BarcodeType[] = [
  'ean-13', 'ean-8', 'code-128', 'code-39', 
  'upc-a', 'upc-e', 'qr'
];

export const ProductScannerScreen = () => {
  const handleCodesScanned = useCallback((code?: string) => {
    if (code) {
      console.log(`Scanned: ${code}`);
      // Process scanned code
    }
  }, []);

  return (
    <CommonCamera
      mode="barcode"
      codeTypes={CODE_TYPES}
      onCodesScanned={handleCodesScanned}
      showScannerFrame={true}
    />
  );
};
```

### ✅ CORRECT - Photo Only Mode

```typescript
import { CommonCamera } from '@features/_global/components/CommonCamera';
import type { PhotoFile } from 'react-native-vision-camera';

export const DocumentUploadScreen = () => {
  const handlePhotoCaptured = (photo: PhotoFile | null) => {
    if (photo) {
      console.log(`Photo saved: ${photo.path}`);
      // Upload photo
    }
  };

  return (
    <CommonCamera
      mode="photo"
      cameraType="back"
      photoQualityBalance="quality"
      onValueChange={handlePhotoCaptured}
    />
  );
};
```

### ✅ CORRECT - Both Modes

```typescript
import { CommonCamera } from '@features/_global/components/CommonCamera';
import type { PhotoFile } from 'react-native-vision-camera';

export const FlexibleInputScreen = () => {
  const handleBarcode = (code?: string) => {
    if (code) {
      console.log('Barcode:', code);
    }
  };

  const handlePhoto = (photo: PhotoFile | null) => {
    if (photo) {
      console.log('Photo:', photo.path);
    }
  };

  return (
    <CommonCamera
      mode="both"
      codeTypes={['qr', 'ean-13']}
      onCodesScanned={handleBarcode}
      onValueChange={handlePhoto}
      showScannerFrame={true}
    />
  );
};
```

---

## Usage Pattern 2: openCamera Helper (RECOMMENDED)

**Use when**: Simple full-screen camera flow without custom UI requirements

**MUST**: Wrap openCamera calls in try/catch blocks for error handling
**MUST**: Handle both resolve (success) and reject (cancel/error) cases
**MUST NOT**: Call openCamera without proper error boundaries

### ✅ CORRECT - Barcode Scanning with Helper

```typescript
import { openCamera } from '@core/utils/helper';
import { useAppNavigation } from '@features/_global';
import { useCallback } from 'react';
import { showMessage } from 'react-native-flash-message';

export const InventoryScreen = () => {
  const navigation = useAppNavigation();

  const handleScanBarcode = useCallback(async () => {
    try {
      const scannedCode = await openCamera(
        navigation,
        'back',           // camera type
        'barcode',        // mode
        ['ean-13', 'ean-8', 'code-128'], // barcode types
        2000              // debounce ms
      );
      
      console.log('Scanned:', scannedCode);
      // Process the scanned code (returns string for barcode mode)
      
    } catch (error) {
      // User cancelled or error occurred
      console.log('Camera cancelled or error:', error);
    }
  }, [navigation]);

  return (
    <Button onPress={handleScanBarcode}>
      Scan Barcode
    </Button>
  );
};
```

### ✅ CORRECT - Photo Capture with Helper

```typescript
import { openCamera } from '@core/utils/helper';
import { useAppNavigation } from '@features/_global';
import { useCallback, useState } from 'react';
import type { PhotoFile } from 'react-native-vision-camera';

export const ProfileScreen = () => {
  const navigation = useAppNavigation();
  const [photoUri, setPhotoUri] = useState<string | null>(null);

  const handleTakePhoto = useCallback(async () => {
    try {
      const photo = await openCamera(
        navigation,
        'front',          // camera type
        'photo',          // mode
        ['qr'],           // barcode types (ignored in photo mode)
        2000,             // debounce ms
        true,             // enable auto focus
        false,            // torch enabled
        undefined,        // on torch toggle
        false             // show scanner frame
      );
      
      // photo is PhotoFile for photo mode
      if (typeof photo !== 'string') {
        setPhotoUri(photo.path);
      }
      
    } catch (error) {
      console.log('Camera cancelled or error:', error);
    }
  }, [navigation]);

  return (
    <Button onPress={handleTakePhoto}>
      Take Photo
    </Button>
  );
};
```

### ✅ CORRECT - Both Modes with Type Guards

```typescript
import { openCamera } from '@core/utils/helper';
import type { PhotoFile } from 'react-native-vision-camera';

const handleOpenCamera = async () => {
  try {
    const result = await openCamera(
      navigation,
      'back',
      'both',
      ['qr', 'code-128'],
      2000
    );
    
    // Result can be PhotoFile or string depending on user action
    if (typeof result === 'string') {
      console.log('Barcode scanned:', result);
      // Handle barcode
    } else {
      console.log('Photo captured:', result.path);
      // Handle photo
    }
  } catch (error) {
    console.log('Camera cancelled');
  }
};
```

---

## Error Handling Requirements

**MUST**: Implement proper error handling for all camera operations
**MUST**: Display user-friendly error messages via showMessage
**MUST NOT**: Swallow errors silently

### Permission Denied Handling

The CommonCamera component automatically handles permission requests and displays UI when denied:

```typescript
// Component renders permission denied UI automatically
// Includes retry button and translated messages
```

### Camera Not Available Handling

The CommonCamera component renders fallback UI when no camera device is available:

```typescript
// Component renders "camera not available" UI automatically
// Includes appropriate icon and translated messages
```

### Processing Error Handling

Barcode processing errors are automatically caught and displayed:

```typescript
// Errors during onCodesScanned callback are caught
// showMessage displays error with type='danger'
// Processing state is reset after 500ms delay
```

### Custom Error Handling

```typescript
const handleCodesScanned = useCallback(async (code?: string) => {
  if (!code) return;
  
  try {
    // Custom validation
    const isValid = await validateBarcode(code);
    if (!isValid) {
      showMessage({
        type: 'warning',
        message: t('camera.invalidBarcode'),
        description: t('camera.tryAgain')
      });
      return;
    }
    
    // Process valid code
    onBarcodeScanned(code);
  } catch (error) {
    showMessage({
      type: 'danger',
      message: t('camera.processingError'),
      description: error instanceof Error ? error.message : t('common.unknownError')
    });
  }
}, [onBarcodeScanned, t]);
```

---

## Barcode Scanning Configuration

### Debounce Configuration

**MUST**: Configure appropriate debounce for your use case
**MUST NOT**: Set debounce too low causing duplicate scans

```typescript
// Standard product scanning - 2 seconds (like POS scanners)
<CommonCamera
  mode="barcode"
  barcodeDebounceMs={2000}
  onCodesScanned={handleCodesScanned}
/>

// Fast scanning for inventory - 1 second
<CommonCamera
  mode="barcode"
  barcodeDebounceMs={1000}
  onCodesScanned={handleCodesScanned}
/>

// Slow scanning for careful validation - 3 seconds
<CommonCamera
  mode="barcode"
  barcodeDebounceMs={3000}
  onCodesScanned={handleCodesScanned}
/>
```

### Supported Barcode Type Selection

**MUST**: Select only the barcode types your feature needs
**MUST NOT**: Scan all types when only specific types are valid

```typescript
// For product barcodes (retail)
const PRODUCT_CODE_TYPES: BarcodeType[] = [
  'ean-13', 'ean-8', 'code-128', 'code-39', 'upc-a', 'upc-e'
];

// For QR codes only
const QR_ONLY_TYPES: BarcodeType[] = ['qr'];

// For shipping/logistics
const SHIPPING_CODE_TYPES: BarcodeType[] = [
  'code-128', 'pdf-417', 'qr'
];
```

---

## Torch Control Patterns

### Internal Torch Control (Default)

```typescript
// Component manages torch state internally
<CommonCamera
  mode="barcode"
  showScannerFrame={true}
/>
// Torch FAB shown automatically in barcode/both modes
```

### External Torch Control

```typescript
const [torchEnabled, setTorchEnabled] = useState(false);

<CommonCamera
  mode="barcode"
  torchEnabled={torchEnabled}
  onTorchToggle={setTorchEnabled}
  showScannerFrame={true}
/>
```

---

## Screen Integration Requirements

### MUST: Use SafeAreaView for Full-Screen Camera

```typescript
import { SafeAreaView } from 'react-native-safe-area-context';
import { appStyles } from '@core/styles';

export const ScannerScreen = () => {
  return (
    <SafeAreaView style={appStyles.flexFill}>
      <CommonCamera mode="barcode" />
    </SafeAreaView>
  );
};
```

### MUST: Memoize Callbacks to Prevent Re-renders

```typescript
const handleCodesScanned = useCallback((code?: string) => {
  if (code) {
    processCode(code);
  }
}, [processCode]);

<CommonCamera
  mode="barcode"
  onCodesScanned={handleCodesScanned}
/>
```

### MUST: Implement Proper Navigation Flow

```typescript
// For screens using CommonCamera directly
export const ScannerScreen = () => {
  const { goBack } = useAppNavigation();
  
  const handleCodesScanned = useCallback((code?: string) => {
    if (code) {
      processCode(code);
      goBack(); // Navigate back after scan
    }
  }, [goBack]);

  return (
    <CommonCamera
      mode="barcode"
      onCodesScanned={handleCodesScanned}
    />
  );
};
```

---

## Real-World Implementation Examples

### Product Barcode Scanner Screen

```typescript
import React, { useCallback } from 'react';
import { StyleSheet, View } from 'react-native';
import { Text } from 'react-native-paper';
import { useTranslation } from 'react-i18next';
import { SafeAreaView } from 'react-native-safe-area-context';

import { appStyles, colors, spacing } from '@core/styles';
import { AppHeader, useAppNavigation } from '@features/_global';
import { CommonCamera, type BarcodeType } from '@features/_global/components/CommonCamera';

const CODE_TYPES: BarcodeType[] = [
  'ean-13', 'ean-8', 'code-128', 'code-39', 'upc-a', 'upc-e', 'qr'
];

export const ProductBarcodeScannerScreen: React.FC = () => {
  const { t } = useTranslation();
  const { goBack, routeParams } = useAppNavigation();
  const { onBarcodeScanned } = routeParams || {};

  const handleCodesScanned = useCallback(
    (code?: string) => {
      if (code) {
        console.log(`Scanned barcode: ${code}`);
        onBarcodeScanned?.(code);
        goBack();
      }
    },
    [onBarcodeScanned, goBack]
  );

  return (
    <SafeAreaView style={[appStyles.flexFill, styles.container]}>
      <AppHeader 
        backButton 
        bgWhite={false}
        title={t('partnercanteen.scanBarcode', 'Pindai Barcode')}
      />
      
      <View style={styles.cameraContainer}>
        <CommonCamera
          mode="barcode"
          codeTypes={CODE_TYPES}
          onCodesScanned={handleCodesScanned}
          showScannerFrame={true}
        />
        
        <View style={styles.instructionContainer}>
          <Text variant="bodyLarge" style={styles.instructionText}>
            {t('partnercanteen.scanBarcodeInstruction', 'Arahkan kamera ke barcode produk')}
          </Text>
        </View>
      </View>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    backgroundColor: colors.background,
  },
  cameraContainer: {
    flex: 1,
    position: 'relative',
  },
  instructionContainer: {
    position: 'absolute',
    bottom: spacing.xxl * 2,
    paddingHorizontal: spacing.lg,
    alignItems: 'center',
    width: '100%',
  },
  instructionText: {
    color: colors.surface,
    textAlign: 'center',
    textShadowColor: 'rgba(0, 0, 0, 0.75)',
    textShadowOffset: { width: -1, height: 1 },
    textShadowRadius: 10,
  },
});
```

### POS QR Scanner Screen with Error Handling

```typescript
import React, { useCallback } from 'react';
import { StyleSheet, View } from 'react-native';
import { Text } from 'react-native-paper';
import { useTranslation } from 'react-i18next';
import { showMessage } from 'react-native-flash-message';

import { colors, spacing } from '@core/styles';
import { BaseLayout, useAppNavigation } from '@features/_global';
import { CommonCamera } from '@features/_global/components/CommonCamera';
import { RouteNames } from '@core/models/navigation.model';
import { usePosCheckout } from '@features/canteen-partner/hooks';
import { parseQrCode } from '@core/utils/qr-parser';
import type { QrParseResult } from '@core/utils/qr-parser';
import { validateQrToken } from '@core/services/canteen-pos.service';

export const PosQrScannerScreen: React.FC = () => {
  const { t } = useTranslation();
  const navigation = useAppNavigation();
  const { setScannedStudent } = usePosCheckout();

  const handleQrScanned = useCallback(async (rawValue?: string) => {
    if (!rawValue) return;

    console.log(`[POS QR Scanner] Scanned: ${rawValue}`);

    try {
      // Parse the QR code
      const parseResult: QrParseResult = parseQrCode(rawValue);
      console.log(`[POS QR Scanner] Type: ${parseResult.qrType}`);

      if (!parseResult.isValid) {
        showMessage({
          type: 'warning',
          message: t('pos.invalidQrFormat', 'Format QR tidak dikenali'),
          description: parseResult.error,
        });
        return;
      }

      // Validate and process
      await validateQrToken(parseResult.rawValue);
      
      // Navigate to next screen on success
      navigation.navigate(RouteNames.posPinInput);
      
    } catch (error) {
      console.error('[POS QR Scanner] Error:', error);
      showMessage({
        type: 'danger',
        message: t('pos.scanError', 'Gagal memproses QR'),
        description: error instanceof Error 
          ? error.message 
          : t('pos.unknownError', 'Terjadi kesalahan'),
      });
    }
  }, [t, navigation, setScannedStudent]);

  return (
    <BaseLayout title={t('pos.qrScanner', 'Scan QR Code')}>
      <View style={styles.container}>
        <CommonCamera
          mode="barcode"
          codeTypes={['qr']}
          cameraType="back"
          onCodesScanned={handleQrScanned}
        />
        
        <View style={styles.actions}>
          <Text variant="bodySmall" style={styles.hintText}>
            {t('pos.scanHint', 'Pastikan QR Code terlihat jelas dan tidak buram')}
          </Text>
        </View>
      </View>
    </BaseLayout>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  actions: {
    paddingHorizontal: spacing.md,
    paddingVertical: spacing.md,
    paddingBottom: spacing.lg,
    backgroundColor: colors.background,
  },
  hintText: {
    textAlign: 'center',
    color: colors.onSurfaceVariant,
  },
});
```

---

## Prohibited Anti-Patterns

### ❌ WRONG - Inline Functions in Callbacks

```typescript
// ❌ BAD - Creates new function every render
<CommonCamera
  mode="barcode"
  onCodesScanned={(code) => {
    console.log(code);
    processCode(code);
  }}
/>
```

### ❌ WRONG - Not Handling Cancel

```typescript
// ❌ BAD - Swallows cancellation
const handleScan = async () => {
  const result = await openCamera(navigation, 'back', 'barcode');
  // Never checks if user cancelled
  setBarcode(result);
};
```

### ❌ WRONG - Direct Service Calls in Camera Callbacks

```typescript
// ❌ BAD - Business logic in screen
const handleCodesScanned = async (code?: string) => {
  if (code) {
    // ❌ Direct API call
    const response = await api.post('/validate', { code });
    // ❌ Complex logic in callback
    if (response.data.valid) {
      // ...
    }
  }
};
```

### ❌ WRONG - Wrong Barcode Types

```typescript
// ❌ BAD - Mixing incompatible types
const types = ['qr', 'upc-a', 'invalid-type']; // 'invalid-type' is not in BarcodeType

<CommonCamera
  mode="barcode"
  codeTypes={types}
/>
```

### ❌ WRONG - Not Using Type Guards

```typescript
// ❌ BAD - Assuming return type
const result = await openCamera(navigation, 'back', 'both');
console.log(result.path); // ❌ Could be string (barcode) or PhotoFile
```

---

## Navigation Integration

**MUST**: Camera screens registered in navigation
**MUST NOT**: Navigate to camera without proper route params

```typescript
// Navigation registration
export const RouteNames = {
  // ... other routes
  globalCamera: 'globalCamera',
  productBarcodeScanner: 'productBarcodeScanner',
  posQrScanner: 'posQrScanner',
};

// Navigation stack
<Stack.Screen 
  name={RouteNames.globalCamera} 
  component={GlobalCameraScreen} 
/>
<Stack.Screen 
  name={RouteNames.productBarcodeScanner} 
  component={ProductBarcodeScannerScreen} 
/>
```

---

## Testing Guidelines

### Mocking CommonCamera

```typescript
import { CommonCamera } from '@features/_global/components/CommonCamera';

jest.mock('@features/_global/components/CommonCamera', () => ({
  CommonCamera: jest.fn(({ onCodesScanned }) => {
    // Simulate barcode scan
    setTimeout(() => onCodesScanned?.('TEST123'), 100);
    return null;
  }),
}));
```

### Testing Error Scenarios

```typescript
it('should handle camera permission denied', async () => {
  jest.spyOn(Camera, 'requestPermission').mockResolvedValue(false);
  
  const { getByText } = render(<ScannerScreen />);
  
  await waitFor(() => {
    expect(getByText('Izin kamera diperlukan')).toBeTruthy();
  });
});
```

---

## Summary Checklist

Before implementing camera functionality, verify:

- [ ] Correct mode selected (`photo`, `barcode`, or `both`)
- [ ] Barcode types restricted to actual needs
- [ ] Callbacks memoized with `useCallback`
- [ ] Error handling implemented (try/catch for openCamera)
- [ ] Cancel handling implemented
- [ ] Type guards used when result type varies (`PhotoFile | string`)
- [ ] SafeAreaView used for full-screen camera
- [ ] Design tokens used for any custom styling
- [ ] i18n used for all UI text
- [ ] Navigation params passed correctly
- [ ] Processing overlay appears during barcode handling

---

## File Locations

| Component | Path |
|-----------|------|
| CommonCamera | `@features/_global/components/CommonCamera` |
| openCamera helper | `@core/utils/helper.ts` |
| GlobalCameraScreen | `@features/_global/screens/global-camera-screen.tsx` |
| Barcode Types | `@features/_global/components/CommonCamera` (BarcodeType) |
| PhotoFile type | `react-native-vision-camera` |
| ProductBarcodeScannerScreen | `@features/canteen-partner/screens/product-barcode-scanner-screen.tsx` |
| PosQrScannerScreen | `@features/canteen-partner/screens/pos/pos-qr-scanner-screen.tsx` |

---

**RULE OF THUMB**: When in doubt, use `openCamera` helper for simple flows, `CommonCamera` directly only when custom layout is required. Always implement proper error handling and never assume user actions.
