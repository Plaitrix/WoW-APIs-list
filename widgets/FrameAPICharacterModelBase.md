# FrameAPICharacterModelBase (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ApplySpellVisualKit(spellVisualKitID, oneShot)` |  | ✅ | ✅ |  |
| `CanSetUnit(unit)` |  | ✅ | ✅ |  |
| `FreezeAnimation(anim, variation, frame)` |  | ✅ | ✅ |  |
| `GetDisplayInfo()` | displayID | ✅ | ✅ |  |
| `GetDoBlend()` | doBlend | ✅ | ✅ |  |
| `GetKeepModelOnHide()` | keepModelOnHide | ✅ | ✅ |  |
| `HasAnimation(anim)` | hasAnimation | ✅ | ✅ |  |
| `PlayAnimKit(animKit, loop)` |  | ✅ | ✅ |  |
| `RefreshCamera()` |  | ✅ | ✅ |  |
| `RefreshUnit()` |  | ✅ | ✅ |  |
| `SetAnimation(anim, [variation])` |  | ✅ | ✅ |  |
| `SetBarberShopAlternateForm()` |  | ✅ | ✅ |  |
| `SetCamDistanceScale(scale)` |  | ✅ | ✅ |  |
| `SetCreature(creatureID, displayID)` |  | ✅ | ✅ |  |
| `SetDisplayInfo(displayID, [mountDisplayID])` |  | ✅ | ✅ |  |
| `SetDoBlend(doBlend)` |  | ✅ | ✅ |  |
| `SetItem(itemID, [appearanceModID], [itemVisualID])` |  | ✅ | ✅ |  |
| `SetItemAppearance(itemAppearanceID, [itemVisualID], [itemSubclass])` |  | ✅ | ✅ |  |
| `SetKeepModelOnHide(keepModelOnHide)` |  | ✅ | ✅ |  |
| `SetPortraitZoom(zoom)` |  | ✅ | ✅ |  |
| `SetRotation(radians, animate)` |  | ✅ | ✅ |  |
| `SetUnit(unit, blend, [useNativeForm])` | success | ✅ | ✅ |  |
| `StopAnimKit()` |  | ✅ | ✅ |  |
| `ZeroCachedCenterXY()` |  | ✅ | ✅ |  |

### Signatures

#### ApplySpellVisualKit
```lua
ApplySpellVisualKit(spellVisualKitID: number, oneShot: bool)
```
Flags: secret args only when untainted

#### CanSetUnit
```lua
CanSetUnit(unit: UnitToken)
```
Flags: secret args only when untainted

#### FreezeAnimation
```lua
FreezeAnimation(anim: AnimationDataEnum, variation: number, frame: number)
```
Flags: secret args only when untainted

#### GetDisplayInfo
```lua
GetDisplayInfo() -> displayID: number
```

#### GetDoBlend
```lua
GetDoBlend() -> doBlend: bool
```

#### GetKeepModelOnHide
```lua
GetKeepModelOnHide() -> keepModelOnHide: bool
```

#### HasAnimation
```lua
HasAnimation(anim: AnimationDataEnum) -> hasAnimation: bool
```
Flags: secret args only when untainted

#### PlayAnimKit
```lua
PlayAnimKit(animKit: number, loop: bool)
```
Flags: secret args only when untainted

#### RefreshCamera
```lua
RefreshCamera()
```

#### RefreshUnit
```lua
RefreshUnit()
```

#### SetAnimation
```lua
SetAnimation(anim: AnimationDataEnum, variation: number?)
```
Flags: secret args only when untainted

#### SetBarberShopAlternateForm
```lua
SetBarberShopAlternateForm()
```

#### SetCamDistanceScale
```lua
SetCamDistanceScale(scale: number)
```
Flags: secret args only when untainted

#### SetCreature
```lua
SetCreature(creatureID: number, displayID: number)
```
Flags: secret args only when untainted

#### SetDisplayInfo
```lua
SetDisplayInfo(displayID: number, mountDisplayID: number?)
```
Flags: secret args only when untainted

#### SetDoBlend
```lua
SetDoBlend(doBlend: bool)
```
Flags: secret args only when untainted

#### SetItem
```lua
SetItem(itemID: number, appearanceModID: number?, itemVisualID: number?)
```
Flags: secret args only when untainted

#### SetItemAppearance
```lua
SetItemAppearance(itemAppearanceID: number, itemVisualID: number?, itemSubclass: ItemWeaponSubclass?)
```
Flags: secret args only when untainted

#### SetKeepModelOnHide
```lua
SetKeepModelOnHide(keepModelOnHide: bool)
```
Flags: secret args only when untainted

#### SetPortraitZoom
```lua
SetPortraitZoom(zoom: number)
```
Flags: secret args only when untainted

#### SetRotation
```lua
SetRotation(radians: number, animate: bool)
```
Flags: secret args only when untainted

#### SetUnit
```lua
SetUnit(unit: UnitToken, blend: bool, useNativeForm: bool?) -> success: bool
```
Flags: secret args only when untainted

#### StopAnimKit
```lua
StopAnimKit()
```

#### ZeroCachedCenterXY
```lua
ZeroCachedCenterXY()
```

