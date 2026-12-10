# PaperDollInfo (`C_PaperDollInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PaperDollInfo.AmmoNeeded()` | ammoNeeded | ✅ | ✅ |  |
| `C_PaperDollInfo.CanAutoEquipCursorItem()` | canAutoEquip | ✅ | ✅ |  |
| `C_PaperDollInfo.CancelTemporaryEnchantment(slot)` |  | ✅ | ✅ | restricted |
| `C_PaperDollInfo.CursorCanGoInSlot(slotIndex)` | canOccupySlot | ✅ | ✅ |  |
| `C_PaperDollInfo.GetArmorEffectiveness(armor, attackerLevel)` | effectiveness | ✅ | ✅ |  |
| `C_PaperDollInfo.GetArmorEffectivenessAgainstTarget(armor)` | effectiveness | ✅ | ✅ |  |
| `C_PaperDollInfo.GetInspectAzeriteItemEmpoweredChoices(unit, equipmentSlotIndex)` | azeritePowerIDs | ✅ | ✅ |  |
| `C_PaperDollInfo.GetInspectGuildInfo(unitString)` | achievementPoints, numMembers, guildName, realmName | ✅ | ✅ |  |
| `C_PaperDollInfo.GetInspectItemLevel(unit)` | equippedItemLevel | ✅ | ✅ |  |
| `C_PaperDollInfo.GetInspectRatedBGBlitzData()` | ratedBGBlitzData | ✅ | ✅ |  |
| `C_PaperDollInfo.GetInspectRatedBGData()` | ratedBGData | ✅ | ✅ |  |
| `C_PaperDollInfo.GetInspectRatedSoloShuffleData()` | ratedSoloShuffleData | ✅ | ✅ |  |
| `C_PaperDollInfo.GetInventorySlotInfo(slotName)` | invSlot, slotTexture, checkRelic | ✅ | ✅ |  |
| `C_PaperDollInfo.GetInventorySlotInfoForInvSlot(invSlotValue)` | invSlot, slotTexture, checkRelic, slotName | ✅ | ✅ |  |
| `C_PaperDollInfo.GetMinItemLevel()` | minItemLevel | ✅ | ✅ |  |
| `C_PaperDollInfo.GetStaggerPercentage(unit)` | stagger, staggerAgainstTarget | ✅ | ✅ |  |
| `C_PaperDollInfo.GetTemporaryEnchantmentInfo(slot)` | enchantInfo | ✅ | ✅ |  |
| `C_PaperDollInfo.IsInventorySlotEnabled(slotName)` | isEnabled | ✅ | ✅ |  |
| `C_PaperDollInfo.IsRangedSlotShown()` | isShown | ✅ | ✅ |  |
| `C_PaperDollInfo.OffhandHasShield()` | offhandHasShield | ✅ | ✅ |  |
| `C_PaperDollInfo.OffhandHasWeapon()` | offhandHasWeapon | ✅ | ✅ |  |

### Signatures

#### C_PaperDollInfo.AmmoNeeded
```lua
C_PaperDollInfo.AmmoNeeded() -> ammoNeeded: bool
```

#### C_PaperDollInfo.CanAutoEquipCursorItem
```lua
C_PaperDollInfo.CanAutoEquipCursorItem() -> canAutoEquip: bool
```

#### C_PaperDollInfo.CancelTemporaryEnchantment
> Cancels active temporary enchantments on inventory slot items. Imbue enchants take priority over temporary enchants.
```lua
C_PaperDollInfo.CancelTemporaryEnchantment(slot: LuaInventorySlot)
```
Flags: restricted, secret args only when untainted

#### C_PaperDollInfo.CursorCanGoInSlot
```lua
C_PaperDollInfo.CursorCanGoInSlot(slotIndex: luaIndex) -> canOccupySlot: bool
```
Flags: secret args only when untainted

#### C_PaperDollInfo.GetArmorEffectiveness
```lua
C_PaperDollInfo.GetArmorEffectiveness(armor: number, attackerLevel: number) -> effectiveness: number
```
Flags: secret args only when untainted

#### C_PaperDollInfo.GetArmorEffectivenessAgainstTarget
```lua
C_PaperDollInfo.GetArmorEffectivenessAgainstTarget(armor: number) -> effectiveness: number?
```
Flags: secret args only when untainted

#### C_PaperDollInfo.GetInspectAzeriteItemEmpoweredChoices
```lua
C_PaperDollInfo.GetInspectAzeriteItemEmpoweredChoices(unit: UnitToken, equipmentSlotIndex: luaIndex) -> azeritePowerIDs: number[]
```
Flags: secret args only when untainted

#### C_PaperDollInfo.GetInspectGuildInfo
```lua
C_PaperDollInfo.GetInspectGuildInfo(unitString: string) -> achievementPoints: number, numMembers: number, guildName: string, realmName: string
```
Flags: secret args only when untainted

#### C_PaperDollInfo.GetInspectItemLevel
```lua
C_PaperDollInfo.GetInspectItemLevel(unit: UnitToken) -> equippedItemLevel: number
```
Flags: secret args only when untainted

#### C_PaperDollInfo.GetInspectRatedBGBlitzData
```lua
C_PaperDollInfo.GetInspectRatedBGBlitzData() -> ratedBGBlitzData: InspectPVPData
```

#### C_PaperDollInfo.GetInspectRatedBGData
```lua
C_PaperDollInfo.GetInspectRatedBGData() -> ratedBGData: InspectRatedBGData
```

#### C_PaperDollInfo.GetInspectRatedSoloShuffleData
```lua
C_PaperDollInfo.GetInspectRatedSoloShuffleData() -> ratedSoloShuffleData: InspectPVPData
```

#### C_PaperDollInfo.GetInventorySlotInfo
```lua
C_PaperDollInfo.GetInventorySlotInfo(slotName: cstring) -> invSlot: number, slotTexture: fileID, checkRelic: bool
```
Flags: secret args only when untainted

#### C_PaperDollInfo.GetInventorySlotInfoForInvSlot
```lua
C_PaperDollInfo.GetInventorySlotInfoForInvSlot(invSlotValue: number) -> invSlot: number, slotTexture: fileID, checkRelic: bool, slotName: cstring
```
Flags: secret args only when untainted

#### C_PaperDollInfo.GetMinItemLevel
```lua
C_PaperDollInfo.GetMinItemLevel() -> minItemLevel: number?
```

#### C_PaperDollInfo.GetStaggerPercentage
```lua
C_PaperDollInfo.GetStaggerPercentage(unit: UnitToken) -> stagger: number, staggerAgainstTarget: number?
```
Flags: secret args only when untainted

#### C_PaperDollInfo.GetTemporaryEnchantmentInfo
> Queries information about active temporary enchants on inventory slot items. Imbue enchants take priority over temporary enchants.
```lua
C_PaperDollInfo.GetTemporaryEnchantmentInfo(slot: LuaInventorySlot) -> enchantInfo: TemporaryItemEnchantInfo
```
Flags: secret args only when untainted

#### C_PaperDollInfo.IsInventorySlotEnabled
```lua
C_PaperDollInfo.IsInventorySlotEnabled(slotName: stringView) -> isEnabled: bool
```
Flags: secret args only when untainted

#### C_PaperDollInfo.IsRangedSlotShown
```lua
C_PaperDollInfo.IsRangedSlotShown() -> isShown: bool
```

#### C_PaperDollInfo.OffhandHasShield
```lua
C_PaperDollInfo.OffhandHasShield() -> offhandHasShield: bool
```

#### C_PaperDollInfo.OffhandHasWeapon
```lua
C_PaperDollInfo.OffhandHasWeapon() -> offhandHasWeapon: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AVOIDANCE_UPDATE` |  | ✅ | ✅ |  |
| `CHARACTER_POINTS_CHANGED` | change | ✅ | ✅ |  |
| `CHARACTER_UPGRADE_SPELL_TIER_SET` | tierIndex | ✅ | ✅ |  |
| `COMBAT_RATING_UPDATE` |  | ✅ | ✅ |  |
| `DISABLE_XP_GAIN` |  | ✅ | ✅ |  |
| `ENABLE_XP_GAIN` |  | ✅ | ✅ |  |
| `EQUIP_BIND_CONFIRM` | slot, itemLocation | ✅ | ✅ |  |
| `INSPECT_HONOR_UPDATE` |  | ✅ | ✅ |  |
| `INSPECT_READY` | inspecteeGUID | ✅ | ✅ |  |
| `LIFESTEAL_UPDATE` |  | ✅ | ✅ |  |
| `MASTERY_UPDATE` |  | ✅ | ✅ |  |
| `PET_STATS_UPDATE` |  | ✅ | ✅ |  |
| `PLAYER_AVG_ITEM_LEVEL_UPDATE` |  | ✅ | ✅ |  |
| `PLAYER_EQUIPMENT_CHANGED` | equipmentSlot, hasCurrent | ✅ | ✅ |  |
| `PROFESSION_EQUIPMENT_CHANGED` | skillLineID, isTool | ✅ | ✅ |  |
| `PVP_POWER_UPDATE` |  | ✅ | ✅ |  |
| `SPEED_UPDATE` |  | ✅ | ✅ |  |
| `SPELL_POWER_CHANGED` |  | ✅ | ✅ |  |
| `STURDINESS_UPDATE` |  | ✅ | ✅ |  |
| `UPDATE_FACTION` |  | ✅ | ✅ |  |
| `UPDATE_INVENTORY_ALERTS` |  | ✅ | ✅ |  |
| `UPDATE_INVENTORY_DURABILITY` |  | ✅ | ✅ |  |
| `WEAPON_SLOT_CHANGED` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### InspectGuildInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `achievementPoints` | number |  |
| `numMembers` | number |  |
| `guildName` | string |  |
| `realmName` | string |  |

### InspectPVPData (Structure)
| Field | Type | Notes |
|---|---|---|
| `rating` | number |  |
| `gamesWon` | number |  |
| `gamesPlayed` | number |  |
| `roundsWon` | number |  |
| `roundsPlayed` | number |  |

### InspectRatedBGData (Structure)
| Field | Type | Notes |
|---|---|---|
| `rating` | number |  |
| `played` | number |  |
| `won` | number |  |

### TemporaryItemEnchantInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `enchantID` | number |  |
| `remainingTimeMs` | number |  |
| `chargesRemaining` | number |  |
| `hasExpirationTime` | bool |  |

