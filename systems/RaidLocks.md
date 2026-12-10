# RaidLocks (`C_RaidLocks`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_RaidLocks.GetRedirectedDifficultyID(mapID, difficultyID)` | redirectedDifficultyID |  |
| `C_RaidLocks.IsEncounterComplete(mapID, encounterID, [difficultyID])` | encounterIsComplete |  |
| `C_RaidLocks.IsRaidLockExtendFeatureEnabled()` | raidLockExtendFeatureEnabled |  |
| `C_RaidLocks.IsRaidLockExtendFeatureSupported()` | raidLockExtendFeatureSupported |  |

### Signatures

#### C_RaidLocks.GetRedirectedDifficultyID
```lua
C_RaidLocks.GetRedirectedDifficultyID(mapID: number, difficultyID: number) -> redirectedDifficultyID: number
```
Flags: secret args only when untainted

#### C_RaidLocks.IsEncounterComplete
```lua
C_RaidLocks.IsEncounterComplete(mapID: number, encounterID: number, difficultyID: number?) -> encounterIsComplete: bool
```
Flags: secret args only when untainted

#### C_RaidLocks.IsRaidLockExtendFeatureEnabled
```lua
C_RaidLocks.IsRaidLockExtendFeatureEnabled() -> raidLockExtendFeatureEnabled: bool
```

#### C_RaidLocks.IsRaidLockExtendFeatureSupported
```lua
C_RaidLocks.IsRaidLockExtendFeatureSupported() -> raidLockExtendFeatureSupported: bool
```

