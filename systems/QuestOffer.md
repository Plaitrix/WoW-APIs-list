# QuestOffer (`C_QuestOffer`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_QuestOffer.GetHideRequiredItems()` | hideRequiredItems | ✅ | ✅ |  |
| `C_QuestOffer.GetQuestOfferMajorFactionReputationRewards()` | reputationRewards | ✅ | ✅ |  |
| `C_QuestOffer.GetQuestRequiredCurrencyInfo(questRewardIndex)` | questRequiredCurrencyInfo | ✅ | ✅ |  |
| `C_QuestOffer.GetQuestRewardCurrencyInfo(questInfoType, questRewardIndex)` | questRewardCurrencyInfo | ✅ | ✅ |  |

### Signatures

#### C_QuestOffer.GetHideRequiredItems
```lua
C_QuestOffer.GetHideRequiredItems() -> hideRequiredItems: bool
```

#### C_QuestOffer.GetQuestOfferMajorFactionReputationRewards
```lua
C_QuestOffer.GetQuestOfferMajorFactionReputationRewards() -> reputationRewards: QuestRewardReputationInfo[]
```

#### C_QuestOffer.GetQuestRequiredCurrencyInfo
```lua
C_QuestOffer.GetQuestRequiredCurrencyInfo(questRewardIndex: luaIndex) -> questRequiredCurrencyInfo: QuestRequiredCurrencyInfo?
```
Flags: secret args only when untainted

#### C_QuestOffer.GetQuestRewardCurrencyInfo
```lua
C_QuestOffer.GetQuestRewardCurrencyInfo(questInfoType: cstring, questRewardIndex: luaIndex) -> questRewardCurrencyInfo: QuestRewardCurrencyInfo?
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `QUEST_ACCEPT_CONFIRM` | name, questTitle, questID | ✅ | ✅ |  |
| `QUEST_FINISHED` |  | ✅ | ✅ |  |
| `QUEST_GREETING` |  | ✅ | ✅ |  |
| `QUEST_ITEM_UPDATE` |  | ✅ | ✅ |  |
| `QUEST_PROGRESS` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### QuestRequiredCurrencyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `texture` | fileID |  |
| `name` | cstring |  |
| `currencyID` | number |  |
| `quality` | number |  |
| `requiredAmount` | number |  |

