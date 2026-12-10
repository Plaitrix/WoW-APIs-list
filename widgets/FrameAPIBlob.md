# FrameAPIBlob (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `DrawAll()` |  | ✅ | ✅ |  |
| `DrawBlob(questID, draw)` |  | ✅ | ✅ |  |
| `DrawNone()` |  | ✅ | ✅ |  |
| `EnableMerging(enable)` |  | ✅ | ✅ |  |
| `EnableSmoothing(enable)` |  | ✅ | ✅ |  |
| `GetMapID()` | uiMapID | ✅ | ✅ |  |
| `SetBorderAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetBorderScalar(scalar)` |  | ✅ | ✅ |  |
| `SetBorderTexture(asset)` |  | ✅ | ✅ |  |
| `SetFillAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetFillTexture(asset)` |  | ✅ | ✅ |  |
| `SetMapID(uiMapID)` |  | ✅ | ✅ |  |
| `SetMergeThreshold(threshold)` |  | ✅ | ✅ |  |
| `SetNumSplinePoints(numSplinePoints)` |  | ✅ | ✅ |  |

### Signatures

#### DrawAll
```lua
DrawAll()
```

#### DrawBlob
```lua
DrawBlob(questID: number, draw: bool)
```
Flags: secret args only when untainted

#### DrawNone
```lua
DrawNone()
```

#### EnableMerging
```lua
EnableMerging(enable: bool)
```
Flags: secret args only when untainted

#### EnableSmoothing
```lua
EnableSmoothing(enable: bool)
```
Flags: secret args only when untainted

#### GetMapID
```lua
GetMapID() -> uiMapID: number
```

#### SetBorderAlpha
```lua
SetBorderAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetBorderScalar
```lua
SetBorderScalar(scalar: number)
```
Flags: secret args only when untainted

#### SetBorderTexture
```lua
SetBorderTexture(asset: FileAsset)
```
Flags: secret args only when untainted

#### SetFillAlpha
```lua
SetFillAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetFillTexture
```lua
SetFillTexture(asset: FileAsset)
```
Flags: secret args only when untainted

#### SetMapID
```lua
SetMapID(uiMapID: number)
```
Flags: secret args only when untainted

#### SetMergeThreshold
```lua
SetMergeThreshold(threshold: number)
```
Flags: secret args only when untainted

#### SetNumSplinePoints
```lua
SetNumSplinePoints(numSplinePoints: number)
```
Flags: secret args only when untainted

