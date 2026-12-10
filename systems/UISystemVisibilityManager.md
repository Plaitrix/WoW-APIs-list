# UISystemVisibilityManager (`C_SystemVisibilityManager`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SystemVisibilityManager.IsSystemVisible(system)` | visible | ✅ | ✅ |  |

### Signatures

#### C_SystemVisibilityManager.IsSystemVisible
```lua
C_SystemVisibilityManager.IsSystemVisible(system: UISystemType) -> visible: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SYSTEM_VISIBILITY_CHANGED` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### UISystemType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `InGameNavigation` | UISystemType | = 0 |

