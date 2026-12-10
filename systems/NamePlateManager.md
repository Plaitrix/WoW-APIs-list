# NamePlateManager (`C_NamePlateManager`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_NamePlateManager.GetNamePlateHitTestInsets(type)` | left, right, top, bottom | ✅ | ✅ |  |
| `C_NamePlateManager.IsNamePlateUnitBehindCamera(unitToken)` | isBehindCamera | ✅ | ✅ |  |
| `C_NamePlateManager.SetNamePlateHitTestInsets(type, left, right, top, bottom)` |  | ✅ | ✅ | no secret args, restricted |
| `C_NamePlateManager.SetNamePlateSimplified(unitToken, isSimplified)` |  | ✅ | ✅ |  |

### Signatures

#### C_NamePlateManager.GetNamePlateHitTestInsets
> Returns the values used to adjust the hit testing area for nameplates.
```lua
C_NamePlateManager.GetNamePlateHitTestInsets(type: NamePlateType) -> left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit
```
Flags: secret args only when untainted

#### C_NamePlateManager.IsNamePlateUnitBehindCamera
> Returns whether the unit to which the nameplate is attached is behind the player's camera.
```lua
C_NamePlateManager.IsNamePlateUnitBehindCamera(unitToken: UnitTokenNamePlate) -> isBehindCamera: bool
```
Flags: secret args only when untainted

#### C_NamePlateManager.SetNamePlateHitTestInsets
> Provide values to adjust the hit testing area for nameplates. Positive values will decrease the hit test area, negative values will increase it. Note that all hit testing is clamped to the bounds of the nameplate and can not be moved outside it.
```lua
C_NamePlateManager.SetNamePlateHitTestInsets(type: NamePlateType, left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit)
```
Flags: no secret args, restricted

#### C_NamePlateManager.SetNamePlateSimplified
> Set whether the nameplate attached to a unit is considered simplified, which can change the way it's displayed.
```lua
C_NamePlateManager.SetNamePlateSimplified(unitToken: UnitTokenNamePlate, isSimplified: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `FORBIDDEN_NAME_PLATE_CREATED` | namePlateFrame | ✅ | ✅ |  |
| `FORBIDDEN_NAME_PLATE_UNIT_ADDED` | unitToken | ✅ | ✅ |  |
| `FORBIDDEN_NAME_PLATE_UNIT_REMOVED` | unitToken | ✅ | ✅ |  |
| `NAME_PLATE_CREATED` | namePlateFrame | ✅ | ✅ |  |
| `NAME_PLATE_UNIT_ADDED` | unitToken | ✅ | ✅ |  |
| `NAME_PLATE_UNIT_BEHIND_CAMERA_CHANGED` | unitTarget, isBehindCamera | ✅ | ✅ |  |
| `NAME_PLATE_UNIT_REMOVED` | unitToken | ✅ | ✅ |  |

