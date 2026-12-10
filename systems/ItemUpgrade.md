# ItemUpgrade (`C_ItemUpgrade`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ItemUpgrade.CanUpgradeItem(baseItem)` | isValid | ✅ | ✅ |  |
| `C_ItemUpgrade.ClearItemUpgrade()` |  | ✅ | ✅ |  |
| `C_ItemUpgrade.CloseItemUpgrade()` |  | ✅ | ✅ |  |
| `C_ItemUpgrade.GetHighWatermarkForItem(itemInfo)` | characterHighWatermark, accountHighWatermark | ✅ | ✅ |  |
| `C_ItemUpgrade.GetHighWatermarkForSlot(itemRedundancySlot)` | characterHighWatermark, accountHighWatermark | ✅ | ✅ |  |
| `C_ItemUpgrade.GetHighWatermarkSlotForItem(itemInfo)` | itemRedundancySlot | ✅ | ✅ |  |
| `C_ItemUpgrade.GetItemHyperlink()` | link | ✅ | ✅ |  |
| `C_ItemUpgrade.GetItemUpgradeCurrentLevel()` | itemLevel, isPvpItemLevel | ✅ | ✅ |  |
| `C_ItemUpgrade.GetItemUpgradeEffect(effectIndex, [numUpgradeLevels])` | outBaseEffect, outUpgradedEffect | ✅ | ✅ |  |
| `C_ItemUpgrade.GetItemUpgradeItemInfo()` | itemInfo | ✅ | ✅ |  |
| `C_ItemUpgrade.GetItemUpgradePvpItemLevelDeltaValues(numUpgradeLevels)` | currentPvPItemLevel, upgradedPvPItemLevel | ✅ | ✅ |  |
| `C_ItemUpgrade.GetNumItemUpgradeEffects()` | numItemUpgradeEffects | ✅ | ✅ |  |
| `C_ItemUpgrade.IsItemBound()` | isBound | ✅ | ✅ |  |
| `C_ItemUpgrade.SetItemUpgradeFromCursorItem()` |  | ✅ | ✅ |  |
| `C_ItemUpgrade.SetItemUpgradeFromLocation(itemToSet)` |  | ✅ | ✅ |  |
| `C_ItemUpgrade.UpgradeItem(numUpgrades)` |  | ✅ | ✅ |  |

### Signatures

#### C_ItemUpgrade.CanUpgradeItem
```lua
C_ItemUpgrade.CanUpgradeItem(baseItem: ItemLocationMixin) -> isValid: bool
```
Flags: secret args only when untainted

#### C_ItemUpgrade.ClearItemUpgrade
```lua
C_ItemUpgrade.ClearItemUpgrade()
```

#### C_ItemUpgrade.CloseItemUpgrade
```lua
C_ItemUpgrade.CloseItemUpgrade()
```

#### C_ItemUpgrade.GetHighWatermarkForItem
```lua
C_ItemUpgrade.GetHighWatermarkForItem(itemInfo: ItemInfo) -> characterHighWatermark: number, accountHighWatermark: number
```
Flags: secret args only when untainted

#### C_ItemUpgrade.GetHighWatermarkForSlot
```lua
C_ItemUpgrade.GetHighWatermarkForSlot(itemRedundancySlot: number) -> characterHighWatermark: number, accountHighWatermark: number
```
Flags: secret args only when untainted

#### C_ItemUpgrade.GetHighWatermarkSlotForItem
```lua
C_ItemUpgrade.GetHighWatermarkSlotForItem(itemInfo: ItemInfo) -> itemRedundancySlot: number
```
Flags: secret args only when untainted

#### C_ItemUpgrade.GetItemHyperlink
```lua
C_ItemUpgrade.GetItemHyperlink() -> link: cstring
```

#### C_ItemUpgrade.GetItemUpgradeCurrentLevel
```lua
C_ItemUpgrade.GetItemUpgradeCurrentLevel() -> itemLevel: number, isPvpItemLevel: bool
```

#### C_ItemUpgrade.GetItemUpgradeEffect
```lua
C_ItemUpgrade.GetItemUpgradeEffect(effectIndex: number, numUpgradeLevels: number?) -> outBaseEffect: string, outUpgradedEffect: string
```
Flags: secret args only when untainted

#### C_ItemUpgrade.GetItemUpgradeItemInfo
```lua
C_ItemUpgrade.GetItemUpgradeItemInfo() -> itemInfo: ItemUpgradeItemInfo
```

#### C_ItemUpgrade.GetItemUpgradePvpItemLevelDeltaValues
```lua
C_ItemUpgrade.GetItemUpgradePvpItemLevelDeltaValues(numUpgradeLevels: number) -> currentPvPItemLevel: number, upgradedPvPItemLevel: number
```
Flags: secret args only when untainted

#### C_ItemUpgrade.GetNumItemUpgradeEffects
```lua
C_ItemUpgrade.GetNumItemUpgradeEffects() -> numItemUpgradeEffects: number
```

#### C_ItemUpgrade.IsItemBound
```lua
C_ItemUpgrade.IsItemBound() -> isBound: bool
```

#### C_ItemUpgrade.SetItemUpgradeFromCursorItem
```lua
C_ItemUpgrade.SetItemUpgradeFromCursorItem()
```

#### C_ItemUpgrade.SetItemUpgradeFromLocation
```lua
C_ItemUpgrade.SetItemUpgradeFromLocation(itemToSet: ItemLocationMixin)
```
Flags: secret args only when untainted

#### C_ItemUpgrade.UpgradeItem
```lua
C_ItemUpgrade.UpgradeItem(numUpgrades: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ITEM_UPGRADE_FAILED` |  | ✅ | ✅ |  |
| `ITEM_UPGRADE_MASTER_SET_ITEM` |  | ✅ | ✅ |  |
| `ITEM_UPGRADE_MASTER_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### ItemUpgradeCostDiscountInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `isDiscounted` | bool |  |
| `discountHighWatermark` | number |  |
| `isPartialTwoHandDiscount` | bool |  |
| `isAccountWideDiscount` | bool |  |
| `doesCurrentCharacterMeetHighWatermark` | bool | Reflects whether current character meets discount's high watermark, even if discount itself is account-wide |

### ItemUpgradeCurrencyCost (Structure)
| Field | Type | Notes |
|---|---|---|
| `cost` | number |  |
| `currencyID` | number |  |
| `discountInfo` | ItemUpgradeCostDiscountInfo |  |

### ItemUpgradeItemCost (Structure)
| Field | Type | Notes |
|---|---|---|
| `cost` | number |  |
| `itemID` | number |  |
| `discountInfo` | ItemUpgradeCostDiscountInfo |  |

### ItemUpgradeItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `iconID` | number |  |
| `name` | string |  |
| `itemUpgradeable` | bool |  |
| `displayQuality` | number |  |
| `highWatermarkSlot` | number |  |
| `currUpgrade` | number |  |
| `maxUpgrade` | number |  |
| `minItemLevel` | number |  |
| `maxItemLevel` | number |  |
| `upgradeLevelInfos` | ItemUpgradeLevelInfo[] |  |
| `customUpgradeString` | string? |  |
| `upgradeCostTypesForSeason` | ItemUpgradeSeasonalCostType[] |  |

### ItemUpgradeLevelInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `upgradeLevel` | number |  |
| `displayQuality` | number |  |
| `itemLevelIncrement` | number |  |
| `levelStats` | ItemUpgradeStat[] |  |
| `currencyCostsToUpgrade` | ItemUpgradeCurrencyCost[] |  |
| `itemCostsToUpgrade` | ItemUpgradeItemCost[] |  |
| `moneyCost` | WOWMONEY? |  |
| `failureMessage` | string? |  |

### ItemUpgradeSeasonalCostType (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number? |  |
| `currencyID` | number? |  |
| `orderIndex` | number |  |
| `sourceString` | string? |  |

### ItemUpgradeStat (Structure)
| Field | Type | Notes |
|---|---|---|
| `displayString` | string |  |
| `statValue` | number |  |
| `active` | bool |  |

