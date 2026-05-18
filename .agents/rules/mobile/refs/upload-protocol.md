## 🚨 MANDATORY: THE 2-STEP UPLOAD PROTOCOL

**Base64 strings inside JSON bodies is STRICTLY FORBIDDEN.**

All media uploads must follow the exact 2-step protocol below. Violations will cause severe performance degradation, memory leaks, and potential app crashes on large files.

---

### STEP 1: Upload Media via Multipart/Form-Data

Upload the file to the dedicated media endpoint using multipart/form-data encoding.

**Endpoint**: `POST /api/v1/media/upload`  
**Content-Type**: `multipart/form-data`  
**Auth**: Bearer token required  

**Request Body**:
```typescript
// FormData structure
const formData = new FormData();
formData.append('file', {
  uri: fileUri,           // File URI from image picker or camera
  name: filename,         // Original filename
  type: mimeType,         // MIME type (image/jpeg, image/png, image/webp, application/pdf)
} as any);
```

**Success Response**:
```json
{
  "success": true,
  "message": "File uploaded successfully",
  "code": "UPLOAD_SUCCESS",
  "data": {
    "url": "https://storage.example.com/academyhub-media/uploads/abc123.jpg",
    "filename": "abc123.jpg"
  }
}
```

**Important**: Save the returned `url` value. This is the public URL to use in Step 2.

---

### STEP 2: Submit JSON with URL to Target API

Use the generated URL from Step 1 when creating or updating resources via their respective API endpoints.

**Pattern**: Send the URL as a string field in your JSON payload, never as Base64.

---

### COMMON USE CASE EXAMPLES

#### Example A: Payment Proof Upload

```typescript
// Step 1: Upload image
const uploadResult = await mediaService.uploadFile({
  uri: imageUri,
  name: 'payment-proof.jpg',
  type: 'image/jpeg',
});
// Returns: { url: "https://storage.example.com/academyhub-media/proofs/def456.jpg", ... }

// Step 2: Create payment with proof URL
const paymentData = {
  orderId: 123,
  amount: 150000,
  paymentProofUrl: uploadResult.url,  // Use the URL, never Base64
  bankName: 'BCA',
  accountNumber: '1234567890',
};

await paymentService.createPayment(paymentData);
```

#### Example B: Product Images

```typescript
// Step 1: Upload product image
const uploadResult = await mediaService.uploadFile({
  uri: productImageUri,
  name: 'product-main.jpg',
  type: 'image/jpeg',
});

// Step 2: Create product with image URL
const productData = {
  name: 'Nasi Goreng Spesial',
  price: 25000,
  imageUrl: uploadResult.url,  // URL from Step 1
  categoryId: 1,
  isAvailable: true,
};

await productService.createProduct(productData);
```

#### Example C: Profile Pictures

```typescript
// Step 1: Upload profile photo
const uploadResult = await mediaService.uploadFile({
  uri: profilePhotoUri,
  name: 'profile-photo.jpg',
  type: 'image/jpeg',
});

// Step 2: Update profile with photo URL
const profileUpdate = {
  name: 'Ahmad Fauzi',
  phone: '081234567890',
  photoUrl: uploadResult.url,  // URL from Step 1
};

await profileService.updateProfile(profileUpdate);
```

---

### SUPPORTED FILE TYPES AND SIZE LIMITS

| Type | MIME Type | Max Size |
|------|-----------|----------|
| PNG | `image/png` | 5MB |
| JPEG | `image/jpeg` | 5MB |
| WEBP | `image/webp` | 5MB |
| PDF | `application/pdf` | 10MB |

**Error Codes**:
- `FILE_TOO_LARGE` - File exceeds size limit
- `INVALID_FILE_TYPE` - File type not in whitelist
- `FILE_READ_ERROR` - Failed to read file content
- `UPLOAD_FAILED` - Storage upload failed

---

### WHAT NOT TO DO (STRICTLY FORBIDDEN)

```typescript
// ❌ WRONG - Base64 inside JSON body
const data = {
  name: 'Product Name',
  image: 'data:image/jpeg;base64,/9j/4AAQSkZJRgABAQ...',  // NEVER DO THIS
};

// ❌ WRONG - Sending file directly to target API
const formData = new FormData();
formData.append('file', file);  // Wrong - target APIs don't accept files directly
await productService.createProduct(formData);

// ❌ WRONG - Mixing steps (upload and create in one call)
await api.post('/products', {
  ...productData,
  file: fileBlob,  // Never send file blobs in JSON
});
```

---

### IMPLEMENTATION PATTERN

```typescript
// services/media.service.ts
export const mediaService = {
  uploadFile: async (file: {
    uri: string;
    name: string;
    type: string;
  }): Promise<{ url: string; filename: string }> => {
    const formData = new FormData();
    formData.append('file', {
      uri: file.uri,
      name: file.name,
      type: file.type,
    } as any);

    const response = await api.post('/media/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });

    if (!response.data.success) {
      throw new Error(response.data.message);
    }

    return response.data.data;
  },
};

// Feature hook with 2-step upload
export const useCreateProduct = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: async ({
      productData,
      imageFile,
    }: {
      productData: ProductFormData;
      imageFile?: { uri: string; name: string; type: string };
    }) => {
      // Step 1: Upload image if provided
      let imageUrl: string | undefined;
      if (imageFile) {
        const uploadResult = await mediaService.uploadFile(imageFile);
        imageUrl = uploadResult.url;
      }

      // Step 2: Create product with image URL
      return productService.createProduct({
        ...productData,
        imageUrl,  // URL from Step 1
      });
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: productKeys.lists() });
    },
  });
};
```

---

### WHY THIS PROTOCOL IS MANDATORY

1. **Performance**: Base64 encoding increases payload size by ~33%, causing slow uploads
2. **Memory**: Large Base64 strings cause memory pressure and potential OOM crashes
3. **Server Load**: Multipart uploads stream directly to storage, reducing server memory usage
4. **Flexibility**: URLs can be reused across multiple resources without re-uploading
5. **Caching**: CDN-friendly URLs enable better caching and faster subsequent loads

**VIOLATIONS**: Any direct file upload to target APIs, Base64 encoding in JSON bodies, or skipping the 2-step process will be rejected.
