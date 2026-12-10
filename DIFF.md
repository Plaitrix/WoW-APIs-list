# Forever vs Retail differences

Retail: 12.1.7, build 71401, interface 120107. Forever: 1.60.1, build 71346, interface 16001.

Everything not listed here is identical in both clients.

## Systems only in Retail

- GameModeExpBarUI (`C_GameModeExpBar`)
- LegacySystemUI (`C_LegacySystem`)
- MawBuffs (`C_MawBuffs`)
- ScribeUI (`C_ScribeUI`)
- WoWHackAppearance (`C_WoWHackAppearance`)
- WoWHackCharacterStats (`C_WoWHackCharacterStats`)

## Systems only in Forever

- SwingTimer (`C_SwingTimer`)

## Systems in both that differ

### ActionBar (`C_ActionBar`)
- ❌ function `C_ActionBar.EnableActionCombatActionRangeCheck` not in Forever
- ❌ function `C_ActionBar.EnterActionButton` not in Forever
- ❌ function `C_ActionBar.GetSpellTypeRestrictionForAction` not in Forever
- ❌ function `C_ActionBar.GetWoWHackUltimateProgressPercent` not in Forever
- ❌ function `C_ActionBar.LeaveActionButton` not in Forever
- ❌ function `C_ActionBar.SpellMatchesActionSpellTypeRestriction` not in Forever
- ❌ event `ACTION_COMBAT_ACTION_RANGE_CHECK_UPDATE` not in Forever
- ❌ event `ULTIMATE_PROGRESS_CHANGED` not in Forever
- ❌ table `ActionBarSpellTypeRestriction` not in Forever

### AreaPoiInfo (`C_AreaPoiInfo`)
- ❌ function `C_AreaPoiInfo.MarkAreaPOISeen` not in Forever

### AuctionHouse (`C_AuctionHouse`)
- ❌ event `COMMODITY_PRICE_UNAVAILABLE_SELF_FOUND` not in Forever

### Build
- ❌ function `GetGameFamily` not in Forever
- ❌ function `GetGameType` not in Forever

### Camera
- ❌ function `TurnOrActionToggle` not in Forever

### CatalogShop (`C_CatalogShop`)
- ❌ function `C_CatalogShop.BypassAchievementRequirement` not in Forever
- ✅ function `C_CatalogShop.ConfirmHousingPurchase` only in Forever
- ❌ function `C_CatalogShop.ConfirmVCProductPurchase` not in Forever
- ❌ function `C_CatalogShop.GetSelectionGroupInfo` not in Forever
- ❌ function `C_CatalogShop.IsFinishedLoadingVirtualCurrencies` not in Forever
- ❌ function `C_CatalogShop.OpenCatalogShopInteractionFromRewards` not in Forever
- ❌ function `C_CatalogShop.PurchaseProductWithSelectedProducts` not in Forever
- ❌ function `C_CatalogShop.ShouldDisplayUsesTemporaryCharactersWarningText` not in Forever
- ❌ function `C_CatalogShop.ValidateOverrideShopInteraction` not in Forever
- ❌ table `CatalogShopSelectionGroupInfo` not in Forever

### CurrencySystem (`C_CurrencyInfo`)
- ❌ function `C_CurrencyInfo.GetVcBalanceForTalebound` not in Forever

### DelvesUI (`C_DelvesUI`)
- ❌ function `C_DelvesUI.GetActiveTieredEntranceProgress` not in Forever
- ❌ function `C_DelvesUI.HasActiveTale` not in Forever
- ❌ function `C_DelvesUI.IsPartyLeaderInTaleInstance` not in Forever
- ❌ function `C_DelvesUI.RequestClearActiveTale` not in Forever
- ❌ event `TALE_RUN_CLEAR_RESULT` not in Forever
- ❌ table `TieredEntranceProgressInfo` not in Forever

### DuelInfo (`C_DuelInfo`)
- ❌ function `C_DuelInfo.GetDuelerInfo` not in Forever

### FrameAPIModelSceneFrameActorBase
- ❌ function `IsShowingFloatingProjectedTextures` not in Forever
- ❌ function `SetShowFloatingProjectedTextures` not in Forever

### GameRules (`C_GameRules`)
- ❌ function `C_GameRules.AlreadyShownOnce` not in Forever
- ❌ function `C_GameRules.GetActiveGameModeForSplashScreen` not in Forever
- ❌ function `C_GameRules.GetActiveGameModeRecIdForSplashScreen` not in Forever
- ❌ function `C_GameRules.IsAccountKeyBindingsEnabled` not in Forever
- ❌ function `C_GameRules.IsRewardsShopEnabled` not in Forever
- ❌ function `C_GameRules.SetAlreadyShownOnce` not in Forever
- ❌ function `C_GameRules.ShouldShowGameModeSplashScreen` not in Forever

### Instance
- ⚠️ `GetInstanceInfo` signature differs. Retail: `GetInstanceInfo() -> name: cstring, instanceType: cstring, difficultyID: number, difficultyName: cstring, maxPlayers: number, dynamicDifficulty: number, isDynamic: bool?, instanceID: number, instanceGroupSize: number, lfgDungeonID: number?, hasWorldTier: bool, instanceServerID: number?` · Forever: `GetInstanceInfo() -> name: cstring, instanceType: cstring, difficultyID: number, difficultyName: cstring, maxPlayers: number, dynamicDifficulty: number, isDynamic: bool?, instanceID: number, instanceGroupSize: number, lfgDungeonID: number?, hasWorldTier: bool`

### LFGInfo (`C_LFGInfo`)
- ❌ function `C_LFGInfo.LeaveInstanceBySpell` not in Forever

### Minimap (`C_Minimap`)
- ⚠️ `C_Minimap.ClearMinimapInsetInfo` signature differs. Retail: `C_Minimap.ClearMinimapInsetInfo(id: cstring)` · Forever: `C_Minimap.ClearMinimapInsetInfo()`
- ⚠️ `C_Minimap.SetMinimapInsetInfo` signature differs. Retail: `C_Minimap.SetMinimapInsetInfo(id: cstring, minAngle: number, maxAngle: number, scalar: number, isCircular: bool)` · Forever: `C_Minimap.SetMinimapInsetInfo(minAngle: number, maxAngle: number, scalar: number)`

### MinimapFrameAPI
- ✅ function `UpdateMouseoverAtPoint` only in Forever

### PartyInfo (`C_PartyInfo`)
- ❌ function `C_PartyInfo.CanPromoteToLeader` not in Forever

### PlayerScript
- ⚠️ `GetEvictionTimeRemaining` signature differs. Retail: `GetEvictionTimeRemaining() -> result: number?` · Forever: `GetEvictionTimeRemaining() -> result: number`
- ❌ function `GetMeleeHitChanceTakenModifier` not in Forever

### SecureTransfer (`C_SecureTransfer`)
- ❌ function `C_SecureTransfer.GetVCPurchaseProductID` not in Forever
- ✅ event `SECURE_TRANSFER_CONFIRM_HOUSING_PURCHASE` only in Forever
- ❌ event `SECURE_TRANSFER_CONFIRM_VC_PRODUCT_PURCHASE` not in Forever

### Spell (`C_Spell`)
- ⚠️ `C_Spell.GetAuraStatChanges` signature differs. Retail: `C_Spell.GetAuraStatChanges(spellID: number) -> healthChange: number, powerTypeChanges: PowerTypeChange[], statAuraChanges: StatAuraChangeInfo?` · Forever: `C_Spell.GetAuraStatChanges(spellID: number) -> healthChange: number, powerTypeChanges: PowerTypeChange[]`
- ❌ function `C_Spell.GetConfirmationPromptHideOnEscape` not in Forever
- ❌ table `StatAuraChangeInfo` not in Forever

### StorePublic (`C_StorePublic`)
- ❌ function `C_StorePublic.IsRewardsShopEnabled` not in Forever
- ❌ function `C_StorePublic.IsRewardsShopOverrideEnabled` not in Forever

### TextureUtils (`C_Texture`)
- ❌ function `C_Texture.GetBestTitleIconVersion` not in Forever
- ⚠️ `C_Texture.SetTitleIconTexture` signature differs. Retail: `C_Texture.SetTitleIconTexture(texture: SimpleTexture, titleID: string, version: TitleIconVersion?, subIcon: string?)` · Forever: `C_Texture.SetTitleIconTexture(texture: SimpleTexture, titleID: string, version: TitleIconVersion, subIcon: string?)`

### TooltipInfo (`C_TooltipInfo`)
- ❌ function `C_TooltipInfo.GetMawBuff` not in Forever

### VoiceChat (`C_VoiceChat`)
- ❌ function `C_VoiceChat.IsPartyLeaderInVoiceChat` not in Forever

