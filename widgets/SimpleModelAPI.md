# SimpleModelAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AdvanceTime()` |  | ✅ | ✅ |  |
| `ClearFog()` |  | ✅ | ✅ |  |
| `ClearModel()` |  | ✅ | ✅ |  |
| `ClearTransform()` |  | ✅ | ✅ |  |
| `GetCameraDistance()` | distance | ✅ | ✅ |  |
| `GetCameraFacing()` | radians | ✅ | ✅ |  |
| `GetCameraPosition()` | positionX, positionY, positionZ | ✅ | ✅ |  |
| `GetCameraRoll()` | radians | ✅ | ✅ |  |
| `GetCameraTarget()` | targetX, targetY, targetZ | ✅ | ✅ |  |
| `GetDesaturation()` | strength | ✅ | ✅ |  |
| `GetFacing()` | facing | ✅ | ✅ |  |
| `GetFogColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetFogFar()` | fogFar | ✅ | ✅ |  |
| `GetFogNear()` | fogNear | ✅ | ✅ |  |
| `GetLight()` | enabled, light | ✅ | ✅ |  |
| `GetModelAlpha()` | alpha | ✅ | ✅ |  |
| `GetModelDrawLayer()` | layer, sublayer | ✅ | ✅ |  |
| `GetModelFileID()` | modelFileID | ✅ | ✅ |  |
| `GetModelScale()` | scale | ✅ | ✅ |  |
| `GetPaused()` | paused | ✅ | ✅ |  |
| `GetPitch()` | pitch | ✅ | ✅ |  |
| `GetPosition()` | positionX, positionY, positionZ | ✅ | ✅ |  |
| `GetRoll()` | roll | ✅ | ✅ |  |
| `GetShadowEffect()` | strength | ✅ | ✅ |  |
| `GetViewInsets()` | left, right, top, bottom | ✅ | ✅ |  |
| `GetViewTranslation()` | x, y | ✅ | ✅ |  |
| `GetWorldScale()` | worldScale | ✅ | ✅ |  |
| `HasAttachmentPoints()` | hasAttachmentPoints | ✅ | ✅ |  |
| `HasCustomCamera()` | hasCustomCamera | ✅ | ✅ |  |
| `IsUsingModelCenterToTransform()` | useCenter | ✅ | ✅ |  |
| `MakeCurrentCameraCustom()` |  | ✅ | ✅ |  |
| `ReplaceIconTexture(asset)` |  | ✅ | ✅ |  |
| `SetCamera(cameraIndex)` |  | ✅ | ✅ |  |
| `SetCameraDistance(distance)` |  | ✅ | ✅ |  |
| `SetCameraFacing(radians)` |  | ✅ | ✅ |  |
| `SetCameraPosition(positionX, positionY, positionZ)` |  | ✅ | ✅ |  |
| `SetCameraRoll(radians)` |  | ✅ | ✅ |  |
| `SetCameraTarget(targetX, targetY, targetZ)` |  | ✅ | ✅ |  |
| `SetCustomCamera(cameraIndex)` |  | ✅ | ✅ |  |
| `SetDesaturation(strength)` |  | ✅ | ✅ |  |
| `SetFacing(facing)` |  | ✅ | ✅ |  |
| `SetFogColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetFogFar(fogFar)` |  | ✅ | ✅ |  |
| `SetFogNear(fogNear)` |  | ✅ | ✅ |  |
| `SetGlow(glow)` |  | ✅ | ✅ |  |
| `SetGradientMask(grad0, grad1, grad2, grad3)` |  | ✅ | ✅ |  |
| `SetLight(enabled, light)` |  | ✅ | ✅ |  |
| `SetModel(asset, noMip)` |  | ✅ | ✅ |  |
| `SetModelAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetModelDrawLayer(layer)` |  | ✅ | ✅ |  |
| `SetModelScale(scale)` |  | ✅ | ✅ |  |
| `SetParticlesEnabled(enabled)` |  | ✅ | ✅ |  |
| `SetPaused(paused)` |  | ✅ | ✅ |  |
| `SetPitch(pitch)` |  | ✅ | ✅ |  |
| `SetPosition(positionX, positionY, positionZ)` |  | ✅ | ✅ |  |
| `SetRoll(roll)` |  | ✅ | ✅ |  |
| `SetSequence(sequence)` |  | ✅ | ✅ |  |
| `SetSequenceTime(sequence, timeOffset)` |  | ✅ | ✅ |  |
| `SetShadowEffect(strength)` |  | ✅ | ✅ |  |
| `SetTransform([translation], [rotation], [scale])` |  | ✅ | ✅ |  |
| `SetUseGBuffer(useGBuffer)` |  | ✅ | ✅ | restricted |
| `SetViewInsets(left, right, top, bottom)` |  | ✅ | ✅ |  |
| `SetViewTranslation(x, y)` |  | ✅ | ✅ |  |
| `TransformCameraSpaceToModelSpace(cameraPosition)` | modelPosition | ✅ | ✅ |  |
| `UseModelCenterToTransform(useCenter)` |  | ✅ | ✅ |  |

### Signatures

#### AdvanceTime
```lua
AdvanceTime()
```

#### ClearFog
```lua
ClearFog()
```

#### ClearModel
```lua
ClearModel()
```

#### ClearTransform
```lua
ClearTransform()
```

#### GetCameraDistance
```lua
GetCameraDistance() -> distance: number
```

#### GetCameraFacing
```lua
GetCameraFacing() -> radians: number
```

#### GetCameraPosition
```lua
GetCameraPosition() -> positionX: number, positionY: number, positionZ: number
```

#### GetCameraRoll
```lua
GetCameraRoll() -> radians: number
```

#### GetCameraTarget
```lua
GetCameraTarget() -> targetX: number, targetY: number, targetZ: number
```

#### GetDesaturation
```lua
GetDesaturation() -> strength: number
```

#### GetFacing
```lua
GetFacing() -> facing: number
```

#### GetFogColor
```lua
GetFogColor() -> colorR: number, colorG: number, colorB: number, colorA: number
```

#### GetFogFar
```lua
GetFogFar() -> fogFar: number
```

#### GetFogNear
```lua
GetFogNear() -> fogNear: number
```

#### GetLight
```lua
GetLight() -> enabled: bool, light: ModelLight
```

#### GetModelAlpha
```lua
GetModelAlpha() -> alpha: number
```

#### GetModelDrawLayer
```lua
GetModelDrawLayer() -> layer: DrawLayer, sublayer: number
```

#### GetModelFileID
```lua
GetModelFileID() -> modelFileID: fileID
```

#### GetModelScale
```lua
GetModelScale() -> scale: number
```

#### GetPaused
```lua
GetPaused() -> paused: bool
```

#### GetPitch
```lua
GetPitch() -> pitch: number
```

#### GetPosition
```lua
GetPosition() -> positionX: number, positionY: number, positionZ: number
```

#### GetRoll
```lua
GetRoll() -> roll: number
```

#### GetShadowEffect
```lua
GetShadowEffect() -> strength: number
```

#### GetViewInsets
```lua
GetViewInsets() -> left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit
```

#### GetViewTranslation
```lua
GetViewTranslation() -> x: uiUnit, y: uiUnit
```

#### GetWorldScale
```lua
GetWorldScale() -> worldScale: number
```

#### HasAttachmentPoints
```lua
HasAttachmentPoints() -> hasAttachmentPoints: bool
```

#### HasCustomCamera
```lua
HasCustomCamera() -> hasCustomCamera: bool
```

#### IsUsingModelCenterToTransform
```lua
IsUsingModelCenterToTransform() -> useCenter: bool
```

#### MakeCurrentCameraCustom
```lua
MakeCurrentCameraCustom()
```

#### ReplaceIconTexture
```lua
ReplaceIconTexture(asset: FileAsset)
```
Flags: secret args only when untainted

#### SetCamera
```lua
SetCamera(cameraIndex: number)
```
Flags: secret args only when untainted

#### SetCameraDistance
```lua
SetCameraDistance(distance: number)
```
Flags: secret args only when untainted

#### SetCameraFacing
```lua
SetCameraFacing(radians: number)
```
Flags: secret args only when untainted

#### SetCameraPosition
```lua
SetCameraPosition(positionX: number, positionY: number, positionZ: number)
```
Flags: secret args only when untainted

#### SetCameraRoll
```lua
SetCameraRoll(radians: number)
```
Flags: secret args only when untainted

#### SetCameraTarget
```lua
SetCameraTarget(targetX: number, targetY: number, targetZ: number)
```
Flags: secret args only when untainted

#### SetCustomCamera
```lua
SetCustomCamera(cameraIndex: number)
```
Flags: secret args only when untainted

#### SetDesaturation
```lua
SetDesaturation(strength: number)
```
Flags: secret args only when untainted

#### SetFacing
```lua
SetFacing(facing: number)
```
Flags: secret args only when untainted

#### SetFogColor
```lua
SetFogColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args only when untainted

#### SetFogFar
```lua
SetFogFar(fogFar: number)
```
Flags: secret args only when untainted

#### SetFogNear
```lua
SetFogNear(fogNear: number)
```
Flags: secret args only when untainted

#### SetGlow
```lua
SetGlow(glow: number)
```
Flags: secret args only when untainted

#### SetGradientMask
```lua
SetGradientMask(grad0: number, grad1: number, grad2: number, grad3: number)
```
Flags: secret args only when untainted

#### SetLight
```lua
SetLight(enabled: bool, light: ModelLight)
```
Flags: secret args only when untainted

#### SetModel
```lua
SetModel(asset: ModelAsset, noMip: bool)
```
Flags: secret args only when untainted

#### SetModelAlpha
```lua
SetModelAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetModelDrawLayer
```lua
SetModelDrawLayer(layer: DrawLayer)
```
Flags: secret args only when untainted

#### SetModelScale
```lua
SetModelScale(scale: number)
```
Flags: secret args only when untainted

#### SetParticlesEnabled
```lua
SetParticlesEnabled(enabled: bool)
```
Flags: secret args only when untainted

#### SetPaused
```lua
SetPaused(paused: bool)
```
Flags: secret args only when untainted

#### SetPitch
```lua
SetPitch(pitch: number)
```
Flags: secret args only when untainted

#### SetPosition
```lua
SetPosition(positionX: number, positionY: number, positionZ: number)
```
Flags: secret args only when untainted

#### SetRoll
```lua
SetRoll(roll: number)
```
Flags: secret args only when untainted

#### SetSequence
```lua
SetSequence(sequence: number)
```
Flags: secret args only when untainted

#### SetSequenceTime
```lua
SetSequenceTime(sequence: number, timeOffset: number)
```
Flags: secret args only when untainted

#### SetShadowEffect
```lua
SetShadowEffect(strength: number)
```
Flags: secret args only when untainted

#### SetTransform
```lua
SetTransform(translation: Vector3DMixin?, rotation: Vector3DMixin?, scale: number?)
```
Flags: secret args only when untainted

#### SetUseGBuffer
```lua
SetUseGBuffer(useGBuffer: bool)
```
Flags: restricted, secret args only when untainted

#### SetViewInsets
```lua
SetViewInsets(left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit)
```
Flags: secret args only when untainted

#### SetViewTranslation
```lua
SetViewTranslation(x: uiUnit, y: uiUnit)
```
Flags: secret args only when untainted

#### TransformCameraSpaceToModelSpace
```lua
TransformCameraSpaceToModelSpace(cameraPosition: Vector3DMixin) -> modelPosition: Vector3DMixin
```
Flags: secret args only when untainted

#### UseModelCenterToTransform
```lua
UseModelCenterToTransform(useCenter: bool)
```
Flags: secret args only when untainted

