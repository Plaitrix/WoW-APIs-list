# Tracker essentials

The APIs a loot, gold and farming tracker actually needs, grouped by feature. A good starting point for any tracker addon.
Links go to the full system page (Retail 12.1.7 (build 71401)).

📜 = not in Blizzard's generated docs (an older global). Its signature is in [LEGACY_GLOBALS.md](LEGACY_GLOBALS.md).

## Loot window

| API | Kind | System | Forever |
|---|---|---|---|
| `LOOT_READY` | event | [Loot](systems/Loot.md) | ❔ unverified |
| `LOOT_OPENED` | event | [Loot](systems/Loot.md) | ❔ unverified |
| `LOOT_SLOT_CLEARED` | event | [Loot](systems/Loot.md) | ❔ unverified |
| `LOOT_CLOSED` | event | [Loot](systems/Loot.md) | ❔ unverified |
| `GetNumLootItems` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getnumlootitems) | ❔ unverified |
| `GetLootSlotInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getlootslotinfo) | ❔ unverified |
| `GetLootSlotLink` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getlootslotlink) | ❔ unverified |
| `GetLootSlotType` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getlootslottype) | ❔ unverified |
| `GetLootSourceInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getlootsourceinfo) | ❔ unverified |
| `IsFishingLoot` | function | 📜 [legacy global](LEGACY_GLOBALS.md#isfishingloot) | ❔ unverified |
| `LootSlot` | function | 📜 [legacy global](LEGACY_GLOBALS.md#lootslot) | ❔ unverified |
| `CloseLoot` | function | 📜 [legacy global](LEGACY_GLOBALS.md#closeloot) | ❔ unverified |
| `C_Loot.IsLegacyLootModeEnabled` | function | [Loot](systems/Loot.md) | ❔ unverified |
| `CHAT_MSG_LOOT` | event | [ChatInfo](systems/ChatInfo.md) | ❔ unverified |
| `ENCOUNTER_LOOT_RECEIVED` | event | [Loot](systems/Loot.md) | ❔ unverified |

## Gold and money

| API | Kind | System | Forever |
|---|---|---|---|
| `GetMoney` | function | [PlayerScript](systems/PlayerScript.md) | ❔ unverified |
| `PLAYER_MONEY` | event | [CurrencySystem](systems/CurrencySystem.md) | ❔ unverified |
| `CHAT_MSG_MONEY` | event | [ChatInfo](systems/ChatInfo.md) | ❔ unverified |
| `GetRepairAllCost` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getrepairallcost) | ❔ unverified |

## Items and prices

| API | Kind | System | Forever |
|---|---|---|---|
| `C_Item.GetItemInfo` | function | [Item](systems/Item.md) | ❔ unverified |
| `C_Item.GetItemInfoInstant` | function | [Item](systems/Item.md) | ❔ unverified |
| `C_Item.GetItemNameByID` | function | [Item](systems/Item.md) | ❔ unverified |
| `C_Item.GetItemQualityByID` | function | [Item](systems/Item.md) | ❔ unverified |
| `C_Item.RequestLoadItemDataByID` | function | [Item](systems/Item.md) | ❔ unverified |
| `ITEM_DATA_LOAD_RESULT` | event | [Item](systems/Item.md) | ❔ unverified |
| `C_TooltipInfo.GetHyperlink` | function | [TooltipInfo](systems/TooltipInfo.md) | ✅ yes |
| `C_TooltipInfo.GetBagItem` | function | [TooltipInfo](systems/TooltipInfo.md) | ✅ yes |

## Bags

| API | Kind | System | Forever |
|---|---|---|---|
| `C_Container.GetContainerNumSlots` | function | [Container](systems/Container.md) | ❔ unverified |
| `C_Container.GetContainerItemInfo` | function | [Container](systems/Container.md) | ❔ unverified |
| `C_Container.GetContainerItemLink` | function | [Container](systems/Container.md) | ❔ unverified |
| `BAG_UPDATE` | event | [Container](systems/Container.md) | ❔ unverified |
| `BAG_UPDATE_DELAYED` | event | [Container](systems/Container.md) | ❔ unverified |

## Mail and auction house

| API | Kind | System | Forever |
|---|---|---|---|
| `MAIL_SHOW` | event | [MailInfo](systems/MailInfo.md) | ❔ unverified |
| `MAIL_CLOSED` | event | [MailInfo](systems/MailInfo.md) | ❔ unverified |
| `MAIL_INBOX_UPDATE` | event | [MailInfo](systems/MailInfo.md) | ❔ unverified |
| `GetInboxNumItems` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getinboxnumitems) | ❔ unverified |
| `GetInboxHeaderInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getinboxheaderinfo) | ❔ unverified |
| `GetInboxInvoiceInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getinboxinvoiceinfo) | ❔ unverified |
| `TakeInboxMoney` | function | 📜 [legacy global](LEGACY_GLOBALS.md#takeinboxmoney) | ❔ unverified |
| `TakeInboxItem` | function | 📜 [legacy global](LEGACY_GLOBALS.md#takeinboxitem) | ❔ unverified |
| `C_Mail.HasInboxMoney` | function | [MailInfo](systems/MailInfo.md) | ❔ unverified |
| `AUCTION_HOUSE_SHOW` | event | [AuctionHouse](systems/AuctionHouse.md) | ❔ unverified |
| `AUCTION_HOUSE_CLOSED` | event | [AuctionHouse](systems/AuctionHouse.md) | ❔ unverified |
| `C_AuctionHouse.GetOwnedAuctions` | function | [AuctionHouse](systems/AuctionHouse.md) | ❔ unverified |
| `OWNED_AUCTIONS_UPDATED` | event | [AuctionHouse](systems/AuctionHouse.md) | ❔ unverified |
| `AUCTION_HOUSE_AUCTION_CREATED` | event | [AuctionHouse](systems/AuctionHouse.md) | ❔ unverified |

## Vendors, trainers, flights, trade

| API | Kind | System | Forever |
|---|---|---|---|
| `MERCHANT_SHOW` | event | [MerchantFrame](systems/MerchantFrame.md) | ❔ unverified |
| `MERCHANT_CLOSED` | event | [MerchantFrame](systems/MerchantFrame.md) | ❔ unverified |
| `C_MerchantFrame.GetItemInfo` | function | [MerchantFrame](systems/MerchantFrame.md) | ❔ unverified |
| `C_MerchantFrame.GetNumJunkItems` | function | [MerchantFrame](systems/MerchantFrame.md) | ❔ unverified |
| `TRAINER_SHOW` | event | [Trainer](systems/Trainer.md) | ✅ yes |
| `TRAINER_CLOSED` | event | [Trainer](systems/Trainer.md) | ✅ yes |
| `TAXIMAP_OPENED` | event | [TaxiMap](systems/TaxiMap.md) | ✅ yes |
| `TAXIMAP_CLOSED` | event | [TaxiMap](systems/TaxiMap.md) | ✅ yes |
| `TRADE_SHOW` | event | [TradeInfo](systems/TradeInfo.md) | ✅ yes |
| `TRADE_CLOSED` | event | [TradeInfo](systems/TradeInfo.md) | ✅ yes |
| `GetTradePlayerItemInfo` | function | 📜 [legacy global](LEGACY_GLOBALS.md#gettradeplayeriteminfo) | ❔ unverified |
| `GetPlayerTradeMoney` | function | 📜 [legacy global](LEGACY_GLOBALS.md#getplayertrademoney) | ❔ unverified |
| `GetTargetTradeMoney` | function | 📜 [legacy global](LEGACY_GLOBALS.md#gettargettrademoney) | ❔ unverified |

## XP and quests

| API | Kind | System | Forever |
|---|---|---|---|
| `UnitXP` | function | [Unit](systems/Unit.md) | ✅ yes |
| `UnitXPMax` | function | [Unit](systems/Unit.md) | ✅ yes |
| `UnitLevel` | function | [Unit](systems/Unit.md) | ✅ yes |
| `PLAYER_XP_UPDATE` | event | [Unit](systems/Unit.md) | ✅ yes |
| `QUEST_COMPLETE` | event | [QuestLog](systems/QuestLog.md) | ❔ unverified |
| `QUEST_FINISHED` | event | [QuestOffer](systems/QuestOffer.md) | ❔ unverified |
| `QUEST_TURNED_IN` | event | [QuestLog](systems/QuestLog.md) | ❔ unverified |

## Zones, map and positions

| API | Kind | System | Forever |
|---|---|---|---|
| `GetRealZoneText` | function | [ZoneScript](systems/ZoneScript.md) | ✅ yes |
| `GetZoneText` | function | [ZoneScript](systems/ZoneScript.md) | ✅ yes |
| `GetSubZoneText` | function | [ZoneScript](systems/ZoneScript.md) | ✅ yes |
| `ZONE_CHANGED_NEW_AREA` | event | [MapUI](systems/MapUI.md) | ❔ unverified |
| `C_Map.GetBestMapForUnit` | function | [MapUI](systems/MapUI.md) | ❔ unverified |
| `C_Map.GetPlayerMapPosition` | function | [MapUI](systems/MapUI.md) | ❔ unverified |
| `C_Map.GetMapInfo` | function | [MapUI](systems/MapUI.md) | ❔ unverified |
| `GetInstanceInfo` | function | [Instance](systems/Instance.md) | ❔ unverified |
| `C_VignetteInfo.GetVignettes` | function | [Vignette](systems/Vignette.md) | ✅ yes |
| `C_VignetteInfo.GetVignetteInfo` | function | [Vignette](systems/Vignette.md) | ✅ yes |
| `C_VignetteInfo.GetVignettePosition` | function | [Vignette](systems/Vignette.md) | ✅ yes |
| `VIGNETTE_MINIMAP_UPDATED` | event | [Vignette](systems/Vignette.md) | ✅ yes |
| `VIGNETTES_UPDATED` | event | [Vignette](systems/Vignette.md) | ✅ yes |

## Gathering and skinning

| API | Kind | System | Forever |
|---|---|---|---|
| `UNIT_SPELLCAST_SENT` | event | [Unit](systems/Unit.md) | ✅ yes |
| `UNIT_SPELLCAST_SUCCEEDED` | event | [Unit](systems/Unit.md) | ✅ yes |
| `UNIT_SPELLCAST_FAILED` | event | [Unit](systems/Unit.md) | ✅ yes |
| `UNIT_SPELLCAST_INTERRUPTED` | event | [Unit](systems/Unit.md) | ✅ yes |
| `C_Spell.GetSpellName` | function | [Spell](systems/Spell.md) | ✅ yes |
| `C_Spell.GetSpellInfo` | function | [Spell](systems/Spell.md) | ✅ yes |
| `C_SkillInfo.GetSkillLineInfoByID` | function | [SkillInfo](systems/SkillInfo.md) | ✅ yes |
| `UnitCreatureType` | function | [Unit](systems/Unit.md) | ✅ yes |
| `UnitGUID` | function | [Unit](systems/Unit.md) | ✅ yes |
| `UPDATE_MOUSEOVER_UNIT` | event | [Unit](systems/Unit.md) | ✅ yes |
| `PLAYER_TARGET_CHANGED` | event | [Unit](systems/Unit.md) | ✅ yes |
| `C_WorldLootObject.GetWorldLootObjectInfo` | function | [WorldLootObject](systems/WorldLootObject.md) | ✅ yes |

## Crafting

| API | Kind | System | Forever |
|---|---|---|---|
| `C_TradeSkillUI.GetRecipeSchematic` | function | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ yes |
| `C_TradeSkillUI.GetRecipeInfo` | function | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ yes |
| `C_TradeSkillUI.GetProfessionInfoBySkillLineID` | function | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ yes |
| `TRADE_SKILL_SHOW` | event | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ yes |
| `TRADE_SKILL_CLOSE` | event | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ yes |
| `TRADE_SKILL_ITEM_CRAFTED_RESULT` | event | [TradeSkillUI](systems/TradeSkillUI.md) | ✅ yes |

## Dungeons, raids and PvP

| API | Kind | System | Forever |
|---|---|---|---|
| `ENCOUNTER_START` | event | [EncounterInfo](systems/EncounterInfo.md) | ❔ unverified |
| `ENCOUNTER_END` | event | [EncounterInfo](systems/EncounterInfo.md) | ❔ unverified |
| `CHALLENGE_MODE_START` | event | [ChallengeModeInfo](systems/ChallengeModeInfo.md) | ❔ unverified |
| `CHALLENGE_MODE_COMPLETED` | event | [ChallengeModeInfo](systems/ChallengeModeInfo.md) | ❔ unverified |
| `C_ChallengeMode.GetActiveKeystoneInfo` | function | [ChallengeModeInfo](systems/ChallengeModeInfo.md) | ❔ unverified |
| `C_PvP.IsPVPMap` | function | [PvpInfo](systems/PvpInfo.md) | ❔ unverified |
| `C_PvP.GetActiveMatchState` | function | [PvpInfo](systems/PvpInfo.md) | ❔ unverified |
| `PVP_MATCH_COMPLETE` | event | [PvpInfo](systems/PvpInfo.md) | ❔ unverified |

## Secret values (Midnight rules)

| API | Kind | System | Forever |
|---|---|---|---|
| `issecretvalue` | function | [FrameScript](systems/FrameScript.md) | ❔ unverified |
| `canaccessvalue` | function | [FrameScript](systems/FrameScript.md) | ❔ unverified |
| `scrubsecretvalues` | function | [FrameScript](systems/FrameScript.md) | ❔ unverified |
| `C_Secrets.HasSecretRestrictions` | function | [SecretUtil](systems/SecretUtil.md) | ✅ yes |
| `C_Secrets.ShouldUnitIdentityBeSecret` | function | [SecretUtil](systems/SecretUtil.md) | ✅ yes |
| `C_RestrictedActions.GetAddOnRestrictionState` | function | [RestrictedActions](systems/RestrictedActions.md) | ❔ unverified |
| `C_RestrictedActions.IsAddOnRestrictionActive` | function | [RestrictedActions](systems/RestrictedActions.md) | ❔ unverified |
| `ADDON_RESTRICTION_STATE_CHANGED` | event | [RestrictedActions](systems/RestrictedActions.md) | ❔ unverified |

## Timers and core

| API | Kind | System | Forever |
|---|---|---|---|
| `GetTime` | function | [SystemTime](systems/SystemTime.md) | ✅ yes |
| `C_Timer.After` | function | [UITimer](systems/UITimer.md) | ✅ yes |
| `C_Timer.NewTicker` | function | [UITimer](systems/UITimer.md) | ✅ yes |
| `C_Timer.NewTimer` | function | [UITimer](systems/UITimer.md) | ✅ yes |
| `GetBuildInfo` | function | [Build](systems/Build.md) | ❔ unverified |
| `GetRealmName` | function | [ConnectionScript](systems/ConnectionScript.md) | ❔ unverified |
| `UnitName` | function | [Unit](systems/Unit.md) | ✅ yes |
| `ADDON_LOADED` | event | [AddOns](systems/AddOns.md) | ❔ unverified |
| `PLAYER_LOGIN` | event | [SystemInfo](systems/SystemInfo.md) | ✅ yes |
| `PLAYER_ENTERING_WORLD` | event | [SystemInfo](systems/SystemInfo.md) | ✅ yes |
| `PLAYER_LOGOUT` | event | [SystemInfo](systems/SystemInfo.md) | ✅ yes |

