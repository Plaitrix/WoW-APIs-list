# TextureUtils (`C_Texture`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Texture.ClearTitleIconTexture(texture)` |  | ✅ | ✅ |  |
| `C_Texture.GetAtlasElementID(atlas)` | elementID | ✅ | ✅ |  |
| `C_Texture.GetAtlasElements()` | atlases | ✅ | ✅ |  |
| `C_Texture.GetAtlasExists(atlas)` | atlasExists | ✅ | ✅ |  |
| `C_Texture.GetAtlasID(atlas)` | atlasID | ✅ | ✅ |  |
| `C_Texture.GetAtlasInfo(atlas)` | info | ✅ | ✅ |  |
| `C_Texture.GetBestTitleIconVersion(texture)` | version | ✅ | ❌ |  |
| `C_Texture.GetFilenameFromFileDataID(fileDataID)` | filename | ✅ | ✅ |  |
| `C_Texture.GetTitleIconTexture(titleID, version, callback, [subIcon])` |  | ✅ | ✅ |  |
| `C_Texture.IsTitleIconTextureReady(titleID, version, [subIcon])` | ready | ✅ | ✅ |  |
| `C_Texture.SetTitleIconTexture(texture, titleID, [version], [subIcon])` |  | ✅ | ⚠️ differs |  |
| `C_Texture.SetURLTexture(texture, url)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_Texture.ClearTitleIconTexture
```lua
C_Texture.ClearTitleIconTexture(texture: SimpleTexture)
```
Flags: secret args only when untainted

#### C_Texture.GetAtlasElementID
```lua
C_Texture.GetAtlasElementID(atlas: textureAtlas) -> elementID: number
```
Flags: secret args only when untainted

#### C_Texture.GetAtlasElements
```lua
C_Texture.GetAtlasElements() -> atlases: textureAtlas[]
```

#### C_Texture.GetAtlasExists
```lua
C_Texture.GetAtlasExists(atlas: textureAtlas) -> atlasExists: bool
```
Flags: secret args only when untainted

#### C_Texture.GetAtlasID
```lua
C_Texture.GetAtlasID(atlas: textureAtlas) -> atlasID: number
```
Flags: secret args only when untainted

#### C_Texture.GetAtlasInfo
```lua
C_Texture.GetAtlasInfo(atlas: textureAtlas) -> info: AtlasInfo
```
Flags: secret args only when untainted

#### C_Texture.GetBestTitleIconVersion
```lua
C_Texture.GetBestTitleIconVersion(texture: SimpleTexture) -> version: TitleIconVersion
```
Not in Forever.
Flags: secret args only when untainted

#### C_Texture.GetFilenameFromFileDataID
```lua
C_Texture.GetFilenameFromFileDataID(fileDataID: number) -> filename: string
```
Flags: secret args only when untainted

#### C_Texture.GetTitleIconTexture
```lua
C_Texture.GetTitleIconTexture(titleID: string, version: TitleIconVersion, callback: GetTitleIconTextureCallback, subIcon: string?)
```
Flags: secret args only when untainted

#### C_Texture.IsTitleIconTextureReady
```lua
C_Texture.IsTitleIconTextureReady(titleID: string, version: TitleIconVersion, subIcon: string?) -> ready: bool
```
Flags: secret args only when untainted

#### C_Texture.SetTitleIconTexture
```lua
C_Texture.SetTitleIconTexture(texture: SimpleTexture, titleID: string, version: TitleIconVersion?, subIcon: string?)
```
Forever signature differs:
```lua
C_Texture.SetTitleIconTexture(texture: SimpleTexture, titleID: string, version: TitleIconVersion, subIcon: string?)
```
Flags: secret args only when untainted

#### C_Texture.SetURLTexture
```lua
C_Texture.SetURLTexture(texture: SimpleTexture, url: cstring)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `URL_TEXTURE_REQUEST_RESULT` | texture, result | ✅ | ✅ |  |

## Tables (enums and structures)

### AtlasInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `elementName` | cstring |  |
| `width` | number |  |
| `height` | number |  |
| `rawSize` | Vector2DMixin |  |
| `leftTexCoord` | number |  |
| `rightTexCoord` | number |  |
| `topTexCoord` | number |  |
| `bottomTexCoord` | number |  |
| `tilesHorizontally` | bool |  |
| `tilesVertically` | bool |  |
| `file` | fileID? |  |
| `filename` | string? |  |
| `sliceData` | UITextureSliceData? |  |

### GetTitleIconTextureCallback (CallbackType)

### TitleIconVersion (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Small` | TitleIconVersion | = 0 |
| `Medium` | TitleIconVersion | = 1 |
| `Large` | TitleIconVersion | = 2 |

### UrlTextureResult (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Found` | UrlTextureResult | = 1 |
| `NotFound` | UrlTextureResult | = 2 |
| `Requested` | UrlTextureResult | = 3 |
| `NotAllowed` | UrlTextureResult | = 4 |

