# QuestInfoSystem (`C_QuestInfoSystem`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_QuestInfoSystem.GetQuestClassification([questID], [questInfoID])` | classification | ✅ | ✅ |  |
| `C_QuestInfoSystem.GetQuestHasShortExpirationWarning([questID])` | hasShortExpirationWarning | ✅ | ✅ |  |
| `C_QuestInfoSystem.GetQuestLogRewardFavor([questID], [clampFavorToCycleCap])` | amount | ✅ | ✅ |  |
| `C_QuestInfoSystem.GetQuestRewardCurrencies([questID])` | questRewardCurrencyInfo | ✅ | ✅ |  |
| `C_QuestInfoSystem.GetQuestRewardSpellInfo([questID], spellID)` | info | ✅ | ✅ |  |
| `C_QuestInfoSystem.GetQuestRewardSpells([questID])` | spellIDs | ✅ | ✅ |  |
| `C_QuestInfoSystem.GetQuestShouldToastCompletion([questID])` | shouldToast | ✅ | ✅ |  |
| `C_QuestInfoSystem.HasQuestRewardCurrencies([questID])` | hasQuestRewardCurrencies | ✅ | ✅ |  |
| `C_QuestInfoSystem.HasQuestRewardSpells([questID])` | hasRewardSpells | ✅ | ✅ |  |

### Signatures

#### C_QuestInfoSystem.GetQuestClassification
```lua
C_QuestInfoSystem.GetQuestClassification(questID: number?, questInfoID: number?) -> classification: QuestClassification
```
Flags: secret args only when untainted

#### C_QuestInfoSystem.GetQuestHasShortExpirationWarning
```lua
C_QuestInfoSystem.GetQuestHasShortExpirationWarning(questID: number?) -> hasShortExpirationWarning: bool
```
Flags: secret args only when untainted

#### C_QuestInfoSystem.GetQuestLogRewardFavor
```lua
C_QuestInfoSystem.GetQuestLogRewardFavor(questID: number?, clampFavorToCycleCap: bool?) -> amount: number
```
Flags: secret args only when untainted

#### C_QuestInfoSystem.GetQuestRewardCurrencies
```lua
C_QuestInfoSystem.GetQuestRewardCurrencies(questID: number?) -> questRewardCurrencyInfo: QuestRewardCurrencyInfo[]
```
Flags: secret args only when untainted

#### C_QuestInfoSystem.GetQuestRewardSpellInfo
```lua
C_QuestInfoSystem.GetQuestRewardSpellInfo(questID: number?, spellID: number) -> info: QuestRewardSpellInfo?
```
Flags: secret args only when untainted

#### C_QuestInfoSystem.GetQuestRewardSpells
```lua
C_QuestInfoSystem.GetQuestRewardSpells(questID: number?) -> spellIDs: number[]
```
Flags: secret args only when untainted

#### C_QuestInfoSystem.GetQuestShouldToastCompletion
```lua
C_QuestInfoSystem.GetQuestShouldToastCompletion(questID: number?) -> shouldToast: bool
```
Flags: secret args only when untainted

#### C_QuestInfoSystem.HasQuestRewardCurrencies
```lua
C_QuestInfoSystem.HasQuestRewardCurrencies(questID: number?) -> hasQuestRewardCurrencies: bool
```
Flags: secret args only when untainted

#### C_QuestInfoSystem.HasQuestRewardSpells
```lua
C_QuestInfoSystem.HasQuestRewardSpells(questID: number?) -> hasRewardSpells: bool
```
Flags: secret args only when untainted

