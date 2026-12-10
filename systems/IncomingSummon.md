# IncomingSummon (`C_IncomingSummon`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_IncomingSummon.HasIncomingSummon(unit)` | summon | ✅ | ✅ |  |
| `C_IncomingSummon.IncomingSummonStatus(unit)` | status | ✅ | ✅ |  |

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

