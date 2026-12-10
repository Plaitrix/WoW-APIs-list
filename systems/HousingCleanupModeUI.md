# HousingCleanupModeUI (`C_HousingCleanupMode`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_HousingCleanupMode.GetHoveredDecorInfo()` | info |  |
| `C_HousingCleanupMode.IsHoveringDecor()` | isHoveringDecor |  |
| `C_HousingCleanupMode.RemoveSelectedDecor()` |  |  |

### Signatures

#### C_HousingCleanupMode.GetHoveredDecorInfo
```lua
C_HousingCleanupMode.GetHoveredDecorInfo() -> info: HousingDecorInstanceInfo?
```

#### C_HousingCleanupMode.IsHoveringDecor
```lua
C_HousingCleanupMode.IsHoveringDecor() -> isHoveringDecor: bool
```

#### C_HousingCleanupMode.RemoveSelectedDecor
```lua
C_HousingCleanupMode.RemoveSelectedDecor()
```

## Events

| Event | Payload | Notes |
|---|---|---|
| `HOUSING_CLEANUP_MODE_HOVERED_TARGET_CHANGED` | hasHoveredTarget, targetType |  |
| `HOUSING_CLEANUP_MODE_TARGET_SELECTED` |  |  |

## Tables (enums and structures)

### HousingCleanupModeTargetType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | HousingCleanupModeTargetType | = 0 |
| `Decor` | HousingCleanupModeTargetType | = 1 |
| `HouseExterior` | HousingCleanupModeTargetType | = 2 |

