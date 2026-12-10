# TooltipInfo (`C_TooltipInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TooltipInfo.GetAchievementByID(achievementID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetAction(actionID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetArtifactItem()` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetArtifactPowerByID(powerID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetAzeriteEssence(essenceID, [rank])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetAzeriteEssenceSlot(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetAzeritePower(itemID, itemLevel, powerID, [owningItemLink])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetBackpackToken(index)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetBagItem(bagIndex, slotIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetBagItemChild(bagIndex, slotIndex, equipSlotIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetBuybackItem(index)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetCompanionPet(petGUID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetConduit(conduitID, conduitRank)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetCurrencyByID(currencyID, [amount])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetCurrencyToken(tokenIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetEnhancedConduit(conduitID, rank)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetEquipmentSet(setID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetExistingSocketGem(index, [toDestroy])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetGuildBankItem(tab, slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetHeirloomByItemID(itemID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetHyperlink(hyperlink, [optionalArg1], [optionalArg2], [hideVendorPrice])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetInboxItem(messageIndex, [attachmentIndex])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetInstanceLockEncountersComplete(index)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetInventoryItem(unit, slot, [hideUselessStats])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetInventoryItemByID(itemID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetItemByGUID(guid)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetItemByID(itemID, [quality], [itemContext], [treasureContextLevel])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetItemByItemModifiedAppearanceID(itemModifiedAppearanceID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetItemInteractionItem()` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetItemKey(itemID, itemLevel, itemSuffix, [requiredLevel])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetLFGDungeonReward(dungeonID, lootIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetLFGDungeonShortageReward(dungeonID, shortageSeverity, lootIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetLootCurrency(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetLootItem(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetLootRollItem(id)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetMawBuff(index)` | data | ✅ | ❌ |  |
| `C_TooltipInfo.GetMerchantCostItem(slot, costIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetMerchantItem(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetMinimapMouseover()` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetMountBySpellID(spellID, [checkIndoors])` | data | ✅ | ✅ | secret args ok |
| `C_TooltipInfo.GetOutfit(outfitID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetOwnedItemByID(itemID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetPetAction(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetPossession(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetPvpBrawl([isSpecial])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetPvpTalent(talentID, [isInspect], [groupIndex], [talentIndex])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetQuestCurrency(type, currencyIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetQuestItem(type, itemIndex, [allowCollectionText])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetQuestLogCurrency(type, currencyIndex, [questID])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetQuestLogItem(type, itemIndex, [questID], [allowCollectionText])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetQuestLogSpecialItem(questIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetQuestPartyProgress(questID, [omitTitle], [ignoreActivePlayer])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetRecipeRankInfo(recipeID, rank)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetRecipeReagentItem(recipeSpellID, dataSlotIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetRecipeResultItem(recipeID, [reagentInfos], [recraftItemGUID], [recipeLevel], [overrideQualityID])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetRecipeResultItemForOrder(recipeID, [reagentInfos], [orderID], [recipeLevel], [overrideQualityID])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetRuneforgeResultItem(itemGUID, itemLevel, [powerID], [modifiers])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetSendMailItem([attachmentIndex])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetShapeshift(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetSlottedKeystone()` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetSocketGem(index)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetSocketedItem()` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetSocketedRelic(slotIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetSpellByID(spellID, [isPet], [showSubtext], [dontOverride], [difficultyID], [isLink])` | data | ✅ | ✅ | secret args ok |
| `C_TooltipInfo.GetTalent(talentID, [isInspect], [groupIndex])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetTotem(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetToyByItemID(itemID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetTradePlayerItem(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetTradeTargetItem(slot)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetTrainerService(serviceIndex)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetTraitEntry(entryID, [rank])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetUnit(unit, [hideStatus])` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetUnitAura(unitToken, index, [filter])` | data | ✅ | ✅ | secret when aura restricted |
| `C_TooltipInfo.GetUnitAuraByAuraInstanceID(unitToken, auraInstanceID, [filter])` | data | ✅ | ✅ | secret when aura restricted |
| `C_TooltipInfo.GetUnitBuff(unitToken, index, [filter])` | data | ✅ | ✅ | secret when aura restricted |
| `C_TooltipInfo.GetUnitBuffByAuraInstanceID(unitToken, auraInstanceID, [filter])` | data | ✅ | ✅ | secret when aura restricted |
| `C_TooltipInfo.GetUnitDebuff(unitToken, index, [filter])` | data | ✅ | ✅ | secret when aura restricted |
| `C_TooltipInfo.GetUnitDebuffByAuraInstanceID(unitToken, auraInstanceID, [filter])` | data | ✅ | ✅ | secret when aura restricted |
| `C_TooltipInfo.GetUpgradeItem()` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetWeeklyReward(itemDBID)` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetWorldCursor()` | data | ✅ | ✅ |  |
| `C_TooltipInfo.GetWorldLootObject(unitTokenString)` | data | ✅ | ✅ |  |

### Signatures

#### C_TooltipInfo.GetAchievementByID
```lua
C_TooltipInfo.GetAchievementByID(achievementID: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetAction
```lua
C_TooltipInfo.GetAction(actionID: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetArtifactItem
```lua
C_TooltipInfo.GetArtifactItem() -> data: TooltipData
```

#### C_TooltipInfo.GetArtifactPowerByID
```lua
C_TooltipInfo.GetArtifactPowerByID(powerID: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetAzeriteEssence
```lua
C_TooltipInfo.GetAzeriteEssence(essenceID: number, rank: number?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetAzeriteEssenceSlot
```lua
C_TooltipInfo.GetAzeriteEssenceSlot(slot: AzeriteEssenceSlot) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetAzeritePower
```lua
C_TooltipInfo.GetAzeritePower(itemID: number, itemLevel: number, powerID: number, owningItemLink: cstring?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetBackpackToken
```lua
C_TooltipInfo.GetBackpackToken(index: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetBagItem
```lua
C_TooltipInfo.GetBagItem(bagIndex: BagIndex, slotIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetBagItemChild
```lua
C_TooltipInfo.GetBagItemChild(bagIndex: BagIndex, slotIndex: luaIndex, equipSlotIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetBuybackItem
```lua
C_TooltipInfo.GetBuybackItem(index: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetCompanionPet
```lua
C_TooltipInfo.GetCompanionPet(petGUID: WOWGUID) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetConduit
```lua
C_TooltipInfo.GetConduit(conduitID: number, conduitRank: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetCurrencyByID
```lua
C_TooltipInfo.GetCurrencyByID(currencyID: number, amount: number?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetCurrencyToken
```lua
C_TooltipInfo.GetCurrencyToken(tokenIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetEnhancedConduit
```lua
C_TooltipInfo.GetEnhancedConduit(conduitID: number, rank: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetEquipmentSet
```lua
C_TooltipInfo.GetEquipmentSet(setID: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetExistingSocketGem
```lua
C_TooltipInfo.GetExistingSocketGem(index: luaIndex, toDestroy: bool?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetGuildBankItem
```lua
C_TooltipInfo.GetGuildBankItem(tab: luaIndex, slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetHeirloomByItemID
```lua
C_TooltipInfo.GetHeirloomByItemID(itemID: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetHyperlink
```lua
C_TooltipInfo.GetHyperlink(hyperlink: cstring, optionalArg1: number?, optionalArg2: number?, hideVendorPrice: bool?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetInboxItem
```lua
C_TooltipInfo.GetInboxItem(messageIndex: luaIndex, attachmentIndex: luaIndex?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetInstanceLockEncountersComplete
```lua
C_TooltipInfo.GetInstanceLockEncountersComplete(index: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetInventoryItem
```lua
C_TooltipInfo.GetInventoryItem(unit: UnitToken, slot: luaIndex, hideUselessStats: bool?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetInventoryItemByID
```lua
C_TooltipInfo.GetInventoryItemByID(itemID: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetItemByGUID
```lua
C_TooltipInfo.GetItemByGUID(guid: WOWGUID) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetItemByID
```lua
C_TooltipInfo.GetItemByID(itemID: number, quality: number?, itemContext: number?, treasureContextLevel: number?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetItemByItemModifiedAppearanceID
```lua
C_TooltipInfo.GetItemByItemModifiedAppearanceID(itemModifiedAppearanceID: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetItemInteractionItem
```lua
C_TooltipInfo.GetItemInteractionItem() -> data: TooltipData
```

#### C_TooltipInfo.GetItemKey
```lua
C_TooltipInfo.GetItemKey(itemID: number, itemLevel: number, itemSuffix: number, requiredLevel: number?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetLFGDungeonReward
```lua
C_TooltipInfo.GetLFGDungeonReward(dungeonID: number, lootIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetLFGDungeonShortageReward
```lua
C_TooltipInfo.GetLFGDungeonShortageReward(dungeonID: number, shortageSeverity: luaIndex, lootIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetLootCurrency
```lua
C_TooltipInfo.GetLootCurrency(slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetLootItem
```lua
C_TooltipInfo.GetLootItem(slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetLootRollItem
```lua
C_TooltipInfo.GetLootRollItem(id: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetMawBuff
> Returns tooltip data for the player's MAW buff at the given index.
```lua
C_TooltipInfo.GetMawBuff(index: luaIndex) -> data: TooltipData
```
Not in Forever.
Flags: secret args only when untainted

#### C_TooltipInfo.GetMerchantCostItem
```lua
C_TooltipInfo.GetMerchantCostItem(slot: luaIndex, costIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetMerchantItem
```lua
C_TooltipInfo.GetMerchantItem(slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetMinimapMouseover
```lua
C_TooltipInfo.GetMinimapMouseover() -> data: TooltipData
```

#### C_TooltipInfo.GetMountBySpellID
```lua
C_TooltipInfo.GetMountBySpellID(spellID: SpellIdentifier, checkIndoors: bool?) -> data: TooltipData
```
Flags: secret args ok

#### C_TooltipInfo.GetOutfit
```lua
C_TooltipInfo.GetOutfit(outfitID: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetOwnedItemByID
```lua
C_TooltipInfo.GetOwnedItemByID(itemID: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetPetAction
```lua
C_TooltipInfo.GetPetAction(slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetPossession
```lua
C_TooltipInfo.GetPossession(slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetPvpBrawl
```lua
C_TooltipInfo.GetPvpBrawl(isSpecial: bool?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetPvpTalent
```lua
C_TooltipInfo.GetPvpTalent(talentID: number, isInspect: bool?, groupIndex: luaIndex?, talentIndex: number?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetQuestCurrency
```lua
C_TooltipInfo.GetQuestCurrency(type: cstring, currencyIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetQuestItem
```lua
C_TooltipInfo.GetQuestItem(type: cstring, itemIndex: luaIndex, allowCollectionText: bool?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetQuestLogCurrency
```lua
C_TooltipInfo.GetQuestLogCurrency(type: cstring, currencyIndex: luaIndex, questID: number?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetQuestLogItem
```lua
C_TooltipInfo.GetQuestLogItem(type: cstring, itemIndex: luaIndex, questID: number?, allowCollectionText: bool?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetQuestLogSpecialItem
```lua
C_TooltipInfo.GetQuestLogSpecialItem(questIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetQuestPartyProgress
```lua
C_TooltipInfo.GetQuestPartyProgress(questID: number, omitTitle: bool?, ignoreActivePlayer: bool?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetRecipeRankInfo
```lua
C_TooltipInfo.GetRecipeRankInfo(recipeID: number, rank: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetRecipeReagentItem
```lua
C_TooltipInfo.GetRecipeReagentItem(recipeSpellID: number, dataSlotIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetRecipeResultItem
```lua
C_TooltipInfo.GetRecipeResultItem(recipeID: number, reagentInfos: CraftingReagentInfo[]?, recraftItemGUID: WOWGUID?, recipeLevel: luaIndex?, overrideQualityID: number?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetRecipeResultItemForOrder
```lua
C_TooltipInfo.GetRecipeResultItemForOrder(recipeID: number, reagentInfos: CraftingReagentInfo[]?, orderID: BigUInteger?, recipeLevel: luaIndex?, overrideQualityID: number?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetRuneforgeResultItem
```lua
C_TooltipInfo.GetRuneforgeResultItem(itemGUID: WOWGUID, itemLevel: number, powerID: number?, modifiers: number[]?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetSendMailItem
```lua
C_TooltipInfo.GetSendMailItem(attachmentIndex: luaIndex?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetShapeshift
```lua
C_TooltipInfo.GetShapeshift(slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetSlottedKeystone
```lua
C_TooltipInfo.GetSlottedKeystone() -> data: TooltipData
```

#### C_TooltipInfo.GetSocketGem
```lua
C_TooltipInfo.GetSocketGem(index: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetSocketedItem
```lua
C_TooltipInfo.GetSocketedItem() -> data: TooltipData
```

#### C_TooltipInfo.GetSocketedRelic
```lua
C_TooltipInfo.GetSocketedRelic(slotIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetSpellBookItem
```lua
C_TooltipInfo.GetSpellBookItem(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetSpellByID
```lua
C_TooltipInfo.GetSpellByID(spellID: SpellIdentifier, isPet: bool?, showSubtext: bool?, dontOverride: bool?, difficultyID: number?, isLink: bool?) -> data: TooltipData
```
Flags: secret args ok

#### C_TooltipInfo.GetTalent
```lua
C_TooltipInfo.GetTalent(talentID: number, isInspect: bool?, groupIndex: luaIndex?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetTotem
```lua
C_TooltipInfo.GetTotem(slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetToyByItemID
```lua
C_TooltipInfo.GetToyByItemID(itemID: number) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetTradePlayerItem
```lua
C_TooltipInfo.GetTradePlayerItem(slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetTradeTargetItem
```lua
C_TooltipInfo.GetTradeTargetItem(slot: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetTrainerService
```lua
C_TooltipInfo.GetTrainerService(serviceIndex: luaIndex) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetTraitEntry
```lua
C_TooltipInfo.GetTraitEntry(entryID: number, rank: number?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetUnit
```lua
C_TooltipInfo.GetUnit(unit: UnitTokenPvPRestrictedForAddOns, hideStatus: bool?) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetUnitAura
```lua
C_TooltipInfo.GetUnitAura(unitToken: UnitTokenRestrictedForAddOns, index: luaIndex, filter: AuraFilters?) -> data: TooltipData
```
Flags: secret when aura restricted, secret args only when untainted

#### C_TooltipInfo.GetUnitAuraByAuraInstanceID
> Obtains aura info like other functions with the caveat that the filters will always at least include the typically mutually exclusive HELPFUL|HARMFUL regardless of what the argument value is set to
```lua
C_TooltipInfo.GetUnitAuraByAuraInstanceID(unitToken: UnitTokenRestrictedForAddOns, auraInstanceID: number, filter: AuraFilters?) -> data: TooltipData
```
Flags: secret when aura restricted, secret args only when untainted

#### C_TooltipInfo.GetUnitBuff
```lua
C_TooltipInfo.GetUnitBuff(unitToken: UnitTokenRestrictedForAddOns, index: luaIndex, filter: AuraFilters?) -> data: TooltipData
```
Flags: secret when aura restricted, secret args only when untainted

#### C_TooltipInfo.GetUnitBuffByAuraInstanceID
```lua
C_TooltipInfo.GetUnitBuffByAuraInstanceID(unitToken: UnitTokenRestrictedForAddOns, auraInstanceID: number, filter: AuraFilters?) -> data: TooltipData
```
Flags: secret when aura restricted, secret args only when untainted

#### C_TooltipInfo.GetUnitDebuff
```lua
C_TooltipInfo.GetUnitDebuff(unitToken: UnitTokenRestrictedForAddOns, index: luaIndex, filter: AuraFilters?) -> data: TooltipData
```
Flags: secret when aura restricted, secret args only when untainted

#### C_TooltipInfo.GetUnitDebuffByAuraInstanceID
```lua
C_TooltipInfo.GetUnitDebuffByAuraInstanceID(unitToken: UnitTokenRestrictedForAddOns, auraInstanceID: number, filter: AuraFilters?) -> data: TooltipData
```
Flags: secret when aura restricted, secret args only when untainted

#### C_TooltipInfo.GetUpgradeItem
```lua
C_TooltipInfo.GetUpgradeItem() -> data: TooltipData
```

#### C_TooltipInfo.GetWeeklyReward
```lua
C_TooltipInfo.GetWeeklyReward(itemDBID: WeeklyRewardItemDBID) -> data: TooltipData
```
Flags: secret args only when untainted

#### C_TooltipInfo.GetWorldCursor
```lua
C_TooltipInfo.GetWorldCursor() -> data: TooltipData
```

#### C_TooltipInfo.GetWorldLootObject
```lua
C_TooltipInfo.GetWorldLootObject(unitTokenString: cstring) -> data: TooltipData
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HIDE_HYPERLINK_TOOLTIP` |  | ✅ | ✅ |  |
| `SHOW_HYPERLINK_TOOLTIP` | hyperlink | ✅ | ✅ |  |
| `TOOLTIP_DATA_UPDATE` | dataInstanceID | ✅ | ✅ | unique |

