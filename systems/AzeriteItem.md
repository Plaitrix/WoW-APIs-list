# AzeriteItem (`C_AzeriteItem`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AzeriteItem.FindActiveAzeriteItem()` | activeAzeriteItemLocation | ✅ | ✅ |  |
| `C_AzeriteItem.GetAzeriteItemXPInfo(azeriteItemLocation)` | xp, totalLevelXP | ✅ | ✅ |  |
| `C_AzeriteItem.GetPowerLevel(azeriteItemLocation)` | powerLevel | ✅ | ✅ |  |
| `C_AzeriteItem.GetUnlimitedPowerLevel(azeriteItemLocation)` | powerLevel | ✅ | ✅ |  |
| `C_AzeriteItem.HasActiveAzeriteItem()` | hasActiveAzeriteItem | ✅ | ✅ |  |
| `C_AzeriteItem.IsAzeriteItem(itemLocation)` | isAzeriteItem | ✅ | ✅ |  |
| `C_AzeriteItem.IsAzeriteItemAtMaxLevel()` | isAtMax | ✅ | ✅ |  |
| `C_AzeriteItem.IsAzeriteItemByID(itemInfo)` | isAzeriteItem | ✅ | ✅ |  |
| `C_AzeriteItem.IsAzeriteItemEnabled(azeriteItemLocation)` | isEnabled | ✅ | ✅ |  |
| `C_AzeriteItem.IsUnlimitedLevelingUnlocked()` | isUnlimitedLevelingUnlocked | ✅ | ✅ |  |

### Signatures

#### C_AzeriteItem.FindActiveAzeriteItem
```lua
C_AzeriteItem.FindActiveAzeriteItem() -> activeAzeriteItemLocation: ItemLocationMixin
```

#### C_AzeriteItem.GetAzeriteItemXPInfo
```lua
C_AzeriteItem.GetAzeriteItemXPInfo(azeriteItemLocation: ItemLocationMixin) -> xp: number, totalLevelXP: number
```
Flags: secret args only when untainted

#### C_AzeriteItem.GetPowerLevel
```lua
C_AzeriteItem.GetPowerLevel(azeriteItemLocation: ItemLocationMixin) -> powerLevel: number
```
Flags: secret args only when untainted

#### C_AzeriteItem.GetUnlimitedPowerLevel
```lua
C_AzeriteItem.GetUnlimitedPowerLevel(azeriteItemLocation: ItemLocationMixin) -> powerLevel: number
```
Flags: secret args only when untainted

#### C_AzeriteItem.HasActiveAzeriteItem
```lua
C_AzeriteItem.HasActiveAzeriteItem() -> hasActiveAzeriteItem: bool
```

#### C_AzeriteItem.IsAzeriteItem
```lua
C_AzeriteItem.IsAzeriteItem(itemLocation: ItemLocationMixin) -> isAzeriteItem: bool
```
Flags: secret args only when untainted

#### C_AzeriteItem.IsAzeriteItemAtMaxLevel
```lua
C_AzeriteItem.IsAzeriteItemAtMaxLevel() -> isAtMax: bool
```

#### C_AzeriteItem.IsAzeriteItemByID
```lua
C_AzeriteItem.IsAzeriteItemByID(itemInfo: ItemInfo) -> isAzeriteItem: bool
```
Flags: secret args only when untainted

#### C_AzeriteItem.IsAzeriteItemEnabled
```lua
C_AzeriteItem.IsAzeriteItemEnabled(azeriteItemLocation: ItemLocationMixin) -> isEnabled: bool
```
Flags: secret args only when untainted

#### C_AzeriteItem.IsUnlimitedLevelingUnlocked
```lua
C_AzeriteItem.IsUnlimitedLevelingUnlocked() -> isUnlimitedLevelingUnlocked: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AZERITE_ITEM_ENABLED_STATE_CHANGED` | enabled | ✅ | ✅ |  |
| `AZERITE_ITEM_EXPERIENCE_CHANGED` | azeriteItemLocation, oldExperienceAmount, newExperienceAmount | ✅ | ✅ |  |
| `AZERITE_ITEM_POWER_LEVEL_CHANGED` | azeriteItemLocation, oldPowerLevel, newPowerLevel, unlockedEmpoweredItemsInfo, azeriteItemID | ✅ | ✅ |  |

## Tables (enums and structures)

### UnlockedAzeriteEmpoweredItems (Structure)
| Field | Type | Notes |
|---|---|---|
| `unlockedItem` | ItemLocationMixin |  |
| `tierIndex` | luaIndex |  |

