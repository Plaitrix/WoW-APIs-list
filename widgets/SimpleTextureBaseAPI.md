# SimpleTextureBaseAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ClearRadialProgressBar()` |  | ✅ | ✅ |  |
| `ClearSVG()` |  | ✅ | ✅ |  |
| `ClearTextureSlice()` |  | ✅ | ✅ |  |
| `ClearVertexOffsets()` |  | ✅ | ✅ |  |
| `GetAtlas()` | atlas | ✅ | ✅ |  |
| `GetBlendMode()` | blendMode | ✅ | ✅ |  |
| `GetDesaturation()` | desaturation | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Desaturation |
| `GetHorizTile()` | tiling | ✅ | ✅ |  |
| `GetRadialProgressBarEndOffset()` | offset | ✅ | ✅ |  |
| `GetRadialProgressBarFeather()` | feather | ✅ | ✅ |  |
| `GetRadialProgressBarPercent()` | percent | ✅ | ✅ | secret for aspect: Enum.SecretAspect.RadialProgress |
| `GetRadialProgressBarReverse()` | reverse | ✅ | ✅ |  |
| `GetRadialProgressBarStartOffset()` | offset | ✅ | ✅ |  |
| `GetRotation()` | radians, normalizedRotationPoint | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Rotation |
| `GetTexCoord()` | ulX, ulY, llX, llY, urX, urY, lrX, lrY | ✅ | ✅ | secret for aspect: Enum.SecretAspect.TexCoords |
| `GetTexelSnappingBias()` | bias | ✅ | ✅ |  |
| `GetTexture()` | textureFile | ✅ | ✅ |  |
| `GetTextureFileID()` | textureFile | ✅ | ✅ |  |
| `GetTextureFilePath()` | textureFile | ✅ | ✅ |  |
| `GetTextureSliceMargins()` | left, top, right, bottom | ✅ | ✅ |  |
| `GetTextureSliceMode()` | sliceMode | ✅ | ✅ |  |
| `GetVertTile()` | tiling | ✅ | ✅ |  |
| `GetVertexOffset(vertexIndex)` | offsetX, offsetY | ✅ | ✅ |  |
| `IsBlockingLoadRequested()` | blocking | ✅ | ✅ |  |
| `IsDesaturated()` | desaturated | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Desaturation |
| `IsSnappingToPixelGrid()` | snap | ✅ | ✅ |  |
| `ResetTexCoord()` |  | ✅ | ✅ |  |
| `SetAtlas(atlas, useAtlasSize, [filterMode], [resetTexCoords], [wrapModeHorizontal], [wrapModeVertical])` |  | ✅ | ✅ | secret args ok |
| `SetBlendMode(blendMode)` |  | ✅ | ✅ |  |
| `SetBlockingLoadsRequested(blocking)` |  | ✅ | ✅ |  |
| `SetColorTexture(colorR, colorG, colorB, [a])` |  | ✅ | ✅ | secret args ok |
| `SetDesaturated(desaturated)` |  | ✅ | ✅ | secret args ok |
| `SetDesaturation(desaturation)` |  | ✅ | ✅ | secret args ok |
| `SetGradient(orientation, minColor, maxColor)` |  | ✅ | ✅ |  |
| `SetHorizTile(tiling)` |  | ✅ | ✅ |  |
| `SetMask(file)` |  | ✅ | ✅ |  |
| `SetRadialProgressBarEndOffset(offset)` |  | ✅ | ✅ |  |
| `SetRadialProgressBarFeather(feather)` |  | ✅ | ✅ |  |
| `SetRadialProgressBarPercent(percent)` |  | ✅ | ✅ | secret args ok |
| `SetRadialProgressBarReverse(reverse)` |  | ✅ | ✅ |  |
| `SetRadialProgressBarStartOffset(offset)` |  | ✅ | ✅ |  |
| `SetRotation(radians, [normalizedRotationPoint])` |  | ✅ | ✅ | secret args ok |
| `SetSVG(svgAsset)` | success | ✅ | ✅ | secret args ok |
| `SetSnapToPixelGrid(snap)` |  | ✅ | ✅ |  |
| `SetSpriteSheetCell(cell, numRows, numColumns, [cellWidth], [cellHeight])` |  | ✅ | ✅ | secret args ok |
| `SetTexCoord(left, right, bottom, top)` |  | ✅ | ✅ | secret args ok |
| `SetTexelSnappingBias(bias)` |  | ✅ | ✅ |  |
| `SetTexture([textureAsset], [wrapModeHorizontal], [wrapModeVertical], [filterMode])` | success | ✅ | ✅ | secret args ok |
| `SetTextureSliceMargins(left, top, right, bottom)` |  | ✅ | ✅ |  |
| `SetTextureSliceMode(sliceMode)` |  | ✅ | ✅ |  |
| `SetVertTile(tiling)` |  | ✅ | ✅ |  |
| `SetVertexOffset(vertexIndex, offsetX, offsetY)` |  | ✅ | ✅ |  |

### Signatures

#### ClearRadialProgressBar
> Disable radial progress bar rendering and restore standard texture display.
```lua
ClearRadialProgressBar()
```

#### ClearSVG
```lua
ClearSVG()
```

#### ClearTextureSlice
> Disable shader based nineslice texture rendering. Since SetAtlas will automatically load slice data for the atlas from the DB, can be useful if you want to disable nineslice after setting an atlas.
```lua
ClearTextureSlice()
```

#### ClearVertexOffsets
```lua
ClearVertexOffsets()
```

#### GetAtlas
```lua
GetAtlas() -> atlas: textureAtlas
```

#### GetBlendMode
```lua
GetBlendMode() -> blendMode: BlendMode
```

#### GetDesaturation
```lua
GetDesaturation() -> desaturation: normalizedValue
```
Flags: secret for aspect: Enum.SecretAspect.Desaturation

#### GetHorizTile
```lua
GetHorizTile() -> tiling: bool
```

#### GetRadialProgressBarEndOffset
> Returns the end angle offset of the radial progress bar as a normalized value (0 to 1).
```lua
GetRadialProgressBarEndOffset() -> offset: normalizedValue
```

#### GetRadialProgressBarFeather
> Returns the feather/blur amount applied to the radial progress bar edge.
```lua
GetRadialProgressBarFeather() -> feather: normalizedValue
```

#### GetRadialProgressBarPercent
> Returns the fill percentage of the radial progress bar (0 to 1).
```lua
GetRadialProgressBarPercent() -> percent: normalizedValue
```
Flags: secret for aspect: Enum.SecretAspect.RadialProgress

#### GetRadialProgressBarReverse
> Returns whether the radial progress bar fills in reverse (counterclockwise) direction.
```lua
GetRadialProgressBarReverse() -> reverse: bool
```

#### GetRadialProgressBarStartOffset
> Returns the start angle offset of the radial progress bar as a normalized value (0 to 1).
```lua
GetRadialProgressBarStartOffset() -> offset: normalizedValue
```

#### GetRotation
```lua
GetRotation() -> radians: number, normalizedRotationPoint: Vector2DMixin
```
Flags: secret for aspect: Enum.SecretAspect.Rotation

#### GetTexCoord
```lua
GetTexCoord() -> ulX: number, ulY: number, llX: number, llY: number, urX: number, urY: number, lrX: number, lrY: number
```
Flags: secret for aspect: Enum.SecretAspect.TexCoords

#### GetTexelSnappingBias
```lua
GetTexelSnappingBias() -> bias: normalizedValue
```

#### GetTexture
```lua
GetTexture() -> textureFile: cstring?
```

#### GetTextureFileID
```lua
GetTextureFileID() -> textureFile: fileID
```

#### GetTextureFilePath
```lua
GetTextureFilePath() -> textureFile: cstring?
```

#### GetTextureSliceMargins
```lua
GetTextureSliceMargins() -> left: number, top: number, right: number, bottom: number
```

#### GetTextureSliceMode
```lua
GetTextureSliceMode() -> sliceMode: UITextureSliceMode
```

#### GetVertTile
```lua
GetVertTile() -> tiling: bool
```

#### GetVertexOffset
```lua
GetVertexOffset(vertexIndex: luaIndex) -> offsetX: uiUnit, offsetY: uiUnit
```
Flags: secret args only when untainted

#### IsBlockingLoadRequested
```lua
IsBlockingLoadRequested() -> blocking: bool
```

#### IsDesaturated
```lua
IsDesaturated() -> desaturated: bool
```
Flags: secret for aspect: Enum.SecretAspect.Desaturation

#### IsSnappingToPixelGrid
```lua
IsSnappingToPixelGrid() -> snap: bool
```

#### ResetTexCoord
```lua
ResetTexCoord()
```

#### SetAtlas
```lua
SetAtlas(atlas: textureAtlas, useAtlasSize: bool, filterMode: FilterMode?, resetTexCoords: bool?, wrapModeHorizontal: cstring?, wrapModeVertical: cstring?)
```
Flags: secret args ok

#### SetBlendMode
```lua
SetBlendMode(blendMode: BlendMode)
```
Flags: secret args only when untainted

#### SetBlockingLoadsRequested
```lua
SetBlockingLoadsRequested(blocking: bool)
```
Flags: secret args only when untainted

#### SetColorTexture
```lua
SetColorTexture(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args ok

#### SetDesaturated
```lua
SetDesaturated(desaturated: bool)
```
Flags: secret args ok

#### SetDesaturation
```lua
SetDesaturation(desaturation: normalizedValue)
```
Flags: secret args ok

#### SetGradient
```lua
SetGradient(orientation: Orientation, minColor: ColorMixin, maxColor: ColorMixin)
```
Flags: secret args only when untainted

#### SetHorizTile
```lua
SetHorizTile(tiling: bool)
```
Flags: secret args only when untainted

#### SetMask
```lua
SetMask(file: cstring)
```
Flags: secret args only when untainted

#### SetRadialProgressBarEndOffset
> Sets the end angle offset of the radial progress bar as a normalized value (0 to 1).
```lua
SetRadialProgressBarEndOffset(offset: normalizedValue)
```
Flags: secret args only when untainted

#### SetRadialProgressBarFeather
> Sets the feather/blur amount applied to the radial progress bar edge (higher = more gradual falloff).
```lua
SetRadialProgressBarFeather(feather: normalizedValue)
```
Flags: secret args only when untainted

#### SetRadialProgressBarPercent
> Sets the fill percentage of the radial progress bar (0 to 1).
```lua
SetRadialProgressBarPercent(percent: normalizedValue)
```
Flags: secret args ok

#### SetRadialProgressBarReverse
> Sets whether the radial progress bar fills in reverse (counterclockwise) direction.
```lua
SetRadialProgressBarReverse(reverse: bool)
```
Flags: secret args only when untainted

#### SetRadialProgressBarStartOffset
> Sets the start angle offset of the radial progress bar as a normalized value (0 to 1), where 0 is at the bottom.
```lua
SetRadialProgressBarStartOffset(offset: normalizedValue)
```
Flags: secret args only when untainted

#### SetRotation
```lua
SetRotation(radians: number, normalizedRotationPoint: Vector2DMixin?)
```
Flags: secret args ok

#### SetSVG
```lua
SetSVG(svgAsset: FileAsset) -> success: bool
```
Flags: secret args ok

#### SetSnapToPixelGrid
```lua
SetSnapToPixelGrid(snap: bool)
```
Flags: secret args only when untainted

#### SetSpriteSheetCell
```lua
SetSpriteSheetCell(cell: luaIndex, numRows: number, numColumns: number, cellWidth: number?, cellHeight: number?)
```
Flags: secret args ok

#### SetTexCoord
```lua
SetTexCoord(left: number, right: number, bottom: number, top: number)
```
Flags: secret args ok

#### SetTexelSnappingBias
```lua
SetTexelSnappingBias(bias: normalizedValue)
```
Flags: secret args only when untainted

#### SetTexture
```lua
SetTexture(textureAsset: cstring?, wrapModeHorizontal: cstring?, wrapModeVertical: cstring?, filterMode: cstring?) -> success: bool
```
Flags: secret args ok

#### SetTextureSliceMargins
> Enables nineslice texture rendering using the specified pixel margins. Preferred over legacy nineslice approach that uses 9 separate textures.
```lua
SetTextureSliceMargins(left: number, top: number, right: number, bottom: number)
```
Flags: secret args only when untainted

#### SetTextureSliceMode
> Controls whether the center and sides are Stretched or Tiled when using nineslice texture rendering. Defaults to Stretched.
```lua
SetTextureSliceMode(sliceMode: UITextureSliceMode)
```
Flags: secret args only when untainted

#### SetVertTile
```lua
SetVertTile(tiling: bool)
```
Flags: secret args only when untainted

#### SetVertexOffset
```lua
SetVertexOffset(vertexIndex: luaIndex, offsetX: uiUnit, offsetY: uiUnit)
```
Flags: secret args only when untainted

