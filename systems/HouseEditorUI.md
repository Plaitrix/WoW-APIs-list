# HouseEditorUI (`C_HouseEditor`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HouseEditor.ActivateHouseEditorMode(editMode)` | result | ✅ | ✅ |  |
| `C_HouseEditor.EnterHouseEditor()` | result | ✅ | ✅ |  |
| `C_HouseEditor.GetActiveHouseEditorMode()` | editMode | ✅ | ✅ |  |
| `C_HouseEditor.GetHouseEditorAvailability()` | result | ✅ | ✅ |  |
| `C_HouseEditor.GetHouseEditorModeAvailability(editMode)` | result | ✅ | ✅ |  |
| `C_HouseEditor.GetHouseEditorPlayerType()` | playerType | ✅ | ✅ |  |
| `C_HouseEditor.IsHouseEditorActive()` | isEditorActive | ✅ | ✅ |  |
| `C_HouseEditor.IsHouseEditorModeActive(editMode)` | isModeActive | ✅ | ✅ |  |
| `C_HouseEditor.IsHouseEditorStatusAvailable()` | editorStatusAvailable | ✅ | ✅ |  |
| `C_HouseEditor.LeaveHouseEditor()` |  | ✅ | ✅ |  |

### Signatures

#### C_HouseEditor.ActivateHouseEditorMode
> Attempts switch the House Editor to a specific House Editor mode
```lua
C_HouseEditor.ActivateHouseEditorMode(editMode: HouseEditorMode) -> result: HousingResult
```
Flags: secret args only when untainted

#### C_HouseEditor.EnterHouseEditor
> Attempts to open the House Editor to the default House Editor mode
```lua
C_HouseEditor.EnterHouseEditor() -> result: HousingResult
```

#### C_HouseEditor.GetActiveHouseEditorMode
```lua
C_HouseEditor.GetActiveHouseEditorMode() -> editMode: HouseEditorMode
```

#### C_HouseEditor.GetHouseEditorAvailability
> Returns the availability state of the House Editor overall
```lua
C_HouseEditor.GetHouseEditorAvailability() -> result: HousingResult
```

#### C_HouseEditor.GetHouseEditorModeAvailability
> Returns the availability of a specific House Editor mode
```lua
C_HouseEditor.GetHouseEditorModeAvailability(editMode: HouseEditorMode) -> result: HousingResult
```
Flags: secret args only when untainted

#### C_HouseEditor.GetHouseEditorPlayerType
```lua
C_HouseEditor.GetHouseEditorPlayerType() -> playerType: HouseEditorPlayerType
```

#### C_HouseEditor.IsHouseEditorActive
> Returns whether the House Editor is active, in any mode
```lua
C_HouseEditor.IsHouseEditorActive() -> isEditorActive: bool
```

#### C_HouseEditor.IsHouseEditorModeActive
> Returns whether the specific House Editor mode is active
```lua
C_HouseEditor.IsHouseEditorModeActive(editMode: HouseEditorMode) -> isModeActive: bool
```
Flags: secret args only when untainted

#### C_HouseEditor.IsHouseEditorStatusAvailable
> Returns true if the HouseEditor currently able process mode availability and switching; May be false if not in a house or plot, or while waiting to get house settings back from the server
```lua
C_HouseEditor.IsHouseEditorStatusAvailable() -> editorStatusAvailable: bool
```

#### C_HouseEditor.LeaveHouseEditor
```lua
C_HouseEditor.LeaveHouseEditor()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HOUSE_EDITOR_AVAILABILITY_CHANGED` |  | ✅ | ✅ |  |
| `HOUSE_EDITOR_MODE_CHANGED` | currentEditMode | ✅ | ✅ |  |
| `HOUSE_EDITOR_MODE_CHANGE_FAILURE` | result | ✅ | ✅ |  |

## Tables (enums and structures)

### HouseEditorPlayerType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | HouseEditorPlayerType | = 0; Not in a house or plot, or at one without even sufficient visiting permissions |
| `Owner` | HouseEditorPlayerType | = 1; Owner of the current house or plot |
| `Visitor` | HouseEditorPlayerType | = 2; A visitor of the current house or plot |

