# PerksProgram (`C_PerksProgram`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PerksProgram.ClearFrozenPerksVendorItem()` |  | ✅ | ✅ |  |
| `C_PerksProgram.CloseInteraction()` |  | ✅ | ✅ |  |
| `C_PerksProgram.GetAvailableCategoryIDs()` | categoryIDs | ✅ | ✅ |  |
| `C_PerksProgram.GetAvailableVendorItemIDs()` | vendorItemIDs | ✅ | ✅ |  |
| `C_PerksProgram.GetCategoryInfo(categoryID)` | categoryInfo | ✅ | ✅ |  |
| `C_PerksProgram.GetCurrencyAmount()` | currencyAmount | ✅ | ✅ |  |
| `C_PerksProgram.GetDraggedPerksVendorItem()` | perksVendorItemID | ✅ | ✅ |  |
| `C_PerksProgram.GetFrozenPerksVendorItemInfo()` | vendorItemInfo | ✅ | ✅ |  |
| `C_PerksProgram.GetPendingChestRewards()` | pendingRewards | ✅ | ✅ |  |
| `C_PerksProgram.GetPerksProgramItemDisplayInfo(id)` | item | ✅ | ✅ |  |
| `C_PerksProgram.GetTimeRemaining(vendorItemID)` | timeRemaining | ✅ | ✅ |  |
| `C_PerksProgram.GetVendorItemInfo(vendorItemID)` | vendorItemInfo | ✅ | ✅ |  |
| `C_PerksProgram.GetVendorItemInfoRefundTimeLeft(vendorItemID)` | refundTimeRemaining | ✅ | ✅ |  |
| `C_PerksProgram.IsAttackAnimToggleEnabled()` | isAttackAnimToggleEnabled | ✅ | ✅ |  |
| `C_PerksProgram.IsFrozenPerksVendorItem(perksVendorItemID)` | isFrozen | ✅ | ✅ |  |
| `C_PerksProgram.IsMountSpecialAnimToggleEnabled()` | isMountSpecialAnimToggleEnabled | ✅ | ✅ |  |
| `C_PerksProgram.ItemSelectedTelemetry(perksVendorItemID)` |  | ✅ | ✅ |  |
| `C_PerksProgram.PickupPerksVendorItem(perksVendorItemID)` |  | ✅ | ✅ |  |
| `C_PerksProgram.RequestCartCheckout(perksVendorItemIDs)` |  | ✅ | ✅ |  |
| `C_PerksProgram.RequestPendingChestRewards()` |  | ✅ | ✅ |  |
| `C_PerksProgram.RequestPurchase(perksVendorItemID)` |  | ✅ | ✅ |  |
| `C_PerksProgram.RequestRefund(perksVendorItemID)` |  | ✅ | ✅ |  |
| `C_PerksProgram.ResetHeldItemDragAndDrop()` |  | ✅ | ✅ |  |
| `C_PerksProgram.SetFrozenPerksVendorItem()` |  | ✅ | ✅ |  |

### Signatures

#### C_PerksProgram.ClearFrozenPerksVendorItem
```lua
C_PerksProgram.ClearFrozenPerksVendorItem()
```

#### C_PerksProgram.CloseInteraction
```lua
C_PerksProgram.CloseInteraction()
```

#### C_PerksProgram.GetAvailableCategoryIDs
```lua
C_PerksProgram.GetAvailableCategoryIDs() -> categoryIDs: number[]
```

#### C_PerksProgram.GetAvailableVendorItemIDs
```lua
C_PerksProgram.GetAvailableVendorItemIDs() -> vendorItemIDs: number[]
```

#### C_PerksProgram.GetCategoryInfo
```lua
C_PerksProgram.GetCategoryInfo(categoryID: number) -> categoryInfo: PerksVendorCategoryInfo
```
Flags: secret args only when untainted

#### C_PerksProgram.GetCurrencyAmount
```lua
C_PerksProgram.GetCurrencyAmount() -> currencyAmount: number
```

#### C_PerksProgram.GetDraggedPerksVendorItem
```lua
C_PerksProgram.GetDraggedPerksVendorItem() -> perksVendorItemID: number
```

#### C_PerksProgram.GetFrozenPerksVendorItemInfo
```lua
C_PerksProgram.GetFrozenPerksVendorItemInfo() -> vendorItemInfo: PerksVendorItemInfo
```

#### C_PerksProgram.GetPendingChestRewards
```lua
C_PerksProgram.GetPendingChestRewards() -> pendingRewards: PerksProgramPendingChestRewards[]
```

#### C_PerksProgram.GetPerksProgramItemDisplayInfo
```lua
C_PerksProgram.GetPerksProgramItemDisplayInfo(id: number) -> item: PerksProgramItemDisplayInfo
```
Flags: secret args only when untainted

#### C_PerksProgram.GetTimeRemaining
```lua
C_PerksProgram.GetTimeRemaining(vendorItemID: number) -> timeRemaining: time_t
```
Flags: secret args only when untainted

#### C_PerksProgram.GetVendorItemInfo
```lua
C_PerksProgram.GetVendorItemInfo(vendorItemID: number) -> vendorItemInfo: PerksVendorItemInfo
```
Flags: secret args only when untainted

#### C_PerksProgram.GetVendorItemInfoRefundTimeLeft
```lua
C_PerksProgram.GetVendorItemInfoRefundTimeLeft(vendorItemID: number) -> refundTimeRemaining: time_t
```
Flags: secret args only when untainted

#### C_PerksProgram.IsAttackAnimToggleEnabled
```lua
C_PerksProgram.IsAttackAnimToggleEnabled() -> isAttackAnimToggleEnabled: bool
```

#### C_PerksProgram.IsFrozenPerksVendorItem
```lua
C_PerksProgram.IsFrozenPerksVendorItem(perksVendorItemID: number) -> isFrozen: bool
```
Flags: secret args only when untainted

#### C_PerksProgram.IsMountSpecialAnimToggleEnabled
```lua
C_PerksProgram.IsMountSpecialAnimToggleEnabled() -> isMountSpecialAnimToggleEnabled: bool
```

#### C_PerksProgram.ItemSelectedTelemetry
```lua
C_PerksProgram.ItemSelectedTelemetry(perksVendorItemID: number)
```
Flags: secret args only when untainted

#### C_PerksProgram.PickupPerksVendorItem
```lua
C_PerksProgram.PickupPerksVendorItem(perksVendorItemID: number)
```
Flags: secret args only when untainted

#### C_PerksProgram.RequestCartCheckout
```lua
C_PerksProgram.RequestCartCheckout(perksVendorItemIDs: number[])
```
Flags: secret args only when untainted

#### C_PerksProgram.RequestPendingChestRewards
```lua
C_PerksProgram.RequestPendingChestRewards()
```

#### C_PerksProgram.RequestPurchase
```lua
C_PerksProgram.RequestPurchase(perksVendorItemID: number)
```
Flags: secret args only when untainted

#### C_PerksProgram.RequestRefund
```lua
C_PerksProgram.RequestRefund(perksVendorItemID: number)
```
Flags: secret args only when untainted

#### C_PerksProgram.ResetHeldItemDragAndDrop
```lua
C_PerksProgram.ResetHeldItemDragAndDrop()
```

#### C_PerksProgram.SetFrozenPerksVendorItem
```lua
C_PerksProgram.SetFrozenPerksVendorItem()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CHEST_REWARDS_UPDATED_FROM_SERVER` |  | ✅ | ✅ |  |
| `PERKS_PROGRAM_ADD_PENDING_SHOP_ITEM` | vendorItemID | ✅ | ✅ |  |
| `PERKS_PROGRAM_CLOSE` |  | ✅ | ✅ |  |
| `PERKS_PROGRAM_CURRENCY_AWARDED` | value | ✅ | ✅ |  |
| `PERKS_PROGRAM_CURRENCY_REFRESH` | oldValue, newValue | ✅ | ✅ |  |
| `PERKS_PROGRAM_DATA_REFRESH` |  | ✅ | ✅ |  |
| `PERKS_PROGRAM_DATA_SPECIFIC_ITEM_REFRESH` | vendorItemID | ✅ | ✅ |  |
| `PERKS_PROGRAM_DISABLED` |  | ✅ | ✅ |  |
| `PERKS_PROGRAM_OPEN` |  | ✅ | ✅ |  |
| `PERKS_PROGRAM_PURCHASE_CART_SUCCESS` | vendorItemIDs | ✅ | ✅ |  |
| `PERKS_PROGRAM_PURCHASE_SUCCESS` | vendorItemID | ✅ | ✅ |  |
| `PERKS_PROGRAM_REFUND_SUCCESS` | vendorItemID | ✅ | ✅ |  |
| `PERKS_PROGRAM_REMOVE_PENDING_SHOP_ITEM` | vendorItemID | ✅ | ✅ |  |
| `PERKS_PROGRAM_RESULT_ERROR` |  | ✅ | ✅ |  |
| `PERKS_PROGRAM_SET_FROZEN_ITEM` | vendorItemID | ✅ | ✅ |  |

## Tables (enums and structures)

### PerksProgramItemDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `overrideModelSceneID` | number? |  |
| `creatureDisplayInfoID` | number? |  |
| `mainHandItemModifiedAppearanceID` | number? |  |
| `offHandItemModifiedAppearanceID` | number? |  |

### PerksProgramPendingChestRewards (Structure)
| Field | Type | Notes |
|---|---|---|
| `rewardTypeID` | number |  |
| `perksVendorItemID` | number? |  |
| `rewardAmount` | number |  |
| `monthRewarded` | string? |  |
| `activityMonthID` | number |  |
| `thresholdOrderIndex` | number |  |

### PerksVendorCategoryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `displayName` | cstring |  |
| `defaultUIModelSceneID` | number |  |

### PerksVendorItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `perksVendorCategoryID` | number |  |
| `description` | string |  |
| `timeRemaining` | time_t |  |
| `purchased` | bool |  |
| `refundable` | bool |  |
| `subItemsLoaded` | bool |  |
| `isPurchasePending` | bool |  |
| `doesNotExpire` | bool |  |
| `price` | number |  |
| `originalPrice` | number? |  |
| `showSaleBanner` | bool |  |
| `perksVendorItemID` | number |  |
| `itemID` | number |  |
| `iconTexture` | string |  |
| `mountID` | number |  |
| `mountTypeName` | string |  |
| `speciesID` | number |  |
| `transmogSetID` | number |  |
| `itemModifiedAppearanceID` | number |  |
| `subItems` | PerksVendorSubItemInfo[] |  |
| `uiGroupInfo` | PerksVendorItemUIGroupInfo? |  |
| `invType` | string |  |
| `quality` | ItemQuality |  |

### PerksVendorItemUIGroupInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `name` | cstring |  |
| `priority` | number |  |

### PerksVendorSubItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `itemID` | number |  |
| `itemModifiedAppearanceID` | number |  |
| `invType` | string |  |
| `quality` | ItemQuality |  |

