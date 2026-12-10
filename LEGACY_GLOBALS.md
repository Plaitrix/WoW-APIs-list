# Legacy globals

Some older functions still work in the modern client but are **not** in Blizzard's generated API docs, so `/api` won't show them and they aren't in [FUNCTIONS.md](FUNCTIONS.md). The signatures below come from community documentation ([warcraft.wiki.gg](https://warcraft.wiki.gg/wiki/World_of_Warcraft_API)) and common addon use.

**Status: ❔ unverified in Forever and Retail 12.x.** Check one in game with `/dump FunctionName(...)`, or `/dump type(FunctionName)` to see if it exists. If you confirm one, please open a PR (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## Loot window

## GetNumLootItems
```lua
GetNumLootItems() -> numLootItems: number
```
Number of slots in the open loot window. Call after `LOOT_READY` / `LOOT_OPENED`.

## GetLootSlotInfo
```lua
GetLootSlotInfo(slot) -> lootIcon, lootName, lootQuantity, currencyID, lootQuality, locked, isQuestItem, questID, isActive, isCoin
```
For money slots, `lootName` holds the coin text and `lootQuantity` is 0.

## GetLootSlotLink
```lua
GetLootSlotLink(slot) -> itemLink: string?
```
`nil` for money and some currency slots.

## GetLootSlotType
```lua
GetLootSlotType(slot) -> slotType: number
```
Community docs give `Enum.LootSlotType`: 0 None, 1 Item, 2 Money, 3 Currency. The enum isn't in the generated docs either, so check with `/dump Enum.LootSlotType`.

## GetLootSourceInfo
```lua
GetLootSourceInfo(slot) -> guid1, quantity1, guid2, quantity2, ...
```
GUID of each corpse, node or container that contributed to the slot. Useful for telling mob loot, gathering nodes and skinning apart.

## IsFishingLoot
```lua
IsFishingLoot() -> isFishing: bool
```

## LootSlot
```lua
LootSlot(slot)
```
Loots one slot. Protected-ish: may ask for bind confirmation.

## CloseLoot
```lua
CloseLoot([errorCode])
```

## Repairs

## GetRepairAllCost
```lua
GetRepairAllCost() -> repairAllCost: number, canRepair: bool
```
Copper. Only meaningful while a repair-capable merchant is open.

## Mail

## GetInboxNumItems
```lua
GetInboxNumItems() -> numItems: number, totalItems: number
```

## GetInboxHeaderInfo
```lua
GetInboxHeaderInfo(index) -> packageIcon, stationeryIcon, sender, subject, money, CODAmount, daysLeft, itemCount, wasRead, wasReturned, textCreated, canReply, isGM
```

## GetInboxInvoiceInfo
```lua
GetInboxInvoiceInfo(index) -> invoiceType, itemName, playerName, bid, buyout, deposit, consignment, moneyDelay, etaHour, etaMin, count, commerceAuction
```
`invoiceType` is `"seller"`, `"seller_temp_invoice"`, `"buyer"` or nil. This is how you learn what sold on the auction house and for how much.

## TakeInboxMoney
```lua
TakeInboxMoney(index)
```

## TakeInboxItem
```lua
TakeInboxItem(index, attachmentIndex)
```

## Trade window

## GetTradePlayerItemInfo
```lua
GetTradePlayerItemInfo(tradeSlot) -> name, texture, numItems, quality, isUsable, enchantment
```
`GetTradeTargetItemInfo` is the same for the other player.

## GetPlayerTradeMoney
```lua
GetPlayerTradeMoney() -> copper: number
```

## GetTargetTradeMoney
```lua
GetTargetTradeMoney() -> copper: number
```
