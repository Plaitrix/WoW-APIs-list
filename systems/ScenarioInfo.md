# ScenarioInfo (`C_ScenarioInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ScenarioInfo.GetCriteriaInfo(criteriaIndex)` | scenarioCriteriaInfo | ✅ | ✅ |  |
| `C_ScenarioInfo.GetCriteriaInfoByStep(stepID, criteriaIndex)` | scenarioCriteriaInfo | ✅ | ✅ |  |
| `C_ScenarioInfo.GetDisplayInfo()` | info | ✅ | ✅ |  |
| `C_ScenarioInfo.GetJailersTowerTypeString(runType)` | typeString | ✅ | ✅ |  |
| `C_ScenarioInfo.GetScenarioIconInfo(uiMapID)` | scenarioInfos | ✅ | ✅ |  |
| `C_ScenarioInfo.GetScenarioInfo()` | scenarioInfo | ✅ | ✅ |  |
| `C_ScenarioInfo.GetScenarioStepInfo([scenarioStepID])` | scenarioStepInfo | ✅ | ✅ |  |
| `C_ScenarioInfo.GetTieredEntranceActiveSpells()` | spellIDs | ✅ | ✅ |  |
| `C_ScenarioInfo.GetUnitCriteriaProgressValues(unit)` | actualValue, percentValue, percentValueString | ✅ | ✅ | secret when unit identity restricted |
| `C_ScenarioInfo.IsTieredEntranceScenario()` | isTieredEntrance | ✅ | ✅ |  |

### Signatures

#### C_ScenarioInfo.GetCriteriaInfo
```lua
C_ScenarioInfo.GetCriteriaInfo(criteriaIndex: number) -> scenarioCriteriaInfo: ScenarioCriteriaInfo
```
Flags: secret args only when untainted

#### C_ScenarioInfo.GetCriteriaInfoByStep
```lua
C_ScenarioInfo.GetCriteriaInfoByStep(stepID: number, criteriaIndex: number) -> scenarioCriteriaInfo: ScenarioCriteriaInfo
```
Flags: secret args only when untainted

#### C_ScenarioInfo.GetDisplayInfo
```lua
C_ScenarioInfo.GetDisplayInfo() -> info: ScenarioDisplayInfo
```

#### C_ScenarioInfo.GetJailersTowerTypeString
```lua
C_ScenarioInfo.GetJailersTowerTypeString(runType: JailersTowerType) -> typeString: cstring?
```
Flags: secret args only when untainted

#### C_ScenarioInfo.GetScenarioIconInfo
```lua
C_ScenarioInfo.GetScenarioIconInfo(uiMapID: number) -> scenarioInfos: ScenarioIconInfo[]
```
Flags: secret args only when untainted

#### C_ScenarioInfo.GetScenarioInfo
```lua
C_ScenarioInfo.GetScenarioInfo() -> scenarioInfo: ScenarioInformation
```

#### C_ScenarioInfo.GetScenarioStepInfo
```lua
C_ScenarioInfo.GetScenarioStepInfo(scenarioStepID: number?) -> scenarioStepInfo: ScenarioStepInfo
```
Flags: secret args only when untainted

#### C_ScenarioInfo.GetTieredEntranceActiveSpells
> Returns list of active challenge spells if inside a tiered entrance scenario
```lua
C_ScenarioInfo.GetTieredEntranceActiveSpells() -> spellIDs: number[]?
```

#### C_ScenarioInfo.GetUnitCriteriaProgressValues
```lua
C_ScenarioInfo.GetUnitCriteriaProgressValues(unit: UnitToken) -> actualValue: number, percentValue: number, percentValueString: string
```
Flags: secret when unit identity restricted, secret args only when untainted

#### C_ScenarioInfo.IsTieredEntranceScenario
```lua
C_ScenarioInfo.IsTieredEntranceScenario() -> isTieredEntrance: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `JAILERS_TOWER_LEVEL_UPDATE` | level, type | ✅ | ✅ |  |
| `SCENARIO_BONUS_OBJECTIVE_COMPLETE` | bonusObjectiveID | ✅ | ✅ |  |
| `SCENARIO_BONUS_VISIBILITY_UPDATE` |  | ✅ | ✅ |  |
| `SCENARIO_COMPLETED` | questID, xp, money | ✅ | ✅ |  |
| `SCENARIO_CRITERIA_SHOW_STATE_UPDATE` | show | ✅ | ✅ |  |
| `SCENARIO_CRITERIA_UPDATE` | criteriaID | ✅ | ✅ |  |
| `SCENARIO_POI_UPDATE` |  | ✅ | ✅ |  |
| `SCENARIO_SPELL_UPDATE` |  | ✅ | ✅ |  |
| `SCENARIO_UPDATE` | newStep | ✅ | ✅ |  |

## Tables (enums and structures)

### JailersTowerType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `TwistingCorridors` | JailersTowerType | = 0 |
| `SkoldusHalls` | JailersTowerType | = 1 |
| `FractureChambers` | JailersTowerType | = 2 |
| `Soulforges` | JailersTowerType | = 3 |
| `Coldheart` | JailersTowerType | = 4 |
| `Mortregar` | JailersTowerType | = 5 |
| `UpperReaches` | JailersTowerType | = 6 |
| `ArkobanHall` | JailersTowerType | = 7 |
| `TormentChamberJaina` | JailersTowerType | = 8 |
| `TormentChamberThrall` | JailersTowerType | = 9 |
| `TormentChamberAnduin` | JailersTowerType | = 10 |
| `AdamantVaults` | JailersTowerType | = 11 |
| `ForgottenCatacombs` | JailersTowerType | = 12 |
| `Ossuary` | JailersTowerType | = 13 |
| `BossRush` | JailersTowerType | = 14 |

### ScenarioCriteriaInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `description` | string |  |
| `criteriaType` | number | default 0 |
| `completed` | bool | default False |
| `quantity` | number | default 0 |
| `totalQuantity` | number | default 0 |
| `flags` | number | default 0 |
| `assetID` | number | default 0 |
| `criteriaID` | number |  |
| `duration` | number | default 0 |
| `elapsed` | number | default 0 |
| `failed` | bool | default False |
| `isWeightedProgress` | bool | default False |
| `isFormatted` | bool | default False |
| `quantityString` | string |  |

### ScenarioDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `themeColor` | ColorMixin? |  |
| `startSoundKitID` | number? |  |

### ScenarioIconInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `x` | number |  |
| `y` | number |  |
| `atlas` | textureAtlas |  |
| `description` | cstring |  |

### ScenarioInformation (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `currentStage` | number |  |
| `numStages` | number |  |
| `flags` | number |  |
| `isComplete` | bool |  |
| `xp` | number |  |
| `money` | number |  |
| `type` | number |  |
| `area` | string |  |
| `uiTextureKit` | textureKit |  |
| `scenarioID` | number |  |

### ScenarioStepInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `title` | string |  |
| `description` | string |  |
| `numCriteria` | number |  |
| `stepFailed` | bool |  |
| `isBonusStep` | bool |  |
| `isForCurrentStepOnly` | bool |  |
| `shouldShowBonusObjective` | bool |  |
| `spells` | ScenarioStepSpellInfo[] |  |
| `weightedProgress` | number? |  |
| `rewardQuestID` | number |  |
| `widgetSetID` | number? |  |
| `stepID` | number |  |

### ScenarioStepSpellInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `name` | string |  |
| `icon` | number |  |

