# DuelInfo (`C_DuelInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_DuelInfo.GetDuelerInfo()` | duelerGuid, realLevel | ✅ | ❌ |  |

### Signatures

#### C_DuelInfo.GetDuelerInfo
```lua
C_DuelInfo.GetDuelerInfo() -> duelerGuid: WOWGUID, realLevel: number
```
Not in Forever.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `DUEL_FINISHED` |  | ✅ | ✅ |  |
| `DUEL_INBOUNDS` |  | ✅ | ✅ |  |
| `DUEL_OUTOFBOUNDS` |  | ✅ | ✅ |  |
| `DUEL_REQUESTED` | playerName | ✅ | ✅ |  |
| `DUEL_TO_THE_DEATH_REQUESTED` | playerName | ✅ | ✅ |  |

