# ContributionCollector (`C_ContributionCollector`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ContributionCollector.Close()` |  | ✅ | ✅ |  |
| `C_ContributionCollector.Contribute(contributionID)` |  | ✅ | ✅ |  |
| `C_ContributionCollector.GetActive()` | contributionID | ✅ | ✅ |  |
| `C_ContributionCollector.GetAtlases(contributionID)` | atlasName | ✅ | ✅ |  |
| `C_ContributionCollector.GetBuffs(contributionID)` | spellID | ✅ | ✅ |  |
| `C_ContributionCollector.GetContributionAppearance(contributionID, contributionState)` | appearance | ✅ | ✅ |  |
| `C_ContributionCollector.GetContributionCollectorsForMap(uiMapID)` | contributionCollectors | ✅ | ✅ |  |
| `C_ContributionCollector.GetContributionResult(contributionID)` | result | ✅ | ✅ |  |
| `C_ContributionCollector.GetDescription(contributionID)` | description | ✅ | ✅ |  |
| `C_ContributionCollector.GetManagedContributionsForCreatureID(creatureID)` | contributionID | ✅ | ✅ |  |
| `C_ContributionCollector.GetName(contributionID)` | name | ✅ | ✅ |  |
| `C_ContributionCollector.GetOrderIndex(contributionID)` | orderIndex | ✅ | ✅ |  |
| `C_ContributionCollector.GetRequiredContributionCurrency(contributionID)` | currencyID, currencyAmount | ✅ | ✅ |  |
| `C_ContributionCollector.GetRequiredContributionItem(contributionID)` | itemID, itemCount | ✅ | ✅ |  |
| `C_ContributionCollector.GetRewardQuestID(contributionID)` | questID | ✅ | ✅ |  |
| `C_ContributionCollector.GetState(contributionID)` | contributionState, contributionPercentageComplete, timeOfNextStateChange, startTime | ✅ | ✅ |  |
| `C_ContributionCollector.HasPendingContribution(contributionID)` | hasPending | ✅ | ✅ |  |
| `C_ContributionCollector.IsAwaitingRewardQuestData(contributionID)` | awaitingData | ✅ | ✅ |  |

### Signatures

#### C_ContributionCollector.Close
```lua
C_ContributionCollector.Close()
```

#### C_ContributionCollector.Contribute
```lua
C_ContributionCollector.Contribute(contributionID: number)
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetActive
```lua
C_ContributionCollector.GetActive() -> contributionID: number
```

#### C_ContributionCollector.GetAtlases
```lua
C_ContributionCollector.GetAtlases(contributionID: number) -> atlasName: textureAtlas[]
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetBuffs
```lua
C_ContributionCollector.GetBuffs(contributionID: number) -> spellID: number
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetContributionAppearance
```lua
C_ContributionCollector.GetContributionAppearance(contributionID: number, contributionState: ContributionState) -> appearance: ContributionAppearance?
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetContributionCollectorsForMap
```lua
C_ContributionCollector.GetContributionCollectorsForMap(uiMapID: number) -> contributionCollectors: ContributionMapInfo[]
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetContributionResult
```lua
C_ContributionCollector.GetContributionResult(contributionID: number) -> result: ContributionResult
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetDescription
```lua
C_ContributionCollector.GetDescription(contributionID: number) -> description: cstring
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetManagedContributionsForCreatureID
```lua
C_ContributionCollector.GetManagedContributionsForCreatureID(creatureID: number) -> contributionID: number
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetName
```lua
C_ContributionCollector.GetName(contributionID: number) -> name: cstring
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetOrderIndex
```lua
C_ContributionCollector.GetOrderIndex(contributionID: number) -> orderIndex: number
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetRequiredContributionCurrency
```lua
C_ContributionCollector.GetRequiredContributionCurrency(contributionID: number) -> currencyID: number, currencyAmount: number
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetRequiredContributionItem
```lua
C_ContributionCollector.GetRequiredContributionItem(contributionID: number) -> itemID: number, itemCount: number
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetRewardQuestID
```lua
C_ContributionCollector.GetRewardQuestID(contributionID: number) -> questID: number
```
Flags: secret args only when untainted

#### C_ContributionCollector.GetState
```lua
C_ContributionCollector.GetState(contributionID: number) -> contributionState: ContributionState, contributionPercentageComplete: number, timeOfNextStateChange: time_t?, startTime: time_t
```
Flags: secret args only when untainted

#### C_ContributionCollector.HasPendingContribution
```lua
C_ContributionCollector.HasPendingContribution(contributionID: number) -> hasPending: bool
```
Flags: secret args only when untainted

#### C_ContributionCollector.IsAwaitingRewardQuestData
```lua
C_ContributionCollector.IsAwaitingRewardQuestData(contributionID: number) -> awaitingData: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CONTRIBUTION_CHANGED` | state, result, name, contributionID | ✅ | ✅ |  |
| `CONTRIBUTION_COLLECTOR_PENDING` | contributionID, isPending, result | ✅ | ✅ |  |
| `CONTRIBUTION_COLLECTOR_UPDATE` |  | ✅ | ✅ | unique |
| `CONTRIBUTION_COLLECTOR_UPDATE_SINGLE` | contributionID | ✅ | ✅ |  |

## Tables (enums and structures)

### ContributionAppearance (Structure)
| Field | Type | Notes |
|---|---|---|
| `stateName` | cstring |  |
| `stateColor` | ColorMixin |  |
| `tooltipLine` | cstring |  |
| `tooltipUseTimeRemaining` | bool |  |
| `statusBarAtlas` | textureAtlas |  |
| `borderAtlas` | textureAtlas |  |
| `bannerAtlas` | textureAtlas |  |

### ContributionMapInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `atlasName` | string |  |
| `collectorCreatureID` | number |  |

### ContributionResult (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Success` | ContributionResult | = 0 |
| `MustBeNearNpc` | ContributionResult | = 1 |
| `IncorrectState` | ContributionResult | = 2 |
| `InvalidID` | ContributionResult | = 3 |
| `QuestDataMissing` | ContributionResult | = 4 |
| `FailedConditionCheck` | ContributionResult | = 5 |
| `UnableToCompleteTurnIn` | ContributionResult | = 6 |
| `InternalError` | ContributionResult | = 7 |

