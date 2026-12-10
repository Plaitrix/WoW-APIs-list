# WoWHackCharacterStats (`C_WoWHackCharacterStats`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❌ no

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_WoWHackCharacterStats.AddPendingStatPointsFromConfig(configID)` |  |  |
| `C_WoWHackCharacterStats.ClearPendingStatPoints()` |  |  |
| `C_WoWHackCharacterStats.GetStatPointsBySpellID(spellID)` | estimatedPoints |  |
| `C_WoWHackCharacterStats.GetStatPointsChangeBySpellID(statSpellID, increaseSpellID)` | estimatedPointsChange |  |

### Signatures

#### C_WoWHackCharacterStats.AddPendingStatPointsFromConfig
> Call right after C_Traits.CommitConfig succeeds. Predicts stat point increases from the config's staged purchases until the server updates the stat auras.
```lua
C_WoWHackCharacterStats.AddPendingStatPointsFromConfig(configID: number)
```
Flags: secret args only when untainted

#### C_WoWHackCharacterStats.ClearPendingStatPoints
> Discards predicted stat point increases, e.g. when a trait commit fails.
```lua
C_WoWHackCharacterStats.ClearPendingStatPoints()
```

#### C_WoWHackCharacterStats.GetStatPointsBySpellID
```lua
C_WoWHackCharacterStats.GetStatPointsBySpellID(spellID: number) -> estimatedPoints: number
```
Flags: secret args only when untainted

#### C_WoWHackCharacterStats.GetStatPointsChangeBySpellID
```lua
C_WoWHackCharacterStats.GetStatPointsChangeBySpellID(statSpellID: number, increaseSpellID: number) -> estimatedPointsChange: number
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `WOW_HACK_STAT_POINTS_CHANGED` |  | unique |

