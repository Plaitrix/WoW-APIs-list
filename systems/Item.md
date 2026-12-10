# Item (`C_Item`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Item.ActionBindsItem()` |  | ✅ | ✅ |  |
| `C_Item.BindEnchant()` |  | ✅ | ✅ |  |
| `C_Item.CanBeRefunded(itemLocation)` | canBeRefunded | ✅ | ✅ |  |
| `C_Item.CanItemTransmogAppearance(itemLoc)` | canTransmog, errorCode | ✅ | ✅ |  |
| `C_Item.CanScrapItem(itemLoc)` | canBeScrapped | ✅ | ✅ |  |
| `C_Item.CanViewItemPowers(itemLoc)` | isItemViewable | ✅ | ✅ |  |
| `C_Item.ConfirmBindOnUse()` |  | ✅ | ✅ |  |
| `C_Item.ConfirmDeleteItem(itemGUID)` |  | ✅ | ✅ | restricted |
| `C_Item.ConfirmNoRefundOnUse()` |  | ✅ | ✅ |  |
| `C_Item.ConfirmOnUse()` |  | ✅ | ✅ |  |
| `C_Item.DeleteItem(itemGUID)` |  | ✅ | ✅ | restricted |
| `C_Item.DoesItemContainSpec(itemInfo, classID, specID)` | result | ✅ | ✅ |  |
| `C_Item.DoesItemExist(emptiableItemLocation)` | itemExists | ✅ | ✅ |  |
| `C_Item.DoesItemExistByID(itemInfo)` | itemExists | ✅ | ✅ |  |
| `C_Item.DoesItemMatchBonusTreeReplacement(itemLoc)` | matchesBonusTree | ✅ | ✅ |  |
| `C_Item.DoesItemMatchSpellItemCondition(itemLoc)` | matches | ✅ | ✅ |  |
| `C_Item.DoesItemMatchTargetEnchantingSpell(itemLoc)` | matchesTargetEnchantingSpell | ✅ | ✅ |  |
| `C_Item.DoesItemMatchTrackJump(itemLoc)` | matchesTrackJump | ✅ | ✅ |  |
| `C_Item.DropItemOnUnit(unitGUID)` |  | ✅ | ✅ |  |
| `C_Item.EndBoundTradeable(type)` |  | ✅ | ✅ |  |
| `C_Item.EndRefund(type)` |  | ✅ | ✅ |  |
| `C_Item.EquipItemByName(itemInfo, [dstSlot])` |  | ✅ | ✅ |  |
| `C_Item.GetAppliedItemTransmogInfo(itemLoc)` | info | ✅ | ✅ |  |
| `C_Item.GetBaseItemTransmogInfo(itemLoc)` | info | ✅ | ✅ |  |
| `C_Item.GetCurrentItemLevel(itemLocation)` | currentItemLevel | ✅ | ✅ |  |
| `C_Item.GetCurrentItemTransmogInfo(itemLoc)` | info | ✅ | ✅ |  |
| `C_Item.GetDelvePreviewItemLink(itemID, context)` | itemLink | ✅ | ✅ |  |
| `C_Item.GetDelvePreviewItemQuality(itemID, context)` | itemQuality | ✅ | ✅ |  |
| `C_Item.GetDetailedItemLevelInfo(itemInfo)` | actualItemLevel, previewLevel, sparseItemLevel | ✅ | ✅ |  |
| `C_Item.GetFirstTriggeredSpellForItem(itemID, itemQuality)` | spellID | ✅ | ✅ |  |
| `C_Item.GetItemChildInfo(itemInfo, [slotID])` | result | ✅ | ✅ |  |
| `C_Item.GetItemClassInfo(itemClassID)` | result | ✅ | ✅ |  |
| `C_Item.GetItemConversionOutputIcon(itemLoc)` | icon | ✅ | ✅ |  |
| `C_Item.GetItemCooldown(itemInfo)` | startTimeSeconds, durationSeconds, enableCooldownTimer | ✅ | ✅ |  |
| `C_Item.GetItemCount(itemInfo, includeBank, includeUses, includeReagentBank, includeAccountBank)` | count | ✅ | ✅ |  |
| `C_Item.GetItemCreationContext(itemInfo)` | itemID, creationContext | ✅ | ✅ |  |
| `C_Item.GetItemFamily(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.GetItemGUID(itemLocation)` | itemGUID | ✅ | ✅ |  |
| `C_Item.GetItemGem(hyperlink, index)` | gemName, gemLink | ✅ | ✅ |  |
| `C_Item.GetItemGemID(itemInfo, index)` | gemID | ✅ | ✅ |  |
| `C_Item.GetItemID(itemLocation)` | itemID | ✅ | ✅ |  |
| `C_Item.GetItemIDByGUID(itemGUID)` | itemID | ✅ | ✅ |  |
| `C_Item.GetItemIDForItemInfo(itemInfo)` | itemID | ✅ | ✅ |  |
| `C_Item.GetItemIcon(itemLocation)` | icon | ✅ | ✅ |  |
| `C_Item.GetItemIconByID(itemInfo)` | icon | ✅ | ✅ |  |
| `C_Item.GetItemInfo(itemInfo)` | itemName, itemLink, itemQuality, itemLevel, itemMinLevel, itemType, itemSubType, itemStackCount, itemEquipLoc, itemTexture, sellPrice, classID, subclassID, bindType, expansionID, setID, isCraftingReagent, itemDescription | ✅ | ✅ |  |
| `C_Item.GetItemInfoInstant(itemInfo)` | itemID, itemType, itemSubType, itemEquipLoc, icon, classID, subClassID | ✅ | ✅ |  |
| `C_Item.GetItemInventorySlotInfo(inventorySlot)` | result | ✅ | ✅ |  |
| `C_Item.GetItemInventorySlotKey(inventorySlot)` | result | ✅ | ✅ |  |
| `C_Item.GetItemInventoryType(itemLocation)` | inventoryType | ✅ | ✅ |  |
| `C_Item.GetItemInventoryTypeByID(itemInfo)` | inventoryType | ✅ | ✅ |  |
| `C_Item.GetItemLearnTransmogSet(itemInfo)` | setID | ✅ | ✅ |  |
| `C_Item.GetItemLink(itemLocation)` | itemLink | ✅ | ✅ |  |
| `C_Item.GetItemLinkByGUID(itemGUID)` | itemLink | ✅ | ✅ |  |
| `C_Item.GetItemLocation(itemGUID)` | itemLocation | ✅ | ✅ |  |
| `C_Item.GetItemMaxStackSize(itemLocation)` | stackSize | ✅ | ✅ |  |
| `C_Item.GetItemMaxStackSizeByID(itemInfo)` | stackSize | ✅ | ✅ |  |
| `C_Item.GetItemName(itemLocation)` | itemName | ✅ | ✅ |  |
| `C_Item.GetItemNameByID(itemInfo)` | itemName | ✅ | ✅ |  |
| `C_Item.GetItemNumAddedSockets(itemInfo)` | socketCount | ✅ | ✅ |  |
| `C_Item.GetItemNumSockets(itemInfo)` | socketCount | ✅ | ✅ |  |
| `C_Item.GetItemQuality(itemLocation)` | itemQuality | ✅ | ✅ |  |
| `C_Item.GetItemQualityByID(itemInfo)` | itemQuality | ✅ | ✅ |  |
| `C_Item.GetItemQualityColor(quality)` | colorRGBR, colorRGBG, colorRGBB, qualityString | ✅ | ✅ |  |
| `C_Item.GetItemSetInfo(setID)` | result | ✅ | ✅ |  |
| `C_Item.GetItemSpecInfo(itemInfo)` | specTable | ✅ | ✅ |  |
| `C_Item.GetItemSpell(itemInfo)` | spellName, spellID | ✅ | ✅ |  |
| `C_Item.GetItemStatDelta(itemLink1, itemLink2)` | statTable | ✅ | ✅ |  |
| `C_Item.GetItemStats(itemLink)` | statTable | ✅ | ✅ |  |
| `C_Item.GetItemSubClassInfo(itemClassID, itemSubClassID)` | subClassName, subClassUsesInvType | ✅ | ✅ |  |
| `C_Item.GetItemUniqueness(itemInfo)` | limitCategory, limitMax | ✅ | ✅ |  |
| `C_Item.GetItemUniquenessByID(itemInfo)` | isUnique, limitCategoryName, limitCategoryCount, limitCategoryID | ✅ | ✅ |  |
| `C_Item.GetItemUpgradeInfo(itemInfo)` | itemUpgradeInfo | ✅ | ✅ |  |
| `C_Item.GetLimitedCurrencyItemInfo(itemInfo)` | name, icon, quantity, maxQuantity, totalEarned | ✅ | ✅ |  |
| `C_Item.GetSetBonusesForSpecializationByItemID(specID, itemID)` | itemSetSpellIDs | ✅ | ✅ |  |
| `C_Item.GetStackCount(itemLocation)` | stackCount | ✅ | ✅ |  |
| `C_Item.GetWeaponEnchantInfo(weaponSlot)` | enchants | ✅ | ✅ |  |
| `C_Item.IsAnimaItemByID(itemInfo)` | isAnimaItem | ✅ | ✅ |  |
| `C_Item.IsArtifactPowerItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsBound(itemLocation)` | isBound | ✅ | ✅ |  |
| `C_Item.IsBoundToAccountUntilEquip(itemLocation)` | isBoundToAccountUntilEquip | ✅ | ✅ |  |
| `C_Item.IsConsumableItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsCorruptedItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsCosmeticItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsCurioItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsCurrentItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsDecorItem(itemInfo)` | isDecor | ✅ | ✅ |  |
| `C_Item.IsDressableItemByID(itemInfo)` | isDressableItem | ✅ | ✅ |  |
| `C_Item.IsEquippableItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsEquippedItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsEquippedItemType(type)` | result | ✅ | ✅ |  |
| `C_Item.IsHarmfulItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsHelpfulItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsItemBindToAccount(itemInfo)` | isItemBindToAccount | ✅ | ✅ |  |
| `C_Item.IsItemBindToAccountUntilEquip(itemInfo)` | isItemBindToAccountUntilEquip | ✅ | ✅ |  |
| `C_Item.IsItemConduit(itemLoc)` | isConduit | ✅ | ✅ |  |
| `C_Item.IsItemConvertibleAndValidForPlayer(itemLoc)` | isItemConvertibleAndValidForPlayer | ✅ | ✅ |  |
| `C_Item.IsItemCorrupted(itemLoc)` | isCorrupted | ✅ | ✅ |  |
| `C_Item.IsItemCorruptionRelated(itemLoc)` | isCorruptionRelated | ✅ | ✅ |  |
| `C_Item.IsItemCorruptionResistant(itemLoc)` | isCorruptionResistant | ✅ | ✅ |  |
| `C_Item.IsItemDataCached(itemLocation)` | isCached | ✅ | ✅ |  |
| `C_Item.IsItemDataCachedByID(itemInfo)` | isCached | ✅ | ✅ |  |
| `C_Item.IsItemGUIDInInventory(itemGUID)` | valid | ✅ | ✅ |  |
| `C_Item.IsItemInRange(itemInfo, targetToken)` | result | ✅ | ✅ |  |
| `C_Item.IsItemKeystoneByID(itemInfo)` | isKeystone | ✅ | ✅ |  |
| `C_Item.IsItemSpecificToPlayerClass(itemInfo)` | isItemSpecificToPlayerClass | ✅ | ✅ |  |
| `C_Item.IsLocked(itemLocation)` | isLocked | ✅ | ✅ |  |
| `C_Item.IsRelicItem(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.IsUsableItem(itemInfo)` | usable, noMana | ✅ | ✅ |  |
| `C_Item.ItemHasRange(itemInfo)` | result | ✅ | ✅ |  |
| `C_Item.LockItem(itemLocation)` |  | ✅ | ✅ |  |
| `C_Item.LockItemByGUID(itemGUID)` |  | ✅ | ✅ |  |
| `C_Item.PickupItem(itemInfo)` |  | ✅ | ✅ |  |
| `C_Item.ReplaceEnchant()` |  | ✅ | ✅ |  |
| `C_Item.ReplaceTradeEnchant()` |  | ✅ | ✅ |  |
| `C_Item.ReplaceTradeskillEnchant()` |  | ✅ | ✅ |  |
| `C_Item.RequestLoadItemData(itemLocation)` |  | ✅ | ✅ |  |
| `C_Item.RequestLoadItemDataByID(itemInfo)` |  | ✅ | ✅ |  |
| `C_Item.UnlockItem(itemLocation)` |  | ✅ | ✅ |  |
| `C_Item.UnlockItemByGUID(itemGUID)` |  | ✅ | ✅ |  |
| `C_Item.UseItemByName(itemInfo, [target])` |  | ✅ | ✅ |  |

### Signatures

#### C_Item.ActionBindsItem
```lua
C_Item.ActionBindsItem()
```

#### C_Item.BindEnchant
```lua
C_Item.BindEnchant()
```

#### C_Item.CanBeRefunded
```lua
C_Item.CanBeRefunded(itemLocation: ItemLocationMixin) -> canBeRefunded: bool
```
Flags: secret args only when untainted

#### C_Item.CanItemTransmogAppearance
```lua
C_Item.CanItemTransmogAppearance(itemLoc: ItemLocationMixin) -> canTransmog: bool, errorCode: TransmogOutfitSlotError
```
Flags: secret args only when untainted

#### C_Item.CanScrapItem
```lua
C_Item.CanScrapItem(itemLoc: ItemLocationMixin) -> canBeScrapped: bool
```
Flags: secret args only when untainted

#### C_Item.CanViewItemPowers
```lua
C_Item.CanViewItemPowers(itemLoc: ItemLocationMixin) -> isItemViewable: bool
```
Flags: secret args only when untainted

#### C_Item.ConfirmBindOnUse
```lua
C_Item.ConfirmBindOnUse()
```

#### C_Item.ConfirmDeleteItem
```lua
C_Item.ConfirmDeleteItem(itemGUID: WOWGUID)
```
Flags: restricted, secret args only when untainted

#### C_Item.ConfirmNoRefundOnUse
```lua
C_Item.ConfirmNoRefundOnUse()
```

#### C_Item.ConfirmOnUse
```lua
C_Item.ConfirmOnUse()
```

#### C_Item.DeleteItem
```lua
C_Item.DeleteItem(itemGUID: WOWGUID)
```
Flags: restricted, secret args only when untainted

#### C_Item.DoesItemContainSpec
```lua
C_Item.DoesItemContainSpec(itemInfo: ItemInfo, classID: number, specID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.DoesItemExist
```lua
C_Item.DoesItemExist(emptiableItemLocation: ItemLocationMixin) -> itemExists: bool
```
Flags: secret args only when untainted

#### C_Item.DoesItemExistByID
```lua
C_Item.DoesItemExistByID(itemInfo: ItemInfo) -> itemExists: bool
```
Flags: secret args only when untainted

#### C_Item.DoesItemMatchBonusTreeReplacement
```lua
C_Item.DoesItemMatchBonusTreeReplacement(itemLoc: ItemLocationMixin) -> matchesBonusTree: bool
```
Flags: secret args only when untainted

#### C_Item.DoesItemMatchSpellItemCondition
```lua
C_Item.DoesItemMatchSpellItemCondition(itemLoc: ItemLocationMixin) -> matches: bool
```
Flags: secret args only when untainted

#### C_Item.DoesItemMatchTargetEnchantingSpell
```lua
C_Item.DoesItemMatchTargetEnchantingSpell(itemLoc: ItemLocationMixin) -> matchesTargetEnchantingSpell: bool
```
Flags: secret args only when untainted

#### C_Item.DoesItemMatchTrackJump
```lua
C_Item.DoesItemMatchTrackJump(itemLoc: ItemLocationMixin) -> matchesTrackJump: bool
```
Flags: secret args only when untainted

#### C_Item.DropItemOnUnit
```lua
C_Item.DropItemOnUnit(unitGUID: UnitToken)
```
Flags: secret args only when untainted

#### C_Item.EndBoundTradeable
```lua
C_Item.EndBoundTradeable(type: cstring)
```
Flags: secret args only when untainted

#### C_Item.EndRefund
```lua
C_Item.EndRefund(type: number)
```
Flags: secret args only when untainted

#### C_Item.EquipItemByName
```lua
C_Item.EquipItemByName(itemInfo: ItemInfo, dstSlot: luaIndex?)
```
Flags: secret args only when untainted

#### C_Item.GetAppliedItemTransmogInfo
```lua
C_Item.GetAppliedItemTransmogInfo(itemLoc: ItemLocationMixin) -> info: ItemTransmogInfoMixin?
```
Flags: secret args only when untainted

#### C_Item.GetBaseItemTransmogInfo
```lua
C_Item.GetBaseItemTransmogInfo(itemLoc: ItemLocationMixin) -> info: ItemTransmogInfoMixin?
```
Flags: secret args only when untainted

#### C_Item.GetCurrentItemLevel
```lua
C_Item.GetCurrentItemLevel(itemLocation: ItemLocationMixin) -> currentItemLevel: number?
```
Flags: secret args only when untainted

#### C_Item.GetCurrentItemTransmogInfo
```lua
C_Item.GetCurrentItemTransmogInfo(itemLoc: ItemLocationMixin) -> info: ItemTransmogInfoMixin?
```
Flags: secret args only when untainted

#### C_Item.GetDelvePreviewItemLink
```lua
C_Item.GetDelvePreviewItemLink(itemID: number, context: ItemCreationContext) -> itemLink: string?
```
Flags: secret args only when untainted

#### C_Item.GetDelvePreviewItemQuality
```lua
C_Item.GetDelvePreviewItemQuality(itemID: number, context: ItemCreationContext) -> itemQuality: ItemQuality
```
Flags: secret args only when untainted

#### C_Item.GetDetailedItemLevelInfo
```lua
C_Item.GetDetailedItemLevelInfo(itemInfo: ItemInfo) -> actualItemLevel: number, previewLevel: bool, sparseItemLevel: number
```
Flags: secret args only when untainted

#### C_Item.GetFirstTriggeredSpellForItem
```lua
C_Item.GetFirstTriggeredSpellForItem(itemID: number, itemQuality: number) -> spellID: number?
```
Flags: secret args only when untainted

#### C_Item.GetItemChildInfo
```lua
C_Item.GetItemChildInfo(itemInfo: ItemInfo, slotID: luaIndex?) -> result: number[]
```
Flags: secret args only when untainted

#### C_Item.GetItemClassInfo
```lua
C_Item.GetItemClassInfo(itemClassID: number) -> result: cstring
```
Flags: secret args only when untainted

#### C_Item.GetItemConversionOutputIcon
```lua
C_Item.GetItemConversionOutputIcon(itemLoc: ItemLocationMixin) -> icon: fileID?
```
Flags: secret args only when untainted

#### C_Item.GetItemCooldown
```lua
C_Item.GetItemCooldown(itemInfo: ItemInfo) -> startTimeSeconds: number, durationSeconds: number, enableCooldownTimer: bool
```
Flags: secret args only when untainted

#### C_Item.GetItemCount
```lua
C_Item.GetItemCount(itemInfo: ItemInfo, includeBank: bool, includeUses: bool, includeReagentBank: bool, includeAccountBank: bool) -> count: number
```
Flags: secret args only when untainted

#### C_Item.GetItemCreationContext
```lua
C_Item.GetItemCreationContext(itemInfo: ItemInfo) -> itemID: number, creationContext: cstring
```
Flags: secret args only when untainted

#### C_Item.GetItemFamily
```lua
C_Item.GetItemFamily(itemInfo: ItemInfo) -> result: number?
```
Flags: secret args only when untainted

#### C_Item.GetItemGUID
```lua
C_Item.GetItemGUID(itemLocation: ItemLocationMixin) -> itemGUID: WOWGUID
```
Flags: secret args only when untainted

#### C_Item.GetItemGem
```lua
C_Item.GetItemGem(hyperlink: cstring, index: luaIndex) -> gemName: string, gemLink: cstring
```
Flags: secret args only when untainted

#### C_Item.GetItemGemID
```lua
C_Item.GetItemGemID(itemInfo: ItemInfo, index: luaIndex) -> gemID: number
```
Flags: secret args only when untainted

#### C_Item.GetItemID
```lua
C_Item.GetItemID(itemLocation: ItemLocationMixin) -> itemID: number
```
Flags: secret args only when untainted

#### C_Item.GetItemIDByGUID
```lua
C_Item.GetItemIDByGUID(itemGUID: WOWGUID) -> itemID: number?
```
Flags: secret args only when untainted

#### C_Item.GetItemIDForItemInfo
```lua
C_Item.GetItemIDForItemInfo(itemInfo: ItemInfo) -> itemID: number
```
Flags: secret args only when untainted

#### C_Item.GetItemIcon
```lua
C_Item.GetItemIcon(itemLocation: ItemLocationMixin) -> icon: fileID?
```
Flags: secret args only when untainted

#### C_Item.GetItemIconByID
```lua
C_Item.GetItemIconByID(itemInfo: ItemInfo) -> icon: fileID?
```
Flags: secret args only when untainted

#### C_Item.GetItemInfo
```lua
C_Item.GetItemInfo(itemInfo: ItemInfo) -> itemName: cstring, itemLink: cstring, itemQuality: ItemQuality, itemLevel: number, itemMinLevel: number, itemType: cstring, itemSubType: cstring, itemStackCount: number, itemEquipLoc: cstring, itemTexture: fileID, sellPrice: number, classID: number, subclassID: number, bindType: number, expansionID: number, setID: number?, isCraftingReagent: bool, itemDescription: cstring
```
Flags: secret args only when untainted

#### C_Item.GetItemInfoInstant
```lua
C_Item.GetItemInfoInstant(itemInfo: ItemInfo) -> itemID: number, itemType: cstring, itemSubType: cstring, itemEquipLoc: cstring, icon: fileID, classID: number, subClassID: number
```
Flags: secret args only when untainted

#### C_Item.GetItemInventorySlotInfo
```lua
C_Item.GetItemInventorySlotInfo(inventorySlot: InventoryType) -> result: cstring
```
Flags: secret args only when untainted

#### C_Item.GetItemInventorySlotKey
```lua
C_Item.GetItemInventorySlotKey(inventorySlot: InventoryType) -> result: cstring
```
Flags: secret args only when untainted

#### C_Item.GetItemInventoryType
```lua
C_Item.GetItemInventoryType(itemLocation: ItemLocationMixin) -> inventoryType: InventoryType?
```
Flags: secret args only when untainted

#### C_Item.GetItemInventoryTypeByID
```lua
C_Item.GetItemInventoryTypeByID(itemInfo: ItemInfo) -> inventoryType: InventoryType?
```
Flags: secret args only when untainted

#### C_Item.GetItemLearnTransmogSet
```lua
C_Item.GetItemLearnTransmogSet(itemInfo: ItemInfo) -> setID: number?
```
Flags: secret args only when untainted

#### C_Item.GetItemLink
```lua
C_Item.GetItemLink(itemLocation: ItemLocationMixin) -> itemLink: string?
```
Flags: secret args only when untainted

#### C_Item.GetItemLinkByGUID
```lua
C_Item.GetItemLinkByGUID(itemGUID: WOWGUID) -> itemLink: string?
```
Flags: secret args only when untainted

#### C_Item.GetItemLocation
```lua
C_Item.GetItemLocation(itemGUID: WOWGUID) -> itemLocation: ItemLocationMixin?
```
Flags: secret args only when untainted

#### C_Item.GetItemMaxStackSize
```lua
C_Item.GetItemMaxStackSize(itemLocation: ItemLocationMixin) -> stackSize: number?
```
Flags: secret args only when untainted

#### C_Item.GetItemMaxStackSizeByID
```lua
C_Item.GetItemMaxStackSizeByID(itemInfo: ItemInfo) -> stackSize: number?
```
Flags: secret args only when untainted

#### C_Item.GetItemName
```lua
C_Item.GetItemName(itemLocation: ItemLocationMixin) -> itemName: string?
```
Flags: secret args only when untainted

#### C_Item.GetItemNameByID
```lua
C_Item.GetItemNameByID(itemInfo: ItemInfo) -> itemName: string?
```
Flags: secret args only when untainted

#### C_Item.GetItemNumAddedSockets
```lua
C_Item.GetItemNumAddedSockets(itemInfo: ItemInfo) -> socketCount: number
```
Flags: secret args only when untainted

#### C_Item.GetItemNumSockets
```lua
C_Item.GetItemNumSockets(itemInfo: ItemInfo) -> socketCount: number
```
Flags: secret args only when untainted

#### C_Item.GetItemQuality
```lua
C_Item.GetItemQuality(itemLocation: ItemLocationMixin) -> itemQuality: ItemQuality?
```
Flags: secret args only when untainted

#### C_Item.GetItemQualityByID
```lua
C_Item.GetItemQualityByID(itemInfo: ItemInfo) -> itemQuality: ItemQuality?
```
Flags: secret args only when untainted

#### C_Item.GetItemQualityColor
```lua
C_Item.GetItemQualityColor(quality: ItemQuality) -> colorRGBR: number, colorRGBG: number, colorRGBB: number, qualityString: cstring
```
Flags: secret args only when untainted

#### C_Item.GetItemSetInfo
```lua
C_Item.GetItemSetInfo(setID: number) -> result: cstring
```
Flags: secret args only when untainted

#### C_Item.GetItemSpecInfo
```lua
C_Item.GetItemSpecInfo(itemInfo: ItemInfo) -> specTable: number[]
```
Flags: secret args only when untainted

#### C_Item.GetItemSpell
```lua
C_Item.GetItemSpell(itemInfo: ItemInfo) -> spellName: cstring, spellID: number
```
Flags: secret args only when untainted

#### C_Item.GetItemStatDelta
```lua
C_Item.GetItemStatDelta(itemLink1: cstring, itemLink2: cstring) -> statTable: LuaValueVariant
```
Flags: secret args only when untainted

#### C_Item.GetItemStats
```lua
C_Item.GetItemStats(itemLink: cstring) -> statTable: LuaValueVariant
```
Flags: secret args only when untainted

#### C_Item.GetItemSubClassInfo
```lua
C_Item.GetItemSubClassInfo(itemClassID: number, itemSubClassID: number) -> subClassName: cstring, subClassUsesInvType: bool
```
Flags: secret args only when untainted

#### C_Item.GetItemUniqueness
```lua
C_Item.GetItemUniqueness(itemInfo: ItemInfo) -> limitCategory: number, limitMax: number
```
Flags: secret args only when untainted

#### C_Item.GetItemUniquenessByID
```lua
C_Item.GetItemUniquenessByID(itemInfo: ItemInfo) -> isUnique: bool, limitCategoryName: cstring?, limitCategoryCount: number?, limitCategoryID: number?
```
Flags: secret args only when untainted

#### C_Item.GetItemUpgradeInfo
```lua
C_Item.GetItemUpgradeInfo(itemInfo: ItemInfo) -> itemUpgradeInfo: ItemUpgradeInfo?
```
Flags: secret args only when untainted

#### C_Item.GetLimitedCurrencyItemInfo
```lua
C_Item.GetLimitedCurrencyItemInfo(itemInfo: ItemInfo) -> name: cstring, icon: fileID, quantity: number, maxQuantity: number, totalEarned: number
```
Flags: secret args only when untainted

#### C_Item.GetSetBonusesForSpecializationByItemID
```lua
C_Item.GetSetBonusesForSpecializationByItemID(specID: number, itemID: number) -> itemSetSpellIDs: number[]
```
Flags: secret args only when untainted

#### C_Item.GetStackCount
```lua
C_Item.GetStackCount(itemLocation: ItemLocationMixin) -> stackCount: number
```
Flags: secret args only when untainted

#### C_Item.GetWeaponEnchantInfo
```lua
C_Item.GetWeaponEnchantInfo(weaponSlot: WeaponSlot) -> enchants: WeaponEnchantInfo[]
```
Flags: secret args only when untainted

#### C_Item.IsAnimaItemByID
```lua
C_Item.IsAnimaItemByID(itemInfo: ItemInfo) -> isAnimaItem: bool
```
Flags: secret args only when untainted

#### C_Item.IsArtifactPowerItem
```lua
C_Item.IsArtifactPowerItem(itemInfo: ItemInfo) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.IsBound
```lua
C_Item.IsBound(itemLocation: ItemLocationMixin) -> isBound: bool
```
Flags: secret args only when untainted

#### C_Item.IsBoundToAccountUntilEquip
> You can use IsItemBindToAccountUntilEquip instead if the item is not in your inventory
```lua
C_Item.IsBoundToAccountUntilEquip(itemLocation: ItemLocationMixin) -> isBoundToAccountUntilEquip: bool
```
Flags: secret args only when untainted

#### C_Item.IsConsumableItem
```lua
C_Item.IsConsumableItem(itemInfo: ItemInfo) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.IsCorruptedItem
```lua
C_Item.IsCorruptedItem(itemInfo: ItemInfo) -> result: bool?
```
Flags: secret args only when untainted

#### C_Item.IsCosmeticItem
```lua
C_Item.IsCosmeticItem(itemInfo: ItemInfo) -> result: bool?
```
Flags: secret args only when untainted

#### C_Item.IsCurioItem
> Returns whether the item is a consumable curio that can be applied to a delves companion.
```lua
C_Item.IsCurioItem(itemInfo: ItemInfo) -> result: bool?
```
Flags: secret args only when untainted

#### C_Item.IsCurrentItem
```lua
C_Item.IsCurrentItem(itemInfo: ItemInfo) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.IsDecorItem
> Returns whether the item is a consumable decor item.
```lua
C_Item.IsDecorItem(itemInfo: ItemInfo) -> isDecor: bool?
```
Flags: secret args only when untainted

#### C_Item.IsDressableItemByID
```lua
C_Item.IsDressableItemByID(itemInfo: ItemInfo) -> isDressableItem: bool
```
Flags: secret args only when untainted

#### C_Item.IsEquippableItem
```lua
C_Item.IsEquippableItem(itemInfo: ItemInfo) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.IsEquippedItem
```lua
C_Item.IsEquippedItem(itemInfo: ItemInfo) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.IsEquippedItemType
```lua
C_Item.IsEquippedItemType(type: cstring) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.IsHarmfulItem
```lua
C_Item.IsHarmfulItem(itemInfo: ItemInfo) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.IsHelpfulItem
```lua
C_Item.IsHelpfulItem(itemInfo: ItemInfo) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemBindToAccount
```lua
C_Item.IsItemBindToAccount(itemInfo: ItemInfo) -> isItemBindToAccount: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemBindToAccountUntilEquip
> You can use IsBoundToAccountUntilEquip instead if the item exists in your inventory
```lua
C_Item.IsItemBindToAccountUntilEquip(itemInfo: ItemInfo) -> isItemBindToAccountUntilEquip: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemConduit
```lua
C_Item.IsItemConduit(itemLoc: ItemLocationMixin) -> isConduit: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemConvertibleAndValidForPlayer
```lua
C_Item.IsItemConvertibleAndValidForPlayer(itemLoc: ItemLocationMixin) -> isItemConvertibleAndValidForPlayer: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemCorrupted
```lua
C_Item.IsItemCorrupted(itemLoc: ItemLocationMixin) -> isCorrupted: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemCorruptionRelated
```lua
C_Item.IsItemCorruptionRelated(itemLoc: ItemLocationMixin) -> isCorruptionRelated: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemCorruptionResistant
```lua
C_Item.IsItemCorruptionResistant(itemLoc: ItemLocationMixin) -> isCorruptionResistant: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemDataCached
```lua
C_Item.IsItemDataCached(itemLocation: ItemLocationMixin) -> isCached: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemDataCachedByID
```lua
C_Item.IsItemDataCachedByID(itemInfo: ItemInfo) -> isCached: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemGUIDInInventory
```lua
C_Item.IsItemGUIDInInventory(itemGUID: WOWGUID) -> valid: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemInRange
```lua
C_Item.IsItemInRange(itemInfo: ItemInfo, targetToken: cstring) -> result: bool?
```
Flags: secret args only when untainted

#### C_Item.IsItemKeystoneByID
```lua
C_Item.IsItemKeystoneByID(itemInfo: ItemInfo) -> isKeystone: bool
```
Flags: secret args only when untainted

#### C_Item.IsItemSpecificToPlayerClass
```lua
C_Item.IsItemSpecificToPlayerClass(itemInfo: ItemInfo) -> isItemSpecificToPlayerClass: bool
```
Flags: secret args only when untainted

#### C_Item.IsLocked
```lua
C_Item.IsLocked(itemLocation: ItemLocationMixin) -> isLocked: bool
```
Flags: secret args only when untainted

#### C_Item.IsRelicItem
> Returns whether the item is a consumable relic  that can be applied to an artifact weapon.
```lua
C_Item.IsRelicItem(itemInfo: ItemInfo) -> result: bool?
```
Flags: secret args only when untainted

#### C_Item.IsUsableItem
```lua
C_Item.IsUsableItem(itemInfo: ItemInfo) -> usable: bool, noMana: bool
```
Flags: secret args only when untainted

#### C_Item.ItemHasRange
```lua
C_Item.ItemHasRange(itemInfo: ItemInfo) -> result: bool
```
Flags: secret args only when untainted

#### C_Item.LockItem
```lua
C_Item.LockItem(itemLocation: ItemLocationMixin)
```
Flags: secret args only when untainted

#### C_Item.LockItemByGUID
```lua
C_Item.LockItemByGUID(itemGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_Item.PickupItem
```lua
C_Item.PickupItem(itemInfo: ItemInfo)
```
Flags: secret args only when untainted

#### C_Item.ReplaceEnchant
```lua
C_Item.ReplaceEnchant()
```

#### C_Item.ReplaceTradeEnchant
```lua
C_Item.ReplaceTradeEnchant()
```

#### C_Item.ReplaceTradeskillEnchant
```lua
C_Item.ReplaceTradeskillEnchant()
```

#### C_Item.RequestLoadItemData
```lua
C_Item.RequestLoadItemData(itemLocation: ItemLocationMixin)
```
Flags: secret args only when untainted

#### C_Item.RequestLoadItemDataByID
```lua
C_Item.RequestLoadItemDataByID(itemInfo: ItemInfo)
```
Flags: secret args only when untainted

#### C_Item.UnlockItem
```lua
C_Item.UnlockItem(itemLocation: ItemLocationMixin)
```
Flags: secret args only when untainted

#### C_Item.UnlockItemByGUID
```lua
C_Item.UnlockItemByGUID(itemGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_Item.UseItemByName
```lua
C_Item.UseItemByName(itemInfo: ItemInfo, target: cstring?)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACTION_WILL_BIND_ITEM` |  | ✅ | ✅ |  |
| `BIND_ENCHANT` |  | ✅ | ✅ |  |
| `CHARACTER_ITEM_FIXUP_NOTIFICATION` | fixupVersion | ✅ | ✅ |  |
| `CONFIRM_BEFORE_USE` |  | ✅ | ✅ |  |
| `CONVERT_TO_BIND_TO_ACCOUNT_CONFIRM` |  | ✅ | ✅ |  |
| `DELETE_ITEM_CONFIRM` | itemName, qualityID, bonding, questWarn, itemGUID | ✅ | ✅ |  |
| `END_BOUND_TRADEABLE` | reason | ✅ | ✅ |  |
| `GET_ITEM_INFO_RECEIVED` | itemID, success | ✅ | ✅ |  |
| `ITEM_CHANGED` | previousHyperlink, newHyperlink | ✅ | ✅ |  |
| `ITEM_CONVERSION_DATA_READY` | itemGUID | ✅ | ✅ |  |
| `ITEM_COUNT_CHANGED` | itemID | ✅ | ✅ | unique |
| `ITEM_DATA_LOAD_RESULT` | itemID, success | ✅ | ✅ |  |
| `MERCHANT_CONFIRM_TRADE_TIMER_REMOVAL` | itemLink | ✅ | ✅ |  |
| `REPLACE_ENCHANT` | existingStr, replacementStr | ✅ | ✅ |  |
| `REPLACE_TRADESKILL_ENCHANT` | existing, replacement | ✅ | ✅ |  |
| `TRADE_REPLACE_ENCHANT` | existing, replacement | ✅ | ✅ |  |
| `USE_BIND_CONFIRM` |  | ✅ | ✅ |  |
| `USE_NO_REFUND_CONFIRM` |  | ✅ | ✅ |  |
| `WEAPON_ENCHANT_CHANGED` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### ItemInfoResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemName` | cstring |  |
| `itemLink` | cstring |  |
| `itemQuality` | ItemQuality |  |
| `itemLevel` | number |  |
| `itemMinLevel` | number |  |
| `itemType` | cstring |  |
| `itemSubType` | cstring |  |
| `itemStackCount` | number |  |
| `itemEquipLoc` | cstring |  |
| `itemTexture` | fileID |  |
| `sellPrice` | number |  |
| `classID` | number |  |
| `subclassID` | number |  |
| `bindType` | number |  |
| `expansionID` | number |  |
| `setID` | number? |  |
| `isCraftingReagent` | bool |  |
| `itemDescription` | cstring |  |

### ItemUpgradeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `currentLevel` | number |  |
| `maxLevel` | number |  |
| `maxItemLevel` | number |  |
| `trackString` | cstring? |  |
| `trackStringID` | number? |  |

### WeaponEnchantInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `hasEnchant` | bool |  |
| `enchantType` | ItemEnchantType |  |
| `timeLeft` | number |  |
| `charges` | number |  |
| `enchantID` | number |  |
| `enchantIconID` | number |  |

