# WoWHackCharacterStats (`C_WoWHackCharacterStats`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ❌ not in Forever

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_WoWHackCharacterStats.AddPendingStatPointsFromConfig(configID)` |  | ✅ | ❌ |  |
| `C_WoWHackCharacterStats.ClearPendingStatPoints()` |  | ✅ | ❌ |  |
| `C_WoWHackCharacterStats.GetStatPointsBySpellID(spellID)` | estimatedPoints | ✅ | ❌ |  |
| `C_WoWHackCharacterStats.GetStatPointsChangeBySpellID(statSpellID, increaseSpellID)` | estimatedPointsChange | ✅ | ❌ |  |

### Signatures

#### C_WoWHackCharacterStats.AddPendingStatPointsFromConfig
> Call right after C_Traits.CommitConfig succeeds. Predicts stat point increases from the config's staged purchases until the server updates the stat auras.
```lua
C_WoWHackCharacterStats.AddPendingStatPointsFromConfig(configID: number)
```
Not in Forever.
Flags: secret args only when untainted

#### C_WoWHackCharacterStats.ClearPendingStatPoints
> Discards predicted stat point increases, e.g. when a trait commit fails.
```lua
C_WoWHackCharacterStats.ClearPendingStatPoints()
```
Not in Forever.

#### C_WoWHackCharacterStats.GetStatPointsBySpellID
```lua
C_WoWHackCharacterStats.GetStatPointsBySpellID(spellID: number) -> estimatedPoints: number
```
Not in Forever.
Flags: secret args only when untainted

#### C_WoWHackCharacterStats.GetStatPointsChangeBySpellID
```lua
C_WoWHackCharacterStats.GetStatPointsChangeBySpellID(statSpellID: number, increaseSpellID: number) -> estimatedPointsChange: number
```
Not in Forever.
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `WOW_HACK_STAT_POINTS_CHANGED` |  | ✅ | ❌ | unique |

