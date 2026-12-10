# AzeriteEmpoweredItem (`C_AzeriteEmpoweredItem`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AzeriteEmpoweredItem.CanSelectPower(azeriteEmpoweredItemLocation, powerID)` | canSelect | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.ConfirmAzeriteEmpoweredItemRespec(azeriteEmpoweredItemLocation)` |  | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.GetAllTierInfo(azeriteEmpoweredItemLocation)` | tierInfo | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.GetAllTierInfoByItemID(itemInfo, [classID])` | tierInfo | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.GetAzeriteEmpoweredItemRespecCost()` | cost | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.GetPowerInfo(powerID)` | powerInfo | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.GetPowerText(azeriteEmpoweredItemLocation, powerID, level)` | powerText | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.GetSpecsForPower(powerID)` | specInfo | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.HasAnyUnselectedPowers(azeriteEmpoweredItemLocation)` | hasAnyUnselectedPowers | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.HasBeenViewed(azeriteEmpoweredItemLocation)` | hasBeenViewed | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItem(itemLocation)` | isAzeriteEmpoweredItem | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItemByID(itemInfo)` | isAzeriteEmpoweredItem | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.IsAzeritePreviewSourceDisplayable(itemInfo, [classID])` | isAzeritePreviewSourceDisplayable | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.IsHeartOfAzerothEquipped()` | isHeartOfAzerothEquipped | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.IsPowerAvailableForSpec(powerID, specID)` | isPowerAvailableForSpec | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.IsPowerSelected(azeriteEmpoweredItemLocation, powerID)` | isSelected | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.SelectPower(azeriteEmpoweredItemLocation, powerID)` | success | ✅ | ✅ |  |
| `C_AzeriteEmpoweredItem.SetHasBeenViewed(azeriteEmpoweredItemLocation)` |  | ✅ | ✅ |  |

### Signatures

#### C_AzeriteEmpoweredItem.CanSelectPower
```lua
C_AzeriteEmpoweredItem.CanSelectPower(azeriteEmpoweredItemLocation: ItemLocationMixin, powerID: number) -> canSelect: bool
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.ConfirmAzeriteEmpoweredItemRespec
```lua
C_AzeriteEmpoweredItem.ConfirmAzeriteEmpoweredItemRespec(azeriteEmpoweredItemLocation: ItemLocationMixin)
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.GetAllTierInfo
```lua
C_AzeriteEmpoweredItem.GetAllTierInfo(azeriteEmpoweredItemLocation: ItemLocationMixin) -> tierInfo: AzeriteEmpoweredItemTierInfo[]
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.GetAllTierInfoByItemID
```lua
C_AzeriteEmpoweredItem.GetAllTierInfoByItemID(itemInfo: ItemInfo, classID: number?) -> tierInfo: AzeriteEmpoweredItemTierInfo[]
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.GetAzeriteEmpoweredItemRespecCost
```lua
C_AzeriteEmpoweredItem.GetAzeriteEmpoweredItemRespecCost() -> cost: number
```

#### C_AzeriteEmpoweredItem.GetPowerInfo
```lua
C_AzeriteEmpoweredItem.GetPowerInfo(powerID: number) -> powerInfo: AzeriteEmpoweredItemPowerInfo
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.GetPowerText
```lua
C_AzeriteEmpoweredItem.GetPowerText(azeriteEmpoweredItemLocation: ItemLocationMixin, powerID: number, level: AzeritePowerLevel) -> powerText: AzeriteEmpoweredItemPowerText
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.GetSpecsForPower
```lua
C_AzeriteEmpoweredItem.GetSpecsForPower(powerID: number) -> specInfo: AzeriteSpecInfo[]
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.HasAnyUnselectedPowers
```lua
C_AzeriteEmpoweredItem.HasAnyUnselectedPowers(azeriteEmpoweredItemLocation: ItemLocationMixin) -> hasAnyUnselectedPowers: bool
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.HasBeenViewed
```lua
C_AzeriteEmpoweredItem.HasBeenViewed(azeriteEmpoweredItemLocation: ItemLocationMixin) -> hasBeenViewed: bool
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItem
```lua
C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItem(itemLocation: ItemLocationMixin) -> isAzeriteEmpoweredItem: bool
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItemByID
```lua
C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItemByID(itemInfo: ItemInfo) -> isAzeriteEmpoweredItem: bool
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.IsAzeritePreviewSourceDisplayable
```lua
C_AzeriteEmpoweredItem.IsAzeritePreviewSourceDisplayable(itemInfo: ItemInfo, classID: number?) -> isAzeritePreviewSourceDisplayable: bool
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.IsHeartOfAzerothEquipped
```lua
C_AzeriteEmpoweredItem.IsHeartOfAzerothEquipped() -> isHeartOfAzerothEquipped: bool
```

#### C_AzeriteEmpoweredItem.IsPowerAvailableForSpec
```lua
C_AzeriteEmpoweredItem.IsPowerAvailableForSpec(powerID: number, specID: number) -> isPowerAvailableForSpec: bool
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.IsPowerSelected
```lua
C_AzeriteEmpoweredItem.IsPowerSelected(azeriteEmpoweredItemLocation: ItemLocationMixin, powerID: number) -> isSelected: bool
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.SelectPower
```lua
C_AzeriteEmpoweredItem.SelectPower(azeriteEmpoweredItemLocation: ItemLocationMixin, powerID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_AzeriteEmpoweredItem.SetHasBeenViewed
```lua
C_AzeriteEmpoweredItem.SetHasBeenViewed(azeriteEmpoweredItemLocation: ItemLocationMixin)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AZERITE_EMPOWERED_ITEM_EQUIPPED_STATUS_CHANGED` | isHeartEquipped | ✅ | ✅ |  |
| `AZERITE_EMPOWERED_ITEM_SELECTION_UPDATED` | azeriteEmpoweredItemLocation | ✅ | ✅ |  |

## Tables (enums and structures)

### AzeriteEmpoweredItemPowerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `azeritePowerID` | number |  |
| `spellID` | number |  |

### AzeriteEmpoweredItemPowerText (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `description` | string |  |

### AzeriteEmpoweredItemTierInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `azeritePowerIDs` | number[] |  |
| `unlockLevel` | number |  |

### AzeritePowerLevel (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Base` | AzeritePowerLevel | = 0 |
| `Upgraded` | AzeritePowerLevel | = 1 |
| `Downgraded` | AzeritePowerLevel | = 2 |

### AzeriteSpecInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `classID` | number |  |
| `specID` | number |  |

