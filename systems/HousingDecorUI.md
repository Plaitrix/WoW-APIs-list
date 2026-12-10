# HousingDecorUI (`C_HousingDecor`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HousingDecor.AnyDecorPlacedInRoom(roomGUID)` | isPlaced | ✅ | ✅ |  |
| `C_HousingDecor.CancelActiveEditing()` |  | ✅ | ✅ |  |
| `C_HousingDecor.CommitDecorMovement()` |  | ✅ | ✅ |  |
| `C_HousingDecor.EnterPreviewState()` |  | ✅ | ✅ |  |
| `C_HousingDecor.ExitPreviewState()` |  | ✅ | ✅ |  |
| `C_HousingDecor.GetAllMaxPlacementBudgets()` | interiorMaxBudgets, exteriorMaxBudgets | ✅ | ✅ |  |
| `C_HousingDecor.GetAllPlacedDecor()` | placedDecor | ✅ | ✅ | restricted |
| `C_HousingDecor.GetAllSpentPlacementBudgets()` | interiorSpentBudgets, exteriorSpentBudgets | ✅ | ✅ |  |
| `C_HousingDecor.GetDecorAssignedPetName(decorGUID)` | name | ✅ | ✅ |  |
| `C_HousingDecor.GetDecorCanAttachPet(decorID)` | canAttachPet | ✅ | ✅ |  |
| `C_HousingDecor.GetDecorHyperlink(decorID)` | hyperLink | ✅ | ✅ |  |
| `C_HousingDecor.GetDecorIcon(decorID)` | icon | ✅ | ✅ |  |
| `C_HousingDecor.GetDecorInstanceInfoForGUID(decorGUID)` | info | ✅ | ✅ |  |
| `C_HousingDecor.GetDecorName(decorID)` | name | ✅ | ✅ |  |
| `C_HousingDecor.GetHoveredDecorInfo()` | info | ✅ | ✅ |  |
| `C_HousingDecor.GetMaxPetPlacementBudget()` | maxBudget | ✅ | ✅ |  |
| `C_HousingDecor.GetMaxPlacementBudget()` | maxBudget | ✅ | ✅ |  |
| `C_HousingDecor.GetNumDecorPlaced()` | numPlaced | ✅ | ✅ |  |
| `C_HousingDecor.GetNumPreviewDecor()` | numDecor | ✅ | ✅ |  |
| `C_HousingDecor.GetSelectedDecorInfo()` | info | ✅ | ✅ |  |
| `C_HousingDecor.GetSpentPetPlacementBudget()` | totalCost | ✅ | ✅ |  |
| `C_HousingDecor.GetSpentPlacementBudget()` | totalCost | ✅ | ✅ |  |
| `C_HousingDecor.HasMaxPlacementBudget()` | hasMaxBudget | ✅ | ✅ |  |
| `C_HousingDecor.IsDecorSelected()` | hasSelectedDecor | ✅ | ✅ |  |
| `C_HousingDecor.IsGridVisible()` | gridVisible | ✅ | ✅ |  |
| `C_HousingDecor.IsHouseExteriorDoorHovered()` | isHouseExteriorDoorHovered | ✅ | ✅ |  |
| `C_HousingDecor.IsHouseExteriorHovered()` | isHouseExteriorHovered | ✅ | ✅ |  |
| `C_HousingDecor.IsHoveringDecor()` | isHoveringDecor | ✅ | ✅ |  |
| `C_HousingDecor.IsModeDisabledForPreviewState(mode)` | isModeDisabled | ✅ | ✅ |  |
| `C_HousingDecor.IsPreviewState()` | isPreviewState | ✅ | ✅ |  |
| `C_HousingDecor.RemovePlacedDecorEntry(decorGUID)` |  | ✅ | ✅ | restricted |
| `C_HousingDecor.RemoveSelectedDecor()` |  | ✅ | ✅ |  |
| `C_HousingDecor.SetGridVisible(gridVisible)` |  | ✅ | ✅ |  |
| `C_HousingDecor.SetPlacedDecorEntryHovered(decorGUID, hovered)` |  | ✅ | ✅ | restricted |
| `C_HousingDecor.SetPlacedDecorEntrySelected(decorGUID, selected)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_HousingDecor.AnyDecorPlacedInRoom
> Returns true if any decor objects are placed in a given room
```lua
C_HousingDecor.AnyDecorPlacedInRoom(roomGUID: WOWGUID) -> isPlaced: bool
```
Flags: secret args only when untainted

#### C_HousingDecor.CancelActiveEditing
> Cancels all in-progress editing of the selected target, which will reset any unsaved changes and deselect the active target
```lua
C_HousingDecor.CancelActiveEditing()
```

#### C_HousingDecor.CommitDecorMovement
> Attempt to save the changes made to the currently selected decor instance
```lua
C_HousingDecor.CommitDecorMovement()
```

#### C_HousingDecor.EnterPreviewState
```lua
C_HousingDecor.EnterPreviewState()
```

#### C_HousingDecor.ExitPreviewState
```lua
C_HousingDecor.ExitPreviewState()
```

#### C_HousingDecor.GetAllMaxPlacementBudgets
> Returns the interior and exterior max decor placement budgets for the current owned house interior or plot; Can be increased via house level
```lua
C_HousingDecor.GetAllMaxPlacementBudgets() -> interiorMaxBudgets: number[]?, exteriorMaxBudgets: number[]?
```

#### C_HousingDecor.GetAllPlacedDecor
> Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked & opened up in the future
```lua
C_HousingDecor.GetAllPlacedDecor() -> placedDecor: HousingDecorInstanceListEntry[]
```
Flags: restricted

#### C_HousingDecor.GetAllSpentPlacementBudgets
> Returns how much of the interior and exterior placement budgets for the current owned house interior or plot's decor budget have been spent
```lua
C_HousingDecor.GetAllSpentPlacementBudgets() -> interiorSpentBudgets: number[]?, exteriorSpentBudgets: number[]?
```

#### C_HousingDecor.GetDecorAssignedPetName
> Returns pet name for the placed decor instance associated with the passed Decor GUID, if there is one
```lua
C_HousingDecor.GetDecorAssignedPetName(decorGUID: WOWGUID) -> name: string?
```
Flags: secret args only when untainted

#### C_HousingDecor.GetDecorCanAttachPet
```lua
C_HousingDecor.GetDecorCanAttachPet(decorID: number) -> canAttachPet: bool
```
Flags: secret args only when untainted

#### C_HousingDecor.GetDecorHyperlink
```lua
C_HousingDecor.GetDecorHyperlink(decorID: number) -> hyperLink: string
```
Flags: secret args only when untainted

#### C_HousingDecor.GetDecorIcon
```lua
C_HousingDecor.GetDecorIcon(decorID: number) -> icon: fileID
```
Flags: secret args only when untainted

#### C_HousingDecor.GetDecorInstanceInfoForGUID
> Returns info for the placed decor instance associated with the passed Decor GUID, if there is one
```lua
C_HousingDecor.GetDecorInstanceInfoForGUID(decorGUID: WOWGUID) -> info: HousingDecorInstanceInfo?
```
Flags: secret args only when untainted

#### C_HousingDecor.GetDecorName
```lua
C_HousingDecor.GetDecorName(decorID: number) -> name: string
```
Flags: secret args only when untainted

#### C_HousingDecor.GetHoveredDecorInfo
> Returns info for the placed decor instance currently being hovered, if there is one
```lua
C_HousingDecor.GetHoveredDecorInfo() -> info: HousingDecorInstanceInfo?
```

#### C_HousingDecor.GetMaxPetPlacementBudget
> Returns the max pet decor placement budget for the current owned house interior or plot
```lua
C_HousingDecor.GetMaxPetPlacementBudget() -> maxBudget: number?
```

#### C_HousingDecor.GetMaxPlacementBudget
> Returns the max decor placement budget for the current owned house interior or plot; Can be increased via house level
```lua
C_HousingDecor.GetMaxPlacementBudget() -> maxBudget: number?
```

#### C_HousingDecor.GetNumDecorPlaced
> Returns the number of individual decor objects placed in the current house or plot; This is NOT the value used in placement budget calculations, see GetSpentPlacementBudget for that
```lua
C_HousingDecor.GetNumDecorPlaced() -> numPlaced: number
```

#### C_HousingDecor.GetNumPreviewDecor
```lua
C_HousingDecor.GetNumPreviewDecor() -> numDecor: number
```

#### C_HousingDecor.GetSelectedDecorInfo
> Returns info for the placed decor instance that's currently selected, if there is one
```lua
C_HousingDecor.GetSelectedDecorInfo() -> info: HousingDecorInstanceInfo?
```

#### C_HousingDecor.GetSpentPetPlacementBudget
> Returns how much of the current owned house interior or plot's pet decor placement budget has been spent
```lua
C_HousingDecor.GetSpentPetPlacementBudget() -> totalCost: number?
```

#### C_HousingDecor.GetSpentPlacementBudget
> Returns how much of the current owned house interior or plot's decor placement budget has been spent; Different kinds of decor take up different budget amounts, so this value isn't an individual decor count, see GetNumDecorPlaced for that
```lua
C_HousingDecor.GetSpentPlacementBudget() -> totalCost: number?
```

#### C_HousingDecor.HasMaxPlacementBudget
> Returns whether there's a max decor placement budget available and active for the current player, in the current house interior or plot
```lua
C_HousingDecor.HasMaxPlacementBudget() -> hasMaxBudget: bool
```

#### C_HousingDecor.IsDecorSelected
> Returns true if a placed decor instance is currently selected
```lua
C_HousingDecor.IsDecorSelected() -> hasSelectedDecor: bool
```

#### C_HousingDecor.IsGridVisible
```lua
C_HousingDecor.IsGridVisible() -> gridVisible: bool
```

#### C_HousingDecor.IsHouseExteriorDoorHovered
> Returns true if the entry door of the house's exterior is currently being hovered
```lua
C_HousingDecor.IsHouseExteriorDoorHovered() -> isHouseExteriorDoorHovered: bool
```

#### C_HousingDecor.IsHouseExteriorHovered
> Returns true if the house's exterior is currently being hovered
```lua
C_HousingDecor.IsHouseExteriorHovered() -> isHouseExteriorHovered: bool
```

#### C_HousingDecor.IsHoveringDecor
> Returns true if a placed decor instance is currently being hovered
```lua
C_HousingDecor.IsHoveringDecor() -> isHoveringDecor: bool
```

#### C_HousingDecor.IsModeDisabledForPreviewState
```lua
C_HousingDecor.IsModeDisabledForPreviewState(mode: HouseEditorMode) -> isModeDisabled: bool
```
Flags: secret args only when untainted

#### C_HousingDecor.IsPreviewState
```lua
C_HousingDecor.IsPreviewState() -> isPreviewState: bool
```

#### C_HousingDecor.RemovePlacedDecorEntry
> Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked & opened up in the future
```lua
C_HousingDecor.RemovePlacedDecorEntry(decorGUID: WOWGUID)
```
Flags: restricted, secret args only when untainted

#### C_HousingDecor.RemoveSelectedDecor
> Attempt to return the currently selected decor instance back to the house chest
```lua
C_HousingDecor.RemoveSelectedDecor()
```

#### C_HousingDecor.SetGridVisible
```lua
C_HousingDecor.SetGridVisible(gridVisible: bool)
```
Flags: secret args only when untainted

#### C_HousingDecor.SetPlacedDecorEntryHovered
> Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked & opened up in the future
```lua
C_HousingDecor.SetPlacedDecorEntryHovered(decorGUID: WOWGUID, hovered: bool)
```
Flags: restricted, secret args only when untainted

#### C_HousingDecor.SetPlacedDecorEntrySelected
> Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked & opened up in the future
```lua
C_HousingDecor.SetPlacedDecorEntrySelected(decorGUID: WOWGUID, selected: bool)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HOUSE_DECOR_ADDED_TO_CHEST` | decorGUID, decorID | ✅ | ✅ |  |
| `HOUSE_EXTERIOR_POSITION_FAILURE` | housingResult | ✅ | ✅ |  |
| `HOUSE_EXTERIOR_POSITION_SUCCESS` |  | ✅ | ✅ |  |
| `HOUSING_DECOR_GRID_VISIBILITY_STATUS_CHANGED` | isGridVisible | ✅ | ✅ |  |
| `HOUSING_DECOR_PLACE_FAILURE` | housingResult | ✅ | ✅ |  |
| `HOUSING_DECOR_PLACE_SUCCESS` | decorGUID, size, isNew, isPreview | ✅ | ✅ |  |
| `HOUSING_DECOR_PREVIEW_STATE_CHANGED` | isPreviewState | ✅ | ✅ |  |
| `HOUSING_DECOR_REMOVED` | decorGUID | ✅ | ✅ |  |
| `HOUSING_DECOR_SELECT_RESPONSE` | result | ✅ | ✅ |  |
| `HOUSING_NEW_DECOR_PLACE_COMPLETE` | decorGUID | ✅ | ✅ |  |
| `HOUSING_NUM_DECOR_PLACED_CHANGED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### HousingDecorInstanceListEntry (Structure)
| Field | Type | Notes |
|---|---|---|
| `decorGUID` | WOWGUID |  |
| `name` | cstring |  |

### LightRadiusIndicatorType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Always` | LightRadiusIndicatorType | = 0 |
| `Overlap` | LightRadiusIndicatorType | = 1 |
| `Never` | LightRadiusIndicatorType | = 2 |

