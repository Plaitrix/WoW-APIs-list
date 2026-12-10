# AssistedCombat (`C_AssistedCombat`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AssistedCombat.GetActionSpell()` | spellID | ✅ | ✅ |  |
| `C_AssistedCombat.GetNextCastSpell(checkForVisibleButton)` | spellID | ✅ | ✅ |  |
| `C_AssistedCombat.GetRotationSpells()` | spellIDs | ✅ | ✅ |  |
| `C_AssistedCombat.IsAvailable()` | isAvailable, failureReason | ✅ | ✅ |  |

### Signatures

#### C_AssistedCombat.GetActionSpell
```lua
C_AssistedCombat.GetActionSpell() -> spellID: number?
```

#### C_AssistedCombat.GetNextCastSpell
```lua
C_AssistedCombat.GetNextCastSpell(checkForVisibleButton: bool) -> spellID: number?
```
Flags: secret args only when untainted

#### C_AssistedCombat.GetRotationSpells
```lua
C_AssistedCombat.GetRotationSpells() -> spellIDs: number[]
```

#### C_AssistedCombat.IsAvailable
```lua
C_AssistedCombat.IsAvailable() -> isAvailable: bool, failureReason: string
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ASSISTED_COMBAT_ACTION_SPELL_CAST` |  | ✅ | ✅ |  |

