# UISystemVisibilityManager (`C_SystemVisibilityManager`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_SystemVisibilityManager.IsSystemVisible(system)` | visible |  |

### Signatures

#### C_SystemVisibilityManager.IsSystemVisible
```lua
C_SystemVisibilityManager.IsSystemVisible(system: UISystemType) -> visible: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `SYSTEM_VISIBILITY_CHANGED` |  | unique |

## Tables (enums and structures)

### UISystemType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `InGameNavigation` | UISystemType | = 0 |

