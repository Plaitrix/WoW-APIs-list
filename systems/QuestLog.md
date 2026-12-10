# QuestLog (`C_QuestLog`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_QuestLog.AbandonQuest()` |  | ✅ | ✅ |  |
| `C_QuestLog.AddQuestWatch(questID)` | wasWatched | ✅ | ✅ |  |
| `C_QuestLog.AddWorldQuestWatch(questID, [watchType])` | wasWatched | ✅ | ✅ |  |
| `C_QuestLog.CanAbandonQuest(questID)` | canAbandon | ✅ | ✅ |  |
| `C_QuestLog.DoesQuestAwardReputationWithFaction(questID, targetFactionID)` | awardsReputation | ✅ | ✅ |  |
| `C_QuestLog.GetAbandonQuest()` | questID | ✅ | ✅ |  |
| `C_QuestLog.GetAbandonQuestItems()` | itemIDs | ✅ | ✅ |  |
| `C_QuestLog.GetActivePreyQuest()` | questID | ✅ | ✅ |  |
| `C_QuestLog.GetActiveThreatMaps()` | uiMapIDs | ✅ | ✅ |  |
| `C_QuestLog.GetAllCompletedQuestIDs()` | quests | ✅ | ✅ |  |
| `C_QuestLog.GetBountiesForMapID(uiMapID)` | bounties | ✅ | ✅ |  |
| `C_QuestLog.GetBountySetInfoForMapID(uiMapID)` | displayLocation, lockQuestID, bountySetID, isActivitySet | ✅ | ✅ |  |
| `C_QuestLog.GetDistanceSqToQuest(questID)` | distanceSq, onContinent | ✅ | ✅ |  |
| `C_QuestLog.GetHeaderIndexForQuest(questID)` | index | ✅ | ✅ |  |
| `C_QuestLog.GetInfo(questLogIndex)` | info | ✅ | ✅ |  |
| `C_QuestLog.GetLogIndexForQuestID(questID)` | questLogIndex | ✅ | ✅ |  |
| `C_QuestLog.GetMapForQuestPOIs()` | uiMapID | ✅ | ✅ |  |
| `C_QuestLog.GetMaxNumQuests()` | maxNumQuests | ✅ | ✅ |  |
| `C_QuestLog.GetMaxNumQuestsCanAccept()` | maxNumQuestsCanAccept | ✅ | ✅ |  |
| `C_QuestLog.GetNextWaypoint(questID)` | mapID, x, y | ✅ | ✅ |  |
| `C_QuestLog.GetNextWaypointForMap(questID, uiMapID)` | x, y | ✅ | ✅ |  |
| `C_QuestLog.GetNextWaypointText(questID)` | waypointText | ✅ | ✅ |  |
| `C_QuestLog.GetNumQuestLogEntries()` | numShownEntries, numQuests | ✅ | ✅ |  |
| `C_QuestLog.GetNumQuestObjectives(questID)` | leaderboardCount | ✅ | ✅ |  |
| `C_QuestLog.GetNumQuestWatches()` | numQuestWatches | ✅ | ✅ |  |
| `C_QuestLog.GetNumWorldQuestWatches()` | numQuestWatches | ✅ | ✅ |  |
| `C_QuestLog.GetQuestAdditionalHighlights(questID)` | uiMapID, worldQuests, worldQuestsElite, dungeons, treasures | ✅ | ✅ |  |
| `C_QuestLog.GetQuestDetailsTheme(questID)` | theme | ✅ | ✅ |  |
| `C_QuestLog.GetQuestDifficultyLevel(questID)` | level | ✅ | ✅ |  |
| `C_QuestLog.GetQuestIDForLogIndex(questLogIndex)` | questID | ✅ | ✅ |  |
| `C_QuestLog.GetQuestIDForQuestWatchIndex(questWatchIndex)` | questID | ✅ | ✅ |  |
| `C_QuestLog.GetQuestIDForWorldQuestWatchIndex(questWatchIndex)` | questID | ✅ | ✅ |  |
| `C_QuestLog.GetQuestLogMajorFactionReputationRewards(questID)` | reputationRewards | ✅ | ✅ |  |
| `C_QuestLog.GetQuestLogPortraitGiver([questLogIndex])` | portraitGiver, portraitGiverText, portraitGiverName, portraitGiverMount, portraitGiverModelSceneID | ✅ | ✅ |  |
| `C_QuestLog.GetQuestObjectives(questID)` | objectives | ✅ | ✅ |  |
| `C_QuestLog.GetQuestRewardCurrencies(questID)` | questRewardCurrencies | ✅ | ✅ |  |
| `C_QuestLog.GetQuestRewardCurrencyInfo(questID, currencyIndex, isChoice)` | questRewardCurrencyInfo | ✅ | ✅ |  |
| `C_QuestLog.GetQuestTagInfo(questID)` | info | ✅ | ✅ |  |
| `C_QuestLog.GetQuestTimers()` | questTimers | ✅ | ✅ |  |
| `C_QuestLog.GetQuestType(questID)` | questType | ✅ | ✅ |  |
| `C_QuestLog.GetQuestWatchType(questID)` | watchType | ✅ | ✅ |  |
| `C_QuestLog.GetQuestsOnMap(uiMapID)` | quests | ✅ | ✅ |  |
| `C_QuestLog.GetRequiredMoney([questID])` | requiredMoney | ✅ | ✅ |  |
| `C_QuestLog.GetSelectedQuest()` | questID | ✅ | ✅ |  |
| `C_QuestLog.GetSuggestedGroupSize(questID)` | suggestedGroupSize | ✅ | ✅ |  |
| `C_QuestLog.GetTimeAllowed(questID)` | totalTime, elapsedTime | ✅ | ✅ |  |
| `C_QuestLog.GetTitleForLogIndex(questLogIndex)` | title | ✅ | ✅ |  |
| `C_QuestLog.GetTitleForQuestID(questID)` | title | ✅ | ✅ |  |
| `C_QuestLog.GetTrivialRange()` | range | ✅ | ✅ |  |
| `C_QuestLog.GetZoneStoryInfo(uiMapID)` | achievementID, storyMapID | ✅ | ✅ |  |
| `C_QuestLog.HasActiveThreats()` | hasActiveThreats | ✅ | ✅ |  |
| `C_QuestLog.IsAccountQuest(questID)` | isAccountQuest | ✅ | ✅ |  |
| `C_QuestLog.IsComplete(questID)` | isComplete | ✅ | ✅ |  |
| `C_QuestLog.IsEliteQuest(questID)` | isEliteQuest | ✅ | ✅ |  |
| `C_QuestLog.IsFailed(questID)` | isFailed | ✅ | ✅ |  |
| `C_QuestLog.IsImportantQuest(questID)` | isImportant | ✅ | ✅ |  |
| `C_QuestLog.IsMetaQuest(questID)` | isMeta | ✅ | ✅ |  |
| `C_QuestLog.IsOnMap(questID)` | onMap, hasLocalPOI | ✅ | ✅ |  |
| `C_QuestLog.IsOnQuest(questID)` | isOnQuest | ✅ | ✅ |  |
| `C_QuestLog.IsPushableQuest(questID)` | isPushable | ✅ | ✅ |  |
| `C_QuestLog.IsQuestBounty(questID)` | isBounty | ✅ | ✅ |  |
| `C_QuestLog.IsQuestCalling(questID)` | isCalling | ✅ | ✅ |  |
| `C_QuestLog.IsQuestCriteriaForBounty(questID, bountyQuestID)` | isCriteriaForBounty | ✅ | ✅ |  |
| `C_QuestLog.IsQuestDisabledForSession(questID)` | isDisabled | ✅ | ✅ |  |
| `C_QuestLog.IsQuestFlaggedCompleted(questID)` | isCompleted | ✅ | ✅ |  |
| `C_QuestLog.IsQuestFlaggedCompletedOnAccount(questID)` | isCompletedOnAccount | ✅ | ✅ |  |
| `C_QuestLog.IsQuestFromContentPush(questID)` | isFromContentPush | ✅ | ✅ |  |
| `C_QuestLog.IsQuestInvasion(questID)` | isInvasion | ✅ | ✅ |  |
| `C_QuestLog.IsQuestReplayable(questID)` | isReplayable | ✅ | ✅ |  |
| `C_QuestLog.IsQuestReplayedRecently(questID)` | recentlyReplayed | ✅ | ✅ |  |
| `C_QuestLog.IsQuestTask(questID)` | isTask | ✅ | ✅ |  |
| `C_QuestLog.IsQuestTrivial(questID)` | isTrivial | ✅ | ✅ |  |
| `C_QuestLog.IsRepeatableQuest(questID)` | isRepeatable | ✅ | ✅ |  |
| `C_QuestLog.IsThreatQuest(questID)` | isThreat | ✅ | ✅ |  |
| `C_QuestLog.IsUnitOnQuest(unit, questID)` | isOnQuest | ✅ | ✅ |  |
| `C_QuestLog.IsWorldQuest(questID)` | isWorldQuest | ✅ | ✅ |  |
| `C_QuestLog.QuestCanHaveWarModeBonus(questID)` | hasBonus | ✅ | ✅ |  |
| `C_QuestLog.QuestContainsFirstTimeRepBonusForPlayer(questID)` | questContainsFirstTimeRepBonusForPlayer | ✅ | ✅ |  |
| `C_QuestLog.QuestHasQuestSessionBonus(questID)` | hasBonus | ✅ | ✅ |  |
| `C_QuestLog.QuestHasWarModeBonus(questID)` | hasBonus | ✅ | ✅ |  |
| `C_QuestLog.QuestIgnoresAccountCompletedFiltering(questID)` | questIgnoresAccountCompletedFiltering | ✅ | ✅ |  |
| `C_QuestLog.ReadyForTurnIn(questID)` | readyForTurnIn | ✅ | ✅ |  |
| `C_QuestLog.RemoveQuestWatch(questID)` | wasRemoved | ✅ | ✅ |  |
| `C_QuestLog.RemoveWorldQuestWatch(questID)` | wasRemoved | ✅ | ✅ |  |
| `C_QuestLog.RequestLoadQuestByID(questID)` |  | ✅ | ✅ |  |
| `C_QuestLog.SetAbandonQuest()` |  | ✅ | ✅ |  |
| `C_QuestLog.SetMapForQuestPOIs(uiMapID)` |  | ✅ | ✅ |  |
| `C_QuestLog.SetSelectedQuest(questID)` |  | ✅ | ✅ |  |
| `C_QuestLog.ShouldDisplayTimeRemaining(questID)` | displayTimeRemaining | ✅ | ✅ |  |
| `C_QuestLog.ShouldShowQuestRewards(questID)` | shouldShow | ✅ | ✅ |  |
| `C_QuestLog.SortQuestWatches()` |  | ✅ | ✅ |  |
| `C_QuestLog.UnitIsRelatedToActiveQuest(unit)` | isRelatedToActiveQuest | ✅ | ✅ |  |
| `C_QuestLog.UpdateCampaignHeaders()` |  | ✅ | ✅ |  |

### Signatures

#### C_QuestLog.AbandonQuest
```lua
C_QuestLog.AbandonQuest()
```

#### C_QuestLog.AddQuestWatch
```lua
C_QuestLog.AddQuestWatch(questID: number) -> wasWatched: bool
```
Flags: secret args only when untainted

#### C_QuestLog.AddWorldQuestWatch
```lua
C_QuestLog.AddWorldQuestWatch(questID: number, watchType: QuestWatchType?) -> wasWatched: bool
```
Flags: secret args only when untainted

#### C_QuestLog.CanAbandonQuest
```lua
C_QuestLog.CanAbandonQuest(questID: number) -> canAbandon: bool
```
Flags: secret args only when untainted

#### C_QuestLog.DoesQuestAwardReputationWithFaction
```lua
C_QuestLog.DoesQuestAwardReputationWithFaction(questID: number, targetFactionID: number) -> awardsReputation: bool
```
Flags: secret args only when untainted

#### C_QuestLog.GetAbandonQuest
```lua
C_QuestLog.GetAbandonQuest() -> questID: number
```

#### C_QuestLog.GetAbandonQuestItems
```lua
C_QuestLog.GetAbandonQuestItems() -> itemIDs: number[]
```

#### C_QuestLog.GetActivePreyQuest
```lua
C_QuestLog.GetActivePreyQuest() -> questID: number
```

#### C_QuestLog.GetActiveThreatMaps
```lua
C_QuestLog.GetActiveThreatMaps() -> uiMapIDs: number[]
```

#### C_QuestLog.GetAllCompletedQuestIDs
```lua
C_QuestLog.GetAllCompletedQuestIDs() -> quests: number[]
```

#### C_QuestLog.GetBountiesForMapID
```lua
C_QuestLog.GetBountiesForMapID(uiMapID: number) -> bounties: BountyInfo[]?
```
Flags: secret args only when untainted

#### C_QuestLog.GetBountySetInfoForMapID
```lua
C_QuestLog.GetBountySetInfoForMapID(uiMapID: number) -> displayLocation: MapOverlayDisplayLocation, lockQuestID: number, bountySetID: number, isActivitySet: bool
```
Flags: secret args only when untainted

#### C_QuestLog.GetDistanceSqToQuest
```lua
C_QuestLog.GetDistanceSqToQuest(questID: number) -> distanceSq: number, onContinent: bool
```
Flags: secret args only when untainted

#### C_QuestLog.GetHeaderIndexForQuest
```lua
C_QuestLog.GetHeaderIndexForQuest(questID: number) -> index: luaIndex?
```
Flags: secret args only when untainted

#### C_QuestLog.GetInfo
```lua
C_QuestLog.GetInfo(questLogIndex: luaIndex) -> info: QuestInfo?
```
Flags: secret args only when untainted

#### C_QuestLog.GetLogIndexForQuestID
> Only returns a log index for actual quests, not headers
```lua
C_QuestLog.GetLogIndexForQuestID(questID: number) -> questLogIndex: luaIndex?
```
Flags: secret args only when untainted

#### C_QuestLog.GetMapForQuestPOIs
```lua
C_QuestLog.GetMapForQuestPOIs() -> uiMapID: number
```

#### C_QuestLog.GetMaxNumQuests
> This is the maximum number of quests a player can be on, including hidden quests, world quests, emissaries etc
```lua
C_QuestLog.GetMaxNumQuests() -> maxNumQuests: number
```

#### C_QuestLog.GetMaxNumQuestsCanAccept
> This is the maximum number of standard quests a player can accept. These are quests that are normally visible in the quest log.
```lua
C_QuestLog.GetMaxNumQuestsCanAccept() -> maxNumQuestsCanAccept: number
```

#### C_QuestLog.GetNextWaypoint
```lua
C_QuestLog.GetNextWaypoint(questID: number) -> mapID: number, x: number, y: number
```
Flags: secret args only when untainted

#### C_QuestLog.GetNextWaypointForMap
```lua
C_QuestLog.GetNextWaypointForMap(questID: number, uiMapID: number) -> x: number, y: number
```
Flags: secret args only when untainted

#### C_QuestLog.GetNextWaypointText
```lua
C_QuestLog.GetNextWaypointText(questID: number) -> waypointText: string
```
Flags: secret args only when untainted

#### C_QuestLog.GetNumQuestLogEntries
```lua
C_QuestLog.GetNumQuestLogEntries() -> numShownEntries: number, numQuests: number
```

#### C_QuestLog.GetNumQuestObjectives
```lua
C_QuestLog.GetNumQuestObjectives(questID: number) -> leaderboardCount: number
```
Flags: secret args only when untainted

#### C_QuestLog.GetNumQuestWatches
```lua
C_QuestLog.GetNumQuestWatches() -> numQuestWatches: number
```

#### C_QuestLog.GetNumWorldQuestWatches
```lua
C_QuestLog.GetNumWorldQuestWatches() -> numQuestWatches: number
```

#### C_QuestLog.GetQuestAdditionalHighlights
```lua
C_QuestLog.GetQuestAdditionalHighlights(questID: number) -> uiMapID: number, worldQuests: bool, worldQuestsElite: bool, dungeons: bool, treasures: bool
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestDetailsTheme
```lua
C_QuestLog.GetQuestDetailsTheme(questID: number) -> theme: QuestTheme?
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestDifficultyLevel
```lua
C_QuestLog.GetQuestDifficultyLevel(questID: number) -> level: number
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestIDForLogIndex
> Only returns a questID for actual quests, not headers
```lua
C_QuestLog.GetQuestIDForLogIndex(questLogIndex: luaIndex) -> questID: number?
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestIDForQuestWatchIndex
```lua
C_QuestLog.GetQuestIDForQuestWatchIndex(questWatchIndex: luaIndex) -> questID: number?
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestIDForWorldQuestWatchIndex
```lua
C_QuestLog.GetQuestIDForWorldQuestWatchIndex(questWatchIndex: luaIndex) -> questID: number?
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestLogMajorFactionReputationRewards
```lua
C_QuestLog.GetQuestLogMajorFactionReputationRewards(questID: number) -> reputationRewards: QuestRewardReputationInfo[]
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestLogPortraitGiver
```lua
C_QuestLog.GetQuestLogPortraitGiver(questLogIndex: luaIndex?) -> portraitGiver: number, portraitGiverText: cstring, portraitGiverName: cstring, portraitGiverMount: number, portraitGiverModelSceneID: number?
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestObjectives
```lua
C_QuestLog.GetQuestObjectives(questID: number) -> objectives: QuestObjectiveInfo[]
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestRewardCurrencies
```lua
C_QuestLog.GetQuestRewardCurrencies(questID: number) -> questRewardCurrencies: QuestRewardCurrencyInfo[]
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestRewardCurrencyInfo
```lua
C_QuestLog.GetQuestRewardCurrencyInfo(questID: number, currencyIndex: luaIndex, isChoice: bool) -> questRewardCurrencyInfo: QuestRewardCurrencyInfo?
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestTagInfo
```lua
C_QuestLog.GetQuestTagInfo(questID: number) -> info: QuestTagInfo?
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestTimers
```lua
C_QuestLog.GetQuestTimers() -> questTimers: QuestTimerInfo[]
```

#### C_QuestLog.GetQuestType
```lua
C_QuestLog.GetQuestType(questID: number) -> questType: number?
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestWatchType
```lua
C_QuestLog.GetQuestWatchType(questID: number) -> watchType: QuestWatchType?
```
Flags: secret args only when untainted

#### C_QuestLog.GetQuestsOnMap
```lua
C_QuestLog.GetQuestsOnMap(uiMapID: number) -> quests: QuestPOIMapInfo[]
```
Flags: secret args only when untainted

#### C_QuestLog.GetRequiredMoney
> Uses the selected quest if no questID is provided
```lua
C_QuestLog.GetRequiredMoney(questID: number?) -> requiredMoney: number
```
Flags: secret args only when untainted

#### C_QuestLog.GetSelectedQuest
```lua
C_QuestLog.GetSelectedQuest() -> questID: number
```

#### C_QuestLog.GetSuggestedGroupSize
```lua
C_QuestLog.GetSuggestedGroupSize(questID: number) -> suggestedGroupSize: number
```
Flags: secret args only when untainted

#### C_QuestLog.GetTimeAllowed
```lua
C_QuestLog.GetTimeAllowed(questID: number) -> totalTime: number, elapsedTime: number
```
Flags: secret args only when untainted

#### C_QuestLog.GetTitleForLogIndex
> Returns a valid title for anything that is in the quest log.
```lua
C_QuestLog.GetTitleForLogIndex(questLogIndex: luaIndex) -> title: cstring?
```
Flags: secret args only when untainted

#### C_QuestLog.GetTitleForQuestID
> Only returns a valid title for quests, header titles cannot be discovered using this.
```lua
C_QuestLog.GetTitleForQuestID(questID: number) -> title: cstring?
```
Flags: secret args only when untainted

#### C_QuestLog.GetTrivialRange
```lua
C_QuestLog.GetTrivialRange() -> range: number
```

#### C_QuestLog.GetZoneStoryInfo
```lua
C_QuestLog.GetZoneStoryInfo(uiMapID: number) -> achievementID: number, storyMapID: number
```
Flags: secret args only when untainted

#### C_QuestLog.HasActiveThreats
```lua
C_QuestLog.HasActiveThreats() -> hasActiveThreats: bool
```

#### C_QuestLog.IsAccountQuest
```lua
C_QuestLog.IsAccountQuest(questID: number) -> isAccountQuest: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsComplete
```lua
C_QuestLog.IsComplete(questID: number) -> isComplete: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsEliteQuest
```lua
C_QuestLog.IsEliteQuest(questID: number) -> isEliteQuest: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsFailed
```lua
C_QuestLog.IsFailed(questID: number) -> isFailed: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsImportantQuest
```lua
C_QuestLog.IsImportantQuest(questID: number) -> isImportant: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsMetaQuest
```lua
C_QuestLog.IsMetaQuest(questID: number) -> isMeta: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsOnMap
```lua
C_QuestLog.IsOnMap(questID: number) -> onMap: bool, hasLocalPOI: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsOnQuest
```lua
C_QuestLog.IsOnQuest(questID: number) -> isOnQuest: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsPushableQuest
```lua
C_QuestLog.IsPushableQuest(questID: number) -> isPushable: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestBounty
```lua
C_QuestLog.IsQuestBounty(questID: number) -> isBounty: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestCalling
```lua
C_QuestLog.IsQuestCalling(questID: number) -> isCalling: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestCriteriaForBounty
```lua
C_QuestLog.IsQuestCriteriaForBounty(questID: number, bountyQuestID: number) -> isCriteriaForBounty: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestDisabledForSession
```lua
C_QuestLog.IsQuestDisabledForSession(questID: number) -> isDisabled: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestFlaggedCompleted
```lua
C_QuestLog.IsQuestFlaggedCompleted(questID: number) -> isCompleted: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestFlaggedCompletedOnAccount
```lua
C_QuestLog.IsQuestFlaggedCompletedOnAccount(questID: number) -> isCompletedOnAccount: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestFromContentPush
```lua
C_QuestLog.IsQuestFromContentPush(questID: number) -> isFromContentPush: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestInvasion
```lua
C_QuestLog.IsQuestInvasion(questID: number) -> isInvasion: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestReplayable
```lua
C_QuestLog.IsQuestReplayable(questID: number) -> isReplayable: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestReplayedRecently
```lua
C_QuestLog.IsQuestReplayedRecently(questID: number) -> recentlyReplayed: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestTask
```lua
C_QuestLog.IsQuestTask(questID: number) -> isTask: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsQuestTrivial
```lua
C_QuestLog.IsQuestTrivial(questID: number) -> isTrivial: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsRepeatableQuest
```lua
C_QuestLog.IsRepeatableQuest(questID: number) -> isRepeatable: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsThreatQuest
```lua
C_QuestLog.IsThreatQuest(questID: number) -> isThreat: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsUnitOnQuest
```lua
C_QuestLog.IsUnitOnQuest(unit: UnitToken, questID: number) -> isOnQuest: bool
```
Flags: secret args only when untainted

#### C_QuestLog.IsWorldQuest
```lua
C_QuestLog.IsWorldQuest(questID: number) -> isWorldQuest: bool
```
Flags: secret args only when untainted

#### C_QuestLog.QuestCanHaveWarModeBonus
> Tests whether a quest is eligible for warmode bonuses (e.g. most world quests, some daily quests
```lua
C_QuestLog.QuestCanHaveWarModeBonus(questID: number) -> hasBonus: bool
```
Flags: secret args only when untainted

#### C_QuestLog.QuestContainsFirstTimeRepBonusForPlayer
```lua
C_QuestLog.QuestContainsFirstTimeRepBonusForPlayer(questID: number) -> questContainsFirstTimeRepBonusForPlayer: bool
```
Flags: secret args only when untainted

#### C_QuestLog.QuestHasQuestSessionBonus
```lua
C_QuestLog.QuestHasQuestSessionBonus(questID: number) -> hasBonus: bool
```
Flags: secret args only when untainted

#### C_QuestLog.QuestHasWarModeBonus
> Tests whether a quest in the player's quest log that is eligible for warmode bonuses (see 'QuestCanHaveWarModeBOnus') has been completed in warmode (including accepting it)
```lua
C_QuestLog.QuestHasWarModeBonus(questID: number) -> hasBonus: bool
```
Flags: secret args only when untainted

#### C_QuestLog.QuestIgnoresAccountCompletedFiltering
```lua
C_QuestLog.QuestIgnoresAccountCompletedFiltering(questID: number) -> questIgnoresAccountCompletedFiltering: bool
```
Flags: secret args only when untainted

#### C_QuestLog.ReadyForTurnIn
```lua
C_QuestLog.ReadyForTurnIn(questID: number) -> readyForTurnIn: bool?
```
Flags: secret args only when untainted

#### C_QuestLog.RemoveQuestWatch
```lua
C_QuestLog.RemoveQuestWatch(questID: number) -> wasRemoved: bool
```
Flags: secret args only when untainted

#### C_QuestLog.RemoveWorldQuestWatch
```lua
C_QuestLog.RemoveWorldQuestWatch(questID: number) -> wasRemoved: bool
```
Flags: secret args only when untainted

#### C_QuestLog.RequestLoadQuestByID
```lua
C_QuestLog.RequestLoadQuestByID(questID: number)
```
Flags: secret args only when untainted

#### C_QuestLog.SetAbandonQuest
```lua
C_QuestLog.SetAbandonQuest()
```

#### C_QuestLog.SetMapForQuestPOIs
```lua
C_QuestLog.SetMapForQuestPOIs(uiMapID: number)
```
Flags: secret args only when untainted

#### C_QuestLog.SetSelectedQuest
```lua
C_QuestLog.SetSelectedQuest(questID: number)
```
Flags: secret args only when untainted

#### C_QuestLog.ShouldDisplayTimeRemaining
```lua
C_QuestLog.ShouldDisplayTimeRemaining(questID: number) -> displayTimeRemaining: bool
```
Flags: secret args only when untainted

#### C_QuestLog.ShouldShowQuestRewards
```lua
C_QuestLog.ShouldShowQuestRewards(questID: number) -> shouldShow: bool
```
Flags: secret args only when untainted

#### C_QuestLog.SortQuestWatches
```lua
C_QuestLog.SortQuestWatches()
```

#### C_QuestLog.UnitIsRelatedToActiveQuest
```lua
C_QuestLog.UnitIsRelatedToActiveQuest(unit: UnitToken) -> isRelatedToActiveQuest: bool
```
Flags: secret args only when untainted

#### C_QuestLog.UpdateCampaignHeaders
```lua
C_QuestLog.UpdateCampaignHeaders()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `QUESTLINE_UPDATE` | requestRequired | ✅ | ✅ |  |
| `QUEST_ACCEPTED` | questId | ✅ | ✅ |  |
| `QUEST_AUTOCOMPLETE` | questId | ✅ | ✅ |  |
| `QUEST_COMPLETE` |  | ✅ | ✅ |  |
| `QUEST_DATA_LOAD_RESULT` | questID, success | ✅ | ✅ |  |
| `QUEST_DETAIL` | questStartItemID | ✅ | ✅ |  |
| `QUEST_LOG_CRITERIA_UPDATE` | questID, specificTreeID, description, numFulfilled, numRequired | ✅ | ✅ |  |
| `QUEST_LOG_UPDATE` |  | ✅ | ✅ | unique |
| `QUEST_POI_UPDATE` |  | ✅ | ✅ | unique |
| `QUEST_REMOVED` | questID, wasReplayQuest | ✅ | ✅ |  |
| `QUEST_TURNED_IN` | questID, xpReward, moneyReward | ✅ | ✅ |  |
| `QUEST_WATCH_LIST_CHANGED` | questID, added | ✅ | ✅ | unique |
| `QUEST_WATCH_UPDATE` | questID | ✅ | ✅ |  |
| `TASK_PROGRESS_UPDATE` |  | ✅ | ✅ |  |
| `TREASURE_PICKER_CACHE_FLUSH` |  | ✅ | ✅ |  |
| `WAYPOINT_UPDATE` |  | ✅ | ✅ |  |
| `WORLD_QUEST_COMPLETED_BY_SPELL` | questID | ✅ | ✅ |  |

## Tables (enums and structures)

### MapOverlayDisplayLocation (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Default` | MapOverlayDisplayLocation | = 0 |
| `BottomLeft` | MapOverlayDisplayLocation | = 1 |
| `TopLeft` | MapOverlayDisplayLocation | = 2 |
| `BottomRight` | MapOverlayDisplayLocation | = 3 |
| `TopRight` | MapOverlayDisplayLocation | = 4 |
| `Hidden` | MapOverlayDisplayLocation | = 5 |

### QuestFrequency (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Default` | QuestFrequency | = 0 |
| `Daily` | QuestFrequency | = 1 |
| `Weekly` | QuestFrequency | = 2 |
| `ResetByScheduler` | QuestFrequency | = 3 |

### QuestInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `title` | string |  |
| `questLogIndex` | luaIndex |  |
| `questID` | number |  |
| `campaignID` | number? |  |
| `level` | number |  |
| `difficultyLevel` | number |  |
| `suggestedGroup` | number |  |
| `frequency` | QuestFrequency? |  |
| `isHeader` | bool |  |
| `useMinimalHeader` | bool |  |
| `sortAsNormalQuest` | bool |  |
| `isCollapsed` | bool |  |
| `startEvent` | bool |  |
| `isTask` | bool |  |
| `isBounty` | bool |  |
| `isStory` | bool |  |
| `isScaling` | bool |  |
| `isOnMap` | bool |  |
| `hasLocalPOI` | bool |  |
| `isHidden` | bool |  |
| `isAutoComplete` | bool |  |
| `overridesSortOrder` | bool |  |
| `readyForTranslation` | bool | default True |
| `isInternalOnly` | bool |  |
| `isAbandonOnDisable` | bool |  |
| `headerSortKey` | number? |  |
| `questClassification` | QuestClassification |  |

### QuestObjectiveInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `text` | string |  |
| `type` | string |  |
| `finished` | bool |  |
| `numFulfilled` | number |  |
| `numRequired` | number |  |
| `objectiveType` | QuestObjectiveType? |  |

### QuestTag (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Group` | QuestTag | = 1 |
| `PvP` | QuestTag | = 41 |
| `Raid` | QuestTag | = 62 |
| `Dungeon` | QuestTag | = 81 |
| `Legendary` | QuestTag | = 83 |
| `Heroic` | QuestTag | = 85 |
| `Raid10` | QuestTag | = 88 |
| `Raid25` | QuestTag | = 89 |
| `Scenario` | QuestTag | = 98 |
| `Account` | QuestTag | = 102 |
| `CombatAlly` | QuestTag | = 266 |
| `Delve` | QuestTag | = 288 |

### QuestTagInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `tagName` | cstring |  |
| `tagID` | number |  |
| `worldQuestType` | number? |  |
| `quality` | WorldQuestQuality? |  |
| `tradeskillLineID` | number? |  |
| `isElite` | bool? |  |
| `displayExpiration` | bool? |  |

### QuestTheme (Structure)
| Field | Type | Notes |
|---|---|---|
| `background` | textureAtlas |  |
| `seal` | textureAtlas |  |
| `signature` | cstring |  |
| `poiIcon` | textureAtlas |  |
| `mapPinInfo` | UIMapPinInfo? |  |

### QuestTimerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `questID` | number |  |
| `questTimer` | number |  |

### QuestWatchType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Automatic` | QuestWatchType | = 0 |
| `Manual` | QuestWatchType | = 1 |

### WorldQuestQuality (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Common` | WorldQuestQuality | = 0 |
| `Rare` | WorldQuestQuality | = 1 |
| `Epic` | WorldQuestQuality | = 2 |

