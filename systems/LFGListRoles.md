# LFGListRoles (`C_LFGListRoles`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LFGListRoles.GetRoles()` | roles | ✅ | ✅ |  |
| `C_LFGListRoles.GetSavedRoles()` | roles | ✅ | ✅ |  |
| `C_LFGListRoles.SetRoles(roles, limitToClassRoles)` | success | ✅ | ✅ |  |

### Signatures

#### C_LFGListRoles.GetRoles
```lua
C_LFGListRoles.GetRoles() -> roles: LFGRoles
```

#### C_LFGListRoles.GetSavedRoles
```lua
C_LFGListRoles.GetSavedRoles() -> roles: LFGRoles
```

#### C_LFGListRoles.SetRoles
```lua
C_LFGListRoles.SetRoles(roles: LFGRoles, limitToClassRoles: bool) -> success: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `LFG_LIST_ROLE_UPDATE` |  | ✅ | ✅ |  |

