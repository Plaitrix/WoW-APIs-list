# LFGInfo (`C_LFGInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LFGInfo.AreCrossFactionGroupQueuesAllowed(lfgDungeonID)` | areCrossFactionGroupQueuesAllowed | ✅ | ✅ |  |
| `C_LFGInfo.CanPlayerUseGroupFinder()` | canUse, failureReason | ✅ | ✅ |  |
| `C_LFGInfo.CanPlayerUseLFD()` | canUse, failureReason | ✅ | ✅ |  |
| `C_LFGInfo.CanPlayerUseLFR()` | canUse, failureReason | ✅ | ✅ |  |
| `C_LFGInfo.CanPlayerUsePVP()` | canUse, failureReason | ✅ | ✅ |  |
| `C_LFGInfo.CanPlayerUsePremadeGroup()` | canUse, failureReason | ✅ | ✅ |  |
| `C_LFGInfo.CanPlayerUseScenarioFinder()` | canUse, failureReason | ✅ | ✅ |  |
| `C_LFGInfo.ConfirmLfgExpandSearch()` |  | ✅ | ✅ |  |
| `C_LFGInfo.DoesActivePartyMeetPremadeLaunchCount(lfgDungeonID)` | doesActivePartyMeetPremadeLaunchCount | ✅ | ✅ |  |
| `C_LFGInfo.DoesCrossFactionQueueRequireFullPremade(lfgDungeonID)` | doesCrossFactionQueueRequireFullPremade | ✅ | ✅ |  |
| `C_LFGInfo.GetActiveLFGDungeonName()` | name | ✅ | ✅ |  |
| `C_LFGInfo.GetAllEntriesForCategory(category)` | lfgDungeonIDs | ✅ | ✅ |  |
| `C_LFGInfo.GetDungeonInfo(lfgDungeonID)` | dungeonInfo | ✅ | ✅ |  |
| `C_LFGInfo.GetLFDLockStates()` | lockInfo | ✅ | ✅ |  |
| `C_LFGInfo.GetLevelUpInstances(currPlayerLevel, isRaid)` | instances | ✅ | ✅ |  |
| `C_LFGInfo.GetRoleCheckDifficultyDetails()` | maxLevel, isLevelReduced | ✅ | ✅ |  |
| `C_LFGInfo.HideNameFromUI(dungeonID)` | shouldHide | ✅ | ✅ |  |
| `C_LFGInfo.IsGroupFinderEnabled()` | enabled | ✅ | ✅ |  |
| `C_LFGInfo.IsInLFGFollowerDungeon()` | result | ✅ | ✅ |  |
| `C_LFGInfo.IsInMatchmadeRaidWithoutRoleRequirements()` | result | ✅ | ✅ |  |
| `C_LFGInfo.IsLFDEnabled()` | enabled | ✅ | ✅ |  |
| `C_LFGInfo.IsLFGFollowerDungeon(dungeonID)` | result | ✅ | ✅ |  |
| `C_LFGInfo.IsLFREnabled()` | enabled | ✅ | ✅ |  |
| `C_LFGInfo.LeaveInstanceBySpell()` |  | ✅ | ❌ |  |

### Signatures

#### C_LFGInfo.AreCrossFactionGroupQueuesAllowed
```lua
C_LFGInfo.AreCrossFactionGroupQueuesAllowed(lfgDungeonID: number) -> areCrossFactionGroupQueuesAllowed: bool
```
Flags: secret args only when untainted

#### C_LFGInfo.CanPlayerUseGroupFinder
```lua
C_LFGInfo.CanPlayerUseGroupFinder() -> canUse: bool, failureReason: string
```

#### C_LFGInfo.CanPlayerUseLFD
```lua
C_LFGInfo.CanPlayerUseLFD() -> canUse: bool, failureReason: string
```

#### C_LFGInfo.CanPlayerUseLFR
```lua
C_LFGInfo.CanPlayerUseLFR() -> canUse: bool, failureReason: string
```

#### C_LFGInfo.CanPlayerUsePVP
```lua
C_LFGInfo.CanPlayerUsePVP() -> canUse: bool, failureReason: string
```

#### C_LFGInfo.CanPlayerUsePremadeGroup
```lua
C_LFGInfo.CanPlayerUsePremadeGroup() -> canUse: bool, failureReason: string
```

#### C_LFGInfo.CanPlayerUseScenarioFinder
```lua
C_LFGInfo.CanPlayerUseScenarioFinder() -> canUse: bool, failureReason: string
```

#### C_LFGInfo.ConfirmLfgExpandSearch
```lua
C_LFGInfo.ConfirmLfgExpandSearch()
```

#### C_LFGInfo.DoesActivePartyMeetPremadeLaunchCount
```lua
C_LFGInfo.DoesActivePartyMeetPremadeLaunchCount(lfgDungeonID: number) -> doesActivePartyMeetPremadeLaunchCount: bool
```
Flags: secret args only when untainted

#### C_LFGInfo.DoesCrossFactionQueueRequireFullPremade
```lua
C_LFGInfo.DoesCrossFactionQueueRequireFullPremade(lfgDungeonID: number) -> doesCrossFactionQueueRequireFullPremade: bool
```
Flags: secret args only when untainted

#### C_LFGInfo.GetActiveLFGDungeonName
```lua
C_LFGInfo.GetActiveLFGDungeonName() -> name: string
```

#### C_LFGInfo.GetAllEntriesForCategory
```lua
C_LFGInfo.GetAllEntriesForCategory(category: luaIndex) -> lfgDungeonIDs: number[]
```
Flags: secret args only when untainted

#### C_LFGInfo.GetDungeonInfo
```lua
C_LFGInfo.GetDungeonInfo(lfgDungeonID: number) -> dungeonInfo: LFGDungeonInfo
```
Flags: secret args only when untainted

#### C_LFGInfo.GetLFDLockStates
```lua
C_LFGInfo.GetLFDLockStates() -> lockInfo: LFGLockInfo[]
```

#### C_LFGInfo.GetLevelUpInstances
```lua
C_LFGInfo.GetLevelUpInstances(currPlayerLevel: number, isRaid: bool) -> instances: number[]
```
Flags: secret args only when untainted

#### C_LFGInfo.GetRoleCheckDifficultyDetails
```lua
C_LFGInfo.GetRoleCheckDifficultyDetails() -> maxLevel: number?, isLevelReduced: bool
```

#### C_LFGInfo.HideNameFromUI
```lua
C_LFGInfo.HideNameFromUI(dungeonID: number) -> shouldHide: bool
```
Flags: secret args only when untainted

#### C_LFGInfo.IsGroupFinderEnabled
```lua
C_LFGInfo.IsGroupFinderEnabled() -> enabled: bool
```

#### C_LFGInfo.IsInLFGFollowerDungeon
```lua
C_LFGInfo.IsInLFGFollowerDungeon() -> result: bool
```

#### C_LFGInfo.IsInMatchmadeRaidWithoutRoleRequirements
```lua
C_LFGInfo.IsInMatchmadeRaidWithoutRoleRequirements() -> result: bool
```

#### C_LFGInfo.IsLFDEnabled
```lua
C_LFGInfo.IsLFDEnabled() -> enabled: bool
```

#### C_LFGInfo.IsLFGFollowerDungeon
```lua
C_LFGInfo.IsLFGFollowerDungeon(dungeonID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_LFGInfo.IsLFREnabled
```lua
C_LFGInfo.IsLFREnabled() -> enabled: bool
```

#### C_LFGInfo.LeaveInstanceBySpell
```lua
C_LFGInfo.LeaveInstanceBySpell()
```
Not in Forever.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ISLAND_COMPLETED` | mapID, winner | ✅ | ✅ |  |
| `LFG_BOOT_PROPOSAL_UPDATE` |  | ✅ | ✅ |  |
| `LFG_COMPLETION_REWARD` |  | ✅ | ✅ |  |
| `LFG_COOLDOWNS_UPDATED` |  | ✅ | ✅ |  |
| `LFG_ENABLED_STATE_CHANGED` |  | ✅ | ✅ |  |
| `LFG_INVALID_ERROR_MESSAGE` | reason, subReason1, subReason2 | ✅ | ✅ |  |
| `LFG_LOCK_INFO_RECEIVED` |  | ✅ | ✅ |  |
| `LFG_OFFER_CONTINUE` | name, lfgDungeonsID, typeID | ✅ | ✅ |  |
| `LFG_OPEN_FROM_GOSSIP` | dungeonID | ✅ | ✅ |  |
| `LFG_PROPOSAL_DONE` |  | ✅ | ✅ |  |
| `LFG_PROPOSAL_FAILED` |  | ✅ | ✅ |  |
| `LFG_PROPOSAL_SHOW` |  | ✅ | ✅ |  |
| `LFG_PROPOSAL_SUCCEEDED` |  | ✅ | ✅ |  |
| `LFG_PROPOSAL_UPDATE` |  | ✅ | ✅ |  |
| `LFG_QUEUE_STATUS_UPDATE` |  | ✅ | ✅ |  |
| `LFG_READY_CHECK_DECLINED` | name | ✅ | ✅ |  |
| `LFG_READY_CHECK_HIDE` |  | ✅ | ✅ |  |
| `LFG_READY_CHECK_PLAYER_IS_READY` | name | ✅ | ✅ |  |
| `LFG_READY_CHECK_SHOW` | isRequeue | ✅ | ✅ |  |
| `LFG_READY_CHECK_UPDATE` |  | ✅ | ✅ |  |
| `LFG_ROLE_CHECK_DECLINED` |  | ✅ | ✅ |  |
| `LFG_ROLE_CHECK_HIDE` |  | ✅ | ✅ |  |
| `LFG_ROLE_CHECK_ROLE_CHOSEN` | name, isTank, isHealer, isDamage | ✅ | ✅ |  |
| `LFG_ROLE_CHECK_SHOW` | isRequeue | ✅ | ✅ |  |
| `LFG_ROLE_CHECK_UPDATE` |  | ✅ | ✅ |  |
| `LFG_ROLE_UPDATE` |  | ✅ | ✅ |  |
| `LFG_UPDATE` |  | ✅ | ✅ |  |
| `LFG_UPDATE_RANDOM_INFO` |  | ✅ | ✅ |  |
| `SHOW_LFG_EXPAND_SEARCH_PROMPT` |  | ✅ | ✅ |  |
| `UPDATE_LFG_LIST` |  | ✅ | ✅ |  |
| `WARFRONT_COMPLETED` | mapID, winner | ✅ | ✅ |  |

## Tables (enums and structures)

### LFGDungeonInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `iconID` | fileID |  |
| `link` | string? |  |

### LFGLockInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `lfgID` | number |  |
| `reason` | number |  |
| `hideEntry` | bool |  |

