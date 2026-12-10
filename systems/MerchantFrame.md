# MerchantFrame (`C_MerchantFrame`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_MerchantFrame.GetBuybackItemID(buybackSlotIndex)` | buybackItemID | ✅ | ✅ |  |
| `C_MerchantFrame.GetItemInfo(index)` | info | ✅ | ✅ |  |
| `C_MerchantFrame.GetMerchantCurrencies()` | currencies | ✅ | ✅ |  |
| `C_MerchantFrame.GetNumJunkItems()` | numJunkItems | ✅ | ✅ |  |
| `C_MerchantFrame.IsMerchantItemRefundable(index)` | refundable | ✅ | ✅ |  |
| `C_MerchantFrame.IsSellAllJunkEnabled()` | enabled | ✅ | ✅ |  |
| `C_MerchantFrame.SellAllJunkItems()` |  | ✅ | ✅ |  |

### Signatures

#### C_MerchantFrame.GetBuybackItemID
```lua
C_MerchantFrame.GetBuybackItemID(buybackSlotIndex: luaIndex) -> buybackItemID: number
```
Flags: secret args only when untainted

#### C_MerchantFrame.GetItemInfo
```lua
C_MerchantFrame.GetItemInfo(index: luaIndex) -> info: MerchantItemInfo
```
Flags: secret args only when untainted

#### C_MerchantFrame.GetMerchantCurrencies
```lua
C_MerchantFrame.GetMerchantCurrencies() -> currencies: number[]
```

#### C_MerchantFrame.GetNumJunkItems
```lua
C_MerchantFrame.GetNumJunkItems() -> numJunkItems: number
```

#### C_MerchantFrame.IsMerchantItemRefundable
```lua
C_MerchantFrame.IsMerchantItemRefundable(index: luaIndex) -> refundable: bool
```
Flags: secret args only when untainted

#### C_MerchantFrame.IsSellAllJunkEnabled
```lua
C_MerchantFrame.IsSellAllJunkEnabled() -> enabled: bool
```

#### C_MerchantFrame.SellAllJunkItems
```lua
C_MerchantFrame.SellAllJunkItems()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `MERCHANT_CLOSED` |  | ✅ | ✅ |  |
| `MERCHANT_FILTER_ITEM_UPDATE` | itemID | ✅ | ✅ |  |
| `MERCHANT_SHOW` |  | ✅ | ✅ |  |
| `MERCHANT_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### MerchantItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string? |  |
| `texture` | fileID |  |
| `price` | number | default 0 |
| `stackCount` | number | default 0 |
| `numAvailable` | number | default 0 |
| `isPurchasable` | bool | default False |
| `isUsable` | bool | default False |
| `hasExtendedCost` | bool | default False |
| `currencyID` | number? |  |
| `spellID` | number? |  |
| `isQuestStartItem` | bool | default False |

