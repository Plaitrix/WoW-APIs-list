# Legacy globals

Some older functions still work in the modern client but are **not** in Blizzard's generated API docs, so `/api` won't show them and they aren't in [FUNCTIONS.md](FUNCTIONS.md). The signatures below come from community documentation ([warcraft.wiki.gg](https://warcraft.wiki.gg/wiki/World_of_Warcraft_API)) and common addon use.

Each entry is marked ✅ when it has been confirmed to exist in Forever, otherwise ❔ unverified. Check one in game with `/run print(FunctionName ~= nil)`: it prints `true` if the function exists. (`/dump` can print nothing in Forever, so use `/run print`.) If you confirm one, please open a PR (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## Loot window

## GetNumLootItems
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetNumLootItems() -> numLootItems: number
```
Number of slots in the open loot window. Call after `LOOT_READY` / `LOOT_OPENED`.

## GetLootSlotInfo
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetLootSlotInfo(slot) -> lootIcon, lootName, lootQuantity, currencyID, lootQuality, locked, isQuestItem, questID, isActive, isCoin
```
For money slots, `lootName` holds the coin text and `lootQuantity` is 0.

## GetLootSlotLink
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetLootSlotLink(slot) -> itemLink: string?
```
`nil` for money and some currency slots.

## GetLootSlotType
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetLootSlotType(slot) -> slotType: number
```
Community docs give `Enum.LootSlotType`: 0 None, 1 Item, 2 Money, 3 Currency. The enum isn't in the generated docs either, so check with `/run for k, v in pairs(Enum.LootSlotType) do print(k, v) end`.

## GetLootSourceInfo
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetLootSourceInfo(slot) -> guid1, quantity1, guid2, quantity2, ...
```
GUID of each corpse, node or container that contributed to the slot. Useful for telling mob loot, gathering nodes and skinning apart.

## IsFishingLoot
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
IsFishingLoot() -> isFishing: bool
```

## LootSlot
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
LootSlot(slot)
```
Loots one slot. Protected-ish: may ask for bind confirmation.

## CloseLoot
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
CloseLoot([errorCode])
```

## Repairs

## GetRepairAllCost
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetRepairAllCost() -> repairAllCost: number, canRepair: bool
```
Copper. Only meaningful while a repair-capable merchant is open.

## Mail

## GetInboxNumItems
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetInboxNumItems() -> numItems: number, totalItems: number
```

## GetInboxHeaderInfo
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetInboxHeaderInfo(index) -> packageIcon, stationeryIcon, sender, subject, money, CODAmount, daysLeft, itemCount, wasRead, wasReturned, textCreated, canReply, isGM
```

## GetInboxInvoiceInfo
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetInboxInvoiceInfo(index) -> invoiceType, itemName, playerName, bid, buyout, deposit, consignment, moneyDelay, etaHour, etaMin, count, commerceAuction
```
`invoiceType` is `"seller"`, `"seller_temp_invoice"`, `"buyer"` or nil. This is how you learn what sold on the auction house and for how much.

## TakeInboxMoney
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
TakeInboxMoney(index)
```

## AutoLootMailItem
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
AutoLootMailItem(index)
```
Takes all money and items from one mail, like the "Open All" button does per mail.

## TakeInboxItem
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
TakeInboxItem(index, attachmentIndex)
```

## Trade window

## GetTradePlayerItemInfo
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetTradePlayerItemInfo(tradeSlot) -> name, texture, numItems, quality, isUsable, enchantment
```
`GetTradeTargetItemInfo` is the same for the other player.

## GetPlayerTradeMoney
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetPlayerTradeMoney() -> copper: number
```

## GetTargetTradeMoney
✅ **Exists in Forever** (checked 2026-12-10). Signature still from community docs.
```lua
GetTargetTradeMoney() -> copper: number
```

## Statistics

## GetStatisticsCategoryList
✅ **Exists in Forever** (checked 2026-12-10, used by a working addon). Signature still from community docs.
```lua
GetStatisticsCategoryList() -> categoryIDs: table
```
Category IDs of the Statistics tab in the achievement window. Get each category's entries with `GetCategoryNumAchievements(categoryID)` and `GetAchievementInfo(categoryID, index)`.

## GetStatistic
✅ **Exists in Forever** (checked 2026-12-10, used by a working addon). Signature still from community docs.
```lua
GetStatistic(statisticID) -> value: string
```
The value as display text (for example `"1,234"` or `"--"`), not a number. Strip separators before doing math with it.

