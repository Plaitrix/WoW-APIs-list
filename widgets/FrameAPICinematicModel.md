# FrameAPICinematicModel (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `EquipItem(itemID)` |  | ✅ | ✅ |  |
| `InitializeCamera(scaleFactor)` |  | ✅ | ✅ |  |
| `InitializePanCamera(scaleFactor)` |  | ✅ | ✅ |  |
| `RefreshCamera()` |  | ✅ | ✅ |  |
| `SetAnimOffset(offset)` |  | ✅ | ✅ |  |
| `SetCameraPosition(positionX, positionY, positionZ)` |  | ✅ | ✅ |  |
| `SetCameraTarget(positionX, positionY, positionZ)` |  | ✅ | ✅ |  |
| `SetCreatureData(creatureID)` |  | ✅ | ✅ |  |
| `SetFacingLeft(isFacingLeft)` |  | ✅ | ✅ |  |
| `SetFadeTimes(fadeInSeconds, fadeOutSeconds)` |  | ✅ | ✅ |  |
| `SetHeightFactor(factor)` |  | ✅ | ✅ |  |
| `SetJumpInfo(jumpLength, jumpHeight)` |  | ✅ | ✅ |  |
| `SetPanDistance(scale)` |  | ✅ | ✅ |  |
| `SetSpellVisualKit(visualKitID)` |  | ✅ | ✅ |  |
| `SetTargetDistance(scale)` |  | ✅ | ✅ |  |
| `StartPan(panType, durationSeconds, doFade, visKitID, startPositionScale, speedMultiplier)` |  | ✅ | ✅ |  |
| `StopPan()` |  | ✅ | ✅ |  |
| `UnequipItems()` |  | ✅ | ✅ |  |

### Signatures

#### EquipItem
```lua
EquipItem(itemID: number)
```
Flags: secret args only when untainted

#### InitializeCamera
```lua
InitializeCamera(scaleFactor: number)
```
Flags: secret args only when untainted

#### InitializePanCamera
```lua
InitializePanCamera(scaleFactor: number)
```
Flags: secret args only when untainted

#### RefreshCamera
```lua
RefreshCamera()
```

#### SetAnimOffset
```lua
SetAnimOffset(offset: number)
```
Flags: secret args only when untainted

#### SetCameraPosition
```lua
SetCameraPosition(positionX: number, positionY: number, positionZ: number)
```
Flags: secret args only when untainted

#### SetCameraTarget
```lua
SetCameraTarget(positionX: number, positionY: number, positionZ: number)
```
Flags: secret args only when untainted

#### SetCreatureData
```lua
SetCreatureData(creatureID: number)
```
Flags: secret args only when untainted

#### SetFacingLeft
```lua
SetFacingLeft(isFacingLeft: bool)
```
Flags: secret args only when untainted

#### SetFadeTimes
```lua
SetFadeTimes(fadeInSeconds: number, fadeOutSeconds: number)
```
Flags: secret args only when untainted

#### SetHeightFactor
```lua
SetHeightFactor(factor: number)
```
Flags: secret args only when untainted

#### SetJumpInfo
```lua
SetJumpInfo(jumpLength: number, jumpHeight: number)
```
Flags: secret args only when untainted

#### SetPanDistance
```lua
SetPanDistance(scale: number)
```
Flags: secret args only when untainted

#### SetSpellVisualKit
```lua
SetSpellVisualKit(visualKitID: number)
```
Flags: secret args only when untainted

#### SetTargetDistance
```lua
SetTargetDistance(scale: number)
```
Flags: secret args only when untainted

#### StartPan
```lua
StartPan(panType: luaIndex, durationSeconds: number, doFade: bool, visKitID: number, startPositionScale: number, speedMultiplier: number)
```
Flags: secret args only when untainted

#### StopPan
```lua
StopPan()
```

#### UnequipItems
```lua
UnequipItems()
```

