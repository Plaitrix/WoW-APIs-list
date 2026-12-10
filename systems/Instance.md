# Instance (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CanChangePlayerDifficulty()` | canChange, notOnCooldown | ✅ | ✅ |  |
| `CanMapChangeDifficulty([mapID])` | canChange | ✅ | ✅ |  |
| `CanShowResetInstances()` | result | ✅ | ✅ |  |
| `GetBaseDifficultyID(difficultyID)` | baseDifficultyID | ✅ | ✅ |  |
| `GetDifficultyInfo(difficultyID)` | name, instanceType, isHeroic, isChallengeMode, displayHeroic, displayMythic, toggleDifficultyID, isLFR, minPlayers, maxPlayers, isUserSelectable | ✅ | ✅ |  |
| `GetDungeonDifficultyID()` | result | ✅ | ✅ |  |
| `GetInstanceBootTimeRemaining()` | result | ✅ | ✅ |  |
| `GetInstanceInfo()` | name, instanceType, difficultyID, difficultyName, maxPlayers, dynamicDifficulty, isDynamic, instanceID, instanceGroupSize, lfgDungeonID, hasWorldTier, instanceServerID | ✅ | ⚠️ differs |  |
| `GetInstanceLockTimeRemaining()` | timeLeft, extending, encountersTotal, encountersCompleted | ✅ | ✅ |  |
| `GetInstanceLockTimeRemainingEncounter(encounterIndex)` | encounterName, texture, isKilled, ineligible | ✅ | ✅ |  |
| `GetLegacyRaidDifficultyID()` | result | ✅ | ✅ |  |
| `GetRaidDifficultyID()` | result | ✅ | ✅ |  |
| `IsInInstance()` | isInInstance, instanceType | ✅ | ✅ |  |
| `IsLegacyDifficulty(difficultyID)` | result | ✅ | ✅ |  |
| `ResetInstances()` |  | ✅ | ✅ |  |
| `SetDungeonDifficultyID(difficultyID)` |  | ✅ | ✅ |  |
| `SetLegacyRaidDifficultyID(difficultyID, force)` |  | ✅ | ✅ |  |
| `SetRaidDifficultyID(difficultyID, force)` |  | ✅ | ✅ |  |

### Signatures

#### CanChangePlayerDifficulty
```lua
CanChangePlayerDifficulty() -> canChange: bool, notOnCooldown: bool
```

#### CanMapChangeDifficulty
```lua
CanMapChangeDifficulty(mapID: number?) -> canChange: bool
```
Flags: secret args only when untainted

#### CanShowResetInstances
```lua
CanShowResetInstances() -> result: bool
```

#### GetBaseDifficultyID
```lua
GetBaseDifficultyID(difficultyID: number) -> baseDifficultyID: number
```
Flags: secret args only when untainted

#### GetDifficultyInfo
```lua
GetDifficultyInfo(difficultyID: number) -> name: cstring, instanceType: cstring, isHeroic: bool, isChallengeMode: bool, displayHeroic: bool, displayMythic: bool, toggleDifficultyID: number?, isLFR: bool, minPlayers: number?, maxPlayers: number?, isUserSelectable: bool
```
Flags: secret args only when untainted

#### GetDungeonDifficultyID
```lua
GetDungeonDifficultyID() -> result: number
```

#### GetInstanceBootTimeRemaining
```lua
GetInstanceBootTimeRemaining() -> result: number
```

#### GetInstanceInfo
```lua
GetInstanceInfo() -> name: cstring, instanceType: cstring, difficultyID: number, difficultyName: cstring, maxPlayers: number, dynamicDifficulty: number, isDynamic: bool?, instanceID: number, instanceGroupSize: number, lfgDungeonID: number?, hasWorldTier: bool, instanceServerID: number?
```
Forever signature differs:
```lua
GetInstanceInfo() -> name: cstring, instanceType: cstring, difficultyID: number, difficultyName: cstring, maxPlayers: number, dynamicDifficulty: number, isDynamic: bool?, instanceID: number, instanceGroupSize: number, lfgDungeonID: number?, hasWorldTier: bool
```

#### GetInstanceLockTimeRemaining
```lua
GetInstanceLockTimeRemaining() -> timeLeft: number, extending: bool, encountersTotal: number, encountersCompleted: number
```

#### GetInstanceLockTimeRemainingEncounter
```lua
GetInstanceLockTimeRemainingEncounter(encounterIndex: luaIndex) -> encounterName: cstring, texture: cstring, isKilled: bool, ineligible: bool
```
Flags: secret args only when untainted

#### GetLegacyRaidDifficultyID
```lua
GetLegacyRaidDifficultyID() -> result: number?
```

#### GetRaidDifficultyID
```lua
GetRaidDifficultyID() -> result: number?
```

#### IsInInstance
```lua
IsInInstance() -> isInInstance: bool, instanceType: cstring
```

#### IsLegacyDifficulty
```lua
IsLegacyDifficulty(difficultyID: number) -> result: bool?
```
Flags: secret args only when untainted

#### ResetInstances
```lua
ResetInstances()
```

#### SetDungeonDifficultyID
```lua
SetDungeonDifficultyID(difficultyID: number)
```
Flags: secret args only when untainted

#### SetLegacyRaidDifficultyID
```lua
SetLegacyRaidDifficultyID(difficultyID: number, force: bool)
```
Flags: secret args only when untainted

#### SetRaidDifficultyID
```lua
SetRaidDifficultyID(difficultyID: number, force: bool)
```
Flags: secret args only when untainted

## Tables (enums and structures)

### DifficultyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `instanceType` | cstring |  |
| `isHeroic` | bool |  |
| `isChallengeMode` | bool |  |
| `displayHeroic` | bool |  |
| `displayMythic` | bool |  |
| `toggleDifficultyID` | number? |  |
| `isLFR` | bool |  |
| `minPlayers` | number? |  |
| `maxPlayers` | number? |  |
| `isUserSelectable` | bool |  |

### DungeonEncounterInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `encounterName` | cstring |  |
| `texture` | cstring |  |
| `isKilled` | bool |  |
| `ineligible` | bool |  |

### InstanceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `instanceType` | cstring |  |
| `difficultyID` | number |  |
| `difficultyName` | cstring |  |
| `maxPlayers` | number |  |
| `dynamicDifficulty` | number |  |
| `isDynamic` | bool? |  |
| `instanceID` | number |  |
| `instanceGroupSize` | number |  |
| `lfgDungeonID` | number? |  |
| `hasWorldTier` | bool | default False |
| `instanceServerID` | number? |  |

