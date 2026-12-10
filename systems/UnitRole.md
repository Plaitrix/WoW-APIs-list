# UnitRole (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `AreClassRolesSoftSuggestions()` | result |  |
| `CanShowSetRoleButton()` | result |  |
| `InitiateRolePoll()` | result |  |
| `UnitGetAvailableRoles(unit)` | tank, healer, dps | secret when unit identity restricted |
| `UnitSetRole(unit, [roleStr])` | result | restricted |
| `UnitSetRoleEnum(unit, [role])` | result | restricted |

### Signatures

#### AreClassRolesSoftSuggestions
> If true, UnitGetAvailableRoles results should be treated as suggested role, not hard limits on what role the current player can display as.
```lua
AreClassRolesSoftSuggestions() -> result: bool
```

#### CanShowSetRoleButton
```lua
CanShowSetRoleButton() -> result: bool
```

#### InitiateRolePoll
```lua
InitiateRolePoll() -> result: bool
```

#### UnitGetAvailableRoles
```lua
UnitGetAvailableRoles(unit: UnitToken) -> tank: bool, healer: bool, dps: bool
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitSetRole
```lua
UnitSetRole(unit: UnitToken, roleStr: cstring?) -> result: bool
```
Flags: restricted, secret args only when untainted

#### UnitSetRoleEnum
```lua
UnitSetRoleEnum(unit: UnitToken, role: LFGRole?) -> result: bool
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `ROLE_CHANGED_INFORM` | changedName, fromName, oldRole, newRole |  |
| `ROLE_POLL_BEGIN` | fromName |  |

