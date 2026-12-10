# IncomingSummon (`C_IncomingSummon`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_IncomingSummon.HasIncomingSummon(unit)` | summon |  |
| `C_IncomingSummon.IncomingSummonStatus(unit)` | status |  |

### Signatures

#### C_IncomingSummon.HasIncomingSummon
```lua
C_IncomingSummon.HasIncomingSummon(unit: UnitToken) -> summon: bool
```
Flags: secret args only when untainted

#### C_IncomingSummon.IncomingSummonStatus
```lua
C_IncomingSummon.IncomingSummonStatus(unit: UnitToken) -> status: SummonStatus
```
Flags: secret args only when untainted

## Tables (enums and structures)

### SummonStatus (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | SummonStatus | = 0 |
| `Pending` | SummonStatus | = 1 |
| `Accepted` | SummonStatus | = 2 |
| `Declined` | SummonStatus | = 3 |

