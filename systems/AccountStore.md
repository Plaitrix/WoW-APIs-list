# AccountStore (`C_AccountStore`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AccountStore.BeginPurchase(itemID)` | purchaseStarted | ✅ | ✅ |  |
| `C_AccountStore.GetCategories(storeFrontID)` | categories | ✅ | ✅ |  |
| `C_AccountStore.GetCategoryInfo(categoryID)` | info | ✅ | ✅ |  |
| `C_AccountStore.GetCategoryItems(categoryID)` | itemIDs | ✅ | ✅ |  |
| `C_AccountStore.GetCurrencyAvailable(currencyID)` | amount | ✅ | ✅ |  |
| `C_AccountStore.GetCurrencyIDForStore(storeFrontID)` | currencyID | ✅ | ✅ |  |
| `C_AccountStore.GetCurrencyInfo(currencyID)` | info | ✅ | ✅ |  |
| `C_AccountStore.GetItemInfo(itemID)` | info | ✅ | ✅ |  |
| `C_AccountStore.GetStoreFrontState(storeFrontID)` | state | ✅ | ✅ |  |
| `C_AccountStore.RefundItem(itemID)` | refundStarted | ✅ | ✅ |  |
| `C_AccountStore.RequestStoreFrontInfoUpdate(storeFrontID)` |  | ✅ | ✅ |  |

### Signatures

#### C_AccountStore.BeginPurchase
```lua
C_AccountStore.BeginPurchase(itemID: number) -> purchaseStarted: bool
```
Flags: secret args only when untainted

#### C_AccountStore.GetCategories
```lua
C_AccountStore.GetCategories(storeFrontID: number) -> categories: number[]
```
Flags: secret args only when untainted

#### C_AccountStore.GetCategoryInfo
```lua
C_AccountStore.GetCategoryInfo(categoryID: number) -> info: AccountStoreCategoryInfo
```
Flags: secret args only when untainted

#### C_AccountStore.GetCategoryItems
```lua
C_AccountStore.GetCategoryItems(categoryID: number) -> itemIDs: number[]
```
Flags: secret args only when untainted

#### C_AccountStore.GetCurrencyAvailable
```lua
C_AccountStore.GetCurrencyAvailable(currencyID: number) -> amount: number
```
Flags: secret args only when untainted

#### C_AccountStore.GetCurrencyIDForStore
```lua
C_AccountStore.GetCurrencyIDForStore(storeFrontID: number) -> currencyID: number?
```
Flags: secret args only when untainted

#### C_AccountStore.GetCurrencyInfo
```lua
C_AccountStore.GetCurrencyInfo(currencyID: number) -> info: AccountStoreCurrencyInfo
```
Flags: secret args only when untainted

#### C_AccountStore.GetItemInfo
```lua
C_AccountStore.GetItemInfo(itemID: number) -> info: AccountStoreItemInfo?
```
Flags: secret args only when untainted

#### C_AccountStore.GetStoreFrontState
```lua
C_AccountStore.GetStoreFrontState(storeFrontID: number) -> state: AccountStoreState
```
Flags: secret args only when untainted

#### C_AccountStore.RefundItem
```lua
C_AccountStore.RefundItem(itemID: number) -> refundStarted: bool
```
Flags: secret args only when untainted

#### C_AccountStore.RequestStoreFrontInfoUpdate
```lua
C_AccountStore.RequestStoreFrontInfoUpdate(storeFrontID: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACCOUNT_STORE_CURRENCY_AVAILABLE_UPDATED` | currencyID | ✅ | ✅ |  |
| `ACCOUNT_STORE_FRONT_UPDATED` | storeFrontID | ✅ | ✅ |  |
| `ACCOUNT_STORE_ITEM_INFO_UPDATED` | itemID | ✅ | ✅ |  |
| `ACCOUNT_STORE_TRANSACTION_ERROR` | result | ✅ | ✅ |  |
| `STORE_FRONT_STATE_UPDATED` | storeFrontID | ✅ | ✅ |  |

## Tables (enums and structures)

### AccountStoreCategoryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `name` | cstring |  |
| `type` | AccountStoreCategoryType |  |
| `icon` | fileID |  |

### AccountStoreCurrencyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `amount` | number |  |
| `maxQuantity` | number? |  |
| `name` | cstring |  |
| `icon` | fileID |  |

### AccountStoreItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `status` | AccountStoreItemStatus |  |
| `mode` | AccountStoreItemMode |  |
| `currencyID` | number |  |
| `flags` | AccountStoreItemFlag |  |
| `customUIModelSceneID` | number? |  |
| `name` | cstring |  |
| `description` | cstring? |  |
| `price` | number |  |
| `nonrefundable` | bool |  |
| `creatureDisplayID` | number? |  |
| `transmogSetID` | number? |  |
| `displayIcon` | fileID? |  |
| `refundSecondsRemaining` | time_t? |  |

