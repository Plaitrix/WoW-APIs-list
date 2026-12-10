# PhotoSharingUI (`C_PhotoSharing`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PhotoSharing.BeginAuthorizationFlow()` |  | ✅ | ✅ |  |
| `C_PhotoSharing.ClearAuthorization()` |  | ✅ | ✅ |  |
| `C_PhotoSharing.CompleteAuthorizationFlow(callbackURL)` |  | ✅ | ✅ |  |
| `C_PhotoSharing.GetCropRatio()` | cropRatio | ✅ | ✅ |  |
| `C_PhotoSharing.GetPhotoSharingAuthURL()` | authUrl | ✅ | ✅ |  |
| `C_PhotoSharing.GetStatus()` | status | ✅ | ✅ |  |
| `C_PhotoSharing.IsAuthorized()` | authorized | ✅ | ✅ |  |
| `C_PhotoSharing.IsEnabled()` | enabled | ✅ | ✅ |  |
| `C_PhotoSharing.SetScreenshotPreviewTexture(textureObject)` |  | ✅ | ✅ |  |
| `C_PhotoSharing.TakePhoto()` |  | ✅ | ✅ |  |
| `C_PhotoSharing.UploadPhotoToService(optionalTitle, optionalDescription)` |  | ✅ | ✅ |  |

### Signatures

#### C_PhotoSharing.BeginAuthorizationFlow
```lua
C_PhotoSharing.BeginAuthorizationFlow()
```

#### C_PhotoSharing.ClearAuthorization
```lua
C_PhotoSharing.ClearAuthorization()
```

#### C_PhotoSharing.CompleteAuthorizationFlow
```lua
C_PhotoSharing.CompleteAuthorizationFlow(callbackURL: cstring)
```
Flags: secret args only when untainted

#### C_PhotoSharing.GetCropRatio
```lua
C_PhotoSharing.GetCropRatio() -> cropRatio: number
```

#### C_PhotoSharing.GetPhotoSharingAuthURL
```lua
C_PhotoSharing.GetPhotoSharingAuthURL() -> authUrl: cstring
```

#### C_PhotoSharing.GetStatus
```lua
C_PhotoSharing.GetStatus() -> status: PhotoSharingStatus
```

#### C_PhotoSharing.IsAuthorized
```lua
C_PhotoSharing.IsAuthorized() -> authorized: bool
```

#### C_PhotoSharing.IsEnabled
```lua
C_PhotoSharing.IsEnabled() -> enabled: bool
```

#### C_PhotoSharing.SetScreenshotPreviewTexture
```lua
C_PhotoSharing.SetScreenshotPreviewTexture(textureObject: SimpleTexture)
```
Flags: secret args only when untainted

#### C_PhotoSharing.TakePhoto
```lua
C_PhotoSharing.TakePhoto()
```

#### C_PhotoSharing.UploadPhotoToService
```lua
C_PhotoSharing.UploadPhotoToService(optionalTitle: cstring, optionalDescription: cstring)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PHOTO_SHARING_AUTHORIZATION_NEEDED` |  | ✅ | ✅ |  |
| `PHOTO_SHARING_AUTHORIZATION_UPDATED` | showNotification | ✅ | ✅ |  |
| `PHOTO_SHARING_PHOTO_UPLOAD_STATUS` | uploadStatus | ✅ | ✅ |  |
| `PHOTO_SHARING_SCREENSHOT_READY` |  | ✅ | ✅ |  |
| `PHOTO_SHARING_THIRD_PARTY_AUTHORIZATION_NEEDED` | authUrl | ✅ | ✅ |  |

