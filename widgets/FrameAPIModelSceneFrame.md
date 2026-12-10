# FrameAPIModelSceneFrame (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ClearFog()` |  | ✅ | ✅ |  |
| `CreateActor(name, template)` |  | ✅ | ✅ |  |
| `GetActorAtIndex(index)` |  | ✅ | ✅ |  |
| `GetAllowOverlappedModels()` | allowOverlappedModels | ✅ | ✅ |  |
| `GetCameraFarClip()` | farClip | ✅ | ✅ |  |
| `GetCameraFieldOfView()` | fov | ✅ | ✅ |  |
| `GetCameraForward()` | forwardX, forwardY, forwardZ | ✅ | ✅ |  |
| `GetCameraNearClip()` | nearClip | ✅ | ✅ |  |
| `GetCameraPosition()` | positionX, positionY, positionZ | ✅ | ✅ |  |
| `GetCameraRight()` | rightX, rightY, rightZ | ✅ | ✅ |  |
| `GetCameraUp()` | upX, upY, upZ | ✅ | ✅ |  |
| `GetDrawLayer()` | layer, sublevel | ✅ | ✅ |  |
| `GetFogColor()` | colorR, colorG, colorB | ✅ | ✅ |  |
| `GetFogFar()` | far | ✅ | ✅ |  |
| `GetFogNear()` | near | ✅ | ✅ |  |
| `GetLightAmbientColor()` | colorR, colorG, colorB | ✅ | ✅ |  |
| `GetLightDiffuseColor()` | colorR, colorG, colorB | ✅ | ✅ |  |
| `GetLightDirection()` | directionX, directionY, directionZ | ✅ | ✅ |  |
| `GetLightPosition()` | positionX, positionY, positionZ | ✅ | ✅ |  |
| `GetLightType()` | lightType | ✅ | ✅ |  |
| `GetNumActors()` | numActors | ✅ | ✅ |  |
| `GetViewInsets()` | insets | ✅ | ✅ |  |
| `GetViewTranslation()` | translationX, translationY | ✅ | ✅ |  |
| `IsLightVisible()` | isVisible | ✅ | ✅ |  |
| `Project3DPointTo2D(pointX, pointY, pointZ)` | point2DX, point2DY, depth | ✅ | ✅ |  |
| `SetAllowOverlappedModels(allowOverlappedModels)` |  | ✅ | ✅ |  |
| `SetCameraFarClip(farClip)` |  | ✅ | ✅ |  |
| `SetCameraFieldOfView(fov)` |  | ✅ | ✅ |  |
| `SetCameraNearClip(nearClip)` |  | ✅ | ✅ |  |
| `SetCameraOrientationByAxisVectors(forwardX, forwardY, forwardZ, rightX, rightY, rightZ, upX, upY, upZ)` |  | ✅ | ✅ |  |
| `SetCameraOrientationByYawPitchRoll(yaw, pitch, roll)` |  | ✅ | ✅ |  |
| `SetCameraPosition(positionX, positionY, positionZ)` |  | ✅ | ✅ |  |
| `SetDesaturation(strength)` |  | ✅ | ✅ |  |
| `SetDrawLayer(layer)` |  | ✅ | ✅ |  |
| `SetFogColor(colorR, colorG, colorB)` |  | ✅ | ✅ |  |
| `SetFogFar(far)` |  | ✅ | ✅ |  |
| `SetFogNear(near)` |  | ✅ | ✅ |  |
| `SetLightAmbientColor(colorR, colorG, colorB)` |  | ✅ | ✅ |  |
| `SetLightDiffuseColor(colorR, colorG, colorB)` |  | ✅ | ✅ |  |
| `SetLightDirection(directionX, directionY, directionZ)` |  | ✅ | ✅ |  |
| `SetLightPosition(positionX, positionY, positionZ)` |  | ✅ | ✅ |  |
| `SetLightType(lightType)` |  | ✅ | ✅ |  |
| `SetLightVisible(visible)` |  | ✅ | ✅ |  |
| `SetPaused(paused, affectsGlobalPause)` |  | ✅ | ✅ |  |
| `SetViewInsets(insets)` |  | ✅ | ✅ |  |
| `SetViewTranslation(translationX, translationY)` |  | ✅ | ✅ |  |
| `TakeActor()` |  | ✅ | ✅ |  |

### Signatures

#### ClearFog
```lua
ClearFog()
```

#### CreateActor
```lua
CreateActor(name: cstring, template: cstring)
```
Flags: secret args only when untainted

#### GetActorAtIndex
```lua
GetActorAtIndex(index: luaIndex)
```
Flags: secret args only when untainted

#### GetAllowOverlappedModels
```lua
GetAllowOverlappedModels() -> allowOverlappedModels: bool
```

#### GetCameraFarClip
```lua
GetCameraFarClip() -> farClip: number
```

#### GetCameraFieldOfView
> Field of view in radians
```lua
GetCameraFieldOfView() -> fov: number
```

#### GetCameraForward
```lua
GetCameraForward() -> forwardX: number, forwardY: number, forwardZ: number
```

#### GetCameraNearClip
```lua
GetCameraNearClip() -> nearClip: number
```

#### GetCameraPosition
```lua
GetCameraPosition() -> positionX: number, positionY: number, positionZ: number
```

#### GetCameraRight
```lua
GetCameraRight() -> rightX: number, rightY: number, rightZ: number
```

#### GetCameraUp
```lua
GetCameraUp() -> upX: number, upY: number, upZ: number
```

#### GetDrawLayer
```lua
GetDrawLayer() -> layer: DrawLayer, sublevel: number
```

#### GetFogColor
```lua
GetFogColor() -> colorR: number, colorG: number, colorB: number
```

#### GetFogFar
```lua
GetFogFar() -> far: number
```

#### GetFogNear
```lua
GetFogNear() -> near: number
```

#### GetLightAmbientColor
```lua
GetLightAmbientColor() -> colorR: number, colorG: number, colorB: number
```

#### GetLightDiffuseColor
```lua
GetLightDiffuseColor() -> colorR: number, colorG: number, colorB: number
```

#### GetLightDirection
```lua
GetLightDirection() -> directionX: number, directionY: number, directionZ: number
```

#### GetLightPosition
```lua
GetLightPosition() -> positionX: number, positionY: number, positionZ: number
```

#### GetLightType
```lua
GetLightType() -> lightType: ModelLightType?
```

#### GetNumActors
```lua
GetNumActors() -> numActors: number
```

#### GetViewInsets
```lua
GetViewInsets() -> insets: uiRect
```

#### GetViewTranslation
```lua
GetViewTranslation() -> translationX: number, translationY: number
```

#### IsLightVisible
```lua
IsLightVisible() -> isVisible: bool
```

#### Project3DPointTo2D
```lua
Project3DPointTo2D(pointX: number, pointY: number, pointZ: number) -> point2DX: number, point2DY: number, depth: number
```
Flags: secret args only when untainted

#### SetAllowOverlappedModels
```lua
SetAllowOverlappedModels(allowOverlappedModels: bool)
```
Flags: secret args only when untainted

#### SetCameraFarClip
```lua
SetCameraFarClip(farClip: number)
```
Flags: secret args only when untainted

#### SetCameraFieldOfView
> Field of view in radians
```lua
SetCameraFieldOfView(fov: number)
```
Flags: secret args only when untainted

#### SetCameraNearClip
```lua
SetCameraNearClip(nearClip: number)
```
Flags: secret args only when untainted

#### SetCameraOrientationByAxisVectors
```lua
SetCameraOrientationByAxisVectors(forwardX: number, forwardY: number, forwardZ: number, rightX: number, rightY: number, rightZ: number, upX: number, upY: number, upZ: number)
```
Flags: secret args only when untainted

#### SetCameraOrientationByYawPitchRoll
```lua
SetCameraOrientationByYawPitchRoll(yaw: number, pitch: number, roll: number)
```
Flags: secret args only when untainted

#### SetCameraPosition
```lua
SetCameraPosition(positionX: number, positionY: number, positionZ: number)
```
Flags: secret args only when untainted

#### SetDesaturation
```lua
SetDesaturation(strength: number)
```
Flags: secret args only when untainted

#### SetDrawLayer
```lua
SetDrawLayer(layer: DrawLayer)
```
Flags: secret args only when untainted

#### SetFogColor
```lua
SetFogColor(colorR: number, colorG: number, colorB: number)
```
Flags: secret args only when untainted

#### SetFogFar
```lua
SetFogFar(far: number)
```
Flags: secret args only when untainted

#### SetFogNear
```lua
SetFogNear(near: number)
```
Flags: secret args only when untainted

#### SetLightAmbientColor
```lua
SetLightAmbientColor(colorR: number, colorG: number, colorB: number)
```
Flags: secret args only when untainted

#### SetLightDiffuseColor
```lua
SetLightDiffuseColor(colorR: number, colorG: number, colorB: number)
```
Flags: secret args only when untainted

#### SetLightDirection
```lua
SetLightDirection(directionX: number, directionY: number, directionZ: number)
```
Flags: secret args only when untainted

#### SetLightPosition
```lua
SetLightPosition(positionX: number, positionY: number, positionZ: number)
```
Flags: secret args only when untainted

#### SetLightType
```lua
SetLightType(lightType: ModelLightType)
```
Flags: secret args only when untainted

#### SetLightVisible
```lua
SetLightVisible(visible: bool)
```
Flags: secret args only when untainted

#### SetPaused
```lua
SetPaused(paused: bool, affectsGlobalPause: bool)
```
Flags: secret args only when untainted

#### SetViewInsets
```lua
SetViewInsets(insets: uiRect)
```
Flags: secret args only when untainted

#### SetViewTranslation
```lua
SetViewTranslation(translationX: number, translationY: number)
```
Flags: secret args only when untainted

#### TakeActor
```lua
TakeActor()
```

