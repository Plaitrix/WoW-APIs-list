# MinimapFrameAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetPingPosition()` | positionX, positionY | ✅ | ✅ |  |
| `GetZoom()` | zoomFactor | ✅ | ✅ |  |
| `GetZoomLevels()` | zoomLevels | ✅ | ✅ |  |
| `PingLocation(locationX, locationY)` |  | ✅ | ✅ |  |
| `SetArchBlobInsideAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetArchBlobInsideTexture(asset)` |  | ✅ | ✅ |  |
| `SetArchBlobOutsideAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetArchBlobOutsideTexture(asset)` |  | ✅ | ✅ |  |
| `SetArchBlobRingAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetArchBlobRingScalar(scalar)` |  | ✅ | ✅ |  |
| `SetArchBlobRingTexture(asset)` |  | ✅ | ✅ |  |
| `SetIconScale(scale)` |  | ✅ | ✅ |  |
| `SetMaskTexture(asset)` |  | ✅ | ✅ |  |
| `SetQuestBlobInsideAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetQuestBlobInsideTexture(asset)` |  | ✅ | ✅ |  |
| `SetQuestBlobOutsideAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetQuestBlobOutsideTexture(asset)` |  | ✅ | ✅ |  |
| `SetQuestBlobRingAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetQuestBlobRingScalar(scalar)` |  | ✅ | ✅ |  |
| `SetQuestBlobRingTexture(asset)` |  | ✅ | ✅ |  |
| `SetTaskBlobInsideAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetTaskBlobInsideTexture(asset)` |  | ✅ | ✅ |  |
| `SetTaskBlobOutsideAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetTaskBlobOutsideTexture(asset)` |  | ✅ | ✅ |  |
| `SetTaskBlobRingAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetTaskBlobRingScalar(scalar)` |  | ✅ | ✅ |  |
| `SetTaskBlobRingTexture(asset)` |  | ✅ | ✅ |  |
| `SetUsingSoftCursor(usingSoftCursor)` |  | ✅ | ✅ |  |
| `SetZoom(zoomFactor)` |  | ✅ | ✅ |  |
| `UpdateBlips()` |  | ✅ | ✅ |  |
| `UpdateMouseoverAtPoint(pointX, pointY)` |  | ❌ | ✅ |  |

### Signatures

#### GetPingPosition
```lua
GetPingPosition() -> positionX: number, positionY: number
```

#### GetZoom
```lua
GetZoom() -> zoomFactor: number
```

#### GetZoomLevels
```lua
GetZoomLevels() -> zoomLevels: number
```

#### PingLocation
```lua
PingLocation(locationX: number, locationY: number)
```
Flags: secret args only when untainted

#### SetArchBlobInsideAlpha
```lua
SetArchBlobInsideAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetArchBlobInsideTexture
```lua
SetArchBlobInsideTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetArchBlobOutsideAlpha
```lua
SetArchBlobOutsideAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetArchBlobOutsideTexture
```lua
SetArchBlobOutsideTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetArchBlobRingAlpha
```lua
SetArchBlobRingAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetArchBlobRingScalar
```lua
SetArchBlobRingScalar(scalar: number)
```
Flags: secret args only when untainted

#### SetArchBlobRingTexture
```lua
SetArchBlobRingTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetIconScale
```lua
SetIconScale(scale: number)
```
Flags: secret args only when untainted

#### SetMaskTexture
```lua
SetMaskTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetQuestBlobInsideAlpha
```lua
SetQuestBlobInsideAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetQuestBlobInsideTexture
```lua
SetQuestBlobInsideTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetQuestBlobOutsideAlpha
```lua
SetQuestBlobOutsideAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetQuestBlobOutsideTexture
```lua
SetQuestBlobOutsideTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetQuestBlobRingAlpha
```lua
SetQuestBlobRingAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetQuestBlobRingScalar
```lua
SetQuestBlobRingScalar(scalar: number)
```
Flags: secret args only when untainted

#### SetQuestBlobRingTexture
```lua
SetQuestBlobRingTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetTaskBlobInsideAlpha
```lua
SetTaskBlobInsideAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetTaskBlobInsideTexture
```lua
SetTaskBlobInsideTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetTaskBlobOutsideAlpha
```lua
SetTaskBlobOutsideAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetTaskBlobOutsideTexture
```lua
SetTaskBlobOutsideTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetTaskBlobRingAlpha
```lua
SetTaskBlobRingAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetTaskBlobRingScalar
```lua
SetTaskBlobRingScalar(scalar: number)
```
Flags: secret args only when untainted

#### SetTaskBlobRingTexture
```lua
SetTaskBlobRingTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetUsingSoftCursor
```lua
SetUsingSoftCursor(usingSoftCursor: bool)
```
Flags: secret args only when untainted

#### SetZoom
```lua
SetZoom(zoomFactor: number)
```
Flags: secret args only when untainted

#### UpdateBlips
```lua
UpdateBlips()
```

#### UpdateMouseoverAtPoint
```lua
UpdateMouseoverAtPoint(pointX: number, pointY: number)
```
Forever only (not in Retail).
Flags: secret args only when untainted

