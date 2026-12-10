# CombatText (`C_CombatText`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CombatText.GetActiveUnit()` | unitTarget | ✅ | ✅ |  |
| `C_CombatText.GetCurrentEventInfo()` |  | ✅ | ✅ | secret returns |
| `C_CombatText.SetActiveUnit(unitToken)` |  | ✅ | ✅ |  |

### Signatures

#### C_CombatText.GetActiveUnit
```lua
C_CombatText.GetActiveUnit() -> unitTarget: string
```

#### C_CombatText.GetCurrentEventInfo
```lua
C_CombatText.GetCurrentEventInfo()
```
Flags: secret returns

#### C_CombatText.SetActiveUnit
```lua
C_CombatText.SetActiveUnit(unitToken: UnitToken)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `COMBAT_TEXT_UPDATE` | combatTextType | ✅ | ✅ |  |

