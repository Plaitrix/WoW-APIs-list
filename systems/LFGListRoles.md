# LFGListRoles (`C_LFGListRoles`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_LFGListRoles.GetRoles()` | roles |  |
| `C_LFGListRoles.GetSavedRoles()` | roles |  |
| `C_LFGListRoles.SetRoles(roles, limitToClassRoles)` | success |  |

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

| Event | Payload | Notes |
|---|---|---|
| `LFG_LIST_ROLE_UPDATE` |  |  |

