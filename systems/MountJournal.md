# MountJournal (`C_MountJournal`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_MountJournal.ApplyMountEquipment(itemLocation)` | canContinue | ✅ | ✅ |  |
| `C_MountJournal.AreMountEquipmentEffectsSuppressed()` | areEffectsSuppressed | ✅ | ✅ |  |
| `C_MountJournal.ClearFanfare(mountID)` |  | ✅ | ✅ |  |
| `C_MountJournal.ClearRecentFanfares()` |  | ✅ | ✅ |  |
| `C_MountJournal.Dismiss()` |  | ✅ | ✅ |  |
| `C_MountJournal.GetAllCreatureDisplayIDsForMountID(mountID)` | creatureDisplayIDs | ✅ | ✅ |  |
| `C_MountJournal.GetAppliedMountEquipmentID()` | itemID | ✅ | ✅ |  |
| `C_MountJournal.GetCollectedDragonridingMounts()` | mountIDs | ✅ | ✅ |  |
| `C_MountJournal.GetCollectedFilterSetting(filterIndex)` | isChecked | ✅ | ✅ |  |
| `C_MountJournal.GetDisplayedMountAllCreatureDisplayInfo(mountIndex)` | allDisplayInfo | ✅ | ✅ |  |
| `C_MountJournal.GetDisplayedMountID(displayIndex)` | mountID | ✅ | ✅ |  |
| `C_MountJournal.GetDisplayedMountInfo(displayIndex)` | name, spellID, icon, isActive, isUsable, sourceType, isFavorite, isFactionSpecific, faction, shouldHideOnChar, isCollected, mountID, isSteadyFlight | ✅ | ✅ |  |
| `C_MountJournal.GetDisplayedMountInfoExtra(mountIndex)` | creatureDisplayInfoID, description, source, isSelfMount, mountTypeID, uiModelSceneID, animID, spellVisualKitID, disablePlayerMountPreview | ✅ | ✅ |  |
| `C_MountJournal.GetDynamicFlightModeSpellID()` | spellID | ✅ | ✅ |  |
| `C_MountJournal.GetIsFavorite(mountIndex)` | isFavorite, canSetFavorite | ✅ | ✅ |  |
| `C_MountJournal.GetMountAllCreatureDisplayInfoByID(mountID)` | allDisplayInfo | ✅ | ✅ |  |
| `C_MountJournal.GetMountEquipmentUnlockLevel()` | level | ✅ | ✅ |  |
| `C_MountJournal.GetMountFromItem(itemID)` | mountID | ✅ | ✅ |  |
| `C_MountJournal.GetMountFromSpell(spellID)` | mountID | ✅ | ✅ | secret args ok |
| `C_MountJournal.GetMountIDs()` | mountIDs | ✅ | ✅ |  |
| `C_MountJournal.GetMountInfoByID(mountID)` | name, spellID, icon, isActive, isUsable, sourceType, isFavorite, isFactionSpecific, faction, shouldHideOnChar, isCollected, mountID, isSteadyFlight | ✅ | ✅ |  |
| `C_MountJournal.GetMountInfoExtraByID(mountID)` | creatureDisplayInfoID, description, source, isSelfMount, mountTypeID, uiModelSceneID, animID, spellVisualKitID, disablePlayerMountPreview | ✅ | ✅ |  |
| `C_MountJournal.GetMountLink(spellID)` | mountCreatureDisplayInfoLink | ✅ | ✅ |  |
| `C_MountJournal.GetMountUsabilityByID(mountID, checkIndoors)` | isUsable, useError | ✅ | ✅ |  |
| `C_MountJournal.GetNumDisplayedMounts()` | numMounts | ✅ | ✅ |  |
| `C_MountJournal.GetNumMounts()` | numMounts | ✅ | ✅ |  |
| `C_MountJournal.GetNumMountsNeedingFanfare()` | numMountsNeedingFanfare | ✅ | ✅ |  |
| `C_MountJournal.HasDisplayableMount()` | hasMount | ✅ | ✅ |  |
| `C_MountJournal.IsDragonridingUnlocked()` | isUnlocked | ✅ | ✅ |  |
| `C_MountJournal.IsItemMountEquipment(itemLocation)` | isMountEquipment | ✅ | ✅ |  |
| `C_MountJournal.IsMountEquipmentApplied()` | isApplied | ✅ | ✅ |  |
| `C_MountJournal.IsSourceChecked(filterIndex)` | isChecked | ✅ | ✅ |  |
| `C_MountJournal.IsTypeChecked(filterIndex)` | isChecked | ✅ | ✅ |  |
| `C_MountJournal.IsUsingDefaultFilters()` | isUsingDefaultFilters | ✅ | ✅ |  |
| `C_MountJournal.IsValidSourceFilter(filterIndex)` | isValid | ✅ | ✅ |  |
| `C_MountJournal.IsValidTypeFilter(filterIndex)` | isValid | ✅ | ✅ |  |
| `C_MountJournal.MountEquipmentAvailable()` | isMountEquipmentAvailable | ✅ | ✅ |  |
| `C_MountJournal.NeedsFanfare(mountID)` | needsFanfare | ✅ | ✅ |  |
| `C_MountJournal.Pickup(displayIndex)` |  | ✅ | ✅ |  |
| `C_MountJournal.PickupDynamicFlightMode()` |  | ✅ | ✅ |  |
| `C_MountJournal.SetAllSourceFilters(isChecked)` |  | ✅ | ✅ |  |
| `C_MountJournal.SetAllTypeFilters(isChecked)` |  | ✅ | ✅ |  |
| `C_MountJournal.SetCollectedFilterSetting(filterIndex, isChecked)` |  | ✅ | ✅ |  |
| `C_MountJournal.SetDefaultFilters()` |  | ✅ | ✅ |  |
| `C_MountJournal.SetIsFavorite(mountIndex, isFavorite)` |  | ✅ | ✅ |  |
| `C_MountJournal.SetSearch(searchValue)` |  | ✅ | ✅ |  |
| `C_MountJournal.SetSourceFilter(filterIndex, isChecked)` |  | ✅ | ✅ |  |
| `C_MountJournal.SetTypeFilter(filterIndex, isChecked)` |  | ✅ | ✅ |  |
| `C_MountJournal.SummonByID(mountID)` |  | ✅ | ✅ |  |
| `C_MountJournal.SwapDynamicFlightMode()` |  | ✅ | ✅ |  |

### Signatures

#### C_MountJournal.ApplyMountEquipment
```lua
C_MountJournal.ApplyMountEquipment(itemLocation: ItemLocationMixin) -> canContinue: bool
```
Flags: secret args only when untainted

#### C_MountJournal.AreMountEquipmentEffectsSuppressed
```lua
C_MountJournal.AreMountEquipmentEffectsSuppressed() -> areEffectsSuppressed: bool
```

#### C_MountJournal.ClearFanfare
```lua
C_MountJournal.ClearFanfare(mountID: number)
```
Flags: secret args only when untainted

#### C_MountJournal.ClearRecentFanfares
```lua
C_MountJournal.ClearRecentFanfares()
```

#### C_MountJournal.Dismiss
```lua
C_MountJournal.Dismiss()
```

#### C_MountJournal.GetAllCreatureDisplayIDsForMountID
```lua
C_MountJournal.GetAllCreatureDisplayIDsForMountID(mountID: number) -> creatureDisplayIDs: number[]
```
Flags: secret args only when untainted

#### C_MountJournal.GetAppliedMountEquipmentID
```lua
C_MountJournal.GetAppliedMountEquipmentID() -> itemID: number?
```

#### C_MountJournal.GetCollectedDragonridingMounts
```lua
C_MountJournal.GetCollectedDragonridingMounts() -> mountIDs: number[]
```

#### C_MountJournal.GetCollectedFilterSetting
```lua
C_MountJournal.GetCollectedFilterSetting(filterIndex: luaIndex) -> isChecked: bool
```
Flags: secret args only when untainted

#### C_MountJournal.GetDisplayedMountAllCreatureDisplayInfo
```lua
C_MountJournal.GetDisplayedMountAllCreatureDisplayInfo(mountIndex: luaIndex) -> allDisplayInfo: MountCreatureDisplayInfo[]
```
Flags: secret args only when untainted

#### C_MountJournal.GetDisplayedMountID
```lua
C_MountJournal.GetDisplayedMountID(displayIndex: luaIndex) -> mountID: number
```
Flags: secret args only when untainted

#### C_MountJournal.GetDisplayedMountInfo
```lua
C_MountJournal.GetDisplayedMountInfo(displayIndex: luaIndex) -> name: cstring, spellID: number, icon: fileID, isActive: bool, isUsable: bool, sourceType: number, isFavorite: bool, isFactionSpecific: bool, faction: PvPFaction?, shouldHideOnChar: bool, isCollected: bool, mountID: number, isSteadyFlight: bool
```
Flags: secret args only when untainted

#### C_MountJournal.GetDisplayedMountInfoExtra
```lua
C_MountJournal.GetDisplayedMountInfoExtra(mountIndex: luaIndex) -> creatureDisplayInfoID: number?, description: cstring, source: cstring, isSelfMount: bool, mountTypeID: number, uiModelSceneID: number, animID: number, spellVisualKitID: number, disablePlayerMountPreview: bool
```
Flags: secret args only when untainted

#### C_MountJournal.GetDynamicFlightModeSpellID
```lua
C_MountJournal.GetDynamicFlightModeSpellID() -> spellID: number
```

#### C_MountJournal.GetIsFavorite
```lua
C_MountJournal.GetIsFavorite(mountIndex: luaIndex) -> isFavorite: bool, canSetFavorite: bool
```
Flags: secret args only when untainted

#### C_MountJournal.GetMountAllCreatureDisplayInfoByID
```lua
C_MountJournal.GetMountAllCreatureDisplayInfoByID(mountID: number) -> allDisplayInfo: MountCreatureDisplayInfo[]
```
Flags: secret args only when untainted

#### C_MountJournal.GetMountEquipmentUnlockLevel
```lua
C_MountJournal.GetMountEquipmentUnlockLevel() -> level: number
```

#### C_MountJournal.GetMountFromItem
```lua
C_MountJournal.GetMountFromItem(itemID: number) -> mountID: number?
```
Flags: secret args only when untainted

#### C_MountJournal.GetMountFromSpell
```lua
C_MountJournal.GetMountFromSpell(spellID: SpellIdentifier) -> mountID: number?
```
Flags: secret args ok

#### C_MountJournal.GetMountIDs
```lua
C_MountJournal.GetMountIDs() -> mountIDs: number[]
```

#### C_MountJournal.GetMountInfoByID
```lua
C_MountJournal.GetMountInfoByID(mountID: number) -> name: cstring, spellID: number, icon: fileID, isActive: bool, isUsable: bool, sourceType: number, isFavorite: bool, isFactionSpecific: bool, faction: PvPFaction?, shouldHideOnChar: bool, isCollected: bool, mountID: number, isSteadyFlight: bool
```
Flags: secret args only when untainted

#### C_MountJournal.GetMountInfoExtraByID
```lua
C_MountJournal.GetMountInfoExtraByID(mountID: number) -> creatureDisplayInfoID: number?, description: cstring, source: cstring, isSelfMount: bool, mountTypeID: number, uiModelSceneID: number, animID: number, spellVisualKitID: number, disablePlayerMountPreview: bool
```
Flags: secret args only when untainted

#### C_MountJournal.GetMountLink
```lua
C_MountJournal.GetMountLink(spellID: number) -> mountCreatureDisplayInfoLink: string?
```
Flags: secret args only when untainted

#### C_MountJournal.GetMountUsabilityByID
```lua
C_MountJournal.GetMountUsabilityByID(mountID: number, checkIndoors: bool) -> isUsable: bool, useError: cstring?
```
Flags: secret args only when untainted

#### C_MountJournal.GetNumDisplayedMounts
```lua
C_MountJournal.GetNumDisplayedMounts() -> numMounts: number
```

#### C_MountJournal.GetNumMounts
```lua
C_MountJournal.GetNumMounts() -> numMounts: number
```

#### C_MountJournal.GetNumMountsNeedingFanfare
```lua
C_MountJournal.GetNumMountsNeedingFanfare() -> numMountsNeedingFanfare: number
```

#### C_MountJournal.HasDisplayableMount
```lua
C_MountJournal.HasDisplayableMount() -> hasMount: bool
```

#### C_MountJournal.IsDragonridingUnlocked
> Returns whether the player has unlocked the ability to switch between Skyriding and steady flight styles for flying mounts .
```lua
C_MountJournal.IsDragonridingUnlocked() -> isUnlocked: bool
```

#### C_MountJournal.IsItemMountEquipment
> Determines if the item is mount equipment based on its class and subclass.
```lua
C_MountJournal.IsItemMountEquipment(itemLocation: ItemLocationMixin) -> isMountEquipment: bool
```
Flags: secret args only when untainted

#### C_MountJournal.IsMountEquipmentApplied
```lua
C_MountJournal.IsMountEquipmentApplied() -> isApplied: bool
```

#### C_MountJournal.IsSourceChecked
```lua
C_MountJournal.IsSourceChecked(filterIndex: luaIndex) -> isChecked: bool
```
Flags: secret args only when untainted

#### C_MountJournal.IsTypeChecked
```lua
C_MountJournal.IsTypeChecked(filterIndex: luaIndex) -> isChecked: bool
```
Flags: secret args only when untainted

#### C_MountJournal.IsUsingDefaultFilters
```lua
C_MountJournal.IsUsingDefaultFilters() -> isUsingDefaultFilters: bool
```

#### C_MountJournal.IsValidSourceFilter
```lua
C_MountJournal.IsValidSourceFilter(filterIndex: luaIndex) -> isValid: bool
```
Flags: secret args only when untainted

#### C_MountJournal.IsValidTypeFilter
```lua
C_MountJournal.IsValidTypeFilter(filterIndex: luaIndex) -> isValid: bool
```
Flags: secret args only when untainted

#### C_MountJournal.MountEquipmentAvailable
```lua
C_MountJournal.MountEquipmentAvailable() -> isMountEquipmentAvailable: bool
```

#### C_MountJournal.NeedsFanfare
```lua
C_MountJournal.NeedsFanfare(mountID: number) -> needsFanfare: bool
```
Flags: secret args only when untainted

#### C_MountJournal.Pickup
```lua
C_MountJournal.Pickup(displayIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_MountJournal.PickupDynamicFlightMode
```lua
C_MountJournal.PickupDynamicFlightMode()
```

#### C_MountJournal.SetAllSourceFilters
```lua
C_MountJournal.SetAllSourceFilters(isChecked: bool)
```
Flags: secret args only when untainted

#### C_MountJournal.SetAllTypeFilters
```lua
C_MountJournal.SetAllTypeFilters(isChecked: bool)
```
Flags: secret args only when untainted

#### C_MountJournal.SetCollectedFilterSetting
```lua
C_MountJournal.SetCollectedFilterSetting(filterIndex: luaIndex, isChecked: bool)
```
Flags: secret args only when untainted

#### C_MountJournal.SetDefaultFilters
```lua
C_MountJournal.SetDefaultFilters()
```

#### C_MountJournal.SetIsFavorite
```lua
C_MountJournal.SetIsFavorite(mountIndex: luaIndex, isFavorite: bool)
```
Flags: secret args only when untainted

#### C_MountJournal.SetSearch
```lua
C_MountJournal.SetSearch(searchValue: cstring)
```
Flags: secret args only when untainted

#### C_MountJournal.SetSourceFilter
```lua
C_MountJournal.SetSourceFilter(filterIndex: luaIndex, isChecked: bool)
```
Flags: secret args only when untainted

#### C_MountJournal.SetTypeFilter
```lua
C_MountJournal.SetTypeFilter(filterIndex: luaIndex, isChecked: bool)
```
Flags: secret args only when untainted

#### C_MountJournal.SummonByID
```lua
C_MountJournal.SummonByID(mountID: number)
```
Flags: secret args only when untainted

#### C_MountJournal.SwapDynamicFlightMode
```lua
C_MountJournal.SwapDynamicFlightMode()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `MOUNT_EQUIPMENT_APPLY_RESULT` | success | ✅ | ✅ |  |
| `MOUNT_JOURNAL_SEARCH_UPDATED` |  | ✅ | ✅ |  |
| `MOUNT_JOURNAL_USABILITY_CHANGED` |  | ✅ | ✅ |  |
| `NEW_MOUNT_ADDED` | mountID | ✅ | ✅ |  |

## Tables (enums and structures)

### MountCreatureDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `creatureDisplayID` | number |  |
| `isVisible` | bool |  |

### MountInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `spellID` | number |  |
| `icon` | fileID |  |
| `isActive` | bool |  |
| `isUsable` | bool |  |
| `sourceType` | number |  |
| `isFavorite` | bool |  |
| `isFactionSpecific` | bool |  |
| `faction` | PvPFaction? |  |
| `shouldHideOnChar` | bool |  |
| `isCollected` | bool |  |
| `mountID` | number |  |
| `isSteadyFlight` | bool |  |

### MountInfoExtra (Structure)
| Field | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | number? |  |
| `description` | cstring |  |
| `source` | cstring |  |
| `isSelfMount` | bool |  |
| `mountTypeID` | number |  |
| `uiModelSceneID` | number |  |
| `animID` | number |  |
| `spellVisualKitID` | number |  |
| `disablePlayerMountPreview` | bool |  |

