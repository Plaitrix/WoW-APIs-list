# Container (`C_Container`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Container.CalculateTotalNumberOfFreeBagSlots()` | totalFreeSlots | ✅ | ✅ |  |
| `C_Container.ContainerIDToInventoryID(containerID)` | inventoryID | ✅ | ✅ |  |
| `C_Container.ContainerRefundItemPurchase(containerIndex, slotIndex, isEquipped)` |  | ✅ | ✅ |  |
| `C_Container.GetBackpackAutosortDisabled()` | isDisabled | ✅ | ✅ |  |
| `C_Container.GetBackpackSellJunkDisabled()` | isDisabled | ✅ | ✅ |  |
| `C_Container.GetBagName(bagIndex)` | name | ✅ | ✅ |  |
| `C_Container.GetBagSlotFlag(bagIndex, flag)` | isSet | ✅ | ✅ |  |
| `C_Container.GetBankAutosortDisabled()` | isDisabled | ✅ | ✅ |  |
| `C_Container.GetContainerFreeSlots(containerIndex)` | freeSlots | ✅ | ✅ |  |
| `C_Container.GetContainerItemCooldown(containerIndex, slotIndex)` | startTime, duration, enable | ✅ | ✅ |  |
| `C_Container.GetContainerItemDurability(containerIndex, slotIndex)` | durability, maxDurability | ✅ | ✅ |  |
| `C_Container.GetContainerItemEquipmentSetInfo(containerIndex, slotIndex)` | inSet, setList | ✅ | ✅ |  |
| `C_Container.GetContainerItemID(containerIndex, slotIndex)` | containerID | ✅ | ✅ |  |
| `C_Container.GetContainerItemInfo(containerIndex, slotIndex)` | containerInfo | ✅ | ✅ |  |
| `C_Container.GetContainerItemLink(containerIndex, slotIndex)` | itemLink | ✅ | ✅ |  |
| `C_Container.GetContainerItemPurchaseCurrency(containerIndex, slotIndex, itemIndex, isEquipped)` | currencyInfo | ✅ | ✅ |  |
| `C_Container.GetContainerItemPurchaseInfo(containerIndex, slotIndex, isEquipped)` | info | ✅ | ✅ |  |
| `C_Container.GetContainerItemPurchaseItem(containerIndex, slotIndex, itemIndex, isEquipped)` | itemInfo | ✅ | ✅ |  |
| `C_Container.GetContainerItemQuestInfo(containerIndex, slotIndex)` | questInfo | ✅ | ✅ |  |
| `C_Container.GetContainerNumFreeSlots(bagIndex)` | numFreeSlots, bagFamily | ✅ | ✅ |  |
| `C_Container.GetContainerNumSlots(containerIndex)` | numSlots | ✅ | ✅ |  |
| `C_Container.GetInsertItemsLeftToRight()` | isEnabled | ✅ | ✅ |  |
| `C_Container.GetItemCooldown(itemID)` | startTime, duration, enable | ✅ | ✅ |  |
| `C_Container.GetMaxArenaCurrency()` | maxCurrency | ✅ | ✅ |  |
| `C_Container.GetSortBagsRightToLeft()` | isEnabled | ✅ | ✅ |  |
| `C_Container.HasContainerItem(containerIndex, slotIndex)` | hasItem | ✅ | ✅ |  |
| `C_Container.IsBattlePayItem(containerIndex, slotIndex)` | isBattlePayItem | ✅ | ✅ |  |
| `C_Container.IsContainerFiltered(containerIndex)` | isFiltered | ✅ | ✅ |  |
| `C_Container.PickupContainerItem(containerIndex, slotIndex)` |  | ✅ | ✅ |  |
| `C_Container.PlayerHasHearthstone()` | itemID | ✅ | ✅ |  |
| `C_Container.SetBackpackAutosortDisabled(disable)` |  | ✅ | ✅ |  |
| `C_Container.SetBackpackSellJunkDisabled(disable)` |  | ✅ | ✅ |  |
| `C_Container.SetBagPortraitTexture(texture, bagIndex)` |  | ✅ | ✅ |  |
| `C_Container.SetBagSlotFlag(bagIndex, flag, isSet)` |  | ✅ | ✅ |  |
| `C_Container.SetBankAutosortDisabled(disable)` |  | ✅ | ✅ |  |
| `C_Container.SetInsertItemsLeftToRight(enable)` |  | ✅ | ✅ |  |
| `C_Container.SetItemSearch(searchString)` |  | ✅ | ✅ |  |
| `C_Container.SetSortBagsRightToLeft(enable)` |  | ✅ | ✅ |  |
| `C_Container.ShowContainerSellCursor(containerIndex, slotIndex)` |  | ✅ | ✅ |  |
| `C_Container.SocketContainerItem(containerIndex, slotIndex)` | success | ✅ | ✅ |  |
| `C_Container.SortAccountBankBags()` |  | ✅ | ✅ |  |
| `C_Container.SortBags()` |  | ✅ | ✅ |  |
| `C_Container.SortBank(bankType)` |  | ✅ | ✅ |  |
| `C_Container.SortBankBags()` |  | ✅ | ✅ |  |
| `C_Container.SplitContainerItem(containerIndex, slotIndex, amount)` |  | ✅ | ✅ |  |
| `C_Container.UseContainerItem(containerIndex, slotIndex, [unitToken], [bankType], reagentBankOpen)` |  | ✅ | ✅ |  |
| `C_Container.UseHearthstone()` | used | ✅ | ✅ |  |

### Signatures

#### C_Container.CalculateTotalNumberOfFreeBagSlots
```lua
C_Container.CalculateTotalNumberOfFreeBagSlots() -> totalFreeSlots: number
```

#### C_Container.ContainerIDToInventoryID
```lua
C_Container.ContainerIDToInventoryID(containerID: BagIndex) -> inventoryID: luaIndex
```
Flags: secret args only when untainted

#### C_Container.ContainerRefundItemPurchase
```lua
C_Container.ContainerRefundItemPurchase(containerIndex: BagIndex, slotIndex: luaIndex, isEquipped: bool)
```
Flags: secret args only when untainted

#### C_Container.GetBackpackAutosortDisabled
```lua
C_Container.GetBackpackAutosortDisabled() -> isDisabled: bool
```

#### C_Container.GetBackpackSellJunkDisabled
```lua
C_Container.GetBackpackSellJunkDisabled() -> isDisabled: bool
```

#### C_Container.GetBagName
```lua
C_Container.GetBagName(bagIndex: BagIndex) -> name: cstring
```
Flags: secret args only when untainted

#### C_Container.GetBagSlotFlag
```lua
C_Container.GetBagSlotFlag(bagIndex: BagIndex, flag: BagSlotFlags) -> isSet: bool
```
Flags: secret args only when untainted

#### C_Container.GetBankAutosortDisabled
```lua
C_Container.GetBankAutosortDisabled() -> isDisabled: bool
```

#### C_Container.GetContainerFreeSlots
```lua
C_Container.GetContainerFreeSlots(containerIndex: BagIndex) -> freeSlots: luaIndex[]
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemCooldown
```lua
C_Container.GetContainerItemCooldown(containerIndex: BagIndex, slotIndex: luaIndex) -> startTime: number, duration: number, enable: number
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemDurability
```lua
C_Container.GetContainerItemDurability(containerIndex: BagIndex, slotIndex: luaIndex) -> durability: number, maxDurability: number
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemEquipmentSetInfo
```lua
C_Container.GetContainerItemEquipmentSetInfo(containerIndex: BagIndex, slotIndex: luaIndex) -> inSet: bool, setList: string
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemID
```lua
C_Container.GetContainerItemID(containerIndex: BagIndex, slotIndex: luaIndex) -> containerID: number
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemInfo
```lua
C_Container.GetContainerItemInfo(containerIndex: BagIndex, slotIndex: luaIndex) -> containerInfo: ContainerItemInfo
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemLink
```lua
C_Container.GetContainerItemLink(containerIndex: BagIndex, slotIndex: luaIndex) -> itemLink: cstring
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemPurchaseCurrency
```lua
C_Container.GetContainerItemPurchaseCurrency(containerIndex: BagIndex, slotIndex: luaIndex, itemIndex: luaIndex, isEquipped: bool) -> currencyInfo: ItemPurchaseCurrency
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemPurchaseInfo
```lua
C_Container.GetContainerItemPurchaseInfo(containerIndex: BagIndex, slotIndex: luaIndex, isEquipped: bool) -> info: ItemPurchaseInfo
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemPurchaseItem
```lua
C_Container.GetContainerItemPurchaseItem(containerIndex: BagIndex, slotIndex: luaIndex, itemIndex: luaIndex, isEquipped: bool) -> itemInfo: ItemPurchaseItem
```
Flags: secret args only when untainted

#### C_Container.GetContainerItemQuestInfo
```lua
C_Container.GetContainerItemQuestInfo(containerIndex: BagIndex, slotIndex: luaIndex) -> questInfo: ItemQuestInfo
```
Flags: secret args only when untainted

#### C_Container.GetContainerNumFreeSlots
```lua
C_Container.GetContainerNumFreeSlots(bagIndex: BagIndex) -> numFreeSlots: number, bagFamily: number?
```
Flags: secret args only when untainted

#### C_Container.GetContainerNumSlots
```lua
C_Container.GetContainerNumSlots(containerIndex: BagIndex) -> numSlots: number
```
Flags: secret args only when untainted

#### C_Container.GetInsertItemsLeftToRight
```lua
C_Container.GetInsertItemsLeftToRight() -> isEnabled: bool
```

#### C_Container.GetItemCooldown
```lua
C_Container.GetItemCooldown(itemID: number) -> startTime: number, duration: number, enable: number
```
Flags: secret args only when untainted

#### C_Container.GetMaxArenaCurrency
```lua
C_Container.GetMaxArenaCurrency() -> maxCurrency: number
```

#### C_Container.GetSortBagsRightToLeft
```lua
C_Container.GetSortBagsRightToLeft() -> isEnabled: bool
```

#### C_Container.HasContainerItem
```lua
C_Container.HasContainerItem(containerIndex: BagIndex, slotIndex: luaIndex) -> hasItem: bool
```
Flags: secret args only when untainted

#### C_Container.IsBattlePayItem
```lua
C_Container.IsBattlePayItem(containerIndex: BagIndex, slotIndex: luaIndex) -> isBattlePayItem: bool
```
Flags: secret args only when untainted

#### C_Container.IsContainerFiltered
```lua
C_Container.IsContainerFiltered(containerIndex: BagIndex) -> isFiltered: bool
```
Flags: secret args only when untainted

#### C_Container.PickupContainerItem
```lua
C_Container.PickupContainerItem(containerIndex: BagIndex, slotIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Container.PlayerHasHearthstone
```lua
C_Container.PlayerHasHearthstone() -> itemID: number?
```

#### C_Container.SetBackpackAutosortDisabled
```lua
C_Container.SetBackpackAutosortDisabled(disable: bool)
```
Flags: secret args only when untainted

#### C_Container.SetBackpackSellJunkDisabled
```lua
C_Container.SetBackpackSellJunkDisabled(disable: bool)
```
Flags: secret args only when untainted

#### C_Container.SetBagPortraitTexture
```lua
C_Container.SetBagPortraitTexture(texture: SimpleTexture, bagIndex: BagIndex)
```
Flags: secret args only when untainted

#### C_Container.SetBagSlotFlag
```lua
C_Container.SetBagSlotFlag(bagIndex: BagIndex, flag: BagSlotFlags, isSet: bool)
```
Flags: secret args only when untainted

#### C_Container.SetBankAutosortDisabled
```lua
C_Container.SetBankAutosortDisabled(disable: bool)
```
Flags: secret args only when untainted

#### C_Container.SetInsertItemsLeftToRight
```lua
C_Container.SetInsertItemsLeftToRight(enable: bool)
```
Flags: secret args only when untainted

#### C_Container.SetItemSearch
```lua
C_Container.SetItemSearch(searchString: cstring)
```
Flags: secret args only when untainted

#### C_Container.SetSortBagsRightToLeft
```lua
C_Container.SetSortBagsRightToLeft(enable: bool)
```
Flags: secret args only when untainted

#### C_Container.ShowContainerSellCursor
```lua
C_Container.ShowContainerSellCursor(containerIndex: BagIndex, slotIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Container.SocketContainerItem
```lua
C_Container.SocketContainerItem(containerIndex: BagIndex, slotIndex: luaIndex) -> success: bool
```
Flags: secret args only when untainted

#### C_Container.SortAccountBankBags
```lua
C_Container.SortAccountBankBags()
```

#### C_Container.SortBags
```lua
C_Container.SortBags()
```

#### C_Container.SortBank
```lua
C_Container.SortBank(bankType: BankType)
```
Flags: secret args only when untainted

#### C_Container.SortBankBags
```lua
C_Container.SortBankBags()
```

#### C_Container.SplitContainerItem
```lua
C_Container.SplitContainerItem(containerIndex: BagIndex, slotIndex: luaIndex, amount: number)
```
Flags: secret args only when untainted

#### C_Container.UseContainerItem
```lua
C_Container.UseContainerItem(containerIndex: BagIndex, slotIndex: luaIndex, unitToken: UnitToken?, bankType: BankType?, reagentBankOpen: bool)
```
Flags: secret args only when untainted

#### C_Container.UseHearthstone
```lua
C_Container.UseHearthstone() -> used: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BAG_CLOSED` | bagID | ✅ | ✅ |  |
| `BAG_CONTAINER_UPDATE` |  | ✅ | ✅ |  |
| `BAG_NEW_ITEMS_UPDATED` |  | ✅ | ✅ |  |
| `BAG_OPEN` | bagID | ✅ | ✅ |  |
| `BAG_OVERFLOW_WITH_FULL_INVENTORY` |  | ✅ | ✅ |  |
| `BAG_SLOT_FLAGS_UPDATED` | slot | ✅ | ✅ |  |
| `BAG_UPDATE` | bagID | ✅ | ✅ |  |
| `BAG_UPDATE_COOLDOWN` |  | ✅ | ✅ | unique |
| `BAG_UPDATE_DELAYED` |  | ✅ | ✅ | unique |
| `EQUIP_BIND_REFUNDABLE_CONFIRM` | slot, itemLocation | ✅ | ✅ |  |
| `EQUIP_BIND_TRADEABLE_CONFIRM` | slot, itemLocation | ✅ | ✅ |  |
| `EXPAND_BAG_BAR_CHANGED` | expandBagBar | ✅ | ✅ |  |
| `INVENTORY_SEARCH_UPDATE` |  | ✅ | ✅ |  |
| `ITEM_LOCKED` | bagOrSlotIndex, slotIndex | ✅ | ✅ |  |
| `ITEM_LOCK_CHANGED` | bagOrSlotIndex, slotIndex | ✅ | ✅ |  |
| `ITEM_UNLOCKED` | bagOrSlotIndex, slotIndex | ✅ | ✅ |  |
| `USE_COMBINED_BAGS_CHANGED` | useCombinedBags | ✅ | ✅ |  |

## Tables (enums and structures)

### ContainerItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `iconFileID` | fileID |  |
| `stackCount` | number |  |
| `isLocked` | bool |  |
| `quality` | ItemQuality? |  |
| `isReadable` | bool |  |
| `hasLoot` | bool |  |
| `hyperlink` | string |  |
| `isFiltered` | bool |  |
| `hasNoValue` | bool |  |
| `itemID` | number |  |
| `isBound` | bool |  |
| `itemName` | string |  |

### ItemPurchaseCurrency (Structure)
| Field | Type | Notes |
|---|---|---|
| `iconFileID` | number? |  |
| `currencyCount` | number |  |
| `name` | cstring |  |

### ItemPurchaseInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `money` | WOWMONEY |  |
| `itemCount` | number |  |
| `refundSeconds` | time_t |  |
| `currencyCount` | number |  |
| `hasEnchants` | bool |  |

### ItemPurchaseItem (Structure)
| Field | Type | Notes |
|---|---|---|
| `iconFileID` | number? |  |
| `itemCount` | number |  |
| `hyperlink` | string |  |

### ItemQuestInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `isQuestItem` | bool |  |
| `questID` | number? |  |
| `isActive` | bool |  |

