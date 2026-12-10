# Tracker essentials

The APIs a loot, gold and farming tracker actually needs, grouped by feature. A good starting point for any tracker addon.

📜 = not in Blizzard's generated docs (an older global). Its signature is in [LEGACY_GLOBALS.md](LEGACY_GLOBALS.md).

## Loot window

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `LOOT_READY` | event | [Loot](systems/Loot.md) | ✅ | ✅ |
| `LOOT_OPENED` | event | [Loot](systems/Loot.md) | ✅ | ✅ |
| `LOOT_SLOT_CLEARED` | event | [Loot](systems/Loot.md) | ✅ | ✅ |
| `LOOT_CLOSED` | event | [Loot](systems/Loot.md) | ✅ | ✅ |
| `GetNumLootItems` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getnumlootitems) | ❔ | ✅ |
| `GetLootSlotInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getlootslotinfo) | ❔ | ✅ |
| `GetLootSlotLink` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getlootslotlink) | ❔ | ✅ |
| `GetLootSlotType` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getlootslottype) | ❔ | ✅ |
| `GetLootSourceInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getlootsourceinfo) | ❔ | ✅ |
| `IsFishingLoot` | function | 📜 [legacy global](LEGACY_GLOBALS.md#isfishingloot) | ❔ | ✅ |
| `LootSlot` | function | 📜 [legacy global](LEGACY_GLOBALS.md#lootslot) | ❔ | ✅ |
| `CloseLoot` | function | 📜 [legacy global](LEGACY_GLOBALS.md#closeloot) | ❔ | ✅ |
| `C_Loot.IsLegacyLootModeEnabled` | function | [Loot](systems/Loot.md) | ✅ | ✅ |
| `CHAT_MSG_LOOT` | event | [ChatInfo](systems/ChatInfo.md) | ✅ | ✅ |
| `ENCOUNTER_LOOT_RECEIVED` | event | [Loot](systems/Loot.md) | ✅ | ✅ |

## Gold and money

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `GetMoney` | function | [PlayerScript](systems/PlayerScript.md) | ✅ | ✅ |
| `PLAYER_MONEY` | event | [CurrencySystem](systems/CurrencySystem.md) | ✅ | ✅ |
| `CHAT_MSG_MONEY` | event | [ChatInfo](systems/ChatInfo.md) | ✅ | ✅ |
| `GetRepairAllCost` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getrepairallcost) | ❔ | ✅ |

## Items and prices

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `C_Item.GetItemInfo` | function | [Item](systems/Item.md) | ✅ | ✅ |
| `C_Item.GetItemInfoInstant` | function | [Item](systems/Item.md) | ✅ | ✅ |
| `C_Item.GetItemNameByID` | function | [Item](systems/Item.md) | ✅ | ✅ |
| `C_Item.GetItemQualityByID` | function | [Item](systems/Item.md) | ✅ | ✅ |
| `C_Item.RequestLoadItemDataByID` | function | [Item](systems/Item.md) | ✅ | ✅ |
| `ITEM_DATA_LOAD_RESULT` | event | [Item](systems/Item.md) | ✅ | ✅ |
| `C_TooltipInfo.GetHyperlink` | function | [TooltipInfo](systems/TooltipInfo.md) | ✅ | ✅ |
| `C_TooltipInfo.GetBagItem` | function | [TooltipInfo](systems/TooltipInfo.md) | ✅ | ✅ |

## Bags

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `C_Container.GetContainerNumSlots` | function | [Container](systems/Container.md) | ✅ | ✅ |
| `C_Container.GetContainerItemInfo` | function | [Container](systems/Container.md) | ✅ | ✅ |
| `C_Container.GetContainerItemLink` | function | [Container](systems/Container.md) | ✅ | ✅ |
| `BAG_UPDATE` | event | [Container](systems/Container.md) | ✅ | ✅ |
| `BAG_UPDATE_DELAYED` | event | [Container](systems/Container.md) | ✅ | ✅ |

## Mail and auction house

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `MAIL_SHOW` | event | [MailInfo](systems/MailInfo.md) | ✅ | ✅ |
| `MAIL_CLOSED` | event | [MailInfo](systems/MailInfo.md) | ✅ | ✅ |
| `MAIL_INBOX_UPDATE` | event | [MailInfo](systems/MailInfo.md) | ✅ | ✅ |
| `GetInboxNumItems` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getinboxnumitems) | ❔ | ✅ |
| `GetInboxHeaderInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getinboxheaderinfo) | ❔ | ✅ |
| `GetInboxInvoiceInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getinboxinvoiceinfo) | ❔ | ✅ |
| `TakeInboxMoney` | function | 📜 [legacy global](LEGACY_GLOBALS.md#takeinboxmoney) | ❔ | ✅ |
| `AutoLootMailItem` | function | 📜 [legacy global](LEGACY_GLOBALS.md#autolootmailitem) | ❔ | ✅ |
| `TakeInboxItem` | function | 📜 [legacy global](LEGACY_GLOBALS.md#takeinboxitem) | ❔ | ✅ |
| `C_Mail.HasInboxMoney` | function | [MailInfo](systems/MailInfo.md) | ✅ | ✅ |
| `AUCTION_HOUSE_SHOW` | event | [AuctionHouse](systems/AuctionHouse.md) | ✅ | ✅ |
| `AUCTION_HOUSE_CLOSED` | event | [AuctionHouse](systems/AuctionHouse.md) | ✅ | ✅ |
| `C_AuctionHouse.GetOwnedAuctions` | function | [AuctionHouse](systems/AuctionHouse.md) | ✅ | ✅ |
| `OWNED_AUCTIONS_UPDATED` | event | [AuctionHouse](systems/AuctionHouse.md) | ✅ | ✅ |
| `AUCTION_HOUSE_AUCTION_CREATED` | event | [AuctionHouse](systems/AuctionHouse.md) | ✅ | ✅ |

## Vendors, trainers, flights, trade

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `MERCHANT_SHOW` | event | [MerchantFrame](systems/MerchantFrame.md) | ✅ | ✅ |
| `MERCHANT_CLOSED` | event | [MerchantFrame](systems/MerchantFrame.md) | ✅ | ✅ |
| `C_MerchantFrame.GetItemInfo` | function | [MerchantFrame](systems/MerchantFrame.md) | ✅ | ✅ |
| `C_MerchantFrame.GetNumJunkItems` | function | [MerchantFrame](systems/MerchantFrame.md) | ✅ | ✅ |
| `TRAINER_SHOW` | event | [Trainer](systems/Trainer.md) | ✅ | ✅ |
| `TRAINER_CLOSED` | event | [Trainer](systems/Trainer.md) | ✅ | ✅ |
| `TAXIMAP_OPENED` | event | [TaxiMap](systems/TaxiMap.md) | ✅ | ✅ |
| `TAXIMAP_CLOSED` | event | [TaxiMap](systems/TaxiMap.md) | ✅ | ✅ |
| `TRADE_SHOW` | event | [TradeInfo](systems/TradeInfo.md) | ✅ | ✅ |
| `TRADE_CLOSED` | event | [TradeInfo](systems/TradeInfo.md) | ✅ | ✅ |
| `GetTradePlayerItemInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#gettradeplayeriteminfo) | ❔ | ✅ |
| `GetPlayerTradeMoney` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getplayertrademoney) | ❔ | ✅ |
| `GetTargetTradeMoney` | function | 📜 [legacy global](LEGACY_GLOBALS.md#gettargettrademoney) | ❔ | ✅ |

## XP and quests

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `UnitXP` | function | [Unit](systems/Unit.md) | ✅ | ✅ |
| `UnitXPMax` | function | [Unit](systems/Unit.md) | ✅ | ✅ |
| `UnitLevel` | function | [Unit](systems/Unit.md) | ✅ | ✅ |
| `PLAYER_XP_UPDATE` | event | [Unit](systems/Unit.md) | ✅ | ✅ |
| `QUEST_COMPLETE` | event | [QuestLog](systems/QuestLog.md) | ✅ | ✅ |
| `QUEST_FINISHED` | event | [QuestOffer](systems/QuestOffer.md) | ✅ | ✅ |
| `QUEST_TURNED_IN` | event | [QuestLog](systems/QuestLog.md) | ✅ | ✅ |

## Zones, map and positions

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `GetRealZoneText` | function | [ZoneScript](systems/ZoneScript.md) | ✅ | ✅ |
| `GetZoneText` | function | [ZoneScript](systems/ZoneScript.md) | ✅ | ✅ |
| `GetSubZoneText` | function | [ZoneScript](systems/ZoneScript.md) | ✅ | ✅ |
| `ZONE_CHANGED_NEW_AREA` | event | [MapUI](systems/MapUI.md) | ✅ | ✅ |
| `C_Map.GetBestMapForUnit` | function | [MapUI](systems/MapUI.md) | ✅ | ✅ |
| `C_Map.GetPlayerMapPosition` | function | [MapUI](systems/MapUI.md) | ✅ | ✅ |
| `C_Map.GetMapInfo` | function | [MapUI](systems/MapUI.md) | ✅ | ✅ |
| `GetInstanceInfo` | function | [Instance](systems/Instance.md) | ✅ | ⚠️ differs |
| `C_VignetteInfo.GetVignettes` | function | [Vignette](systems/Vignette.md) | ✅ | ✅ |
| `C_VignetteInfo.GetVignetteInfo` | function | [Vignette](systems/Vignette.md) | ✅ | ✅ |
| `C_VignetteInfo.GetVignettePosition` | function | [Vignette](systems/Vignette.md) | ✅ | ✅ |
| `VIGNETTE_MINIMAP_UPDATED` | event | [Vignette](systems/Vignette.md) | ✅ | ✅ |
| `VIGNETTES_UPDATED` | event | [Vignette](systems/Vignette.md) | ✅ | ✅ |

## Gathering and skinning

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `UNIT_SPELLCAST_SENT` | event | [Unit](systems/Unit.md) | ✅ | ✅ |
| `UNIT_SPELLCAST_SUCCEEDED` | event | [Unit](systems/Unit.md) | ✅ | ✅ |
| `UNIT_SPELLCAST_FAILED` | event | [Unit](systems/Unit.md) | ✅ | ✅ |
| `UNIT_SPELLCAST_INTERRUPTED` | event | [Unit](systems/Unit.md) | ✅ | ✅ |
| `C_Spell.GetSpellName` | function | [Spell](systems/Spell.md) | ✅ | ✅ |
| `C_Spell.GetSpellInfo` | function | [Spell](systems/Spell.md) | ✅ | ✅ |
| `C_SkillInfo.GetSkillLineInfoByID` | function | [SkillInfo](systems/SkillInfo.md) | ✅ | ✅ |
| `UnitCreatureType` | function | [Unit](systems/Unit.md) | ✅ | ✅ |
| `UnitGUID` | function | [Unit](systems/Unit.md) | ✅ | ✅ |
| `UPDATE_MOUSEOVER_UNIT` | event | [Unit](systems/Unit.md) | ✅ | ✅ |
| `PLAYER_TARGET_CHANGED` | event | [Unit](systems/Unit.md) | ✅ | ✅ |
| `C_WorldLootObject.GetWorldLootObjectInfo` | function | [WorldLootObject](systems/WorldLootObject.md) | ✅ | ✅ |

## Crafting

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `C_TradeSkillUI.GetRecipeSchematic` | function | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ | ✅ |
| `C_TradeSkillUI.GetRecipeInfo` | function | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ | ✅ |
| `C_TradeSkillUI.GetProfessionInfoBySkillLineID` | function | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ | ✅ |
| `TRADE_SKILL_SHOW` | event | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ | ✅ |
| `TRADE_SKILL_CLOSE` | event | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ | ✅ |
| `TRADE_SKILL_ITEM_CRAFTED_RESULT` | event | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ | ✅ |

## Dungeons, raids and PvP

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `ENCOUNTER_START` | event | [EncounterInfo](systems/EncounterInfo.md) | ✅ | ✅ |
| `ENCOUNTER_END` | event | [EncounterInfo](systems/EncounterInfo.md) | ✅ | ✅ |
| `CHALLENGE_MODE_START` | event | [ChallengeModeInfo](systems/ChallengeModeInfo.md) | ✅ | ✅ |
| `CHALLENGE_MODE_COMPLETED` | event | [ChallengeModeInfo](systems/ChallengeModeInfo.md) | ✅ | ✅ |
| `C_ChallengeMode.GetActiveKeystoneInfo` | function | [ChallengeModeInfo](systems/ChallengeModeInfo.md) | ✅ | ✅ |
| `C_PvP.IsPVPMap` | function | [PvpInfo](systems/PvpInfo.md) | ✅ | ✅ |
| `C_PvP.GetActiveMatchState` | function | [PvpInfo](systems/PvpInfo.md) | ✅ | ✅ |
| `PVP_MATCH_COMPLETE` | event | [PvpInfo](systems/PvpInfo.md) | ✅ | ✅ |
| `GetStatisticsCategoryList` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getstatisticscategorylist) | ❔ | ✅ |
| `GetStatistic` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getstatistic) | ❔ | ✅ |

## Secret values (Midnight rules)

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `issecretvalue` | function | [FrameScript](systems/FrameScript.md) | ✅ | ✅ |
| `canaccessvalue` | function | [FrameScript](systems/FrameScript.md) | ✅ | ✅ |
| `scrubsecretvalues` | function | [FrameScript](systems/FrameScript.md) | ✅ | ✅ |
| `C_Secrets.HasSecretRestrictions` | function | [SecretUtil](systems/SecretUtil.md) | ✅ | ✅ |
| `C_Secrets.ShouldUnitIdentityBeSecret` | function | [SecretUtil](systems/SecretUtil.md) | ✅ | ✅ |
| `C_RestrictedActions.GetAddOnRestrictionState` | function | [RestrictedActions](systems/RestrictedActions.md) | ✅ | ✅ |
| `C_RestrictedActions.IsAddOnRestrictionActive` | function | [RestrictedActions](systems/RestrictedActions.md) | ✅ | ✅ |
| `ADDON_RESTRICTION_STATE_CHANGED` | event | [RestrictedActions](systems/RestrictedActions.md) | ✅ | ✅ |

## Timers and core

| API | Kind | System | Retail | Forever |
|---|---|---|---|---|
| `GetTime` | function | [SystemTime](systems/SystemTime.md) | ✅ | ✅ |
| `C_Timer.After` | function | [UITimer](systems/UITimer.md) | ✅ | ✅ |
| `C_Timer.NewTicker` | function | [UITimer](systems/UITimer.md) | ✅ | ✅ |
| `C_Timer.NewTimer` | function | [UITimer](systems/UITimer.md) | ✅ | ✅ |
| `GetBuildInfo` | function | [Build](systems/Build.md) | ✅ | ✅ |
| `GetRealmName` | function | [ConnectionScript](systems/ConnectionScript.md) | ✅ | ✅ |
| `UnitName` | function | [Unit](systems/Unit.md) | ✅ | ✅ |
| `ADDON_LOADED` | event | [AddOns](systems/AddOns.md) | ✅ | ✅ |
| `PLAYER_LOGIN` | event | [SystemInfo](systems/SystemInfo.md) | ✅ | ✅ |
| `PLAYER_ENTERING_WORLD` | event | [SystemInfo](systems/SystemInfo.md) | ✅ | ✅ |
| `PLAYER_LOGOUT` | event | [SystemInfo](systems/SystemInfo.md) | ✅ | ✅ |

