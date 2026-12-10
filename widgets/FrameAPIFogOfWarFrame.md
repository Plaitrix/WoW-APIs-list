# FrameAPIFogOfWarFrame (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetFogOfWarBackgroundAtlas()` | atlas |  |
| `GetFogOfWarBackgroundTexture()` | asset |  |
| `GetFogOfWarMaskAtlas()` | atlas |  |
| `GetFogOfWarMaskTexture()` | asset |  |
| `GetMaskScalar()` | scalar |  |
| `GetUiMapID()` | uiMapID |  |
| `SetFogOfWarBackgroundAtlas(atlas)` |  |  |
| `SetFogOfWarBackgroundTexture(asset, horizontalTile, verticalTile)` |  |  |
| `SetFogOfWarMaskAtlas(atlas)` |  |  |
| `SetFogOfWarMaskTexture(asset)` |  |  |
| `SetMaskScalar(scalar)` |  |  |
| `SetUiMapID(uiMapID)` |  |  |

### Signatures

#### GetFogOfWarBackgroundAtlas
```lua
GetFogOfWarBackgroundAtlas() -> atlas: textureAtlas
```

#### GetFogOfWarBackgroundTexture
```lua
GetFogOfWarBackgroundTexture() -> asset: FileAsset?
```

#### GetFogOfWarMaskAtlas
```lua
GetFogOfWarMaskAtlas() -> atlas: textureAtlas
```

#### GetFogOfWarMaskTexture
```lua
GetFogOfWarMaskTexture() -> asset: FileAsset?
```

#### GetMaskScalar
```lua
GetMaskScalar() -> scalar: number
```

#### GetUiMapID
```lua
GetUiMapID() -> uiMapID: number
```

#### SetFogOfWarBackgroundAtlas
```lua
SetFogOfWarBackgroundAtlas(atlas: textureAtlas)
```
Flags: secret args only when untainted

#### SetFogOfWarBackgroundTexture
```lua
SetFogOfWarBackgroundTexture(asset: FileAsset, horizontalTile: bool, verticalTile: bool)
```
Flags: secret args only when untainted

#### SetFogOfWarMaskAtlas
```lua
SetFogOfWarMaskAtlas(atlas: textureAtlas)
```
Flags: secret args only when untainted

#### SetFogOfWarMaskTexture
```lua
SetFogOfWarMaskTexture(asset: FileAsset)
```
Flags: secret args only when untainted

#### SetMaskScalar
```lua
SetMaskScalar(scalar: number)
```
Flags: secret args only when untainted

#### SetUiMapID
```lua
SetUiMapID(uiMapID: number)
```
Flags: secret args only when untainted

