# QuestOffer (`C_QuestOffer`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_QuestOffer.GetHideRequiredItems()` | hideRequiredItems |  |
| `C_QuestOffer.GetQuestOfferMajorFactionReputationRewards()` | reputationRewards |  |
| `C_QuestOffer.GetQuestRequiredCurrencyInfo(questRewardIndex)` | questRequiredCurrencyInfo |  |
| `C_QuestOffer.GetQuestRewardCurrencyInfo(questInfoType, questRewardIndex)` | questRewardCurrencyInfo |  |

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

| Event | Payload | Notes |
|---|---|---|
| `QUEST_ACCEPT_CONFIRM` | name, questTitle, questID |  |
| `QUEST_FINISHED` |  |  |
| `QUEST_GREETING` |  |  |
| `QUEST_ITEM_UPDATE` |  |  |
| `QUEST_PROGRESS` |  |  |

## Tables (enums and structures)

### QuestRequiredCurrencyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `texture` | fileID |  |
| `name` | cstring |  |
| `currencyID` | number |  |
| `quality` | number |  |
| `requiredAmount` | number |  |

