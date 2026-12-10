# HousingBasicModeUI (`C_HousingBasicMode`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HousingBasicMode.CancelActiveEditing()` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.CommitDecorMovement()` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.CommitHouseExteriorPosition()` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.FinishPlacingNewDecor()` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.GetHoveredDecorInfo()` | info | ✅ | ✅ |  |
| `C_HousingBasicMode.GetSelectedDecorInfo()` | info | ✅ | ✅ |  |
| `C_HousingBasicMode.IsDecorSelected()` | hasSelectedDecor | ✅ | ✅ |  |
| `C_HousingBasicMode.IsFreePlaceEnabled()` | freePlaceEnabled | ✅ | ✅ |  |
| `C_HousingBasicMode.IsGridSnapEnabled()` | isGridSnapEnabled | ✅ | ✅ |  |
| `C_HousingBasicMode.IsGridVisible()` | gridVisible | ✅ | ✅ |  |
| `C_HousingBasicMode.IsHouseExteriorHovered()` | isHouseExteriorHovered | ✅ | ✅ |  |
| `C_HousingBasicMode.IsHouseExteriorSelected()` | isHouseExteriorSelected | ✅ | ✅ |  |
| `C_HousingBasicMode.IsHoveringDecor()` | isHoveringDecor | ✅ | ✅ |  |
| `C_HousingBasicMode.IsPlacingNewDecor()` | hasPendingDecor | ✅ | ✅ |  |
| `C_HousingBasicMode.RemoveSelectedDecor()` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.RotateDecor(rotDegrees)` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.RotateHouseExterior(rotDegrees)` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.SetFreePlaceEnabled(freePlaceEnabled)` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.SetGridSnapEnabled(isGridSnapEnabled)` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.SetGridVisible(gridVisible)` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.StartPlacingNewDecor(catalogEntryVariantID)` |  | ✅ | ✅ |  |
| `C_HousingBasicMode.StartPlacingPreviewDecor(decorRecordID, [bundleCatalogShopProductID])` |  | ✅ | ✅ |  |

### Signatures

#### C_HousingBasicMode.CancelActiveEditing
> Cancels all in-progress editing of the selected target, which will reset any unsaved changes and deselect the active target; Un-placed decor will be returned to the house chest
```lua
C_HousingBasicMode.CancelActiveEditing()
```

#### C_HousingBasicMode.CommitDecorMovement
> Attempt to save the changes made to the currently selected decor instance
```lua
C_HousingBasicMode.CommitDecorMovement()
```

#### C_HousingBasicMode.CommitHouseExteriorPosition
> Attempt to save the changes made to the House Exterior's position within the plot
```lua
C_HousingBasicMode.CommitHouseExteriorPosition()
```

#### C_HousingBasicMode.FinishPlacingNewDecor
```lua
C_HousingBasicMode.FinishPlacingNewDecor()
```

#### C_HousingBasicMode.GetHoveredDecorInfo
> Returns info for the placed decor instance currently being hovered, if there is one
```lua
C_HousingBasicMode.GetHoveredDecorInfo() -> info: HousingDecorInstanceInfo?
```

#### C_HousingBasicMode.GetSelectedDecorInfo
> Returns info for the decor instance that's currently selected, if there is one
```lua
C_HousingBasicMode.GetSelectedDecorInfo() -> info: HousingDecorInstanceInfo?
```

#### C_HousingBasicMode.IsDecorSelected
> Returns true if a decor instance is currently selected and being dragged
```lua
C_HousingBasicMode.IsDecorSelected() -> hasSelectedDecor: bool
```

#### C_HousingBasicMode.IsFreePlaceEnabled
> When free place is enabled, collision checks while dragging decor/the house exterior are ignored
```lua
C_HousingBasicMode.IsFreePlaceEnabled() -> freePlaceEnabled: bool
```

#### C_HousingBasicMode.IsGridSnapEnabled
```lua
C_HousingBasicMode.IsGridSnapEnabled() -> isGridSnapEnabled: bool
```

#### C_HousingBasicMode.IsGridVisible
```lua
C_HousingBasicMode.IsGridVisible() -> gridVisible: bool
```

#### C_HousingBasicMode.IsHouseExteriorHovered
> Returns true if the house's exterior is currently being hovered
```lua
C_HousingBasicMode.IsHouseExteriorHovered() -> isHouseExteriorHovered: bool
```

#### C_HousingBasicMode.IsHouseExteriorSelected
> Returns true if the house's exterior is currently selected and being moved
```lua
C_HousingBasicMode.IsHouseExteriorSelected() -> isHouseExteriorSelected: bool
```

#### C_HousingBasicMode.IsHoveringDecor
> Returns true if a placed decor instance is currently being hovered
```lua
C_HousingBasicMode.IsHoveringDecor() -> isHoveringDecor: bool
```

#### C_HousingBasicMode.IsPlacingNewDecor
```lua
C_HousingBasicMode.IsPlacingNewDecor() -> hasPendingDecor: bool
```

#### C_HousingBasicMode.RemoveSelectedDecor
> Attempt to return the currently selected decor instance back to the house chest
```lua
C_HousingBasicMode.RemoveSelectedDecor()
```

#### C_HousingBasicMode.RotateDecor
> Rotates the currently selected decor along a single axis; For wall decor, rotates such that the object stays flat against its current wall; For all other decor, rotates around the Z (vertical) axis
```lua
C_HousingBasicMode.RotateDecor(rotDegrees: number)
```
Flags: secret args only when untainted

#### C_HousingBasicMode.RotateHouseExterior
> Rotates the House Exterior around the Z (vertical) axis
```lua
C_HousingBasicMode.RotateHouseExterior(rotDegrees: number)
```
Flags: secret args only when untainted

#### C_HousingBasicMode.SetFreePlaceEnabled
> Set whether free place is enabled; When free place is enabled, collision checks while dragging decor/the house exterior are ignored
```lua
C_HousingBasicMode.SetFreePlaceEnabled(freePlaceEnabled: bool)
```
Flags: secret args only when untainted

#### C_HousingBasicMode.SetGridSnapEnabled
```lua
C_HousingBasicMode.SetGridSnapEnabled(isGridSnapEnabled: bool)
```
Flags: secret args only when untainted

#### C_HousingBasicMode.SetGridVisible
```lua
C_HousingBasicMode.SetGridVisible(gridVisible: bool)
```
Flags: secret args only when untainted

#### C_HousingBasicMode.StartPlacingNewDecor
```lua
C_HousingBasicMode.StartPlacingNewDecor(catalogEntryVariantID: HousingCatalogEntryVariantID)
```
Flags: secret args only when untainted

#### C_HousingBasicMode.StartPlacingPreviewDecor
```lua
C_HousingBasicMode.StartPlacingPreviewDecor(decorRecordID: number, bundleCatalogShopProductID: number?)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HOUSING_BASIC_MODE_HOVERED_TARGET_CHANGED` | hasHoveredTarget, targetType | ✅ | ✅ |  |
| `HOUSING_BASIC_MODE_PLACEMENT_FLAGS_UPDATED` | targetType, activeFlags | ✅ | ✅ |  |
| `HOUSING_BASIC_MODE_SELECTED_TARGET_CHANGED` | hasSelectedTarget, targetType, isPreview | ✅ | ✅ |  |
| `HOUSING_DECOR_FREE_PLACE_STATUS_CHANGED` | isFreePlaceEnabled | ✅ | ✅ |  |
| `HOUSING_DECOR_GRID_SNAP_OCCURRED` |  | ✅ | ✅ |  |
| `HOUSING_DECOR_GRID_SNAP_STATUS_CHANGED` | isGridSnapEnabled | ✅ | ✅ |  |

## Tables (enums and structures)

### HousingBasicModeTargetType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | HousingBasicModeTargetType | = 0 |
| `Decor` | HousingBasicModeTargetType | = 1 |
| `House` | HousingBasicModeTargetType | = 2 |

