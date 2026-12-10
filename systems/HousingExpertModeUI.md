# HousingExpertModeUI (`C_HousingExpertMode`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HousingExpertMode.CancelActiveEditing()` |  | ✅ | ✅ |  |
| `C_HousingExpertMode.CommitDecorMovement()` |  | ✅ | ✅ |  |
| `C_HousingExpertMode.CommitHouseExteriorPosition()` |  | ✅ | ✅ |  |
| `C_HousingExpertMode.GetHoveredDecorInfo()` | info | ✅ | ✅ |  |
| `C_HousingExpertMode.GetPrecisionSubmode()` | activeSubMode | ✅ | ✅ |  |
| `C_HousingExpertMode.GetPrecisionSubmodeRestriction(subMode)` | restriction | ✅ | ✅ |  |
| `C_HousingExpertMode.GetSelectedDecorInfo()` | info | ✅ | ✅ |  |
| `C_HousingExpertMode.IsDecorSelected()` | hasSelectedDecor | ✅ | ✅ |  |
| `C_HousingExpertMode.IsGridVisible()` | gridVisible | ✅ | ✅ |  |
| `C_HousingExpertMode.IsHouseExteriorHovered()` | isHouseExteriorHovered | ✅ | ✅ |  |
| `C_HousingExpertMode.IsHouseExteriorSelected()` | isHouseExteriorSelected | ✅ | ✅ |  |
| `C_HousingExpertMode.IsHoveringDecor()` | isHoveringDecor | ✅ | ✅ |  |
| `C_HousingExpertMode.RemoveSelectedDecor()` |  | ✅ | ✅ |  |
| `C_HousingExpertMode.ResetPrecisionChanges(activeSubmodeOnly)` |  | ✅ | ✅ |  |
| `C_HousingExpertMode.SelectNextRotationAxis()` |  | ✅ | ✅ |  |
| `C_HousingExpertMode.SetGridVisible(gridVisible)` |  | ✅ | ✅ |  |
| `C_HousingExpertMode.SetPrecisionIncrementingActive(incrementType, active)` |  | ✅ | ✅ |  |
| `C_HousingExpertMode.SetPrecisionSubmode(subMode)` |  | ✅ | ✅ |  |

### Signatures

#### C_HousingExpertMode.CancelActiveEditing
> Cancels all in-progress editing of the selected target, which will reset any unsaved changes and deselect the active target; Will not reset any already-applied changes
```lua
C_HousingExpertMode.CancelActiveEditing()
```

#### C_HousingExpertMode.CommitDecorMovement
> Attempt to save the changes made to the currently selected decor instance
```lua
C_HousingExpertMode.CommitDecorMovement()
```

#### C_HousingExpertMode.CommitHouseExteriorPosition
> Attempt to save the changes made to the House Exterior's position within the plot
```lua
C_HousingExpertMode.CommitHouseExteriorPosition()
```

#### C_HousingExpertMode.GetHoveredDecorInfo
> Returns info for the placed decor instance currently being hovered, if there is one
```lua
C_HousingExpertMode.GetHoveredDecorInfo() -> info: HousingDecorInstanceInfo?
```

#### C_HousingExpertMode.GetPrecisionSubmode
> Returns the currently active Expert submode, if there is one
```lua
C_HousingExpertMode.GetPrecisionSubmode() -> activeSubMode: HousingPrecisionSubmode?
```

#### C_HousingExpertMode.GetPrecisionSubmodeRestriction
> Returns the type of restriction currently active on the submode; Will return HousingExpertSubmodeRestriction:None if submode is not currently restricted
```lua
C_HousingExpertMode.GetPrecisionSubmodeRestriction(subMode: HousingPrecisionSubmode) -> restriction: HousingExpertSubmodeRestriction
```
Flags: secret args only when untainted

#### C_HousingExpertMode.GetSelectedDecorInfo
> Returns info for the placed decor instance that's currently selected, if there is one
```lua
C_HousingExpertMode.GetSelectedDecorInfo() -> info: HousingDecorInstanceInfo?
```

#### C_HousingExpertMode.IsDecorSelected
> Returns true if a placed decor instance is currently selected
```lua
C_HousingExpertMode.IsDecorSelected() -> hasSelectedDecor: bool
```

#### C_HousingExpertMode.IsGridVisible
```lua
C_HousingExpertMode.IsGridVisible() -> gridVisible: bool
```

#### C_HousingExpertMode.IsHouseExteriorHovered
> Returns true if the house's exterior is currently being hovered
```lua
C_HousingExpertMode.IsHouseExteriorHovered() -> isHouseExteriorHovered: bool
```

#### C_HousingExpertMode.IsHouseExteriorSelected
> Returns true if the house's exterior is currently selected
```lua
C_HousingExpertMode.IsHouseExteriorSelected() -> isHouseExteriorSelected: bool
```

#### C_HousingExpertMode.IsHoveringDecor
> Returns true if a placed decor instance is currently being hovered
```lua
C_HousingExpertMode.IsHoveringDecor() -> isHoveringDecor: bool
```

#### C_HousingExpertMode.RemoveSelectedDecor
> Attempt to return the currently selected decor instance back to the house chest
```lua
C_HousingExpertMode.RemoveSelectedDecor()
```

#### C_HousingExpertMode.ResetPrecisionChanges
> Reset the selected target's transform back to default values; This is NOT an undo, meaning it will completely reset the transform value to default, NOT just recently-made changes
```lua
C_HousingExpertMode.ResetPrecisionChanges(activeSubmodeOnly: bool)
```
Flags: secret args only when untainted

#### C_HousingExpertMode.SelectNextRotationAxis
> In the rotation submode, swaps the selected axis to the next available one, in order of X -> Y -> Z (wrapping back around to X again, etc); If no axis is selected, selects the first available one, also in that order
```lua
C_HousingExpertMode.SelectNextRotationAxis()
```

#### C_HousingExpertMode.SetGridVisible
```lua
C_HousingExpertMode.SetGridVisible(gridVisible: bool)
```
Flags: secret args only when untainted

#### C_HousingExpertMode.SetPrecisionIncrementingActive
> Sets a specific type of incremental change active or inactive; Whilever that type is active and target stays selected, incremental changes of that type will continue to be made every frame
```lua
C_HousingExpertMode.SetPrecisionIncrementingActive(incrementType: HousingIncrementType, active: bool)
```
Flags: secret args only when untainted

#### C_HousingExpertMode.SetPrecisionSubmode
> Activate a specific Expert submode
```lua
C_HousingExpertMode.SetPrecisionSubmode(subMode: HousingPrecisionSubmode)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HOUSING_DECOR_PRECISION_MANIPULATION_EVENT` | event | ✅ | ✅ |  |
| `HOUSING_DECOR_PRECISION_MANIPULATION_STATUS_CHANGED` | isManipulatingSelection | ✅ | ✅ |  |
| `HOUSING_DECOR_PRECISION_SUBMODE_CHANGED` | activeSubmode | ✅ | ✅ |  |
| `HOUSING_EXPERT_MODE_HOVERED_TARGET_CHANGED` | hasHoveredTarget, targetType | ✅ | ✅ |  |
| `HOUSING_EXPERT_MODE_PLACEMENT_FLAGS_UPDATED` | targetType, activeFlags | ✅ | ✅ |  |
| `HOUSING_EXPERT_MODE_SELECTED_TARGET_CHANGED` | hasSelectedTarget, targetType | ✅ | ✅ |  |

## Tables (enums and structures)

### HousingExpertModeTargetType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | HousingExpertModeTargetType | = 0 |
| `Decor` | HousingExpertModeTargetType | = 1 |
| `House` | HousingExpertModeTargetType | = 2 |

### HousingExpertSubmodeRestriction (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | HousingExpertSubmodeRestriction | = 0 |
| `NotInExpertMode` | HousingExpertSubmodeRestriction | = 1 |
| `NoHouseExteriorScale` | HousingExpertSubmodeRestriction | = 2 |
| `NoWMOScale` | HousingExpertSubmodeRestriction | = 3 |

### HousingIncrementType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Left` | HousingIncrementType | = 1 |
| `Right` | HousingIncrementType | = 2 |
| `Forward` | HousingIncrementType | = 4 |
| `Back` | HousingIncrementType | = 8 |
| `Up` | HousingIncrementType | = 16 |
| `Down` | HousingIncrementType | = 32 |
| `RotateLeft` | HousingIncrementType | = 64 |
| `RotateRight` | HousingIncrementType | = 128 |
| `ScaleUp` | HousingIncrementType | = 256 |
| `ScaleDown` | HousingIncrementType | = 512 |

### HousingPrecisionSubmode (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Translate` | HousingPrecisionSubmode | = 0 |
| `Rotate` | HousingPrecisionSubmode | = 1 |
| `Scale` | HousingPrecisionSubmode | = 2 |

