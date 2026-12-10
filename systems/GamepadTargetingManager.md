# GamepadTargetingManager (`C_GamepadTargeting`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_GamepadTargeting.Disable()` | targetAlreadySelected |  |
| `C_GamepadTargeting.Enable()` |  |  |
| `C_GamepadTargeting.SetFilter(filter)` |  |  |

### Signatures

#### C_GamepadTargeting.Disable
```lua
C_GamepadTargeting.Disable() -> targetAlreadySelected: bool
```

#### C_GamepadTargeting.Enable
```lua
C_GamepadTargeting.Enable()
```

#### C_GamepadTargeting.SetFilter
```lua
C_GamepadTargeting.SetFilter(filter: GamepadTargetingFilters)
```
Flags: secret args only when untainted

## Tables (enums and structures)

### GamepadTargetingFilters (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Hostile` | GamepadTargetingFilters | = 0 |
| `Friendly` | GamepadTargetingFilters | = 1 |
| `All` | GamepadTargetingFilters | = 2 |

