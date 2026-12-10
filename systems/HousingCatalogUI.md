# HousingCatalogUI (`C_HousingCatalog`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HousingCatalog.CreateCatalogSearcher()` | searcher | ✅ | ✅ |  |
| `C_HousingCatalog.DeletePreviewCartDecor(decorGUID)` |  | ✅ | ✅ |  |
| `C_HousingCatalog.DestroyEntry(entryVariantID, destroyAll)` |  | ✅ | ✅ |  |
| `C_HousingCatalog.GetAllFilterTagGroups()` | filterTagGroups | ✅ | ✅ |  |
| `C_HousingCatalog.GetAllVariantInfosForEntry(entryID)` | variantInfos | ✅ | ✅ |  |
| `C_HousingCatalog.GetBundleInfo(bundleCatalogShopProductID)` | bundleInfo | ✅ | ✅ |  |
| `C_HousingCatalog.GetCartSizeLimit()` | cartSizeLimit | ✅ | ✅ |  |
| `C_HousingCatalog.GetCatalogCategoryAndSubcategoryNames(subcategoryID)` | categoryName, subcategoryName | ✅ | ✅ |  |
| `C_HousingCatalog.GetCatalogCategoryInfo(categoryID)` | info | ✅ | ✅ |  |
| `C_HousingCatalog.GetCatalogEntryInfo(entryID)` | info | ✅ | ✅ |  |
| `C_HousingCatalog.GetCatalogEntryInfoByItem(itemInfo)` | info | ✅ | ✅ |  |
| `C_HousingCatalog.GetCatalogEntryInfoByRecordID(entryType, recordID)` | info | ✅ | ✅ |  |
| `C_HousingCatalog.GetCatalogEntryRefundTimeStampByRecordID(entryType, recordID)` | refundTimeStamp | ✅ | ✅ |  |
| `C_HousingCatalog.GetCatalogEntryVariantInfo(entryVariantID)` | info | ✅ | ✅ |  |
| `C_HousingCatalog.GetCatalogSubcategoryInfo(subcategoryID)` | info | ✅ | ✅ |  |
| `C_HousingCatalog.GetDecorMaxOwnedCount()` | maxOwnedCount | ✅ | ✅ |  |
| `C_HousingCatalog.GetDecorTotalOwnedCount()` | totalOwnedCount, exemptDecorCount | ✅ | ✅ |  |
| `C_HousingCatalog.GetDestroyableInstanceCount(entryVariantID)` | destroyableInstanceCount | ✅ | ✅ |  |
| `C_HousingCatalog.GetFeaturedBundles()` | bundleInfos | ✅ | ✅ |  |
| `C_HousingCatalog.GetFeaturedSmallProducts()` | infos | ✅ | ✅ |  |
| `C_HousingCatalog.GetMarketInfoForDecor(decorID)` | marketInfo | ✅ | ✅ |  |
| `C_HousingCatalog.HasFeaturedEntries()` | hasEntries | ✅ | ✅ |  |
| `C_HousingCatalog.HousingMarketActionAddToCart(productID, withPreview)` |  | ✅ | ✅ | restricted |
| `C_HousingCatalog.HousingMarketActionClearCart()` |  | ✅ | ✅ | restricted |
| `C_HousingCatalog.HousingMarketActionRemoveFromCart(productID)` |  | ✅ | ✅ | restricted |
| `C_HousingCatalog.HousingMarketActionViewBundle(productID)` |  | ✅ | ✅ | restricted |
| `C_HousingCatalog.HousingMarketActionViewInStore(productID)` |  | ✅ | ✅ | restricted |
| `C_HousingCatalog.IsPreviewCartItemShown(decorGUID)` | isShown | ✅ | ✅ |  |
| `C_HousingCatalog.PromotePreviewDecor(decorID, previewDecorGUID)` | success | ✅ | ✅ |  |
| `C_HousingCatalog.RequestHousingMarketInfoRefresh()` |  | ✅ | ✅ |  |
| `C_HousingCatalog.RequestHousingMarketRefundInfo()` |  | ✅ | ✅ |  |
| `C_HousingCatalog.SearchCatalogCategories(searchParams)` | categoryIDs | ✅ | ✅ |  |
| `C_HousingCatalog.SearchCatalogSubcategories(searchParams)` | subcategoryIDs | ✅ | ✅ |  |
| `C_HousingCatalog.SetPreviewCartItemShown(decorGUID, shown)` |  | ✅ | ✅ |  |

### Signatures

#### C_HousingCatalog.CreateCatalogSearcher
> Creates a new instance of a HousingCatalog searcher; This can be used to asynchronously search/filter the HousingCatalog without affecting/being restricted by the filter state of other Housing Catalog UI displays
```lua
C_HousingCatalog.CreateCatalogSearcher() -> searcher: HousingCatalogSearcher
```

#### C_HousingCatalog.DeletePreviewCartDecor
```lua
C_HousingCatalog.DeletePreviewCartDecor(decorGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_HousingCatalog.DestroyEntry
> Attempt to delete the entry from storage
```lua
C_HousingCatalog.DestroyEntry(entryVariantID: HousingCatalogEntryVariantID, destroyAll: bool)
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetAllFilterTagGroups
```lua
C_HousingCatalog.GetAllFilterTagGroups() -> filterTagGroups: HousingCatalogFilterTagGroupInfo[]
```

#### C_HousingCatalog.GetAllVariantInfosForEntry
> Returns variant info for all variants of a given catalog entry; Variants represent different visual modifications of the same base entry (ex: dyed versions)
```lua
C_HousingCatalog.GetAllVariantInfosForEntry(entryID: HousingCatalogEntryID) -> variantInfos: HousingCatalogEntryVariantInfo[]
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetBundleInfo
```lua
C_HousingCatalog.GetBundleInfo(bundleCatalogShopProductID: number) -> bundleInfo: HousingBundleInfo?
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetCartSizeLimit
```lua
C_HousingCatalog.GetCartSizeLimit() -> cartSizeLimit: number
```

#### C_HousingCatalog.GetCatalogCategoryAndSubcategoryNames
> If found, returns the names of the parent category and the specified subcategory
```lua
C_HousingCatalog.GetCatalogCategoryAndSubcategoryNames(subcategoryID: number) -> categoryName: string, subcategoryName: string
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetCatalogCategoryInfo
```lua
C_HousingCatalog.GetCatalogCategoryInfo(categoryID: number) -> info: HousingCatalogCategoryInfo?
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetCatalogEntryInfo
```lua
C_HousingCatalog.GetCatalogEntryInfo(entryID: HousingCatalogEntryID) -> info: HousingCatalogEntryInfo?
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetCatalogEntryInfoByItem
```lua
C_HousingCatalog.GetCatalogEntryInfoByItem(itemInfo: ItemInfo) -> info: HousingCatalogEntryInfo?
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetCatalogEntryInfoByRecordID
```lua
C_HousingCatalog.GetCatalogEntryInfoByRecordID(entryType: HousingCatalogEntryType, recordID: number) -> info: HousingCatalogEntryInfo?
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetCatalogEntryRefundTimeStampByRecordID
```lua
C_HousingCatalog.GetCatalogEntryRefundTimeStampByRecordID(entryType: HousingCatalogEntryType, recordID: number) -> refundTimeStamp: time_t?
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetCatalogEntryVariantInfo
```lua
C_HousingCatalog.GetCatalogEntryVariantInfo(entryVariantID: HousingCatalogEntryVariantID) -> info: HousingCatalogEntryVariantInfo?
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetCatalogSubcategoryInfo
```lua
C_HousingCatalog.GetCatalogSubcategoryInfo(subcategoryID: number) -> info: HousingCatalogSubcategoryInfo?
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetDecorMaxOwnedCount
> Returns the maximum total number of decor that can be in storage/in the house chest; Note that not all decor entries in storage count towards this limit (see GetDecorTotalOwnedCount)
```lua
C_HousingCatalog.GetDecorMaxOwnedCount() -> maxOwnedCount: number
```

#### C_HousingCatalog.GetDecorTotalOwnedCount
```lua
C_HousingCatalog.GetDecorTotalOwnedCount() -> totalOwnedCount: number, exemptDecorCount: number
```

#### C_HousingCatalog.GetDestroyableInstanceCount
> Returns the number of instances that can be to be destroyed in storage; These instances count towards the max storage limit
```lua
C_HousingCatalog.GetDestroyableInstanceCount(entryVariantID: HousingCatalogEntryVariantID) -> destroyableInstanceCount: number
```
Flags: secret args only when untainted

#### C_HousingCatalog.GetFeaturedBundles
```lua
C_HousingCatalog.GetFeaturedBundles() -> bundleInfos: HousingBundleInfo[]
```

#### C_HousingCatalog.GetFeaturedSmallProducts
```lua
C_HousingCatalog.GetFeaturedSmallProducts() -> infos: HousingFeaturedSmallProductInfo[]
```

#### C_HousingCatalog.GetMarketInfoForDecor
> Returns market info for a specific decor. This is decor-only for now but should be extended to support entry type and recordID generically
```lua
C_HousingCatalog.GetMarketInfoForDecor(decorID: number) -> marketInfo: HousingMarketInfo?
```
Flags: secret args only when untainted

#### C_HousingCatalog.HasFeaturedEntries
```lua
C_HousingCatalog.HasFeaturedEntries() -> hasEntries: bool
```

#### C_HousingCatalog.HousingMarketActionAddToCart
```lua
C_HousingCatalog.HousingMarketActionAddToCart(productID: number, withPreview: bool)
```
Flags: restricted, secret args only when untainted

#### C_HousingCatalog.HousingMarketActionClearCart
```lua
C_HousingCatalog.HousingMarketActionClearCart()
```
Flags: restricted

#### C_HousingCatalog.HousingMarketActionRemoveFromCart
```lua
C_HousingCatalog.HousingMarketActionRemoveFromCart(productID: number)
```
Flags: restricted, secret args only when untainted

#### C_HousingCatalog.HousingMarketActionViewBundle
```lua
C_HousingCatalog.HousingMarketActionViewBundle(productID: number)
```
Flags: restricted, secret args only when untainted

#### C_HousingCatalog.HousingMarketActionViewInStore
```lua
C_HousingCatalog.HousingMarketActionViewInStore(productID: number)
```
Flags: restricted, secret args only when untainted

#### C_HousingCatalog.IsPreviewCartItemShown
```lua
C_HousingCatalog.IsPreviewCartItemShown(decorGUID: WOWGUID) -> isShown: bool
```
Flags: secret args only when untainted

#### C_HousingCatalog.PromotePreviewDecor
```lua
C_HousingCatalog.PromotePreviewDecor(decorID: number, previewDecorGUID: WOWGUID) -> success: bool
```
Flags: secret args only when untainted

#### C_HousingCatalog.RequestHousingMarketInfoRefresh
```lua
C_HousingCatalog.RequestHousingMarketInfoRefresh()
```

#### C_HousingCatalog.RequestHousingMarketRefundInfo
```lua
C_HousingCatalog.RequestHousingMarketRefundInfo()
```

#### C_HousingCatalog.SearchCatalogCategories
```lua
C_HousingCatalog.SearchCatalogCategories(searchParams: HousingCategorySearchInfo) -> categoryIDs: number[]
```
Flags: secret args only when untainted

#### C_HousingCatalog.SearchCatalogSubcategories
```lua
C_HousingCatalog.SearchCatalogSubcategories(searchParams: HousingCategorySearchInfo) -> subcategoryIDs: number[]
```
Flags: secret args only when untainted

#### C_HousingCatalog.SetPreviewCartItemShown
```lua
C_HousingCatalog.SetPreviewCartItemShown(decorGUID: WOWGUID, shown: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HOUSING_CATALOG_CATEGORY_UPDATED` | categoryID | ✅ | ✅ | unique |
| `HOUSING_CATALOG_SUBCATEGORY_UPDATED` | subcategoryID | ✅ | ✅ | unique |
| `HOUSING_DECOR_ADD_TO_PREVIEW_LIST` | previewItemData | ✅ | ✅ |  |
| `HOUSING_DECOR_PREVIEW_LIST_REMOVE_FROM_WORLD` | decorGUID | ✅ | ✅ |  |
| `HOUSING_DECOR_PREVIEW_LIST_UPDATED` |  | ✅ | ✅ |  |
| `HOUSING_REFUND_LIST_UPDATED` |  | ✅ | ✅ |  |
| `HOUSING_STORAGE_ENTRY_UPDATED` | entryVariantID | ✅ | ✅ | unique |
| `HOUSING_STORAGE_UPDATED` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### HousingBundleDecorEntryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `decorID` | number |  |
| `quantity` | number |  |

### HousingBundleInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `productID` | number |  |
| `price` | number |  |
| `originalPrice` | number? |  |
| `nonDecorProducts` | number[] |  |
| `decorEntries` | HousingBundleDecorEntryInfo[] |  |
| `canPreview` | bool | default True; Bundles containing non-decor items cannot be previewed |

### HousingCatalogCategoryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `orderIndex` | number |  |
| `name` | cstring? |  |
| `icon` | textureAtlas? |  |
| `subcategoryIDs` | number[] |  |
| `anyStoredEntries` | bool | True if the player owns anything that falls under this category |

### HousingCatalogEntryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `recordID` | number |  |
| `entryType` | HousingCatalogEntryType |  |
| `itemID` | number? |  |
| `name` | cstring |  |
| `asset` | ModelAsset? | 3D model asset for displaying in the UI; May be nil if the entry doesn't have a model, or has one that isn't supported by UI model scenes |
| `iconTexture` | FileAsset? | Entry icon in the form of a texture file; Catalog entries should have either this OR an iconAtlas set |
| `iconAtlas` | textureAtlas? | Entry icon in the form a texture atlas element; Catalog entries should have either this OR an iconTexture set |
| `uiModelSceneID` | number? | Specific UI model scene ID to use when previewing this entry's 3D model; If not set, the default catalog model scene is used |
| `categoryIDs` | number[] |  |
| `subcategoryIDs` | number[] |  |
| `dataTagsByID` | LuaValueVariant | Simple localized 'tag' strings that are primarily used for things like categorization and filtering |
| `size` | HousingCatalogEntrySize |  |
| `placementCost` | number | How much of the applicable budget placing this entry would cost (if any) |
| `totalNumStored` | number | The total number of instances of this entry that exist in storage across all variants; Does not include unredeemed instances (see remainingRedeemable) |
| `remainingRedeemable` | number | The number of unredeemed instances of this entry that exist in storage; Some auto-awarded housing objects are granted in this 'lazily-instantiated' way, and will be 'redeemed' on first being placed |
| `totalNumPlaced` | number | The total number of instances of this entry that have been placed across all of the player's houses and plots, across all variants |
| `destroyableInstanceCount` | number | The number of instances that can be destroyed for this entry. |
| `isUniqueTrophy` | bool | This decor is flagged to display as a unique trophy item. |
| `isAllowedOutdoors` | bool | True if this entry is something that is allowed to be placed outside, within a plot |
| `isAllowedIndoors` | bool | True if this entry is something that is allowed to be placed indoors, within a house interior |
| `canCustomize` | bool | True if this entry is something that can be customized; Kinds of customization vary depending on the entry type |
| `isPrefab` | bool |  |
| `quality` | ItemQuality? |  |
| `firstAcquisitionBonus` | number | House XP that can be gained upon acquiring this entry for the first time |
| `sourceText` | cstring | Describes specific sources this entry may be gained from; Faction-specific sources may or may not be included based on the current player's faction |

### HousingCatalogEntryVariantInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `entryVariantID` | HousingCatalogEntryVariantID |  |
| `numStored` | number | The number of instances of this specific variant that exist in storage |
| `dyeSlots` | HousingDecorDyeSlot[] | Dye slot information for this variant; Empty for entries that can't be dyed |

### HousingCatalogSubcategoryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `orderIndex` | number |  |
| `parentCategoryID` | number |  |
| `name` | cstring? |  |
| `icon` | textureAtlas? |  |
| `anyStoredEntries` | bool | True if the player owns anything that falls under this subcategory |

### HousingCategorySearchInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `withStoredEntriesOnly` | bool | default False; If true, search will only return categories/subcategories that the player has something stored under |
| `includeFeaturedCategory` | bool | default False |
| `editorModeContext` | HouseEditorMode? | If set, will restrict results to only categories associated with/used by this Editor Mode |

### HousingFeaturedSmallProductInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `entryVariantID` | HousingCatalogEntryVariantID? |  |
| `productID` | number |  |
| `price` | number |  |
| `originalPrice` | number? |  |
| `canPreview` | bool |  |

### HousingMarketInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `price` | number |  |
| `productID` | number |  |
| `bundleIDs` | number[] |  |

### HousingPreviewItemData (Structure)
| Field | Type | Notes |
|---|---|---|
| `decorGUID` | WOWGUID? |  |
| `productID` | number? |  |
| `bundleCatalogShopProductID` | number? |  |
| `isBundleParent` | bool |  |
| `isBundleChild` | bool |  |
| `id` | number |  |
| `decorID` | number |  |
| `name` | string |  |
| `icon` | number |  |
| `price` | number |  |
| `salePrice` | number? |  |

