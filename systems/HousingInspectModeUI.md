# HousingInspectModeUI (`C_HousingInspectMode`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_HousingInspectMode.EnterInspectMode()` |  |  |
| `C_HousingInspectMode.ExitInspectMode()` |  |  |
| `C_HousingInspectMode.GetHoveredDecorGUID()` | decorGUID |  |
| `C_HousingInspectMode.IsHoveringDecor()` | isHoveringDecor |  |
| `C_HousingInspectMode.IsInInspectMode()` | isInInspectMode |  |

### Signatures

#### C_HousingInspectMode.EnterInspectMode
> Enters inspect mode, enabling decor inspection
```lua
C_HousingInspectMode.EnterInspectMode()
```

#### C_HousingInspectMode.ExitInspectMode
> Exits inspect mode, disabling decor inspection
```lua
C_HousingInspectMode.ExitInspectMode()
```

#### C_HousingInspectMode.GetHoveredDecorGUID
> Returns the GUID of the decor instance currently being hovered, if there is one
```lua
C_HousingInspectMode.GetHoveredDecorGUID() -> decorGUID: WOWGUID
```

#### C_HousingInspectMode.IsHoveringDecor
> Returns true if a decor instance is currently being hovered in inspect mode
```lua
C_HousingInspectMode.IsHoveringDecor() -> isHoveringDecor: bool
```

#### C_HousingInspectMode.IsInInspectMode
> Returns true if the player is currently in inspect mode
```lua
C_HousingInspectMode.IsInInspectMode() -> isInInspectMode: bool
```

## Events

| Event | Payload | Notes |
|---|---|---|
| `HOUSING_INSPECT_MODE_DECOR_HOVERED_CHANGED` |  |  |
| `HOUSING_INSPECT_MODE_STATE_UPDATED` |  |  |

