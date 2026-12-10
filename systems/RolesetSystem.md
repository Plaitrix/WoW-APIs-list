# RolesetSystem (`C_Roleset`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_Roleset.ApplyRolesetFilters(blockedRolesets, allowedRolesets)` |  | restricted |
| `C_Roleset.GetActiveAllowedRolesets()` | allowedRolesets |  |
| `C_Roleset.GetActiveBlockedRolesets()` | blockedRolesets |  |

### Signatures

#### C_Roleset.ApplyRolesetFilters
> Sets or clears both blocklist and allowlist filters atomically with a single visibility reevaluation. Pass an empty table to clear the corresponding filter. Blocked for tainted callers while in combat lockdown.
```lua
C_Roleset.ApplyRolesetFilters(blockedRolesets: string[], allowedRolesets: string[])
```
Flags: restricted, secret args only when untainted

#### C_Roleset.GetActiveAllowedRolesets
> Returns the rolesets in the currently active allowlist.
```lua
C_Roleset.GetActiveAllowedRolesets() -> allowedRolesets: string[]
```

#### C_Roleset.GetActiveBlockedRolesets
> Returns the rolesets in the currently active blocklist.
```lua
C_Roleset.GetActiveBlockedRolesets() -> blockedRolesets: string[]
```

