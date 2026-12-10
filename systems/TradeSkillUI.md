# TradeSkillUI (`C_TradeSkillUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TradeSkillUI.CanStoreEnchantInItem(itemGUID)` | canStore | ✅ | ✅ |  |
| `C_TradeSkillUI.CanTradeSkillShowCraftingUI(tradeSkillSpellID)` | canShow | ✅ | ✅ |  |
| `C_TradeSkillUI.CancelProfessionRespec()` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.CheckRespecNPC()` | canInteract | ✅ | ✅ |  |
| `C_TradeSkillUI.CloseTradeSkill()` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.ConfirmProfessionRespec()` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.CraftEnchant(recipeSpellID, numCasts, [craftingReagents], [itemTarget], [applyConcentration])` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.CraftRecipe(recipeSpellID, numCasts, [craftingReagents], [recipeLevel], [orderID], [applyConcentration])` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.CraftSalvage(recipeSpellID, numCasts, itemTarget, [craftingReagents], [applyConcentration])` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.DoesRecraftingRecipeAcceptItem(itemLocation, recipeID)` | result | ✅ | ✅ |  |
| `C_TradeSkillUI.GetAllProfessionTradeSkillLines()` | skillLineID | ✅ | ✅ |  |
| `C_TradeSkillUI.GetBaseProfessionInfo()` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetChildProfessionInfo()` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetChildProfessionInfos()` | infos | ✅ | ✅ |  |
| `C_TradeSkillUI.GetConcentrationCurrencyID(skillLineID)` | currencyType | ✅ | ✅ |  |
| `C_TradeSkillUI.GetCraftableCount(recipeSpellID, [recipeLevel])` | numAvailable | ✅ | ✅ |  |
| `C_TradeSkillUI.GetCraftingOperationInfo(recipeID, craftingReagents, [allocationItemGUID], applyConcentration)` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetCraftingOperationInfoForOrder(recipeID, craftingReagents, orderID, applyConcentration)` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetCraftingReagentBonusText(recipeSpellID, craftingReagentIndex, craftingReagents, [allocationItemGUID])` | bonusText | ✅ | ✅ |  |
| `C_TradeSkillUI.GetCraftingTargetItems(itemIDs)` | items | ✅ | ✅ |  |
| `C_TradeSkillUI.GetDependentReagents(reagent)` | reagents | ✅ | ✅ |  |
| `C_TradeSkillUI.GetEnchantItems(recipeID, [craftingReagents])` | items | ✅ | ✅ |  |
| `C_TradeSkillUI.GetFactionSpecificOutputItem(recipeSpellID)` | itemID | ✅ | ✅ |  |
| `C_TradeSkillUI.GetGatheringOperationInfo(recipeID)` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetHideUnownedFlags(recipeID)` | cannotModifyHideUnowned, alwaysShowUnowned | ✅ | ✅ |  |
| `C_TradeSkillUI.GetItemCraftedQualityByItemInfo(itemInfo)` | quality | ✅ | ✅ |  |
| `C_TradeSkillUI.GetItemCraftedQualityInfo(itemInfo)` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetItemReagentQualityByItemInfo(itemInfo)` | quality | ✅ | ✅ |  |
| `C_TradeSkillUI.GetItemReagentQualityInfo(itemInfo)` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetItemSlotModifications(itemGUID)` | slotMods | ✅ | ✅ |  |
| `C_TradeSkillUI.GetItemSlotModificationsForOrder(orderID)` | slotMods | ✅ | ✅ |  |
| `C_TradeSkillUI.GetOriginalCraftRecipeID(itemGUID)` | recipeID, skillLineAbilityID | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionByInventorySlot(slot)` | profession | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionChildSkillLineID()` | skillLineID | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionForCursorItem()` | profession | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionInfoByRecipeID(recipeID)` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionInfoBySkillLineID(skillLineID)` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionInventorySlots()` | invSlots | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionNameForSkillLineAbility(skillLineAbilityID)` | professionNmae | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionSkillLineID(profession)` | skillLineID | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionSlots(profession)` | slots | ✅ | ✅ |  |
| `C_TradeSkillUI.GetProfessionSpells(professionID, [skillLineID])` | knownSpells | ✅ | ✅ |  |
| `C_TradeSkillUI.GetQualitiesForRecipe(recipeID)` | qualityIDs | ✅ | ✅ |  |
| `C_TradeSkillUI.GetReagentDifficultyText(craftingReagentIndex, craftingReagents)` | bonusText | ✅ | ✅ |  |
| `C_TradeSkillUI.GetReagentSlotStatus(mcrSlotID, recipeSpellID, skillLineAbilityID)` | locked, lockedReason | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipeDescription(recipeID, craftingReagents, [allocationItemGUID])` | description | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipeInfo(recipeSpellID, [recipeLevel])` | recipeInfo | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipeInfoForSkillLineAbility(skillLineAbilityID, [recipeLevel])` | recipeInfo | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipeItemQualityInfo(recipeID, quality)` | info | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipeOutputItemData(recipeSpellID, [reagents], [allocationItemGUID], [overrideQualityID], [recraftOrderID])` | outputInfo | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipeQualityItemIDs(recipeSpellID)` | qualityItemIDs | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipeQualityReagentLink(recipeID, dataSlotIndex, qualityIndex)` | link | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipeRequirements(recipeID)` | requirements | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipeSchematic(recipeSpellID, isRecraft, [recipeLevel])` | schematic | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecipesTracked(isRecraft)` | recipeIDs | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecraftItems([recipeID])` | items | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRecraftRemovalWarnings(itemGUID, replacedReagents)` | warnings | ✅ | ✅ |  |
| `C_TradeSkillUI.GetRemainingRecasts()` | remaining | ✅ | ✅ |  |
| `C_TradeSkillUI.GetSalvagableItemIDs(recipeID)` | itemIDs | ✅ | ✅ |  |
| `C_TradeSkillUI.GetShowLearned()` | flag | ✅ | ✅ |  |
| `C_TradeSkillUI.GetShowUnlearned()` | flag | ✅ | ✅ |  |
| `C_TradeSkillUI.GetSkillLineForGear(itemInfo)` | skillLineID | ✅ | ✅ |  |
| `C_TradeSkillUI.GetSourceTypeFilter()` | sourceTypeFilter | ✅ | ✅ |  |
| `C_TradeSkillUI.GetTradeSkillDisplayName(skillLineID)` | professionDisplayName | ✅ | ✅ |  |
| `C_TradeSkillUI.HasFavoriteOrderRecipes()` | hasFavorites | ✅ | ✅ |  |
| `C_TradeSkillUI.HasNoReagentCost(recipeID)` | hasNoReagentCost | ✅ | ✅ |  |
| `C_TradeSkillUI.IsEnchantTargetValid(recipeID, itemGUID, [craftingReagents])` | valid | ✅ | ✅ |  |
| `C_TradeSkillUI.IsGuildTradeSkillsEnabled()` | enabled | ✅ | ✅ |  |
| `C_TradeSkillUI.IsNPCCrafting()` | result | ✅ | ✅ |  |
| `C_TradeSkillUI.IsNearProfessionSpellFocus(profession)` | nearFocus | ✅ | ✅ |  |
| `C_TradeSkillUI.IsOriginalCraftRecipeLearned(itemGUID)` | learned | ✅ | ✅ |  |
| `C_TradeSkillUI.IsRecipeFirstCraft(recipeID)` | result | ✅ | ✅ |  |
| `C_TradeSkillUI.IsRecipeInBaseSkillLine(recipeID)` | result | ✅ | ✅ |  |
| `C_TradeSkillUI.IsRecipeInSkillLine(recipeID, skillLineID)` | result | ✅ | ✅ |  |
| `C_TradeSkillUI.IsRecipeProfessionLearned(recipeID)` | recipeProfessionLearned | ✅ | ✅ |  |
| `C_TradeSkillUI.IsRecipeTracked(recipeID, isRecraft)` | tracked | ✅ | ✅ |  |
| `C_TradeSkillUI.IsRecraftItemEquipped(recraftItemGUID)` | isEquipped | ✅ | ✅ |  |
| `C_TradeSkillUI.IsRecraftReagentValid(itemGUID, reagent)` | valid | ✅ | ✅ |  |
| `C_TradeSkillUI.IsRuneforging()` | result | ✅ | ✅ |  |
| `C_TradeSkillUI.OpenRecipe(recipeID)` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.OpenTradeSkill(skillLineID)` | opened | ✅ | ✅ |  |
| `C_TradeSkillUI.RecraftLimitCategoryValid(reagent)` | recraftValid | ✅ | ✅ |  |
| `C_TradeSkillUI.RecraftRecipe(itemGUID, [craftingReagents], [removedModifications], [applyConcentration])` | result | ✅ | ✅ |  |
| `C_TradeSkillUI.RecraftRecipeForOrder(orderID, itemGUID, [craftingReagents], [removedModifications], [applyConcentration])` | result | ✅ | ✅ |  |
| `C_TradeSkillUI.SetOnlyShowAvailableForOrders(flag)` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.SetProfessionChildSkillLineID(skillLineID)` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.SetRecipeTracked(recipeID, tracked, isRecraft)` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.SetShowLearned(flag)` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.SetShowUnlearned(flag)` |  | ✅ | ✅ |  |
| `C_TradeSkillUI.SetSourceTypeFilter(sourceTypeFilter)` |  | ✅ | ✅ |  |

### Signatures

#### C_TradeSkillUI.CanStoreEnchantInItem
```lua
C_TradeSkillUI.CanStoreEnchantInItem(itemGUID: WOWGUID) -> canStore: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.CanTradeSkillShowCraftingUI
```lua
C_TradeSkillUI.CanTradeSkillShowCraftingUI(tradeSkillSpellID: number) -> canShow: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.CancelProfessionRespec
```lua
C_TradeSkillUI.CancelProfessionRespec()
```

#### C_TradeSkillUI.CheckRespecNPC
```lua
C_TradeSkillUI.CheckRespecNPC() -> canInteract: bool
```

#### C_TradeSkillUI.CloseTradeSkill
```lua
C_TradeSkillUI.CloseTradeSkill()
```

#### C_TradeSkillUI.ConfirmProfessionRespec
```lua
C_TradeSkillUI.ConfirmProfessionRespec()
```

#### C_TradeSkillUI.CraftEnchant
```lua
C_TradeSkillUI.CraftEnchant(recipeSpellID: number, numCasts: number, craftingReagents: CraftingReagentInfo[]?, itemTarget: ItemLocationMixin?, applyConcentration: bool?)
```
Flags: secret args only when untainted

#### C_TradeSkillUI.CraftRecipe
```lua
C_TradeSkillUI.CraftRecipe(recipeSpellID: number, numCasts: number, craftingReagents: CraftingReagentInfo[]?, recipeLevel: luaIndex?, orderID: BigUInteger?, applyConcentration: bool?)
```
Flags: secret args only when untainted

#### C_TradeSkillUI.CraftSalvage
```lua
C_TradeSkillUI.CraftSalvage(recipeSpellID: number, numCasts: number, itemTarget: ItemLocationMixin, craftingReagents: CraftingReagentInfo[]?, applyConcentration: bool?)
```
Flags: secret args only when untainted

#### C_TradeSkillUI.DoesRecraftingRecipeAcceptItem
```lua
C_TradeSkillUI.DoesRecraftingRecipeAcceptItem(itemLocation: ItemLocationMixin, recipeID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetAllProfessionTradeSkillLines
```lua
C_TradeSkillUI.GetAllProfessionTradeSkillLines() -> skillLineID: number[]
```

#### C_TradeSkillUI.GetBaseProfessionInfo
```lua
C_TradeSkillUI.GetBaseProfessionInfo() -> info: ProfessionInfo
```

#### C_TradeSkillUI.GetChildProfessionInfo
```lua
C_TradeSkillUI.GetChildProfessionInfo() -> info: ProfessionInfo
```

#### C_TradeSkillUI.GetChildProfessionInfos
```lua
C_TradeSkillUI.GetChildProfessionInfos() -> infos: ProfessionInfo[]
```

#### C_TradeSkillUI.GetConcentrationCurrencyID
```lua
C_TradeSkillUI.GetConcentrationCurrencyID(skillLineID: number) -> currencyType: number
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetCraftableCount
```lua
C_TradeSkillUI.GetCraftableCount(recipeSpellID: number, recipeLevel: luaIndex?) -> numAvailable: number
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetCraftingOperationInfo
```lua
C_TradeSkillUI.GetCraftingOperationInfo(recipeID: number, craftingReagents: CraftingReagentInfo[], allocationItemGUID: WOWGUID?, applyConcentration: bool) -> info: CraftingOperationInfo?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetCraftingOperationInfoForOrder
```lua
C_TradeSkillUI.GetCraftingOperationInfoForOrder(recipeID: number, craftingReagents: CraftingReagentInfo[], orderID: BigUInteger, applyConcentration: bool) -> info: CraftingOperationInfo?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetCraftingReagentBonusText
```lua
C_TradeSkillUI.GetCraftingReagentBonusText(recipeSpellID: number, craftingReagentIndex: luaIndex, craftingReagents: CraftingReagentInfo[], allocationItemGUID: WOWGUID?) -> bonusText: string[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetCraftingTargetItems
```lua
C_TradeSkillUI.GetCraftingTargetItems(itemIDs: number[]) -> items: CraftingTargetItem[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetDependentReagents
```lua
C_TradeSkillUI.GetDependentReagents(reagent: CraftingReagent) -> reagents: CraftingReagent[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetEnchantItems
```lua
C_TradeSkillUI.GetEnchantItems(recipeID: number, craftingReagents: CraftingReagentInfo[]?) -> items: WOWGUID[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetFactionSpecificOutputItem
```lua
C_TradeSkillUI.GetFactionSpecificOutputItem(recipeSpellID: number) -> itemID: number?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetGatheringOperationInfo
```lua
C_TradeSkillUI.GetGatheringOperationInfo(recipeID: number) -> info: GatheringOperationInfo?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetHideUnownedFlags
```lua
C_TradeSkillUI.GetHideUnownedFlags(recipeID: number) -> cannotModifyHideUnowned: bool, alwaysShowUnowned: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetItemCraftedQualityByItemInfo
```lua
C_TradeSkillUI.GetItemCraftedQualityByItemInfo(itemInfo: ItemInfo) -> quality: number?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetItemCraftedQualityInfo
```lua
C_TradeSkillUI.GetItemCraftedQualityInfo(itemInfo: ItemInfo) -> info: CraftingQualityInfo?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetItemReagentQualityByItemInfo
```lua
C_TradeSkillUI.GetItemReagentQualityByItemInfo(itemInfo: ItemInfo) -> quality: number?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetItemReagentQualityInfo
```lua
C_TradeSkillUI.GetItemReagentQualityInfo(itemInfo: ItemInfo) -> info: CraftingQualityInfo?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetItemSlotModifications
```lua
C_TradeSkillUI.GetItemSlotModifications(itemGUID: WOWGUID) -> slotMods: CraftingItemSlotModification[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetItemSlotModificationsForOrder
```lua
C_TradeSkillUI.GetItemSlotModificationsForOrder(orderID: BigUInteger) -> slotMods: CraftingItemSlotModification[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetOriginalCraftRecipeID
```lua
C_TradeSkillUI.GetOriginalCraftRecipeID(itemGUID: WOWGUID) -> recipeID: number?, skillLineAbilityID: number?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetProfessionByInventorySlot
```lua
C_TradeSkillUI.GetProfessionByInventorySlot(slot: luaIndex) -> profession: Profession?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetProfessionChildSkillLineID
```lua
C_TradeSkillUI.GetProfessionChildSkillLineID() -> skillLineID: number
```

#### C_TradeSkillUI.GetProfessionForCursorItem
```lua
C_TradeSkillUI.GetProfessionForCursorItem() -> profession: Profession?
```

#### C_TradeSkillUI.GetProfessionInfoByRecipeID
```lua
C_TradeSkillUI.GetProfessionInfoByRecipeID(recipeID: number) -> info: ProfessionInfo
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetProfessionInfoBySkillLineID
```lua
C_TradeSkillUI.GetProfessionInfoBySkillLineID(skillLineID: number) -> info: ProfessionInfo
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetProfessionInventorySlots
```lua
C_TradeSkillUI.GetProfessionInventorySlots() -> invSlots: InventorySlots[]
```

#### C_TradeSkillUI.GetProfessionNameForSkillLineAbility
```lua
C_TradeSkillUI.GetProfessionNameForSkillLineAbility(skillLineAbilityID: number) -> professionNmae: cstring
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetProfessionSkillLineID
```lua
C_TradeSkillUI.GetProfessionSkillLineID(profession: Profession) -> skillLineID: number
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetProfessionSlots
```lua
C_TradeSkillUI.GetProfessionSlots(profession: Profession) -> slots: luaIndex[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetProfessionSpells
```lua
C_TradeSkillUI.GetProfessionSpells(professionID: number, skillLineID: number?) -> knownSpells: number[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetQualitiesForRecipe
```lua
C_TradeSkillUI.GetQualitiesForRecipe(recipeID: number) -> qualityIDs: number[]?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetReagentDifficultyText
```lua
C_TradeSkillUI.GetReagentDifficultyText(craftingReagentIndex: luaIndex, craftingReagents: CraftingReagentInfo[]) -> bonusText: string
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetReagentSlotStatus
```lua
C_TradeSkillUI.GetReagentSlotStatus(mcrSlotID: number, recipeSpellID: number, skillLineAbilityID: number) -> locked: bool, lockedReason: string
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipeDescription
```lua
C_TradeSkillUI.GetRecipeDescription(recipeID: number, craftingReagents: CraftingReagentInfo[], allocationItemGUID: WOWGUID?) -> description: string
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipeInfo
```lua
C_TradeSkillUI.GetRecipeInfo(recipeSpellID: number, recipeLevel: luaIndex?) -> recipeInfo: TradeSkillRecipeInfo?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipeInfoForSkillLineAbility
```lua
C_TradeSkillUI.GetRecipeInfoForSkillLineAbility(skillLineAbilityID: number, recipeLevel: luaIndex?) -> recipeInfo: TradeSkillRecipeInfo?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipeItemQualityInfo
```lua
C_TradeSkillUI.GetRecipeItemQualityInfo(recipeID: number, quality: number) -> info: CraftingQualityInfo?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipeOutputItemData
```lua
C_TradeSkillUI.GetRecipeOutputItemData(recipeSpellID: number, reagents: CraftingReagentInfo[]?, allocationItemGUID: WOWGUID?, overrideQualityID: number?, recraftOrderID: BigUInteger?) -> outputInfo: CraftingRecipeOutputInfo
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipeQualityItemIDs
```lua
C_TradeSkillUI.GetRecipeQualityItemIDs(recipeSpellID: number) -> qualityItemIDs: number[]?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipeQualityReagentLink
```lua
C_TradeSkillUI.GetRecipeQualityReagentLink(recipeID: number, dataSlotIndex: luaIndex, qualityIndex: luaIndex) -> link: cstring
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipeRequirements
```lua
C_TradeSkillUI.GetRecipeRequirements(recipeID: number) -> requirements: CraftingRecipeRequirement[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipeSchematic
```lua
C_TradeSkillUI.GetRecipeSchematic(recipeSpellID: number, isRecraft: bool, recipeLevel: luaIndex?) -> schematic: CraftingRecipeSchematic
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecipesTracked
```lua
C_TradeSkillUI.GetRecipesTracked(isRecraft: bool) -> recipeIDs: number[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecraftItems
```lua
C_TradeSkillUI.GetRecraftItems(recipeID: number?) -> items: WOWGUID[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRecraftRemovalWarnings
```lua
C_TradeSkillUI.GetRecraftRemovalWarnings(itemGUID: WOWGUID, replacedReagents: CraftingReagent[]) -> warnings: cstring[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetRemainingRecasts
```lua
C_TradeSkillUI.GetRemainingRecasts() -> remaining: number
```

#### C_TradeSkillUI.GetSalvagableItemIDs
```lua
C_TradeSkillUI.GetSalvagableItemIDs(recipeID: number) -> itemIDs: number[]
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetShowLearned
```lua
C_TradeSkillUI.GetShowLearned() -> flag: bool
```

#### C_TradeSkillUI.GetShowUnlearned
```lua
C_TradeSkillUI.GetShowUnlearned() -> flag: bool
```

#### C_TradeSkillUI.GetSkillLineForGear
```lua
C_TradeSkillUI.GetSkillLineForGear(itemInfo: ItemInfo) -> skillLineID: number?
```
Flags: secret args only when untainted

#### C_TradeSkillUI.GetSourceTypeFilter
```lua
C_TradeSkillUI.GetSourceTypeFilter() -> sourceTypeFilter: number
```

#### C_TradeSkillUI.GetTradeSkillDisplayName
```lua
C_TradeSkillUI.GetTradeSkillDisplayName(skillLineID: number) -> professionDisplayName: cstring
```
Flags: secret args only when untainted

#### C_TradeSkillUI.HasFavoriteOrderRecipes
```lua
C_TradeSkillUI.HasFavoriteOrderRecipes() -> hasFavorites: bool
```

#### C_TradeSkillUI.HasNoReagentCost
```lua
C_TradeSkillUI.HasNoReagentCost(recipeID: number) -> hasNoReagentCost: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsEnchantTargetValid
```lua
C_TradeSkillUI.IsEnchantTargetValid(recipeID: number, itemGUID: WOWGUID, craftingReagents: CraftingReagentInfo[]?) -> valid: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsGuildTradeSkillsEnabled
```lua
C_TradeSkillUI.IsGuildTradeSkillsEnabled() -> enabled: bool
```

#### C_TradeSkillUI.IsNPCCrafting
```lua
C_TradeSkillUI.IsNPCCrafting() -> result: bool
```

#### C_TradeSkillUI.IsNearProfessionSpellFocus
```lua
C_TradeSkillUI.IsNearProfessionSpellFocus(profession: Profession) -> nearFocus: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsOriginalCraftRecipeLearned
```lua
C_TradeSkillUI.IsOriginalCraftRecipeLearned(itemGUID: WOWGUID) -> learned: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsRecipeFirstCraft
```lua
C_TradeSkillUI.IsRecipeFirstCraft(recipeID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsRecipeInBaseSkillLine
```lua
C_TradeSkillUI.IsRecipeInBaseSkillLine(recipeID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsRecipeInSkillLine
```lua
C_TradeSkillUI.IsRecipeInSkillLine(recipeID: number, skillLineID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsRecipeProfessionLearned
```lua
C_TradeSkillUI.IsRecipeProfessionLearned(recipeID: number) -> recipeProfessionLearned: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsRecipeTracked
```lua
C_TradeSkillUI.IsRecipeTracked(recipeID: number, isRecraft: bool) -> tracked: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsRecraftItemEquipped
```lua
C_TradeSkillUI.IsRecraftItemEquipped(recraftItemGUID: WOWGUID) -> isEquipped: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsRecraftReagentValid
```lua
C_TradeSkillUI.IsRecraftReagentValid(itemGUID: WOWGUID, reagent: CraftingReagent) -> valid: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.IsRuneforging
```lua
C_TradeSkillUI.IsRuneforging() -> result: bool
```

#### C_TradeSkillUI.OpenRecipe
```lua
C_TradeSkillUI.OpenRecipe(recipeID: number)
```
Flags: secret args only when untainted

#### C_TradeSkillUI.OpenTradeSkill
```lua
C_TradeSkillUI.OpenTradeSkill(skillLineID: number) -> opened: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.RecraftLimitCategoryValid
```lua
C_TradeSkillUI.RecraftLimitCategoryValid(reagent: CraftingReagent) -> recraftValid: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.RecraftRecipe
```lua
C_TradeSkillUI.RecraftRecipe(itemGUID: WOWGUID, craftingReagents: CraftingReagentInfo[]?, removedModifications: CraftingItemSlotModification[]?, applyConcentration: bool?) -> result: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.RecraftRecipeForOrder
```lua
C_TradeSkillUI.RecraftRecipeForOrder(orderID: BigUInteger, itemGUID: WOWGUID, craftingReagents: CraftingReagentInfo[]?, removedModifications: CraftingItemSlotModification[]?, applyConcentration: bool?) -> result: bool
```
Flags: secret args only when untainted

#### C_TradeSkillUI.SetOnlyShowAvailableForOrders
```lua
C_TradeSkillUI.SetOnlyShowAvailableForOrders(flag: bool)
```
Flags: secret args only when untainted

#### C_TradeSkillUI.SetProfessionChildSkillLineID
```lua
C_TradeSkillUI.SetProfessionChildSkillLineID(skillLineID: number)
```
Flags: secret args only when untainted

#### C_TradeSkillUI.SetRecipeTracked
```lua
C_TradeSkillUI.SetRecipeTracked(recipeID: number, tracked: bool, isRecraft: bool)
```
Flags: secret args only when untainted

#### C_TradeSkillUI.SetShowLearned
```lua
C_TradeSkillUI.SetShowLearned(flag: bool)
```
Flags: secret args only when untainted

#### C_TradeSkillUI.SetShowUnlearned
```lua
C_TradeSkillUI.SetShowUnlearned(flag: bool)
```
Flags: secret args only when untainted

#### C_TradeSkillUI.SetSourceTypeFilter
```lua
C_TradeSkillUI.SetSourceTypeFilter(sourceTypeFilter: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CRAFTING_DETAILS_UPDATE` |  | ✅ | ✅ |  |
| `NEW_RECIPE_LEARNED` | recipeID, recipeLevel, baseRecipeID | ✅ | ✅ |  |
| `OBLITERUM_FORGE_PENDING_ITEM_CHANGED` |  | ✅ | ✅ |  |
| `OPEN_RECIPE_RESPONSE` | recipeID, skillLineID, expansionSkillLineID | ✅ | ✅ |  |
| `PROFESSION_RESPEC_CONFIRMATION` | skillName | ✅ | ✅ |  |
| `TRACKED_RECIPE_UPDATE` | recipeID, tracked | ✅ | ✅ |  |
| `TRADE_SKILL_CLOSE` |  | ✅ | ✅ |  |
| `TRADE_SKILL_CRAFTING_REAGENT_BONUS_TEXT_UPDATED` | itemID | ✅ | ✅ |  |
| `TRADE_SKILL_CRAFT_BEGIN` | recipeSpellID | ✅ | ✅ |  |
| `TRADE_SKILL_CURRENCY_REWARD_RESULT` | data | ✅ | ✅ |  |
| `TRADE_SKILL_DATA_SOURCE_CHANGED` |  | ✅ | ✅ | unique |
| `TRADE_SKILL_DATA_SOURCE_CHANGING` |  | ✅ | ✅ | unique |
| `TRADE_SKILL_DETAILS_UPDATE` |  | ✅ | ✅ | unique |
| `TRADE_SKILL_FAVORITES_CHANGED` | isFavorite, recipeSpellID | ✅ | ✅ | unique |
| `TRADE_SKILL_ITEM_CRAFTED_RESULT` | data | ✅ | ✅ |  |
| `TRADE_SKILL_ITEM_UPDATE` | itemGUID | ✅ | ✅ |  |
| `TRADE_SKILL_LIST_UPDATE` |  | ✅ | ✅ | unique |
| `TRADE_SKILL_NAME_UPDATE` |  | ✅ | ✅ |  |
| `TRADE_SKILL_SHOW` |  | ✅ | ✅ |  |
| `UPDATE_TRADESKILL_CAST_STOPPED` | isScrapping | ✅ | ✅ | unique |

