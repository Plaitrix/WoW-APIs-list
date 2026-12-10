# CatalogShop (`C_CatalogShop`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CatalogShop.BulkPurchaseProducts(productIDs)` | canPurchaseProducts | ✅ | ✅ | restricted |
| `C_CatalogShop.BulkRefundDecors(decorGUIDs)` |  | ✅ | ✅ |  |
| `C_CatalogShop.BypassAchievementRequirement()` | force | ✅ | ❌ |  |
| `C_CatalogShop.CloseCatalogShopInteraction()` |  | ✅ | ✅ |  |
| `C_CatalogShop.ConfirmHousingPurchase(productIDs)` |  | ❌ | ✅ |  |
| `C_CatalogShop.ConfirmVCProductPurchase(productIDs)` |  | ✅ | ❌ |  |
| `C_CatalogShop.FindBestCurrencyProductForNeededAmount(vcCurrencyCode, amountNeeded)` | vcProductID | ✅ | ✅ |  |
| `C_CatalogShop.GetAvailableCategoryIDs()` | categoryIDs | ✅ | ✅ |  |
| `C_CatalogShop.GetAvailableTransmogRaceInfos()` | raceIDs | ✅ | ✅ |  |
| `C_CatalogShop.GetCatalogShopProductDisplayInfo(catalogShopProductID)` | item | ✅ | ✅ |  |
| `C_CatalogShop.GetCategoryInfo(categoryID)` | categoryInfo | ✅ | ✅ |  |
| `C_CatalogShop.GetCategorySectionInfo(categoryID, sectionID)` | sectionInfo | ✅ | ✅ |  |
| `C_CatalogShop.GetFailureInfo()` | errorResultEnum, errorResultRaw | ✅ | ✅ |  |
| `C_CatalogShop.GetFirstCategoryByProductID(productID)` | categoryInfo | ✅ | ✅ |  |
| `C_CatalogShop.GetNewProducts()` | newProducts | ✅ | ✅ |  |
| `C_CatalogShop.GetProductAvailabilityTimeRemainingSecs(catalogShopProductID)` | timeRemainingSecs | ✅ | ✅ |  |
| `C_CatalogShop.GetProductIDsForBundle(bundleProductID)` | childIDs | ✅ | ✅ |  |
| `C_CatalogShop.GetProductIDsForCategory(categoryID)` | productIDs | ✅ | ✅ |  |
| `C_CatalogShop.GetProductIDsForCategorySection(categoryID, sectionID)` | productIDs | ✅ | ✅ |  |
| `C_CatalogShop.GetProductInfo(productID)` | productInfo | ✅ | ✅ | restricted |
| `C_CatalogShop.GetProductSortOrder(categoryID, sectionID, productID)` | sortOrder | ✅ | ✅ |  |
| `C_CatalogShop.GetRefundableDecors([productIdFilterOpt])` | refundableDecorInfos, minTimeRemainingSeconds | ✅ | ✅ |  |
| `C_CatalogShop.GetSectionIDsForCategory(categoryID)` | sectionIDs | ✅ | ✅ |  |
| `C_CatalogShop.GetSelectionGroupInfo(bundleProductID)` | selectionGroups | ✅ | ❌ |  |
| `C_CatalogShop.GetSpellVisualInfoForMount(spellVisualID)` | spellVisualInfo | ✅ | ✅ |  |
| `C_CatalogShop.GetVCProductInfos()` | vcProductInfos | ✅ | ✅ |  |
| `C_CatalogShop.GetVirtualCurrencyBalance(currencyCode)` | balance | ✅ | ✅ |  |
| `C_CatalogShop.HasNewProducts()` | hasNewProducts | ✅ | ✅ |  |
| `C_CatalogShop.IsFinishedLoadingVirtualCurrencies()` | isDone | ✅ | ❌ |  |
| `C_CatalogShop.IsProductIncludedInAnyBundle(productID)` | isIncludedInAnyBundle | ✅ | ✅ |  |
| `C_CatalogShop.IsShop2Enabled()` | value | ✅ | ✅ |  |
| `C_CatalogShop.OnLegalDisclaimerClicked(catalogShopProductID)` |  | ✅ | ✅ |  |
| `C_CatalogShop.OnLegalPersonalizedOptOutClicked()` |  | ✅ | ✅ |  |
| `C_CatalogShop.OpenCatalogShopInteractionFromHouse()` | shoppingSessionUUIDStr | ✅ | ✅ |  |
| `C_CatalogShop.OpenCatalogShopInteractionFromRewards()` | shoppingSessionUUIDStr | ✅ | ❌ |  |
| `C_CatalogShop.OpenCatalogShopInteractionFromShop()` | shoppingSessionUUIDStr | ✅ | ✅ |  |
| `C_CatalogShop.ProductDisplayedTelemetry(categoryId, sectionId, catalogShopProductID)` |  | ✅ | ✅ | restricted |
| `C_CatalogShop.ProductSelectedTelemetry(categoryId, sectionId, catalogShopProductID, wasCodeSelection)` |  | ✅ | ✅ | restricted |
| `C_CatalogShop.PurchaseProduct(productID)` | canPurchase | ✅ | ✅ | restricted |
| `C_CatalogShop.PurchaseProductWithSelectedProducts(productID, [selectedProductIDs])` | canPurchase | ✅ | ❌ | restricted |
| `C_CatalogShop.RefreshRefundableDecors()` |  | ✅ | ✅ |  |
| `C_CatalogShop.RefreshVirtualCurrencyBalance(currencyCode)` |  | ✅ | ✅ |  |
| `C_CatalogShop.ShouldDisplayUsesTemporaryCharactersWarningText(catalogShopProductId)` | shouldShow | ✅ | ❌ |  |
| `C_CatalogShop.ShouldShowHousingWarning()` | shouldShowHousingWarning | ✅ | ✅ |  |
| `C_CatalogShop.StartHousingVCPurchaseConfirmation(productID)` |  | ✅ | ✅ |  |
| `C_CatalogShop.ValidateOverrideShopInteraction([shoppingSessionUUIDStr])` | isValid | ✅ | ❌ |  |

### Signatures

#### C_CatalogShop.BulkPurchaseProducts
```lua
C_CatalogShop.BulkPurchaseProducts(productIDs: number[]) -> canPurchaseProducts: bool
```
Flags: restricted, secret args only when untainted

#### C_CatalogShop.BulkRefundDecors
```lua
C_CatalogShop.BulkRefundDecors(decorGUIDs: WOWGUID[])
```
Flags: secret args only when untainted

#### C_CatalogShop.BypassAchievementRequirement
```lua
C_CatalogShop.BypassAchievementRequirement() -> force: bool
```
Not in Forever.

#### C_CatalogShop.CloseCatalogShopInteraction
```lua
C_CatalogShop.CloseCatalogShopInteraction()
```

#### C_CatalogShop.ConfirmHousingPurchase
```lua
C_CatalogShop.ConfirmHousingPurchase(productIDs: number[])
```
Forever only (not in Retail).
Flags: secret args only when untainted

#### C_CatalogShop.ConfirmVCProductPurchase
```lua
C_CatalogShop.ConfirmVCProductPurchase(productIDs: number[])
```
Not in Forever.
Flags: secret args only when untainted

#### C_CatalogShop.FindBestCurrencyProductForNeededAmount
```lua
C_CatalogShop.FindBestCurrencyProductForNeededAmount(vcCurrencyCode: string, amountNeeded: number) -> vcProductID: number?
```
Flags: secret args only when untainted

#### C_CatalogShop.GetAvailableCategoryIDs
```lua
C_CatalogShop.GetAvailableCategoryIDs() -> categoryIDs: number[]
```

#### C_CatalogShop.GetAvailableTransmogRaceInfos
```lua
C_CatalogShop.GetAvailableTransmogRaceInfos() -> raceIDs: AvailableRaceInfo[]
```

#### C_CatalogShop.GetCatalogShopProductDisplayInfo
```lua
C_CatalogShop.GetCatalogShopProductDisplayInfo(catalogShopProductID: number) -> item: CatalogShopProductDisplayInfo
```
Flags: secret args only when untainted

#### C_CatalogShop.GetCategoryInfo
```lua
C_CatalogShop.GetCategoryInfo(categoryID: number) -> categoryInfo: CatalogShopCategoryInfo
```
Flags: secret args only when untainted

#### C_CatalogShop.GetCategorySectionInfo
```lua
C_CatalogShop.GetCategorySectionInfo(categoryID: number, sectionID: number) -> sectionInfo: CatalogShopSectionInfo
```
Flags: secret args only when untainted

#### C_CatalogShop.GetFailureInfo
```lua
C_CatalogShop.GetFailureInfo() -> errorResultEnum: StoreError?, errorResultRaw: number?
```

#### C_CatalogShop.GetFirstCategoryByProductID
```lua
C_CatalogShop.GetFirstCategoryByProductID(productID: number) -> categoryInfo: CatalogShopCategoryInfo?
```
Flags: secret args only when untainted

#### C_CatalogShop.GetNewProducts
```lua
C_CatalogShop.GetNewProducts() -> newProducts: number[]
```

#### C_CatalogShop.GetProductAvailabilityTimeRemainingSecs
```lua
C_CatalogShop.GetProductAvailabilityTimeRemainingSecs(catalogShopProductID: number) -> timeRemainingSecs: number?
```
Flags: secret args only when untainted

#### C_CatalogShop.GetProductIDsForBundle
```lua
C_CatalogShop.GetProductIDsForBundle(bundleProductID: number) -> childIDs: CatalogShopBundleChildInfo[]
```
Flags: secret args only when untainted

#### C_CatalogShop.GetProductIDsForCategory
```lua
C_CatalogShop.GetProductIDsForCategory(categoryID: number) -> productIDs: number[]
```
Flags: secret args only when untainted

#### C_CatalogShop.GetProductIDsForCategorySection
```lua
C_CatalogShop.GetProductIDsForCategorySection(categoryID: number, sectionID: number) -> productIDs: number[]
```
Flags: secret args only when untainted

#### C_CatalogShop.GetProductInfo
```lua
C_CatalogShop.GetProductInfo(productID: number) -> productInfo: CatalogShopProductInfo?
```
Flags: restricted, secret args only when untainted

#### C_CatalogShop.GetProductSortOrder
```lua
C_CatalogShop.GetProductSortOrder(categoryID: number, sectionID: number, productID: number) -> sortOrder: number?
```
Flags: secret args only when untainted

#### C_CatalogShop.GetRefundableDecors
```lua
C_CatalogShop.GetRefundableDecors(productIdFilterOpt: number?) -> refundableDecorInfos: RefundableDecorInfo[], minTimeRemainingSeconds: time_t
```
Flags: secret args only when untainted

#### C_CatalogShop.GetSectionIDsForCategory
```lua
C_CatalogShop.GetSectionIDsForCategory(categoryID: number) -> sectionIDs: number[]
```
Flags: secret args only when untainted

#### C_CatalogShop.GetSelectionGroupInfo
```lua
C_CatalogShop.GetSelectionGroupInfo(bundleProductID: number) -> selectionGroups: CatalogShopSelectionGroupInfo[]
```
Not in Forever.
Flags: secret args only when untainted

#### C_CatalogShop.GetSpellVisualInfoForMount
```lua
C_CatalogShop.GetSpellVisualInfoForMount(spellVisualID: number) -> spellVisualInfo: CatalogShopSpellVisualInfo
```
Flags: secret args only when untainted

#### C_CatalogShop.GetVCProductInfos
```lua
C_CatalogShop.GetVCProductInfos() -> vcProductInfos: CatalogShopVCProductInfo[]
```

#### C_CatalogShop.GetVirtualCurrencyBalance
```lua
C_CatalogShop.GetVirtualCurrencyBalance(currencyCode: string) -> balance: string?
```
Flags: secret args only when untainted

#### C_CatalogShop.HasNewProducts
```lua
C_CatalogShop.HasNewProducts() -> hasNewProducts: bool
```

#### C_CatalogShop.IsFinishedLoadingVirtualCurrencies
```lua
C_CatalogShop.IsFinishedLoadingVirtualCurrencies() -> isDone: bool
```
Not in Forever.

#### C_CatalogShop.IsProductIncludedInAnyBundle
```lua
C_CatalogShop.IsProductIncludedInAnyBundle(productID: number) -> isIncludedInAnyBundle: bool
```
Flags: secret args only when untainted

#### C_CatalogShop.IsShop2Enabled
```lua
C_CatalogShop.IsShop2Enabled() -> value: bool?
```

#### C_CatalogShop.OnLegalDisclaimerClicked
```lua
C_CatalogShop.OnLegalDisclaimerClicked(catalogShopProductID: number)
```
Flags: secret args only when untainted

#### C_CatalogShop.OnLegalPersonalizedOptOutClicked
```lua
C_CatalogShop.OnLegalPersonalizedOptOutClicked()
```

#### C_CatalogShop.OpenCatalogShopInteractionFromHouse
```lua
C_CatalogShop.OpenCatalogShopInteractionFromHouse() -> shoppingSessionUUIDStr: string
```

#### C_CatalogShop.OpenCatalogShopInteractionFromRewards
```lua
C_CatalogShop.OpenCatalogShopInteractionFromRewards() -> shoppingSessionUUIDStr: string
```
Not in Forever.

#### C_CatalogShop.OpenCatalogShopInteractionFromShop
```lua
C_CatalogShop.OpenCatalogShopInteractionFromShop() -> shoppingSessionUUIDStr: string
```

#### C_CatalogShop.ProductDisplayedTelemetry
```lua
C_CatalogShop.ProductDisplayedTelemetry(categoryId: number, sectionId: number, catalogShopProductID: number)
```
Flags: restricted, secret args only when untainted

#### C_CatalogShop.ProductSelectedTelemetry
```lua
C_CatalogShop.ProductSelectedTelemetry(categoryId: number, sectionId: number, catalogShopProductID: number, wasCodeSelection: bool)
```
Flags: restricted, secret args only when untainted

#### C_CatalogShop.PurchaseProduct
```lua
C_CatalogShop.PurchaseProduct(productID: number) -> canPurchase: bool
```
Flags: restricted, secret args only when untainted

#### C_CatalogShop.PurchaseProductWithSelectedProducts
```lua
C_CatalogShop.PurchaseProductWithSelectedProducts(productID: number, selectedProductIDs: number[]?) -> canPurchase: bool
```
Not in Forever.
Flags: restricted, secret args only when untainted

#### C_CatalogShop.RefreshRefundableDecors
```lua
C_CatalogShop.RefreshRefundableDecors()
```

#### C_CatalogShop.RefreshVirtualCurrencyBalance
```lua
C_CatalogShop.RefreshVirtualCurrencyBalance(currencyCode: string)
```
Flags: secret args only when untainted

#### C_CatalogShop.ShouldDisplayUsesTemporaryCharactersWarningText
```lua
C_CatalogShop.ShouldDisplayUsesTemporaryCharactersWarningText(catalogShopProductId: number) -> shouldShow: bool
```
Not in Forever.
Flags: secret args only when untainted

#### C_CatalogShop.ShouldShowHousingWarning
```lua
C_CatalogShop.ShouldShowHousingWarning() -> shouldShowHousingWarning: bool
```

#### C_CatalogShop.StartHousingVCPurchaseConfirmation
```lua
C_CatalogShop.StartHousingVCPurchaseConfirmation(productID: number)
```
Flags: secret args only when untainted

#### C_CatalogShop.ValidateOverrideShopInteraction
```lua
C_CatalogShop.ValidateOverrideShopInteraction(shoppingSessionUUIDStr: string?) -> isValid: bool
```
Not in Forever.
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BULK_PURCHASE_RESULT_RECEIVED` | result, productResults, bestTopUpProductID, totalCost | ✅ | ✅ |  |
| `BULK_REFUND_RESULT_RECEIVED` | result | ✅ | ✅ |  |
| `CATALOG_SHOP_ADD_PENDING_PRODUCT` | productID | ✅ | ✅ |  |
| `CATALOG_SHOP_DATA_REFRESH` | shoppingSessionUUIDStr | ✅ | ✅ |  |
| `CATALOG_SHOP_DISABLED` |  | ✅ | ✅ |  |
| `CATALOG_SHOP_FETCH_FAILURE` | shoppingSessionUUIDStr | ✅ | ✅ |  |
| `CATALOG_SHOP_FETCH_SUCCESS` | shoppingSessionUUIDStr | ✅ | ✅ |  |
| `CATALOG_SHOP_OPEN_SIMPLE_CHECKOUT` | checkoutID | ✅ | ✅ |  |
| `CATALOG_SHOP_PURCHASE_SUCCESS` | productID | ✅ | ✅ |  |
| `CATALOG_SHOP_REBUILD_SCROLL_BOX` |  | ✅ | ✅ |  |
| `CATALOG_SHOP_REFUNDABLE_DECORS_UPDATED` |  | ✅ | ✅ |  |
| `CATALOG_SHOP_REMOVE_PENDING_PRODUCT` | productID | ✅ | ✅ |  |
| `CATALOG_SHOP_RESULT_ERROR` |  | ✅ | ✅ |  |
| `CATALOG_SHOP_SPECIFIC_PRODUCT_REFRESH` | productID | ✅ | ✅ |  |
| `CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE` | currencyCode, balance | ✅ | ✅ |  |
| `CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE_FAILURE` | currencyCode | ✅ | ✅ |  |
| `SET_SEEN_PRODUCTS` | productIds | ✅ | ✅ |  |
| `SHOW_NEW_PRODUCT_NOTIFICATION` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### AvailableRaceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `raceID` | number |  |
| `displayName` | string |  |

### BulkPurchaseIndividualProductResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `recordId` | number |  |
| `parentProductId` | number? |  |
| `entitlementId` | string |  |
| `externalTransactionId` | string |  |
| `status` | SimpleOrderStatus |  |

### CatalogShopBundleChildInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `childProductID` | number |  |
| `displayOrder` | number |  |
| `quantityInBundle` | number |  |
| `selectionConstraint` | SelectionConstraint? |  |

### CatalogShopCategoryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `displayName` | string |  |
| `iconTexture` | string |  |
| `linkTag` | string |  |
| `isDisabled` | bool |  |
| `showPersistentRefundButton` | bool |  |

### CatalogShopProductDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `defaultPreviewModelSceneID` | number |  |
| `defaultCardModelSceneID` | number |  |
| `defaultWideCardModelSceneID` | number |  |
| `itemID` | number |  |
| `overridePreviewModelSceneID` | number? |  |
| `overrideCardModelSceneID` | number? |  |
| `overrideWideCardModelSceneID` | number? |  |
| `creatureDisplayInfoIDs` | number[] |  |
| `spellVisualIDs` | number[] |  |
| `mainHandItemModifiedAppearanceID` | number? |  |
| `offHandItemModifiedAppearanceID` | number? |  |
| `itemModifiedAppearanceIDs` | number[] |  |
| `iconFileDataID` | number? |  |
| `iconTextureKit` | textureKit? |  |
| `productType` | string? |  |
| `itemDescription` | string? |  |
| `hasUnknownLicense` | bool |  |
| `productPMTURL` | string? |  |
| `additionalProductPMTURLs` | string[] |  |
| `otherProductImageAtlasName` | string? |  |
| `otherProductGameTitleBaseTag` | string? |  |
| `otherProductGameType` | string? |  |
| `customLoopingSoundStart` | number? |  |
| `customLoopingSoundMiddle` | number? |  |
| `customLoopingSoundEnd` | number? |  |
| `specialActorID_1` | string? |  |
| `specialActorID_2` | string? |  |
| `specialActorID_3` | string? |  |
| `specialActorID_4` | string? |  |
| `specialActorID_5` | string? |  |
| `gameFlavorID` | number? |  |
| `decorFileDataID` | number? |  |
| `quantity` | number? |  |
| `houseTextureAtlas` | textureAtlas? |  |

### CatalogShopProductInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `catalogShopProductID` | number |  |
| `name` | string |  |
| `type` | string? |  |
| `description` | string |  |
| `iconTexture` | string |  |
| `isFullyOwned` | bool |  |
| `isPurchasePending` | bool |  |
| `refundable` | bool |  |
| `price` | string |  |
| `originalPrice` | string |  |
| `discountPercentage` | number |  |
| `itemID` | number |  |
| `mountID` | number |  |
| `mountTypeName` | string |  |
| `speciesID` | number |  |
| `transmogSetID` | number |  |
| `itemModifiedAppearanceID` | number |  |
| `subItems` | CatalogShopSubItemInfo[] |  |
| `subItemsLoaded` | bool |  |
| `backgroundTexture` | string |  |
| `foregroundTexture` | string? |  |
| `smallCardBGTexture` | string? |  |
| `smallCardFGTexture` | string? |  |
| `wideCardBGTexture` | string? |  |
| `wideCardFGTexture` | string? |  |
| `previewIconTexture` | string? |  |
| `optionalWideCardBackgroundTexture` | string? |  |
| `isBundle` | bool |  |
| `bundleChildrenSize` | number |  |
| `licenseTermType` | number |  |
| `licenseTermDuration` | number |  |
| `virtualCurrencies` | CatalogShopVirtualCurrency[] |  |
| `isHidden` | bool |  |
| `isMystery` | bool |  |
| `hasPendingOrders` | bool |  |
| `numBundleDetailCards` | number |  |
| `isDynamicallyDiscounted` | bool |  |
| `shouldShowOriginalPrice` | bool |  |
| `wideCardBGOverrideProductURL` | string? |  |
| `previewBGOverrideProductURL` | string? |  |
| `previewSmallBGOverrideProductURL` | string? |  |
| `decorQuantity` | DecorQuantity? |  |
| `isVCProduct` | bool |  |
| `containsHousingItem` | bool |  |
| `deferredGameTimeDays` | number |  |
| `vcCurrencyCode` | string? |  |
| `hasAllRequiredAchievements` | bool? |  |
| `missingAchievementName` | string? |  |
| `doNotShowWebString` | bool |  |
| `purchaseEligibility` | CatalogShopPurchaseEligibility |  |
| `purchaseEligibilityText` | string? |  |

### CatalogShopSectionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `displayName` | string |  |
| `parentCatalogShopCategoryInfoID` | number? |  |
| `cardType` | string? |  |
| `scrollGridSize` | number? |  |
| `shouldShowRecommendationOptOutDisclaimer` | bool |  |

### CatalogShopSelectionGroupInfo (Structure)
Retail ✅ · Forever ❌
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `description` | string |  |
| `quantity` | number |  |
| `inclusionMode` | InclusionMode |  |
| `products` | CatalogShopBundleChildInfo[] |  |

### CatalogShopSpellVisualInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `animID` | number? |  |
| `spellVisualKitID` | number? |  |

### CatalogShopSubItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `itemID` | number |  |
| `itemAppearanceID` | number |  |
| `invType` | string |  |
| `quality` | ItemQuality |  |

### CatalogShopVCProductInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `vcProductID` | number |  |

### CatalogShopVirtualCurrency (Structure)
| Field | Type | Notes |
|---|---|---|
| `amount` | number |  |
| `currencyCode` | string |  |

### DecorQuantity (Structure)
| Field | Type | Notes |
|---|---|---|
| `placedQuantity` | number |  |
| `storedQuantity` | number |  |

### RefundableDecorInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `decorGUID` | WOWGUID |  |
| `timeRemainingSeconds` | time_t |  |
| `name` | string |  |
| `price` | string |  |
| `currencyCode` | string |  |

