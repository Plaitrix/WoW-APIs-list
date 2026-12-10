# GarrisonInfo (`C_Garrison`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Garrison.AddFollowerToMission(missionID, followerID, [boardIndex])` | followerAdded | ✅ | ✅ |  |
| `C_Garrison.GetAutoCombatDamageClassValues()` | damageClassStrings | ✅ | ✅ |  |
| `C_Garrison.GetAutoMissionBoardState(missionID)` | targetInfo | ✅ | ✅ |  |
| `C_Garrison.GetAutoMissionEnvironmentEffect(missionID)` | autoMissionEnvEffect | ✅ | ✅ |  |
| `C_Garrison.GetAutoMissionTargetingInfo(missionID, followerID, casterBoardIndex)` | targetInfo | ✅ | ✅ |  |
| `C_Garrison.GetAutoMissionTargetingInfoForSpell(missionID, autoCombatSpellID, casterBoardIndex)` | targetInfo | ✅ | ✅ |  |
| `C_Garrison.GetAutoTroops(followerType)` | autoTroopInfo | ✅ | ✅ |  |
| `C_Garrison.GetCombatLogSpellInfo(autoCombatSpellID)` | spellInfo | ✅ | ✅ |  |
| `C_Garrison.GetCurrentCypherEquipmentLevel()` | equipmentLevel | ✅ | ✅ |  |
| `C_Garrison.GetCurrentGarrTalentTreeFriendshipFactionID()` | currentGarrTalentTreeFriendshipFactionID | ✅ | ✅ |  |
| `C_Garrison.GetCurrentGarrTalentTreeID()` | currentGarrTalentTreeID | ✅ | ✅ |  |
| `C_Garrison.GetCyphersToNextEquipmentLevel()` | cyphersToNext | ✅ | ✅ |  |
| `C_Garrison.GetFollowerAutoCombatSpells(garrFollowerID, followerLevel)` | autoCombatSpells, autoCombatAutoAttack | ✅ | ✅ |  |
| `C_Garrison.GetFollowerAutoCombatStats(garrFollowerID)` | autoCombatInfo | ✅ | ✅ |  |
| `C_Garrison.GetFollowerMissionCompleteInfo(followerID)` | followerMissionCompleteInfo | ✅ | ✅ |  |
| `C_Garrison.GetGarrisonPlotsInstancesForMap(uiMapID)` | garrisonPlotInstances | ✅ | ✅ |  |
| `C_Garrison.GetGarrisonTalentTreeCurrencyTypes(garrTalentTreeID)` | garrTalentTreeCurrencyType | ✅ | ✅ |  |
| `C_Garrison.GetGarrisonTalentTreeType(garrTalentTreeID)` | garrTalentTreeType | ✅ | ✅ |  |
| `C_Garrison.GetMaxCypherEquipmentLevel()` | maxEquipmentLevel | ✅ | ✅ |  |
| `C_Garrison.GetMissionCompleteEncounters(missionID)` | encounters | ✅ | ✅ |  |
| `C_Garrison.GetMissionDeploymentInfo(missionID)` | missionDeploymentInfo | ✅ | ✅ |  |
| `C_Garrison.GetMissionEncounterIconInfo(missionID)` | missionEncounterIconInfo | ✅ | ✅ |  |
| `C_Garrison.GetTalentInfo(talentID)` | info | ✅ | ✅ |  |
| `C_Garrison.GetTalentPointsSpentInTalentTree(garrTalentTreeID)` | talentPoints | ✅ | ✅ |  |
| `C_Garrison.GetTalentTreeIDsByClassID(garrType, classID)` | treeIDs | ✅ | ✅ |  |
| `C_Garrison.GetTalentTreeInfo(treeID)` | info | ✅ | ✅ |  |
| `C_Garrison.GetTalentTreeResetInfo(garrTalentTreeID)` | goldCost, currencyCosts | ✅ | ✅ |  |
| `C_Garrison.GetTalentTreeTalentPointResearchInfo(garrTalentID, researchRank, garrTalentTreeID, talentPointIndex, isRespec)` | goldCost, currencyCosts, durationSecs | ✅ | ✅ |  |
| `C_Garrison.GetTalentUnlockWorldQuest(talentID)` | worldQuestID | ✅ | ✅ |  |
| `C_Garrison.HasAdventures()` | hasAdventures | ✅ | ✅ |  |
| `C_Garrison.IsAtGarrisonMissionNPC()` | atGarrisonMissionNPC | ✅ | ✅ |  |
| `C_Garrison.IsEnvironmentCountered(missionID)` | environmentCountered | ✅ | ✅ |  |
| `C_Garrison.IsFollowerOnCompletedMission(followerID)` | followerOnCompletedMission | ✅ | ✅ |  |
| `C_Garrison.IsLandingPageMinimapButtonVisible(garrType)` | isLandingPageMinimapButtonVisible | ✅ | ✅ |  |
| `C_Garrison.IsTalentConditionMet(talentID)` | isMet, failureString | ✅ | ✅ |  |
| `C_Garrison.RegenerateCombatLog(missionID)` | success | ✅ | ✅ |  |
| `C_Garrison.RemoveFollowerFromMission(missionID, followerID, [boardIndex])` |  | ✅ | ✅ |  |
| `C_Garrison.RushHealAllFollowers(followerType)` |  | ✅ | ✅ |  |
| `C_Garrison.RushHealFollower(garrFollowerID)` |  | ✅ | ✅ |  |
| `C_Garrison.SetAutoCombatSpellFastForward(state)` |  | ✅ | ✅ |  |

### Signatures

#### C_Garrison.AddFollowerToMission
```lua
C_Garrison.AddFollowerToMission(missionID: number, followerID: GarrisonFollower, boardIndex: number?) -> followerAdded: bool
```
Flags: secret args only when untainted

#### C_Garrison.GetAutoCombatDamageClassValues
```lua
C_Garrison.GetAutoCombatDamageClassValues() -> damageClassStrings: AutoCombatDamageClassString[]
```

#### C_Garrison.GetAutoMissionBoardState
```lua
C_Garrison.GetAutoMissionBoardState(missionID: number) -> targetInfo: AutoMissionTargetingInfo[]
```
Flags: secret args only when untainted

#### C_Garrison.GetAutoMissionEnvironmentEffect
```lua
C_Garrison.GetAutoMissionEnvironmentEffect(missionID: number) -> autoMissionEnvEffect: AutoMissionEnvironmentEffect?
```
Flags: secret args only when untainted

#### C_Garrison.GetAutoMissionTargetingInfo
```lua
C_Garrison.GetAutoMissionTargetingInfo(missionID: number, followerID: GarrisonFollower, casterBoardIndex: number) -> targetInfo: AutoMissionTargetingInfo[]
```
Flags: secret args only when untainted

#### C_Garrison.GetAutoMissionTargetingInfoForSpell
```lua
C_Garrison.GetAutoMissionTargetingInfoForSpell(missionID: number, autoCombatSpellID: number, casterBoardIndex: number) -> targetInfo: AutoMissionTargetingInfo[]
```
Flags: secret args only when untainted

#### C_Garrison.GetAutoTroops
```lua
C_Garrison.GetAutoTroops(followerType: number) -> autoTroopInfo: AutoCombatTroopInfo[]
```
Flags: secret args only when untainted

#### C_Garrison.GetCombatLogSpellInfo
```lua
C_Garrison.GetCombatLogSpellInfo(autoCombatSpellID: number) -> spellInfo: AutoCombatSpellInfo?
```
Flags: secret args only when untainted

#### C_Garrison.GetCurrentCypherEquipmentLevel
```lua
C_Garrison.GetCurrentCypherEquipmentLevel() -> equipmentLevel: number
```

#### C_Garrison.GetCurrentGarrTalentTreeFriendshipFactionID
```lua
C_Garrison.GetCurrentGarrTalentTreeFriendshipFactionID() -> currentGarrTalentTreeFriendshipFactionID: number?
```

#### C_Garrison.GetCurrentGarrTalentTreeID
```lua
C_Garrison.GetCurrentGarrTalentTreeID() -> currentGarrTalentTreeID: number?
```

#### C_Garrison.GetCyphersToNextEquipmentLevel
```lua
C_Garrison.GetCyphersToNextEquipmentLevel() -> cyphersToNext: number?
```

#### C_Garrison.GetFollowerAutoCombatSpells
```lua
C_Garrison.GetFollowerAutoCombatSpells(garrFollowerID: GarrisonFollower, followerLevel: number) -> autoCombatSpells: AutoCombatSpellInfo[], autoCombatAutoAttack: AutoCombatSpellInfo?
```
Flags: secret args only when untainted

#### C_Garrison.GetFollowerAutoCombatStats
```lua
C_Garrison.GetFollowerAutoCombatStats(garrFollowerID: GarrisonFollower) -> autoCombatInfo: FollowerAutoCombatStatsInfo?
```
Flags: secret args only when untainted

#### C_Garrison.GetFollowerMissionCompleteInfo
```lua
C_Garrison.GetFollowerMissionCompleteInfo(followerID: GarrisonFollower) -> followerMissionCompleteInfo: FollowerMissionCompleteInfo
```
Flags: secret args only when untainted

#### C_Garrison.GetGarrisonPlotsInstancesForMap
```lua
C_Garrison.GetGarrisonPlotsInstancesForMap(uiMapID: number) -> garrisonPlotInstances: GarrisonPlotInstanceMapInfo[]
```
Flags: secret args only when untainted

#### C_Garrison.GetGarrisonTalentTreeCurrencyTypes
```lua
C_Garrison.GetGarrisonTalentTreeCurrencyTypes(garrTalentTreeID: number) -> garrTalentTreeCurrencyType: number?
```
Flags: secret args only when untainted

#### C_Garrison.GetGarrisonTalentTreeType
```lua
C_Garrison.GetGarrisonTalentTreeType(garrTalentTreeID: number) -> garrTalentTreeType: number
```
Flags: secret args only when untainted

#### C_Garrison.GetMaxCypherEquipmentLevel
```lua
C_Garrison.GetMaxCypherEquipmentLevel() -> maxEquipmentLevel: number
```

#### C_Garrison.GetMissionCompleteEncounters
```lua
C_Garrison.GetMissionCompleteEncounters(missionID: number) -> encounters: GarrisonEnemyEncounterInfo[]
```
Flags: secret args only when untainted

#### C_Garrison.GetMissionDeploymentInfo
```lua
C_Garrison.GetMissionDeploymentInfo(missionID: number) -> missionDeploymentInfo: MissionDeploymentInfo
```
Flags: secret args only when untainted

#### C_Garrison.GetMissionEncounterIconInfo
```lua
C_Garrison.GetMissionEncounterIconInfo(missionID: number) -> missionEncounterIconInfo: MissionEncounterIconInfo
```
Flags: secret args only when untainted

#### C_Garrison.GetTalentInfo
```lua
C_Garrison.GetTalentInfo(talentID: number) -> info: GarrisonTalentInfo
```
Flags: secret args only when untainted

#### C_Garrison.GetTalentPointsSpentInTalentTree
```lua
C_Garrison.GetTalentPointsSpentInTalentTree(garrTalentTreeID: number) -> talentPoints: number
```
Flags: secret args only when untainted

#### C_Garrison.GetTalentTreeIDsByClassID
```lua
C_Garrison.GetTalentTreeIDsByClassID(garrType: number, classID: number) -> treeIDs: number[]
```
Flags: secret args only when untainted

#### C_Garrison.GetTalentTreeInfo
```lua
C_Garrison.GetTalentTreeInfo(treeID: number) -> info: GarrisonTalentTreeInfo
```
Flags: secret args only when untainted

#### C_Garrison.GetTalentTreeResetInfo
```lua
C_Garrison.GetTalentTreeResetInfo(garrTalentTreeID: number) -> goldCost: number, currencyCosts: GarrisonTalentCurrencyCostInfo[]
```
Flags: secret args only when untainted

#### C_Garrison.GetTalentTreeTalentPointResearchInfo
```lua
C_Garrison.GetTalentTreeTalentPointResearchInfo(garrTalentID: number, researchRank: number, garrTalentTreeID: number, talentPointIndex: number, isRespec: bool) -> goldCost: number, currencyCosts: GarrisonTalentCurrencyCostInfo[], durationSecs: number
```
Flags: secret args only when untainted

#### C_Garrison.GetTalentUnlockWorldQuest
```lua
C_Garrison.GetTalentUnlockWorldQuest(talentID: number) -> worldQuestID: number
```
Flags: secret args only when untainted

#### C_Garrison.HasAdventures
```lua
C_Garrison.HasAdventures() -> hasAdventures: bool
```

#### C_Garrison.IsAtGarrisonMissionNPC
```lua
C_Garrison.IsAtGarrisonMissionNPC() -> atGarrisonMissionNPC: bool
```

#### C_Garrison.IsEnvironmentCountered
```lua
C_Garrison.IsEnvironmentCountered(missionID: number) -> environmentCountered: bool
```
Flags: secret args only when untainted

#### C_Garrison.IsFollowerOnCompletedMission
```lua
C_Garrison.IsFollowerOnCompletedMission(followerID: GarrisonFollower) -> followerOnCompletedMission: bool
```
Flags: secret args only when untainted

#### C_Garrison.IsLandingPageMinimapButtonVisible
```lua
C_Garrison.IsLandingPageMinimapButtonVisible(garrType: number) -> isLandingPageMinimapButtonVisible: bool
```
Flags: secret args only when untainted

#### C_Garrison.IsTalentConditionMet
```lua
C_Garrison.IsTalentConditionMet(talentID: number) -> isMet: bool, failureString: cstring?
```
Flags: secret args only when untainted

#### C_Garrison.RegenerateCombatLog
```lua
C_Garrison.RegenerateCombatLog(missionID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Garrison.RemoveFollowerFromMission
```lua
C_Garrison.RemoveFollowerFromMission(missionID: number, followerID: GarrisonFollower, boardIndex: number?)
```
Flags: secret args only when untainted

#### C_Garrison.RushHealAllFollowers
```lua
C_Garrison.RushHealAllFollowers(followerType: number)
```
Flags: secret args only when untainted

#### C_Garrison.RushHealFollower
```lua
C_Garrison.RushHealFollower(garrFollowerID: GarrisonFollower)
```
Flags: secret args only when untainted

#### C_Garrison.SetAutoCombatSpellFastForward
```lua
C_Garrison.SetAutoCombatSpellFastForward(state: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `GARRISON_ARCHITECT_CLOSED` |  | ✅ | ✅ |  |
| `GARRISON_ARCHITECT_OPENED` | followerTypeID | ✅ | ✅ |  |
| `GARRISON_BUILDING_ACTIVATABLE` | buildingName, garrisonType | ✅ | ✅ |  |
| `GARRISON_BUILDING_ACTIVATED` | garrisonPlotInstanceID, garrisonBuildingID | ✅ | ✅ |  |
| `GARRISON_BUILDING_ERROR` |  | ✅ | ✅ |  |
| `GARRISON_BUILDING_LIST_UPDATE` | categoryID | ✅ | ✅ |  |
| `GARRISON_BUILDING_PLACED` | garrisonPlotInstanceID, newPlacement | ✅ | ✅ |  |
| `GARRISON_BUILDING_REMOVED` | garrPlotInstanceID, garrBuildingID | ✅ | ✅ |  |
| `GARRISON_BUILDING_UPDATE` | garrisonBuildingID, garrPlotInstanceID | ✅ | ✅ |  |
| `GARRISON_FOLLOWER_ADDED` | followerDbID, followerName, followerClassName, followerLevel, followerQuality, isUpgraded, textureKit, followerTypeID | ✅ | ✅ |  |
| `GARRISON_FOLLOWER_CATEGORIES_UPDATED` |  | ✅ | ✅ |  |
| `GARRISON_FOLLOWER_DURABILITY_CHANGED` | garrFollowerTypeID, followerDbID, followerDurability | ✅ | ✅ |  |
| `GARRISON_FOLLOWER_HEALED` | followerID | ✅ | ✅ |  |
| `GARRISON_FOLLOWER_LIST_UPDATE` | followerTypeID | ✅ | ✅ |  |
| `GARRISON_FOLLOWER_REMOVED` | followerTypeID | ✅ | ✅ |  |
| `GARRISON_FOLLOWER_UPGRADED` | followerDbID | ✅ | ✅ |  |
| `GARRISON_FOLLOWER_XP_CHANGED` | garrFollowerTypeID, followerDbID, xpChange, oldFollowerXp, oldFollowerLevel, oldFollowerQuality | ✅ | ✅ |  |
| `GARRISON_HIDE_LANDING_PAGE` |  | ✅ | ✅ |  |
| `GARRISON_INVASION_AVAILABLE` |  | ✅ | ✅ |  |
| `GARRISON_INVASION_UNAVAILABLE` |  | ✅ | ✅ |  |
| `GARRISON_LANDINGPAGE_SHIPMENTS` |  | ✅ | ✅ | unique |
| `GARRISON_MISSION_AREA_BONUS_ADDED` | garrisonMissonBonusAbilityID | ✅ | ✅ |  |
| `GARRISON_MISSION_BONUS_ROLL_COMPLETE` | missionID, success | ✅ | ✅ |  |
| `GARRISON_MISSION_COMPLETE_RESPONSE` | missionID, canComplete, success, bonusRollSuccess, followerDeaths, autoCombatResult | ✅ | ✅ |  |
| `GARRISON_MISSION_FINISHED` | followerTypeID, missionID | ✅ | ✅ |  |
| `GARRISON_MISSION_LIST_UPDATE` | garrFollowerTypeID | ✅ | ✅ |  |
| `GARRISON_MISSION_NPC_CLOSED` |  | ✅ | ✅ |  |
| `GARRISON_MISSION_NPC_OPENED` | followerTypeID | ✅ | ✅ |  |
| `GARRISON_MISSION_REWARD_INFO` | missionID, followerDbID | ✅ | ✅ |  |
| `GARRISON_MISSION_STARTED` | garrFollowerTypeID, missionID | ✅ | ✅ |  |
| `GARRISON_MONUMENT_CLOSE_UI` |  | ✅ | ✅ |  |
| `GARRISON_MONUMENT_LIST_LOADED` | success | ✅ | ✅ |  |
| `GARRISON_MONUMENT_REPLACED` | success | ✅ | ✅ |  |
| `GARRISON_MONUMENT_SELECTED_TROPHY_ID_LOADED` | success | ✅ | ✅ |  |
| `GARRISON_MONUMENT_SHOW_UI` |  | ✅ | ✅ |  |
| `GARRISON_RANDOM_MISSION_ADDED` | followerTypeID, missionID | ✅ | ✅ |  |
| `GARRISON_RECALL_PORTAL_LAST_USED_TIME` | success, recallPortalLastUsedTime | ✅ | ✅ |  |
| `GARRISON_RECALL_PORTAL_USED` | success | ✅ | ✅ |  |
| `GARRISON_RECRUITMENT_FOLLOWERS_GENERATED` |  | ✅ | ✅ |  |
| `GARRISON_RECRUITMENT_NPC_CLOSED` |  | ✅ | ✅ |  |
| `GARRISON_RECRUITMENT_NPC_OPENED` | followerTypeID | ✅ | ✅ |  |
| `GARRISON_RECRUITMENT_READY` |  | ✅ | ✅ |  |
| `GARRISON_RECRUIT_FOLLOWER_RESULT` |  | ✅ | ✅ |  |
| `GARRISON_SHIPMENT_RECEIVED` |  | ✅ | ✅ | unique |
| `GARRISON_SHIPYARD_NPC_CLOSED` |  | ✅ | ✅ |  |
| `GARRISON_SHIPYARD_NPC_OPENED` | followerTypeID | ✅ | ✅ |  |
| `GARRISON_SHOW_LANDING_PAGE` |  | ✅ | ✅ |  |
| `GARRISON_SPEC_GROUPS_CLEARED` | garrTypeID | ✅ | ✅ |  |
| `GARRISON_SPEC_GROUP_UPDATED` | garrTypeID, specID | ✅ | ✅ |  |
| `GARRISON_TALENT_COMPLETE` | garrTypeID, doAlert | ✅ | ✅ |  |
| `GARRISON_TALENT_EVENT_UPDATE` | eventType, eventID | ✅ | ✅ |  |
| `GARRISON_TALENT_NPC_CLOSED` |  | ✅ | ✅ |  |
| `GARRISON_TALENT_NPC_OPENED` | garrisonTypeID, garrisonTalentTreeID | ✅ | ✅ |  |
| `GARRISON_TALENT_RESEARCH_STARTED` | garrTypeID, garrisonTalentTreeID, garrTalentID | ✅ | ✅ |  |
| `GARRISON_TALENT_UNLOCKS_RESULT` |  | ✅ | ✅ |  |
| `GARRISON_TALENT_UPDATE` | garrTypeID | ✅ | ✅ |  |
| `GARRISON_TRADESKILL_NPC_CLOSED` |  | ✅ | ✅ |  |
| `GARRISON_UPDATE` |  | ✅ | ✅ |  |
| `GARRISON_UPGRADEABLE_RESULT` | garrisonUpgradeable | ✅ | ✅ |  |
| `GARRISON_USE_PARTY_GARRISON_CHANGED` |  | ✅ | ✅ |  |
| `SHIPMENT_CRAFTER_CLOSED` |  | ✅ | ✅ |  |
| `SHIPMENT_CRAFTER_INFO` | success, shipmentCount, maxShipments, ownedShipments, plotInstanceID | ✅ | ✅ |  |
| `SHIPMENT_CRAFTER_OPENED` | charShipmentContainerID | ✅ | ✅ |  |
| `SHIPMENT_CRAFTER_REAGENT_UPDATE` |  | ✅ | ✅ |  |
| `SHIPMENT_UPDATE` | shipmentStarted, hasAttachedFollower | ✅ | ✅ |  |

## Tables (enums and structures)

### AutoCombatDamageClassString (Structure)
| Field | Type | Notes |
|---|---|---|
| `damageClassValue` | number |  |
| `locString` | cstring |  |

### AutoCombatResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `winner` | bool |  |
| `combatLog` | AutoMissionRound[] |  |

### AutoCombatSpellInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `autoCombatSpellID` | number |  |
| `name` | cstring |  |
| `description` | string |  |
| `cooldown` | number |  |
| `duration` | number |  |
| `schoolMask` | number |  |
| `previewMask` | number |  |
| `icon` | fileID |  |
| `spellTutorialFlag` | number |  |
| `hasThornsEffect` | bool |  |

### AutoCombatTroopInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `followerID` | GarrisonFollower |  |
| `garrFollowerID` | GarrisonFollower |  |
| `followerTypeID` | number |  |
| `displayIDs` | FollowerDisplayID[] |  |
| `level` | number |  |
| `quality` | number |  |
| `levelXP` | number |  |
| `maxXP` | number |  |
| `height` | number |  |
| `scale` | number |  |
| `displayScale` | number? |  |
| `displayHeight` | number? |  |
| `classSpec` | number? |  |
| `className` | string? |  |
| `flavorText` | string? |  |
| `classAtlas` | textureAtlas |  |
| `portraitIconID` | fileID |  |
| `textureKit` | textureKit |  |
| `isTroop` | bool |  |
| `raceID` | number |  |
| `health` | number |  |
| `maxHealth` | number |  |
| `role` | number |  |
| `isAutoTroop` | bool |  |
| `isSoulbind` | bool |  |
| `isCollected` | bool |  |
| `autoCombatStats` | FollowerAutoCombatStatsInfo |  |

### AutoMissionCombatEventInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `boardIndex` | number |  |
| `oldHealth` | number |  |
| `newHealth` | number |  |
| `maxHealth` | number |  |
| `points` | number? |  |

### AutoMissionEnvironmentEffect (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `autoCombatSpellInfo` | AutoCombatSpellInfo |  |

### AutoMissionEvent (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | number |  |
| `spellID` | number |  |
| `schoolMask` | number |  |
| `effectIndex` | number |  |
| `casterBoardIndex` | number |  |
| `auraType` | number |  |
| `targetInfo` | AutoMissionCombatEventInfo[] |  |

### AutoMissionRound (Structure)
| Field | Type | Notes |
|---|---|---|
| `events` | AutoMissionEvent[] |  |

### AutoMissionTargetingInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `targetIndex` | number |  |
| `previewType` | number |  |
| `spellID` | number |  |
| `effectIndex` | number |  |

### FollowerAutoCombatStatsInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `currentHealth` | number |  |
| `maxHealth` | number |  |
| `attack` | number |  |
| `healingTimestamp` | time_t |  |
| `healCost` | number |  |
| `minutesHealingRemaining` | number |  |

### FollowerDisplayID (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `followerPageScale` | number |  |
| `showWeapon` | bool |  |

### FollowerMissionCompleteInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `displayIDs` | FollowerDisplayID[] |  |
| `level` | number |  |
| `quality` | number |  |
| `currentXP` | number |  |
| `maxXP` | number |  |
| `height` | number |  |
| `scale` | number |  |
| `movementType` | number? |  |
| `impactDelay` | number? |  |
| `castID` | number? |  |
| `castSoundID` | number? |  |
| `impactID` | number? |  |
| `impactSoundID` | number? |  |
| `targetImpactID` | number? |  |
| `targetImpactSoundID` | number? |  |
| `className` | string? |  |
| `classAtlas` | textureAtlas |  |
| `portraitIconID` | fileID |  |
| `textureKit` | textureKit |  |
| `isTroop` | bool |  |
| `boardIndex` | number |  |
| `health` | number |  |
| `maxHealth` | number |  |
| `role` | number |  |

### GarrisonAbilityCounterInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `icon` | fileID |  |
| `name` | cstring |  |
| `factor` | number |  |
| `description` | cstring |  |

### GarrisonAbilityInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `name` | cstring |  |
| `description` | string |  |
| `icon` | fileID |  |
| `isTrait` | bool |  |
| `isSpecialization` | bool |  |
| `temporary` | bool |  |
| `category` | string? |  |
| `counters` | GarrisonAbilityCounterInfo[] |  |
| `isEmptySlot` | bool |  |

### GarrisonEnemyEncounterInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `displayID` | fileID |  |
| `portraitFileDataID` | fileID |  |
| `textureKit` | textureKit |  |
| `scale` | number |  |
| `height` | number |  |
| `mechanics` | GarrisonMechanicInfo[] |  |
| `autoCombatSpells` | AutoCombatSpellInfo[] |  |
| `autoCombatAutoAttack` | AutoCombatSpellInfo? |  |
| `role` | number |  |
| `health` | number |  |
| `maxHealth` | number |  |
| `attack` | number |  |
| `boardIndex` | number |  |
| `isElite` | bool |  |

### GarrisonFollowerDeathInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `followerID` | GarrisonFollower |  |
| `state` | luaIndex |  |

### GarrisonMechanicInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `mechanicTypeID` | number |  |
| `icon` | fileID |  |
| `name` | cstring |  |
| `factor` | number |  |
| `description` | cstring |  |
| `ability` | GarrisonAbilityInfo? |  |

### GarrisonPlotInstanceMapInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `buildingPlotInstanceID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `atlasName` | textureAtlas |  |

### MissionDeploymentInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `location` | cstring |  |
| `xp` | number |  |
| `environment` | string? |  |
| `environmentDesc` | string? |  |
| `environmentTexture` | fileID |  |
| `locTextureKit` | textureKit |  |
| `isExhausting` | bool |  |
| `enemies` | GarrisonEnemyEncounterInfo[] |  |

### MissionEncounterIconInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `portraitFileDataID` | fileID |  |
| `missionScalar` | number |  |
| `isElite` | bool |  |
| `isRare` | bool |  |

