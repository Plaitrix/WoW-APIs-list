# GamepadTargetingManager (`C_GamepadTargeting`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_GamepadTargeting.Disable()` | targetAlreadySelected | ✅ | ✅ |  |
| `C_GamepadTargeting.Enable()` |  | ✅ | ✅ |  |
| `C_GamepadTargeting.SetFilter(filter)` |  | ✅ | ✅ |  |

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

