# PvpInfo (`C_PvP`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PvP.ArePvpTalentsUnlocked()` | arePvpTalentsUnlocked | ✅ | ✅ |  |
| `C_PvP.AreTrainingGroundsEnabled()` | areTrainingGroundsEnabled | ✅ | ✅ |  |
| `C_PvP.CanDisplayDeaths()` | canDisplay | ✅ | ✅ |  |
| `C_PvP.CanDisplayHonorableKills()` | canDisplay | ✅ | ✅ |  |
| `C_PvP.CanPlayerUseRatedPVPUI()` | canUse, failureReason | ✅ | ✅ |  |
| `C_PvP.CanPlayerUseTrainingGroundsUI()` | canUseTrainingGroundsUI, failureReason | ✅ | ✅ |  |
| `C_PvP.CanSurrenderArena()` | CanSurrenderArena | ✅ | ✅ |  |
| `C_PvP.CanToggleWarMode(toggle)` | canTogglePvP | ✅ | ✅ |  |
| `C_PvP.CanToggleWarModeInArea()` | canTogglePvPInArea | ✅ | ✅ |  |
| `C_PvP.DoesMatchOutcomeAffectRating()` | doesAffect | ✅ | ✅ |  |
| `C_PvP.GetActiveBrawlInfo()` | brawlInfo | ✅ | ✅ |  |
| `C_PvP.GetActiveMatchBracket()` | bracket | ✅ | ✅ |  |
| `C_PvP.GetActiveMatchDuration()` | seconds | ✅ | ✅ |  |
| `C_PvP.GetActiveMatchState()` | state | ✅ | ✅ |  |
| `C_PvP.GetActiveMatchWinner()` | winner | ✅ | ✅ |  |
| `C_PvP.GetArenaCrowdControlDuration(playerToken)` | duration | ✅ | ✅ |  |
| `C_PvP.GetArenaCrowdControlInfo(playerToken)` | spellID, startTime, duration | ✅ | ✅ |  |
| `C_PvP.GetArenaOpponentSpec(index)` | specializationID, gender | ✅ | ✅ | secret returns |
| `C_PvP.GetArenaRewards(teamSize)` | honor, experience, itemRewards, currencyRewards, roleShortageBonus | ✅ | ✅ |  |
| `C_PvP.GetArenaSkirmishRewards()` | honor, experience, itemRewards, currencyRewards, roleShortageBonus | ✅ | ✅ |  |
| `C_PvP.GetAssignedSpecForBattlefieldQueue(queueID)` | specializationID | ✅ | ✅ |  |
| `C_PvP.GetAvailableBrawlInfo()` | brawlInfo | ✅ | ✅ |  |
| `C_PvP.GetBattlefieldFlagPosition(flagIndex, uiMapId)` | uiPosx, uiPosy, flagTexture | ✅ | ✅ |  |
| `C_PvP.GetBattlefieldVehicleInfo(vehicleIndex, uiMapID)` | info | ✅ | ✅ |  |
| `C_PvP.GetBattlefieldVehicles(uiMapID)` | vehicles | ✅ | ✅ |  |
| `C_PvP.GetBattlegroundInfo(battlegroundIndex)` | battlegroundInfo | ✅ | ✅ |  |
| `C_PvP.GetBrawlRewards(brawlType)` | honor, experience, itemRewards, currencyRewards, roleShortageBonus, hasWon | ✅ | ✅ |  |
| `C_PvP.GetBrawlSoloRBGMinItemLevel()` | minItemLevel | ✅ | ✅ |  |
| `C_PvP.GetCustomVictoryStatID()` | statID | ✅ | ✅ |  |
| `C_PvP.GetGlobalPvpScalingInfoForSpecID(specializationID)` | pvpScalingData | ✅ | ✅ |  |
| `C_PvP.GetHonorRewardInfo(honorLevel)` | info | ✅ | ✅ |  |
| `C_PvP.GetLevelUpBattlegrounds(level)` | battlefields | ✅ | ✅ |  |
| `C_PvP.GetMatchPVPStatColumn(pvpStatID)` | info | ✅ | ✅ |  |
| `C_PvP.GetMatchPVPStatColumns()` | columns | ✅ | ✅ |  |
| `C_PvP.GetNextHonorLevelForReward(honorLevel)` | nextHonorLevelWithReward | ✅ | ✅ |  |
| `C_PvP.GetOutdoorPvPWaitTime(uiMapID)` | pvpWaitTime | ✅ | ✅ |  |
| `C_PvP.GetPVPActiveMatchPersonalRatedInfo()` | info | ✅ | ✅ |  |
| `C_PvP.GetPVPActiveRatedMatchDeserterPenalty()` | deserterPenalty | ✅ | ✅ |  |
| `C_PvP.GetPVPSeasonRewardAchievementID()` | achievementID | ✅ | ✅ |  |
| `C_PvP.GetPersonalRatedBGBlitzSpecStats()` | specStats | ✅ | ✅ |  |
| `C_PvP.GetPersonalRatedSoloShuffleSpecStats()` | specStats | ✅ | ✅ |  |
| `C_PvP.GetPostMatchCurrencyRewards()` | rewards | ✅ | ✅ |  |
| `C_PvP.GetPostMatchItemRewards()` | rewards | ✅ | ✅ |  |
| `C_PvP.GetPvpTalentsUnlockedLevel()` | unlockLevel | ✅ | ✅ |  |
| `C_PvP.GetPvpTierID(tierEnum, bracketEnum)` | id | ✅ | ✅ |  |
| `C_PvP.GetPvpTierInfo(tierID)` | pvpTierInfo | ✅ | ✅ |  |
| `C_PvP.GetRandomBGInfo()` | info | ✅ | ✅ |  |
| `C_PvP.GetRandomBGRewards()` | honor, experience, itemRewards, currencyRewards, roleShortageBonus | ✅ | ✅ |  |
| `C_PvP.GetRandomEpicBGInfo()` | info | ✅ | ✅ |  |
| `C_PvP.GetRandomEpicBGRewards()` | honor, experience, itemRewards, currencyRewards, roleShortageBonus | ✅ | ✅ |  |
| `C_PvP.GetRandomTrainingGroundArenaRewards()` | honor, experience, itemRewards, currencyRewards, roleShortageBonus | ✅ | ✅ |  |
| `C_PvP.GetRandomTrainingGroundBGRewards()` | honor, experience, itemRewards, currencyRewards, roleShortageBonus | ✅ | ✅ |  |
| `C_PvP.GetRatedBGRewards()` | honor, experience, itemRewards, currencyRewards, roleShortageBonus | ✅ | ✅ |  |
| `C_PvP.GetRatedSoloRBGMinItemLevel()` | minItemLevel | ✅ | ✅ |  |
| `C_PvP.GetRatedSoloRBGRewards()` | honor, experience, itemRewards, currencyRewards, roleShortageBonus | ✅ | ✅ |  |
| `C_PvP.GetRatedSoloShuffleMinItemLevel()` | minItemLevel | ✅ | ✅ |  |
| `C_PvP.GetRatedSoloShuffleRewards()` | honor, experience, itemRewards, currencyRewards, roleShortageBonus | ✅ | ✅ |  |
| `C_PvP.GetRewardItemLevelsByTierEnum(pvpTierEnum)` | activityItemLevel, weeklyItemLevel | ✅ | ✅ |  |
| `C_PvP.GetScoreInfo(offsetIndex)` | info | ✅ | ✅ |  |
| `C_PvP.GetScoreInfoByPlayerGuid(guid)` | info | ✅ | ✅ |  |
| `C_PvP.GetSeasonBestInfo()` | tierID, nextTierID | ✅ | ✅ |  |
| `C_PvP.GetSkirmishInfo(pvpBracket)` | battlemasterListInfo | ✅ | ✅ |  |
| `C_PvP.GetSpecialEventBrawlInfo()` | brawlInfo | ✅ | ✅ |  |
| `C_PvP.GetTeamInfo(factionIndex)` | info | ✅ | ✅ |  |
| `C_PvP.GetTrainingGrounds()` | trainingGrounds | ✅ | ✅ |  |
| `C_PvP.GetUIDisplaySeason()` | uiDisplaySeason | ✅ | ✅ |  |
| `C_PvP.GetWarModeRewardBonus()` | rewardBonus | ✅ | ✅ |  |
| `C_PvP.GetWarModeRewardBonusDefault()` | defaultBonus | ✅ | ✅ |  |
| `C_PvP.GetWeeklyChestInfo()` | rewardAchieved, lastWeekRewardAchieved, lastWeekRewardClaimed, pvpTierMaxFromWins | ✅ | ✅ |  |
| `C_PvP.GetZonePVPInfo()` | pvpType, isSubZonePvP, factionName | ✅ | ✅ |  |
| `C_PvP.HasArenaSkirmishWinToday()` | hasArenaSkirmishWinToday | ✅ | ✅ |  |
| `C_PvP.HasMatchStarted()` | hasStarted | ✅ | ✅ |  |
| `C_PvP.HasRandomTrainingGroundArenaWinToday()` | hasRandomTrainingGroundArenaWinToday | ✅ | ✅ |  |
| `C_PvP.HasRandomTrainingGroundBGWinToday()` | hasRandomTrainingGroundBGWinToday | ✅ | ✅ |  |
| `C_PvP.IsActiveBattlefield()` | isActiveBattlefield | ✅ | ✅ |  |
| `C_PvP.IsActiveMatchRegistered()` | registered | ✅ | ✅ |  |
| `C_PvP.IsArena()` | isArena | ✅ | ✅ |  |
| `C_PvP.IsBattleground()` | isBattleground | ✅ | ✅ |  |
| `C_PvP.IsBattlegroundEnlistmentBonusActive()` | battlegroundActive, brawlActive | ✅ | ✅ |  |
| `C_PvP.IsBrawlSoloRBG()` | isBrawlSoloRBG | ✅ | ✅ |  |
| `C_PvP.IsBrawlSoloShuffle()` | isBrawlSoloShuffle | ✅ | ✅ |  |
| `C_PvP.IsInBrawl()` | isInBrawl | ✅ | ✅ |  |
| `C_PvP.IsInRatedMatchWithDeserterPenalty()` | isInRatedMatchWithDeserterPenalty | ✅ | ✅ |  |
| `C_PvP.IsMatchActive()` | isActive | ✅ | ✅ |  |
| `C_PvP.IsMatchComplete()` | isComplete | ✅ | ✅ |  |
| `C_PvP.IsMatchConsideredArena()` | asArena | ✅ | ✅ |  |
| `C_PvP.IsMatchFactional()` | isFactional | ✅ | ✅ |  |
| `C_PvP.IsPVPMap()` | isPVPMap | ✅ | ✅ |  |
| `C_PvP.IsRatedArena()` | isRatedArena | ✅ | ✅ |  |
| `C_PvP.IsRatedBattleground()` | isRatedBattleground | ✅ | ✅ |  |
| `C_PvP.IsRatedMap()` | isRatedMap | ✅ | ✅ |  |
| `C_PvP.IsRatedSoloRBG()` | isRatedSoloRBG | ✅ | ✅ |  |
| `C_PvP.IsRatedSoloShuffle()` | isRatedSoloShuffle | ✅ | ✅ |  |
| `C_PvP.IsSoloRBG()` | isSoloRBG | ✅ | ✅ |  |
| `C_PvP.IsSoloShuffle()` | isSoloShuffle | ✅ | ✅ |  |
| `C_PvP.IsSubZonePVPPOI()` | result | ✅ | ✅ |  |
| `C_PvP.IsTrainingGroundsArena(lfgDungeonsID)` | isTrainingGroundsArena | ✅ | ✅ |  |
| `C_PvP.IsTrainingGroundsBG(lfgDungeonsID)` | isTrainingGroundsBG | ✅ | ✅ |  |
| `C_PvP.IsWarModeActive()` | warModeActive | ✅ | ✅ |  |
| `C_PvP.IsWarModeDesired()` | warModeDesired | ✅ | ✅ |  |
| `C_PvP.IsWarModeFeatureEnabled()` | warModeEnabled | ✅ | ✅ |  |
| `C_PvP.JoinBattlefield(battlemasterListId)` |  | ✅ | ✅ | restricted |
| `C_PvP.JoinBrawl(isSpecialBrawl)` |  | ✅ | ✅ |  |
| `C_PvP.JoinRandomTrainingGroundArena()` |  | ✅ | ✅ |  |
| `C_PvP.JoinRandomTrainingGroundBG()` |  | ✅ | ✅ |  |
| `C_PvP.JoinRatedBGBlitz()` |  | ✅ | ✅ |  |
| `C_PvP.JoinTrainingGround(trainingGroundID)` |  | ✅ | ✅ |  |
| `C_PvP.RequestCrowdControlSpell(playerToken)` |  | ✅ | ✅ |  |
| `C_PvP.SetPVP(enablePVP)` |  | ✅ | ✅ | restricted |
| `C_PvP.SetWarModeDesired(warModeDesired)` |  | ✅ | ✅ | restricted |
| `C_PvP.StartSoloRBGWarGameByName(args)` | success | ✅ | ✅ |  |
| `C_PvP.StartSpectatorSoloRBGWarGame(opaqueID1, opaqueID2, specifiedMap, tournamentRules)` | success | ✅ | ✅ |  |
| `C_PvP.TogglePVP()` |  | ✅ | ✅ | restricted |
| `C_PvP.ToggleWarMode()` |  | ✅ | ✅ | restricted |

### Signatures

#### C_PvP.ArePvpTalentsUnlocked
```lua
C_PvP.ArePvpTalentsUnlocked() -> arePvpTalentsUnlocked: bool
```

#### C_PvP.AreTrainingGroundsEnabled
```lua
C_PvP.AreTrainingGroundsEnabled() -> areTrainingGroundsEnabled: bool
```

#### C_PvP.CanDisplayDeaths
```lua
C_PvP.CanDisplayDeaths() -> canDisplay: bool
```

#### C_PvP.CanDisplayHonorableKills
```lua
C_PvP.CanDisplayHonorableKills() -> canDisplay: bool
```

#### C_PvP.CanPlayerUseRatedPVPUI
```lua
C_PvP.CanPlayerUseRatedPVPUI() -> canUse: bool, failureReason: string
```

#### C_PvP.CanPlayerUseTrainingGroundsUI
```lua
C_PvP.CanPlayerUseTrainingGroundsUI() -> canUseTrainingGroundsUI: bool, failureReason: string
```

#### C_PvP.CanSurrenderArena
```lua
C_PvP.CanSurrenderArena() -> CanSurrenderArena: bool
```

#### C_PvP.CanToggleWarMode
```lua
C_PvP.CanToggleWarMode(toggle: bool) -> canTogglePvP: bool
```
Flags: secret args only when untainted

#### C_PvP.CanToggleWarModeInArea
```lua
C_PvP.CanToggleWarModeInArea() -> canTogglePvPInArea: bool
```

#### C_PvP.DoesMatchOutcomeAffectRating
```lua
C_PvP.DoesMatchOutcomeAffectRating() -> doesAffect: bool
```

#### C_PvP.GetActiveBrawlInfo
```lua
C_PvP.GetActiveBrawlInfo() -> brawlInfo: PvpBrawlInfo?
```

#### C_PvP.GetActiveMatchBracket
```lua
C_PvP.GetActiveMatchBracket() -> bracket: number
```

#### C_PvP.GetActiveMatchDuration
```lua
C_PvP.GetActiveMatchDuration() -> seconds: time_t
```

#### C_PvP.GetActiveMatchState
```lua
C_PvP.GetActiveMatchState() -> state: PvPMatchState
```

#### C_PvP.GetActiveMatchWinner
```lua
C_PvP.GetActiveMatchWinner() -> winner: number
```

#### C_PvP.GetArenaCrowdControlDuration
```lua
C_PvP.GetArenaCrowdControlDuration(playerToken: UnitToken) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### C_PvP.GetArenaCrowdControlInfo
```lua
C_PvP.GetArenaCrowdControlInfo(playerToken: UnitToken) -> spellID: number, startTime: number, duration: number
```
Flags: secret args only when untainted

#### C_PvP.GetArenaOpponentSpec
```lua
C_PvP.GetArenaOpponentSpec(index: luaIndex) -> specializationID: number, gender: number
```
Flags: secret returns, secret args only when untainted

#### C_PvP.GetArenaRewards
```lua
C_PvP.GetArenaRewards(teamSize: number) -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?
```
Flags: secret args only when untainted

#### C_PvP.GetArenaSkirmishRewards
```lua
C_PvP.GetArenaSkirmishRewards() -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?
```

#### C_PvP.GetAssignedSpecForBattlefieldQueue
```lua
C_PvP.GetAssignedSpecForBattlefieldQueue(queueID: number) -> specializationID: number?
```
Flags: secret args only when untainted

#### C_PvP.GetAvailableBrawlInfo
> If nil is returned, PVP_BRAWL_INFO_UPDATED event will be sent when the data is ready.
```lua
C_PvP.GetAvailableBrawlInfo() -> brawlInfo: PvpBrawlInfo?
```

#### C_PvP.GetBattlefieldFlagPosition
```lua
C_PvP.GetBattlefieldFlagPosition(flagIndex: luaIndex, uiMapId: number) -> uiPosx: number?, uiPosy: number?, flagTexture: number
```
Flags: secret args only when untainted

#### C_PvP.GetBattlefieldVehicleInfo
```lua
C_PvP.GetBattlefieldVehicleInfo(vehicleIndex: luaIndex, uiMapID: number) -> info: BattlefieldVehicleInfo
```
Flags: secret args only when untainted

#### C_PvP.GetBattlefieldVehicles
```lua
C_PvP.GetBattlefieldVehicles(uiMapID: number) -> vehicles: BattlefieldVehicleInfo[]
```
Flags: secret args only when untainted

#### C_PvP.GetBattlegroundInfo
```lua
C_PvP.GetBattlegroundInfo(battlegroundIndex: luaIndex) -> battlegroundInfo: BattlegroundInfo?
```
Flags: secret args only when untainted

#### C_PvP.GetBrawlRewards
```lua
C_PvP.GetBrawlRewards(brawlType: BrawlType) -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?, hasWon: bool
```
Flags: secret args only when untainted

#### C_PvP.GetBrawlSoloRBGMinItemLevel
```lua
C_PvP.GetBrawlSoloRBGMinItemLevel() -> minItemLevel: number
```

#### C_PvP.GetCustomVictoryStatID
```lua
C_PvP.GetCustomVictoryStatID() -> statID: number
```

#### C_PvP.GetGlobalPvpScalingInfoForSpecID
```lua
C_PvP.GetGlobalPvpScalingInfoForSpecID(specializationID: number) -> pvpScalingData: PvpScalingData[]
```
Flags: secret args only when untainted

#### C_PvP.GetHonorRewardInfo
```lua
C_PvP.GetHonorRewardInfo(honorLevel: number) -> info: HonorRewardInfo?
```
Flags: secret args only when untainted

#### C_PvP.GetLevelUpBattlegrounds
```lua
C_PvP.GetLevelUpBattlegrounds(level: number) -> battlefields: LevelUpBattlegroundInfo[]
```
Flags: secret args only when untainted

#### C_PvP.GetMatchPVPStatColumn
```lua
C_PvP.GetMatchPVPStatColumn(pvpStatID: number) -> info: MatchPVPStatColumn?
```
Flags: secret args only when untainted

#### C_PvP.GetMatchPVPStatColumns
```lua
C_PvP.GetMatchPVPStatColumns() -> columns: MatchPVPStatColumn[]
```

#### C_PvP.GetNextHonorLevelForReward
```lua
C_PvP.GetNextHonorLevelForReward(honorLevel: number) -> nextHonorLevelWithReward: number?
```
Flags: secret args only when untainted

#### C_PvP.GetOutdoorPvPWaitTime
```lua
C_PvP.GetOutdoorPvPWaitTime(uiMapID: number) -> pvpWaitTime: time_t
```
Flags: secret args only when untainted

#### C_PvP.GetPVPActiveMatchPersonalRatedInfo
```lua
C_PvP.GetPVPActiveMatchPersonalRatedInfo() -> info: PVPPersonalRatedInfo?
```

#### C_PvP.GetPVPActiveRatedMatchDeserterPenalty
```lua
C_PvP.GetPVPActiveRatedMatchDeserterPenalty() -> deserterPenalty: RatedMatchDeserterPenalty?
```

#### C_PvP.GetPVPSeasonRewardAchievementID
```lua
C_PvP.GetPVPSeasonRewardAchievementID() -> achievementID: number
```

#### C_PvP.GetPersonalRatedBGBlitzSpecStats
```lua
C_PvP.GetPersonalRatedBGBlitzSpecStats() -> specStats: RatedBGBlitzSpecStats?
```

#### C_PvP.GetPersonalRatedSoloShuffleSpecStats
```lua
C_PvP.GetPersonalRatedSoloShuffleSpecStats() -> specStats: RatedSoloShuffleSpecStats?
```

#### C_PvP.GetPostMatchCurrencyRewards
```lua
C_PvP.GetPostMatchCurrencyRewards() -> rewards: PVPPostMatchCurrencyReward[]
```

#### C_PvP.GetPostMatchItemRewards
```lua
C_PvP.GetPostMatchItemRewards() -> rewards: PVPPostMatchItemReward[]
```

#### C_PvP.GetPvpTalentsUnlockedLevel
```lua
C_PvP.GetPvpTalentsUnlockedLevel() -> unlockLevel: number
```

#### C_PvP.GetPvpTierID
```lua
C_PvP.GetPvpTierID(tierEnum: number, bracketEnum: luaIndex) -> id: number?
```
Flags: secret args only when untainted

#### C_PvP.GetPvpTierInfo
```lua
C_PvP.GetPvpTierInfo(tierID: number) -> pvpTierInfo: PvpTierInfo?
```
Flags: secret args only when untainted

#### C_PvP.GetRandomBGInfo
```lua
C_PvP.GetRandomBGInfo() -> info: RandomBGInfo
```

#### C_PvP.GetRandomBGRewards
```lua
C_PvP.GetRandomBGRewards() -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?
```

#### C_PvP.GetRandomEpicBGInfo
```lua
C_PvP.GetRandomEpicBGInfo() -> info: RandomBGInfo
```

#### C_PvP.GetRandomEpicBGRewards
```lua
C_PvP.GetRandomEpicBGRewards() -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?
```

#### C_PvP.GetRandomTrainingGroundArenaRewards
```lua
C_PvP.GetRandomTrainingGroundArenaRewards() -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?
```

#### C_PvP.GetRandomTrainingGroundBGRewards
```lua
C_PvP.GetRandomTrainingGroundBGRewards() -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?
```

#### C_PvP.GetRatedBGRewards
```lua
C_PvP.GetRatedBGRewards() -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?
```

#### C_PvP.GetRatedSoloRBGMinItemLevel
```lua
C_PvP.GetRatedSoloRBGMinItemLevel() -> minItemLevel: number
```

#### C_PvP.GetRatedSoloRBGRewards
```lua
C_PvP.GetRatedSoloRBGRewards() -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?
```

#### C_PvP.GetRatedSoloShuffleMinItemLevel
```lua
C_PvP.GetRatedSoloShuffleMinItemLevel() -> minItemLevel: number
```

#### C_PvP.GetRatedSoloShuffleRewards
```lua
C_PvP.GetRatedSoloShuffleRewards() -> honor: number, experience: number, itemRewards: BattlefieldItemReward[]?, currencyRewards: BattlefieldCurrencyReward[]?, roleShortageBonus: RoleShortageReward?
```

#### C_PvP.GetRewardItemLevelsByTierEnum
```lua
C_PvP.GetRewardItemLevelsByTierEnum(pvpTierEnum: number) -> activityItemLevel: number, weeklyItemLevel: number
```
Flags: secret args only when untainted

#### C_PvP.GetScoreInfo
```lua
C_PvP.GetScoreInfo(offsetIndex: luaIndex) -> info: PVPScoreInfo?
```
Flags: secret args only when untainted

#### C_PvP.GetScoreInfoByPlayerGuid
```lua
C_PvP.GetScoreInfoByPlayerGuid(guid: WOWGUID) -> info: PVPScoreInfo?
```
Flags: secret args only when untainted

#### C_PvP.GetSeasonBestInfo
```lua
C_PvP.GetSeasonBestInfo() -> tierID: number, nextTierID: number?
```

#### C_PvP.GetSkirmishInfo
```lua
C_PvP.GetSkirmishInfo(pvpBracket: number) -> battlemasterListInfo: BattlemasterListInfo
```
Flags: secret args only when untainted

#### C_PvP.GetSpecialEventBrawlInfo
```lua
C_PvP.GetSpecialEventBrawlInfo() -> brawlInfo: PvpBrawlInfo?
```

#### C_PvP.GetTeamInfo
```lua
C_PvP.GetTeamInfo(factionIndex: number) -> info: PVPTeamInfo?
```
Flags: secret args only when untainted

#### C_PvP.GetTrainingGrounds
```lua
C_PvP.GetTrainingGrounds() -> trainingGrounds: BattlegroundInfo[]
```

#### C_PvP.GetUIDisplaySeason
```lua
C_PvP.GetUIDisplaySeason() -> uiDisplaySeason: number
```

#### C_PvP.GetWarModeRewardBonus
```lua
C_PvP.GetWarModeRewardBonus() -> rewardBonus: number
```

#### C_PvP.GetWarModeRewardBonusDefault
```lua
C_PvP.GetWarModeRewardBonusDefault() -> defaultBonus: number
```

#### C_PvP.GetWeeklyChestInfo
```lua
C_PvP.GetWeeklyChestInfo() -> rewardAchieved: bool, lastWeekRewardAchieved: bool, lastWeekRewardClaimed: bool, pvpTierMaxFromWins: number
```

#### C_PvP.GetZonePVPInfo
```lua
C_PvP.GetZonePVPInfo() -> pvpType: cstring, isSubZonePvP: bool, factionName: cstring?
```

#### C_PvP.HasArenaSkirmishWinToday
```lua
C_PvP.HasArenaSkirmishWinToday() -> hasArenaSkirmishWinToday: bool
```

#### C_PvP.HasMatchStarted
> Returns true if a match is either active or complete.
```lua
C_PvP.HasMatchStarted() -> hasStarted: bool
```

#### C_PvP.HasRandomTrainingGroundArenaWinToday
```lua
C_PvP.HasRandomTrainingGroundArenaWinToday() -> hasRandomTrainingGroundArenaWinToday: bool
```

#### C_PvP.HasRandomTrainingGroundBGWinToday
```lua
C_PvP.HasRandomTrainingGroundBGWinToday() -> hasRandomTrainingGroundBGWinToday: bool
```

#### C_PvP.IsActiveBattlefield
```lua
C_PvP.IsActiveBattlefield() -> isActiveBattlefield: bool
```

#### C_PvP.IsActiveMatchRegistered
```lua
C_PvP.IsActiveMatchRegistered() -> registered: bool
```

#### C_PvP.IsArena
```lua
C_PvP.IsArena() -> isArena: bool
```

#### C_PvP.IsBattleground
```lua
C_PvP.IsBattleground() -> isBattleground: bool
```

#### C_PvP.IsBattlegroundEnlistmentBonusActive
```lua
C_PvP.IsBattlegroundEnlistmentBonusActive() -> battlegroundActive: bool, brawlActive: bool
```

#### C_PvP.IsBrawlSoloRBG
```lua
C_PvP.IsBrawlSoloRBG() -> isBrawlSoloRBG: bool
```

#### C_PvP.IsBrawlSoloShuffle
```lua
C_PvP.IsBrawlSoloShuffle() -> isBrawlSoloShuffle: bool
```

#### C_PvP.IsInBrawl
```lua
C_PvP.IsInBrawl() -> isInBrawl: bool
```

#### C_PvP.IsInRatedMatchWithDeserterPenalty
```lua
C_PvP.IsInRatedMatchWithDeserterPenalty() -> isInRatedMatchWithDeserterPenalty: bool
```

#### C_PvP.IsMatchActive
```lua
C_PvP.IsMatchActive() -> isActive: bool
```

#### C_PvP.IsMatchComplete
```lua
C_PvP.IsMatchComplete() -> isComplete: bool
```

#### C_PvP.IsMatchConsideredArena
```lua
C_PvP.IsMatchConsideredArena() -> asArena: bool
```

#### C_PvP.IsMatchFactional
```lua
C_PvP.IsMatchFactional() -> isFactional: bool
```

#### C_PvP.IsPVPMap
```lua
C_PvP.IsPVPMap() -> isPVPMap: bool
```

#### C_PvP.IsRatedArena
```lua
C_PvP.IsRatedArena() -> isRatedArena: bool
```

#### C_PvP.IsRatedBattleground
```lua
C_PvP.IsRatedBattleground() -> isRatedBattleground: bool
```

#### C_PvP.IsRatedMap
```lua
C_PvP.IsRatedMap() -> isRatedMap: bool
```

#### C_PvP.IsRatedSoloRBG
```lua
C_PvP.IsRatedSoloRBG() -> isRatedSoloRBG: bool
```

#### C_PvP.IsRatedSoloShuffle
```lua
C_PvP.IsRatedSoloShuffle() -> isRatedSoloShuffle: bool
```

#### C_PvP.IsSoloRBG
```lua
C_PvP.IsSoloRBG() -> isSoloRBG: bool
```

#### C_PvP.IsSoloShuffle
```lua
C_PvP.IsSoloShuffle() -> isSoloShuffle: bool
```

#### C_PvP.IsSubZonePVPPOI
```lua
C_PvP.IsSubZonePVPPOI() -> result: bool
```

#### C_PvP.IsTrainingGroundsArena
```lua
C_PvP.IsTrainingGroundsArena(lfgDungeonsID: number) -> isTrainingGroundsArena: bool
```
Flags: secret args only when untainted

#### C_PvP.IsTrainingGroundsBG
```lua
C_PvP.IsTrainingGroundsBG(lfgDungeonsID: number) -> isTrainingGroundsBG: bool
```
Flags: secret args only when untainted

#### C_PvP.IsWarModeActive
```lua
C_PvP.IsWarModeActive() -> warModeActive: bool
```

#### C_PvP.IsWarModeDesired
```lua
C_PvP.IsWarModeDesired() -> warModeDesired: bool
```

#### C_PvP.IsWarModeFeatureEnabled
```lua
C_PvP.IsWarModeFeatureEnabled() -> warModeEnabled: bool
```

#### C_PvP.JoinBattlefield
```lua
C_PvP.JoinBattlefield(battlemasterListId: number)
```
Flags: restricted, secret args only when untainted

#### C_PvP.JoinBrawl
```lua
C_PvP.JoinBrawl(isSpecialBrawl: bool)
```
Flags: secret args only when untainted

#### C_PvP.JoinRandomTrainingGroundArena
```lua
C_PvP.JoinRandomTrainingGroundArena()
```

#### C_PvP.JoinRandomTrainingGroundBG
```lua
C_PvP.JoinRandomTrainingGroundBG()
```

#### C_PvP.JoinRatedBGBlitz
```lua
C_PvP.JoinRatedBGBlitz()
```

#### C_PvP.JoinTrainingGround
```lua
C_PvP.JoinTrainingGround(trainingGroundID: number)
```
Flags: secret args only when untainted

#### C_PvP.RequestCrowdControlSpell
```lua
C_PvP.RequestCrowdControlSpell(playerToken: UnitToken)
```
Flags: secret args only when untainted

#### C_PvP.SetPVP
```lua
C_PvP.SetPVP(enablePVP: bool)
```
Flags: restricted, secret args only when untainted

#### C_PvP.SetWarModeDesired
```lua
C_PvP.SetWarModeDesired(warModeDesired: bool)
```
Flags: restricted, secret args only when untainted

#### C_PvP.StartSoloRBGWarGameByName
```lua
C_PvP.StartSoloRBGWarGameByName(args: cstring) -> success: number
```
Flags: secret args only when untainted

#### C_PvP.StartSpectatorSoloRBGWarGame
```lua
C_PvP.StartSpectatorSoloRBGWarGame(opaqueID1: number, opaqueID2: number, specifiedMap: cstring, tournamentRules: bool) -> success: number
```
Flags: secret args only when untainted

#### C_PvP.TogglePVP
```lua
C_PvP.TogglePVP()
```
Flags: restricted

#### C_PvP.ToggleWarMode
```lua
C_PvP.ToggleWarMode()
```
Flags: restricted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ARENA_OPPONENT_UPDATE` | unitToken, updateReason | ✅ | ✅ |  |
| `ARENA_PREP_OPPONENT_SPECIALIZATIONS` |  | ✅ | ✅ |  |
| `ARENA_SEASON_WORLD_STATE` |  | ✅ | ✅ |  |
| `BATTLEFIELDS_CLOSED` |  | ✅ | ✅ |  |
| `BATTLEFIELDS_SHOW` | isArena, battleMasterListID | ✅ | ✅ |  |
| `BATTLEFIELD_AUTO_QUEUE` |  | ✅ | ✅ |  |
| `BATTLEFIELD_AUTO_QUEUE_EJECT` |  | ✅ | ✅ |  |
| `BATTLEFIELD_QUEUE_TIMEOUT` |  | ✅ | ✅ |  |
| `BATTLEGROUND_OBJECTIVES_UPDATE` |  | ✅ | ✅ |  |
| `BATTLEGROUND_POINTS_UPDATE` |  | ✅ | ✅ |  |
| `GDF_SIM_COMPLETE` |  | ✅ | ✅ |  |
| `HONOR_LEVEL_UPDATE` | isHigherLevel | ✅ | ✅ |  |
| `NOTIFY_PVP_AFK_RESULT` | offender, numBlackMarksOnOffender, numPlayersIHaveReported | ✅ | ✅ |  |
| `PLAYER_ENTERING_BATTLEGROUND` |  | ✅ | ✅ |  |
| `PLAYER_JOINED_PVP_MATCH` |  | ✅ | ✅ |  |
| `PLAYER_PVP_FLAG_CHANGED` | isPvpFlagged | ✅ | ✅ |  |
| `POST_MATCH_CURRENCY_REWARD_UPDATE` | reward | ✅ | ✅ |  |
| `POST_MATCH_ITEM_REWARD_UPDATE` |  | ✅ | ✅ |  |
| `PVPQUEUE_ANYWHERE_SHOW` |  | ✅ | ✅ |  |
| `PVPQUEUE_ANYWHERE_UPDATE_AVAILABLE` |  | ✅ | ✅ |  |
| `PVP_BRAWL_INFO_UPDATED` |  | ✅ | ✅ |  |
| `PVP_MATCH_ACTIVE` |  | ✅ | ✅ |  |
| `PVP_MATCH_COMPLETE` | winner, duration | ✅ | ✅ |  |
| `PVP_MATCH_INACTIVE` |  | ✅ | ✅ |  |
| `PVP_MATCH_STATE_CHANGED` |  | ✅ | ✅ |  |
| `PVP_RATED_STATS_UPDATE` |  | ✅ | ✅ |  |
| `PVP_REWARDS_UPDATE` |  | ✅ | ✅ |  |
| `PVP_ROLE_POPUP_HIDE` | readyCheckInfo | ✅ | ✅ |  |
| `PVP_ROLE_POPUP_SHOW` | readyCheckInfo | ✅ | ✅ |  |
| `PVP_ROLE_UPDATE` |  | ✅ | ✅ |  |
| `PVP_SPECIAL_EVENT_INFO_UPDATED` |  | ✅ | ✅ |  |
| `PVP_TYPES_ENABLED` | wargameBattlegrounds, ratedBattlegrounds, ratedArenas, ratedSoloShuffle, ratedBGBlitz | ✅ | ✅ |  |
| `PVP_VEHICLE_INFO_UPDATED` |  | ✅ | ✅ | unique |
| `PVP_WORLDSTATE_UPDATE` |  | ✅ | ✅ |  |
| `TRAINING_GROUNDS_ENABLED_STATUS_UPDATED` |  | ✅ | ✅ |  |
| `UPDATE_ACTIVE_BATTLEFIELD` |  | ✅ | ✅ |  |
| `UPDATE_BATTLEFIELD_SCORE` |  | ✅ | ✅ |  |
| `UPDATE_BATTLEFIELD_STATUS` | battleFieldIndex | ✅ | ✅ |  |
| `WARGAME_INVITE_SENT` |  | ✅ | ✅ |  |
| `WARGAME_REQUESTED` | opposingPartyMemberName, battlegroundName, timeoutSeconds, tournamentRules | ✅ | ✅ |  |
| `WARGAME_REQUEST_RESPONSE` | responderGUID, responderName, accepted | ✅ | ✅ |  |
| `WAR_MODE_STATUS_UPDATE` | warModeEnabled | ✅ | ✅ |  |
| `WORLD_PVP_QUEUE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### BattlefieldCurrencyReward (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `quantity` | number |  |

### BattlefieldItemReward (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `name` | cstring |  |
| `texture` | fileID |  |
| `quantity` | number |  |

### BattlefieldRewards (Structure)
| Field | Type | Notes |
|---|---|---|
| `honor` | number |  |
| `experience` | number |  |
| `itemRewards` | BattlefieldItemReward[]? |  |
| `currencyRewards` | BattlefieldCurrencyReward[]? |  |
| `roleShortageBonus` | RoleShortageReward? |  |

### BattlefieldVehicleInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `x` | number |  |
| `y` | number |  |
| `name` | cstring |  |
| `isOccupied` | bool |  |
| `atlas` | textureAtlas |  |
| `textureWidth` | number |  |
| `textureHeight` | number |  |
| `facing` | number |  |
| `isPlayer` | bool |  |
| `isAlive` | bool |  |
| `shouldDrawBelowPlayerBlips` | bool |  |

### BattlegroundInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `icon` | fileID? |  |
| `gameType` | cstring |  |
| `shortDescription` | cstring |  |
| `longDescription` | cstring |  |
| `mapDescription` | cstring |  |
| `maxPlayers` | number |  |
| `battlegroundID` | number? |  |
| `lfgDungeonID` | number? |  |
| `mapID` | number? |  |
| `isHoliday` | bool |  |
| `isRandom` | bool |  |
| `canEnter` | bool |  |
| `isTrainingGround` | bool |  |

### BattlemasterListInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `matchmakingType` | PvPMatchmakingType |  |
| `minPlayers` | number |  |
| `maxPlayers` | number |  |
| `icon` | fileID |  |
| `longDescription` | string |  |
| `shortDescription` | string |  |

### BrawlType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | BrawlType | = 0 |
| `Battleground` | BrawlType | = 1 |
| `Arena` | BrawlType | = 2 |
| `LFG` | BrawlType | = 3 |
| `SoloShuffle` | BrawlType | = 4 |
| `SoloRbg` | BrawlType | = 5 |

### HonorRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `honorLevelName` | string |  |
| `badgeFileDataID` | fileID |  |
| `achievementRewardedID` | number |  |

### LevelUpBattlegroundInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `icon` | fileID |  |
| `name` | string |  |
| `isEpic` | bool |  |

### MatchPVPStatColumn (Structure)
| Field | Type | Notes |
|---|---|---|
| `pvpStatID` | number |  |
| `columnHeaderID` | number |  |
| `orderIndex` | number |  |
| `name` | string |  |
| `tooltipTitle` | string |  |
| `tooltip` | string |  |

### PVPPersonalRatedInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `personalRating` | number |  |
| `bestSeasonRating` | number |  |
| `bestWeeklyRating` | number |  |
| `seasonPlayed` | number |  |
| `seasonWon` | number |  |
| `weeklyPlayed` | number |  |
| `weeklyWon` | number |  |
| `lastWeeksBestRating` | number |  |
| `hasWonBracketToday` | bool |  |
| `tier` | number |  |
| `ranking` | number? |  |
| `roundsSeasonPlayed` | number |  |
| `roundsSeasonWon` | number |  |
| `roundsWeeklyPlayed` | number |  |
| `roundsWeeklyWon` | number |  |

### PVPPostMatchCurrencyReward (Structure)
| Field | Type | Notes |
|---|---|---|
| `currencyType` | number |  |
| `quantityChanged` | number |  |

### PVPPostMatchItemReward (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | string |  |
| `link` | string |  |
| `quantity` | number |  |
| `specID` | number |  |
| `sex` | number |  |
| `isUpgraded` | bool |  |

### PVPScoreInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `guid` | WOWGUID |  |
| `killingBlows` | number |  |
| `honorableKills` | number |  |
| `deaths` | number |  |
| `honorGained` | number |  |
| `faction` | number |  |
| `raceName` | string |  |
| `gender` | number |  |
| `className` | string |  |
| `classToken` | string |  |
| `damageDone` | number |  |
| `healingDone` | number |  |
| `rating` | number |  |
| `ratingChange` | number |  |
| `prematchMMR` | number |  |
| `mmrChange` | number |  |
| `postmatchMMR` | number |  |
| `talentSpec` | string |  |
| `honorLevel` | number |  |
| `roleAssigned` | number |  |
| `stats` | PVPStatInfo[] |  |

### PVPStatInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `pvpStatID` | number |  |
| `pvpStatValue` | number |  |
| `orderIndex` | number |  |
| `name` | string |  |
| `tooltip` | string |  |
| `iconName` | string |  |

### PVPTeamInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `size` | number |  |
| `rating` | number |  |
| `ratingNew` | number |  |
| `ratingMMR` | number |  |

### PvPMatchState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Inactive` | PvPMatchState | = 0 |
| `Waiting` | PvPMatchState | = 1 |
| `StartUp` | PvPMatchState | = 2 |
| `Engaged` | PvPMatchState | = 3 |
| `PostRound` | PvPMatchState | = 4 |
| `Complete` | PvPMatchState | = 5 |

### PvpBrawlInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `brawlID` | number |  |
| `name` | string |  |
| `shortDescription` | string |  |
| `longDescription` | string |  |
| `canQueue` | bool |  |
| `minLevel` | number |  |
| `maxLevel` | number |  |
| `groupsAllowed` | bool |  |
| `crossFactionAllowed` | bool | default False |
| `timeLeftUntilNextChange` | number? |  |
| `brawlType` | BrawlType |  |
| `mapNames` | string[] |  |
| `includesAllArenas` | bool | default False |
| `minItemLevel` | number | default 0 |
| `shouldHideRewardIcon` | bool | default False |

### PvpReadyCheckInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `roles` | PvpRoleQueueInfo[] |  |
| `numPlayersAccepted` | number |  |
| `numPlayersDeclined` | number |  |
| `totalNumPlayers` | number |  |

### PvpRoleQueueInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `role` | cstring |  |
| `totalRole` | number |  |
| `totalAccepted` | number |  |
| `totalDeclined` | number |  |

### PvpScalingData (Structure)
| Field | Type | Notes |
|---|---|---|
| `scalingDataID` | number |  |
| `specializationID` | number |  |
| `name` | cstring |  |
| `value` | number |  |

### PvpTierInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `descendRating` | number |  |
| `ascendRating` | number |  |
| `descendTier` | number |  |
| `ascendTier` | number |  |
| `pvpTierEnum` | number |  |
| `tierIconID` | fileID |  |

### RandomBGInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `canQueue` | bool |  |
| `bgID` | number |  |
| `bgIndex` | luaIndex |  |
| `hasRandomWinToday` | bool |  |
| `minLevel` | number |  |
| `maxLevel` | number |  |
| `name` | string |  |

### RatedBGBlitzSpecStats (Structure)
| Field | Type | Notes |
|---|---|---|
| `weeklyMostPlayedSpecID` | number |  |
| `weeklyMostPlayedSpecGames` | number |  |
| `seasonMostPlayedSpecID` | number |  |
| `seasonMostPlayedSpecGames` | number |  |

### RatedMatchDeserterPenalty (Structure)
| Field | Type | Notes |
|---|---|---|
| `personalRatingChange` | number |  |
| `queuePenaltySpellID` | number |  |
| `queuePenaltyDuration` | number |  |

### RatedSoloShuffleSpecStats (Structure)
| Field | Type | Notes |
|---|---|---|
| `weeklyMostPlayedSpecID` | number |  |
| `weeklyMostPlayedSpecRounds` | number |  |
| `seasonMostPlayedSpecID` | number |  |
| `seasonMostPlayedSpecRounds` | number |  |

### RoleShortageReward (Structure)
| Field | Type | Notes |
|---|---|---|
| `validRoles` | cstring[] |  |
| `rewardSpellID` | number |  |
| `rewardItemID` | number |  |

### WorldPVPBattlegroundInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `bgID` | number |  |
| `name` | string |  |
| `isActive` | bool |  |
| `canQueue` | bool |  |
| `canEnter` | bool |  |
| `startTime` | time_t |  |
| `minLevel` | number |  |
| `maxLevel` | number |  |

