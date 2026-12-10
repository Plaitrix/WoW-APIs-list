# CombatText (`C_CombatText`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_CombatText.GetActiveUnit()` | unitTarget |  |
| `C_CombatText.GetCurrentEventInfo()` |  | secret returns |
| `C_CombatText.SetActiveUnit(unitToken)` |  |  |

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

| Event | Payload | Notes |
|---|---|---|
| `COMBAT_TEXT_UPDATE` | combatTextType |  |

