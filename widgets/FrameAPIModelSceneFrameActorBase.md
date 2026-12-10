# FrameAPIModelSceneFrameActorBase (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ClearModel()` |  | ✅ | ✅ |  |
| `GetActiveBoundingBox()` | boxBottom, boxTop | ✅ | ✅ |  |
| `GetAlpha()` | alpha | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Alpha |
| `GetAnimation()` | animation | ✅ | ✅ |  |
| `GetAnimationBlendOperation()` | blendOp | ✅ | ✅ |  |
| `GetAnimationVariation()` | variation | ✅ | ✅ |  |
| `GetDesaturation()` | strength | ✅ | ✅ |  |
| `GetMaxBoundingBox()` | boxBottom, boxTop | ✅ | ✅ |  |
| `GetModelFileID()` | file | ✅ | ✅ |  |
| `GetModelPath()` | path | ✅ | ✅ |  |
| `GetModelUnitGUID()` | guid | ✅ | ✅ |  |
| `GetParticleOverrideScale()` | scale | ✅ | ✅ |  |
| `GetPitch()` | pitch | ✅ | ✅ |  |
| `GetPosition()` | positionX, positionY, positionZ | ✅ | ✅ |  |
| `GetRoll()` | roll | ✅ | ✅ |  |
| `GetScale()` | scale | ✅ | ✅ |  |
| `GetSpellVisualKit()` | spellVisualKitID | ✅ | ✅ |  |
| `GetYaw()` | yaw | ✅ | ✅ |  |
| `Hide()` |  | ✅ | ✅ |  |
| `IsLoaded()` | isLoaded | ✅ | ✅ |  |
| `IsPreferringModelCollisionBounds()` | preferringCollisionBounds | ✅ | ✅ |  |
| `IsShowingFloatingProjectedTextures()` | isShowing | ✅ | ❌ |  |
| `IsShown()` | isShown | ✅ | ✅ |  |
| `IsUsingCenterForOrigin()` | x, y, z | ✅ | ✅ |  |
| `IsVisible()` | isVisible | ✅ | ✅ |  |
| `PlayAnimationKit(animationKit, isLooping)` |  | ✅ | ✅ |  |
| `SetAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetAnimation(animation, [variation], animSpeed, animOffsetSeconds)` |  | ✅ | ✅ |  |
| `SetAnimationBlendOperation(blendOp)` |  | ✅ | ✅ |  |
| `SetDesaturation(strength)` |  | ✅ | ✅ |  |
| `SetGradientMask(gradientIndex0, gradientIndex1, gradientIndex2, gradientIndex3)` |  | ✅ | ✅ |  |
| `SetGradientMaskWithDyes([grad0DyeColorID], [grad1DyeColorID], [grad2DyeColorID])` |  | ✅ | ✅ |  |
| `SetModelByCreatureDisplayID(creatureDisplayID, useActivePlayerCustomizations)` | success | ✅ | ✅ |  |
| `SetModelByFileID(asset, useMips)` | success | ✅ | ✅ |  |
| `SetModelByPath(asset, useMips)` | success | ✅ | ✅ |  |
| `SetModelByUnit(unit, sheatheWeapons, autoDress, hideWeapons, usePlayerNativeForm, holdBowString, [customRaceID])` | success | ✅ | ✅ |  |
| `SetModelByUnitCreatureDisplayID(unit)` | success | ✅ | ✅ |  |
| `SetParticleOverrideScale([scale])` |  | ✅ | ✅ |  |
| `SetPitch(pitch)` |  | ✅ | ✅ |  |
| `SetPlayerModelFromGlues([characterIndex], sheatheWeapons, autoDress, hideWeapons, usePlayerNativeForm, [customRaceID])` | success | ✅ | ✅ |  |
| `SetPosition(positionX, positionY, positionZ)` |  | ✅ | ✅ |  |
| `SetPreferModelCollisionBounds(preferCollisionBounds)` |  | ✅ | ✅ |  |
| `SetRoll(roll)` |  | ✅ | ✅ |  |
| `SetScale(scale)` |  | ✅ | ✅ |  |
| `SetShowFloatingProjectedTextures(show)` |  | ✅ | ❌ |  |
| `SetShown(show)` |  | ✅ | ✅ |  |
| `SetSpellVisualKit(spellVisualKitID, oneShot)` |  | ✅ | ✅ |  |
| `SetUseCenterForOrigin(x, y, z)` |  | ✅ | ✅ |  |
| `SetYaw(yaw)` |  | ✅ | ✅ |  |
| `Show()` |  | ✅ | ✅ |  |
| `StopAnimationKit()` |  | ✅ | ✅ |  |
| `TryOn(itemLinkOrItemModifiedAppearanceID, [handSlotName], spellEnchantmentID)` | reason | ✅ | ✅ |  |

### Signatures

#### ClearModel
```lua
ClearModel()
```

#### GetActiveBoundingBox
```lua
GetActiveBoundingBox() -> boxBottom: Vector3DMixin, boxTop: Vector3DMixin
```

#### GetAlpha
```lua
GetAlpha() -> alpha: number
```
Flags: secret for aspect: Enum.SecretAspect.Alpha

#### GetAnimation
```lua
GetAnimation() -> animation: AnimationDataEnum
```

#### GetAnimationBlendOperation
```lua
GetAnimationBlendOperation() -> blendOp: ModelBlendOperation
```

#### GetAnimationVariation
```lua
GetAnimationVariation() -> variation: number
```

#### GetDesaturation
```lua
GetDesaturation() -> strength: number
```

#### GetMaxBoundingBox
```lua
GetMaxBoundingBox() -> boxBottom: Vector3DMixin, boxTop: Vector3DMixin
```

#### GetModelFileID
```lua
GetModelFileID() -> file: fileID
```

#### GetModelPath
```lua
GetModelPath() -> path: string
```

#### GetModelUnitGUID
```lua
GetModelUnitGUID() -> guid: WOWGUID
```

#### GetParticleOverrideScale
```lua
GetParticleOverrideScale() -> scale: number?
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

#### GetScale
```lua
GetScale() -> scale: number
```

#### GetSpellVisualKit
```lua
GetSpellVisualKit() -> spellVisualKitID: number
```

#### GetYaw
```lua
GetYaw() -> yaw: number
```

#### Hide
```lua
Hide()
```

#### IsLoaded
```lua
IsLoaded() -> isLoaded: bool
```

#### IsPreferringModelCollisionBounds
```lua
IsPreferringModelCollisionBounds() -> preferringCollisionBounds: bool
```

#### IsShowingFloatingProjectedTextures
```lua
IsShowingFloatingProjectedTextures() -> isShowing: bool
```
Not in Forever.

#### IsShown
```lua
IsShown() -> isShown: bool
```

#### IsUsingCenterForOrigin
```lua
IsUsingCenterForOrigin() -> x: bool, y: bool, z: bool
```

#### IsVisible
```lua
IsVisible() -> isVisible: bool
```

#### PlayAnimationKit
```lua
PlayAnimationKit(animationKit: number, isLooping: bool)
```
Flags: secret args only when untainted

#### SetAlpha
```lua
SetAlpha(alpha: number)
```
Flags: secret args only when untainted

#### SetAnimation
```lua
SetAnimation(animation: AnimationDataEnum, variation: number?, animSpeed: number, animOffsetSeconds: number)
```
Flags: secret args only when untainted

#### SetAnimationBlendOperation
```lua
SetAnimationBlendOperation(blendOp: ModelBlendOperation)
```
Flags: secret args only when untainted

#### SetDesaturation
```lua
SetDesaturation(strength: number)
```
Flags: secret args only when untainted

#### SetGradientMask
```lua
SetGradientMask(gradientIndex0: number, gradientIndex1: number, gradientIndex2: number, gradientIndex3: number)
```
Flags: secret args only when untainted

#### SetGradientMaskWithDyes
```lua
SetGradientMaskWithDyes(grad0DyeColorID: number?, grad1DyeColorID: number?, grad2DyeColorID: number?)
```
Flags: secret args only when untainted

#### SetModelByCreatureDisplayID
```lua
SetModelByCreatureDisplayID(creatureDisplayID: number, useActivePlayerCustomizations: bool) -> success: bool
```
Flags: secret args only when untainted

#### SetModelByFileID
```lua
SetModelByFileID(asset: FileAsset, useMips: bool) -> success: bool
```
Flags: secret args only when untainted

#### SetModelByPath
```lua
SetModelByPath(asset: FileAsset, useMips: bool) -> success: bool
```
Flags: secret args only when untainted

#### SetModelByUnit
```lua
SetModelByUnit(unit: UnitToken, sheatheWeapons: bool, autoDress: bool, hideWeapons: bool, usePlayerNativeForm: bool, holdBowString: bool, customRaceID: number?) -> success: bool
```
Flags: secret args only when untainted

#### SetModelByUnitCreatureDisplayID
```lua
SetModelByUnitCreatureDisplayID(unit: UnitToken) -> success: bool
```
Flags: secret args only when untainted

#### SetParticleOverrideScale
```lua
SetParticleOverrideScale(scale: number?)
```
Flags: secret args only when untainted

#### SetPitch
```lua
SetPitch(pitch: number)
```
Flags: secret args only when untainted

#### SetPlayerModelFromGlues
```lua
SetPlayerModelFromGlues(characterIndex: number?, sheatheWeapons: bool, autoDress: bool, hideWeapons: bool, usePlayerNativeForm: bool, customRaceID: number?) -> success: bool
```
Flags: secret args only when untainted

#### SetPosition
```lua
SetPosition(positionX: number, positionY: number, positionZ: number)
```
Flags: secret args only when untainted

#### SetPreferModelCollisionBounds
> If true, will try to use the collision bounds of models for sizing and centering. Will fall back to default model bounds if set to False, or if collision bounds are unavailable.
```lua
SetPreferModelCollisionBounds(preferCollisionBounds: bool)
```
Flags: secret args only when untainted

#### SetRoll
```lua
SetRoll(roll: number)
```
Flags: secret args only when untainted

#### SetScale
```lua
SetScale(scale: number)
```
Flags: secret args only when untainted

#### SetShowFloatingProjectedTextures
```lua
SetShowFloatingProjectedTextures(show: bool)
```
Not in Forever.
Flags: secret args only when untainted

#### SetShown
```lua
SetShown(show: bool)
```
Flags: secret args only when untainted

#### SetSpellVisualKit
```lua
SetSpellVisualKit(spellVisualKitID: number, oneShot: bool)
```
Flags: secret args only when untainted

#### SetUseCenterForOrigin
```lua
SetUseCenterForOrigin(x: bool, y: bool, z: bool)
```
Flags: secret args only when untainted

#### SetYaw
```lua
SetYaw(yaw: number)
```
Flags: secret args only when untainted

#### Show
```lua
Show()
```

#### StopAnimationKit
```lua
StopAnimationKit()
```

#### TryOn
```lua
TryOn(itemLinkOrItemModifiedAppearanceID: cstring, handSlotName: cstring?, spellEnchantmentID: number) -> reason: ItemTryOnReason?
```
Flags: secret args only when untainted

