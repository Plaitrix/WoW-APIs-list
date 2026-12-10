# MajorFactionsUI (`C_MajorFactions`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_MajorFactions.GetCurrentRenownLevel(majorFactionID)` | level | ✅ | ✅ |  |
| `C_MajorFactions.GetMajorFactionData(majorFactionID)` | data | ✅ | ✅ |  |
| `C_MajorFactions.GetMajorFactionIDs([expansionID])` | majorFactionIDs | ✅ | ✅ |  |
| `C_MajorFactions.GetMajorFactionProgressionInfo(majorFactionID)` | data | ✅ | ✅ |  |
| `C_MajorFactions.GetMajorFactionRenownInfo(majorFactionID)` | data | ✅ | ✅ |  |
| `C_MajorFactions.GetRenownLevels(majorFactionID)` | levels | ✅ | ✅ |  |
| `C_MajorFactions.GetRenownNPCFactionID()` | renownNPCFactionID | ✅ | ✅ |  |
| `C_MajorFactions.GetRenownRewardsForLevel(majorFactionID, renownLevel)` | rewards | ✅ | ✅ |  |
| `C_MajorFactions.GetTotalReputationForRenownLevel(majorFactionID, renownLevel)` | totalReputation | ✅ | ✅ |  |
| `C_MajorFactions.HasMaximumRenown(majorFactionID)` | hasMaxRenown | ✅ | ✅ |  |
| `C_MajorFactions.IsMajorFactionHiddenFromExpansionPage(majorFactionID)` | isHidden | ✅ | ✅ |  |
| `C_MajorFactions.IsWeeklyRenownCapped(majorFactionID)` | isWeeklyCapped | ✅ | ✅ |  |
| `C_MajorFactions.ShouldDisplayMajorFactionAsJourney(majorFactionID)` | shouldDisplayMajorFactionAsJourney | ✅ | ✅ |  |
| `C_MajorFactions.ShouldUseJourneyRewardTrack(majorFactionID)` | shouldUseJourneyRewardTrack | ✅ | ✅ |  |

### Signatures

#### C_MajorFactions.GetCurrentRenownLevel
```lua
C_MajorFactions.GetCurrentRenownLevel(majorFactionID: number) -> level: number
```
Flags: secret args only when untainted

#### C_MajorFactions.GetMajorFactionData
```lua
C_MajorFactions.GetMajorFactionData(majorFactionID: number) -> data: MajorFactionData?
```
Flags: secret args only when untainted

#### C_MajorFactions.GetMajorFactionIDs
```lua
C_MajorFactions.GetMajorFactionIDs(expansionID: number?) -> majorFactionIDs: number[]
```
Flags: secret args only when untainted

#### C_MajorFactions.GetMajorFactionProgressionInfo
```lua
C_MajorFactions.GetMajorFactionProgressionInfo(majorFactionID: number) -> data: MajorFactionProgressionInfo?
```
Flags: secret args only when untainted

#### C_MajorFactions.GetMajorFactionRenownInfo
```lua
C_MajorFactions.GetMajorFactionRenownInfo(majorFactionID: number) -> data: MajorFactionRenownInfo?
```
Flags: secret args only when untainted

#### C_MajorFactions.GetRenownLevels
```lua
C_MajorFactions.GetRenownLevels(majorFactionID: number) -> levels: MajorFactionRenownLevelInfo[]
```
Flags: secret args only when untainted

#### C_MajorFactions.GetRenownNPCFactionID
```lua
C_MajorFactions.GetRenownNPCFactionID() -> renownNPCFactionID: number
```

#### C_MajorFactions.GetRenownRewardsForLevel
```lua
C_MajorFactions.GetRenownRewardsForLevel(majorFactionID: number, renownLevel: number) -> rewards: MajorFactionRenownRewardInfo[]
```
Flags: secret args only when untainted

#### C_MajorFactions.GetTotalReputationForRenownLevel
```lua
C_MajorFactions.GetTotalReputationForRenownLevel(majorFactionID: number, renownLevel: number) -> totalReputation: number
```
Flags: secret args only when untainted

#### C_MajorFactions.HasMaximumRenown
```lua
C_MajorFactions.HasMaximumRenown(majorFactionID: number) -> hasMaxRenown: bool
```
Flags: secret args only when untainted

#### C_MajorFactions.IsMajorFactionHiddenFromExpansionPage
```lua
C_MajorFactions.IsMajorFactionHiddenFromExpansionPage(majorFactionID: number) -> isHidden: bool
```
Flags: secret args only when untainted

#### C_MajorFactions.IsWeeklyRenownCapped
```lua
C_MajorFactions.IsWeeklyRenownCapped(majorFactionID: number) -> isWeeklyCapped: bool
```
Flags: secret args only when untainted

#### C_MajorFactions.ShouldDisplayMajorFactionAsJourney
```lua
C_MajorFactions.ShouldDisplayMajorFactionAsJourney(majorFactionID: number) -> shouldDisplayMajorFactionAsJourney: bool
```
Flags: secret args only when untainted

#### C_MajorFactions.ShouldUseJourneyRewardTrack
```lua
C_MajorFactions.ShouldUseJourneyRewardTrack(majorFactionID: number) -> shouldUseJourneyRewardTrack: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `MAJOR_FACTION_INTERACTION_ENDED` |  | ✅ | ✅ |  |
| `MAJOR_FACTION_INTERACTION_STARTED` |  | ✅ | ✅ |  |
| `MAJOR_FACTION_RENOWN_LEVEL_CHANGED` | majorFactionID, newRenownLevel, oldRenownLevel | ✅ | ✅ |  |
| `MAJOR_FACTION_UNLOCKED` | majorFactionID | ✅ | ✅ |  |

## Tables (enums and structures)

### MajorFactionData (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `description` | cstring |  |
| `highlights` | RenownHighlightInfo[] |  |
| `factionID` | number |  |
| `expansionID` | number |  |
| `bountySetID` | number |  |
| `isUnlocked` | bool |  |
| `useJourneyUnlockToast` | bool |  |
| `hideRenownLevelUpToast` | bool |  |
| `unlockDescription` | cstring? |  |
| `uiPriority` | number |  |
| `renownLevel` | number |  |
| `maxLevel` | number |  |
| `renownReputationEarned` | number |  |
| `renownLevelThreshold` | number |  |
| `textureKit` | textureKit |  |
| `celebrationSoundKit` | number |  |
| `renownFanfareSoundKitID` | number |  |
| `factionFontColor` | DBColorExport? |  |
| `renownTrackLevelEffectID` | number? |  |
| `playerCompanionID` | number? |  |

### MajorFactionProgressionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `renownLevel` | number |  |
| `previousWeekProgressiveMaxLevel` | number |  |
| `currentWeekProgressiveMaxLevel` | number |  |
| `maxLevel` | number |  |
| `renownReputationEarned` | number |  |
| `renownLevelThreshold` | number |  |
| `weekNumber` | number |  |

### MajorFactionRenownInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `renownLevel` | number |  |
| `renownReputationEarned` | number |  |
| `renownLevelThreshold` | number |  |

### MajorFactionRenownLevelInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `factionID` | number |  |
| `level` | number |  |
| `locked` | bool |  |
| `isMilestone` | bool |  |
| `isCapstone` | bool |  |

### MajorFactionRenownRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `renownRewardID` | number |  |
| `uiOrder` | number |  |
| `isAccountUnlock` | bool |  |
| `itemID` | number? |  |
| `spellID` | number? |  |
| `mountID` | number? |  |
| `transmogID` | number? |  |
| `transmogSetID` | number? |  |
| `titleMaskID` | number? |  |
| `transmogIllusionSourceID` | number? |  |
| `icon` | fileID? |  |
| `name` | cstring? |  |
| `description` | cstring? |  |
| `toastDescription` | cstring? |  |
| `rewardType` | number? |  |
| `isCollected` | bool? |  |

### RenownHighlightInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `title` | cstring |  |
| `description` | cstring |  |
| `level` | number |  |

