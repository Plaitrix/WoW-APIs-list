# TransmogOutfitInfo (`C_TransmogOutfitInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TransmogOutfitInfo.AddNewOutfit(name, icon)` |  | ✅ | ✅ | restricted |
| `C_TransmogOutfitInfo.CanPlayerTransmogSlot(slot)` | valid | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.ChangeDisplayedOutfit(outfitID, trigger, toggleLock, allowRemoveOutfit)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.ChangeToOutfit(playerFacingOutfitIndex, allowRemoveOutfit)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.ChangeViewedOutfit(outfitID)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.ClearAllPendingSituations()` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.ClearAllPendingTransmogs()` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.ClearDisplayedOutfit(trigger, toggleLock)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.ClearOutfit()` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.CommitAndApplyAllPending(useAvailableDiscount)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.CommitOutfitInfo(outfitID, name, icon)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.CommitPendingSituations()` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetActiveOutfitID()` | outfitID | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetAllSlotLocationInfo()` | appearanceSlotInfo, illusionSlotInfo | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetAllTransmogOutfitOptionSheatheCategoryInfo(imaID)` | categoryInfo | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetCollectionInfoForSlotAndOption(slot, option, collectionType)` | collectionInfo | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetCurrentlyViewedOutfitID()` | outfitID | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetEquippedSlotOptionFromTransmogSlot(slot)` | option | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetIllusionDefaultIMAIDForCollectionType(collectionType)` | imaID | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetItemModifiedAppearanceEffectiveCategory(imaID)` | categoryID | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetLinkedSlotInfo(slot)` | linkedSlotInfo | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetMaxNumberOfTotalOutfitsForSource(source)` | maxOutfitCount | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetMaxNumberOfUsableOutfits()` | maxOutfitCount | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetNextOutfitCost()` | outfitCost | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetNumberOfOutfitsUnlockedForSource(source)` | unlockedOutfitCount | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetOptionsForSlot(slot)` | options, artifactOptions | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetOutfitInfo(outfitID)` | outfitInfo | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetOutfitInfoByName(name)` | outfitInfo | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetOutfitInfoByPlayerFacingIndex(playerFacingOutfitIndex)` | outfitInfo | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetOutfitSituation(option)` | value | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetOutfitSituationsEnabled()` | enabled | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetOutfitsInfo()` | outfitsInfo | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetPendingTransmogCost()` | cost, modifierFlags | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetSecondarySlotState(slot, option)` | state | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetSetSourcesForSlot(transmogSetID, slot)` | sources | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetSlotGroupInfo()` | slotGroups | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetSourceIDsForSlot(transmogSetID, slot)` | sources | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetTransmogOutfitSlotForInventoryType(inventoryType)` | slot | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetTransmogOutfitSlotFromInventorySlot(inventorySlot)` | slot | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetUISituationCategoriesAndOptions()` | categoryData | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetUnassignedAtlasForSlot(slot)` | atlas | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetUnassignedDisplayAtlasForSlot(slot)` | atlas | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.GetViewedOutfitSlotInfo(slot, type, option)` | slotInfo | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.HasPendingOutfitSituations()` | hasPending | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.HasPendingOutfitTransmogs()` | hasPending | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.InTransmogEvent()` | inTransmogEvent | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.IsEquippedGearOutfitDisplayed()` | isDisplayed | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.IsEquippedGearOutfitLocked()` | isLocked | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.IsLockedOutfit(outfitID)` | isLocked | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.IsSlotWeaponSlot(slot)` | isWeaponSlot | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.IsTransmogEnabled()` | enabled | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.IsUsableDiscountAvailable()` | isAvailable | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.IsValidTransmogOutfitName(name)` | isApproved | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.PickupOutfit(outfitID)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.ResetOutfitSituations()` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.RevertPendingTransmog(slot, type, option)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.SetOutfitSituationsEnabled(enabled)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.SetOutfitToCustomSet(transmogCustomSetID)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.SetOutfitToOutfit(outfitID)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.SetOutfitToSet(transmogSetID)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.SetPendingTransmog(slot, type, option, transmogID, displayType)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.SetPendingTransmogSheatheCategory(slot, option, category)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.SetSecondarySlotState(slot, option, state)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.SetViewedOptionForSlot(slot, option)` |  | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.SlotHasSecondary(slot)` | hasSecondary | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.TransmogEventActive()` | transmogEventActive | ✅ | ✅ |  |
| `C_TransmogOutfitInfo.UpdatePendingSituation(option, value)` |  | ✅ | ✅ |  |

### Signatures

#### C_TransmogOutfitInfo.AddNewOutfit
```lua
C_TransmogOutfitInfo.AddNewOutfit(name: cstring, icon: fileID)
```
Flags: restricted, secret args only when untainted

#### C_TransmogOutfitInfo.CanPlayerTransmogSlot
```lua
C_TransmogOutfitInfo.CanPlayerTransmogSlot(slot: TransmogOutfitSlot) -> valid: bool
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.ChangeDisplayedOutfit
```lua
C_TransmogOutfitInfo.ChangeDisplayedOutfit(outfitID: number, trigger: TransmogSituationTrigger, toggleLock: bool, allowRemoveOutfit: bool)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.ChangeToOutfit
```lua
C_TransmogOutfitInfo.ChangeToOutfit(playerFacingOutfitIndex: number, allowRemoveOutfit: bool)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.ChangeViewedOutfit
```lua
C_TransmogOutfitInfo.ChangeViewedOutfit(outfitID: number)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.ClearAllPendingSituations
```lua
C_TransmogOutfitInfo.ClearAllPendingSituations()
```

#### C_TransmogOutfitInfo.ClearAllPendingTransmogs
```lua
C_TransmogOutfitInfo.ClearAllPendingTransmogs()
```

#### C_TransmogOutfitInfo.ClearDisplayedOutfit
```lua
C_TransmogOutfitInfo.ClearDisplayedOutfit(trigger: TransmogSituationTrigger, toggleLock: bool)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.ClearOutfit
```lua
C_TransmogOutfitInfo.ClearOutfit()
```

#### C_TransmogOutfitInfo.CommitAndApplyAllPending
```lua
C_TransmogOutfitInfo.CommitAndApplyAllPending(useAvailableDiscount: bool)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.CommitOutfitInfo
```lua
C_TransmogOutfitInfo.CommitOutfitInfo(outfitID: number, name: cstring, icon: fileID)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.CommitPendingSituations
```lua
C_TransmogOutfitInfo.CommitPendingSituations()
```

#### C_TransmogOutfitInfo.GetActiveOutfitID
```lua
C_TransmogOutfitInfo.GetActiveOutfitID() -> outfitID: number
```

#### C_TransmogOutfitInfo.GetAllSlotLocationInfo
```lua
C_TransmogOutfitInfo.GetAllSlotLocationInfo() -> appearanceSlotInfo: TransmogOutfitSlotInfo[], illusionSlotInfo: TransmogOutfitSlotInfo[]
```

#### C_TransmogOutfitInfo.GetAllTransmogOutfitOptionSheatheCategoryInfo
```lua
C_TransmogOutfitInfo.GetAllTransmogOutfitOptionSheatheCategoryInfo(imaID: number) -> categoryInfo: TransmogOutfitOptionSheatheCategoryInfo[]
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetCollectionInfoForSlotAndOption
```lua
C_TransmogOutfitInfo.GetCollectionInfoForSlotAndOption(slot: TransmogOutfitSlot, option: TransmogOutfitSlotOption, collectionType: TransmogCollectionType) -> collectionInfo: TransmogOutfitCollectionInfo
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetCurrentlyViewedOutfitID
```lua
C_TransmogOutfitInfo.GetCurrentlyViewedOutfitID() -> outfitID: number
```

#### C_TransmogOutfitInfo.GetEquippedSlotOptionFromTransmogSlot
```lua
C_TransmogOutfitInfo.GetEquippedSlotOptionFromTransmogSlot(slot: TransmogOutfitSlot) -> option: TransmogOutfitSlotOption
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetIllusionDefaultIMAIDForCollectionType
```lua
C_TransmogOutfitInfo.GetIllusionDefaultIMAIDForCollectionType(collectionType: TransmogCollectionType) -> imaID: number
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetItemModifiedAppearanceEffectiveCategory
```lua
C_TransmogOutfitInfo.GetItemModifiedAppearanceEffectiveCategory(imaID: number) -> categoryID: TransmogCollectionType
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetLinkedSlotInfo
```lua
C_TransmogOutfitInfo.GetLinkedSlotInfo(slot: TransmogOutfitSlot) -> linkedSlotInfo: TransmogOutfitLinkedSlotInfo
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetMaxNumberOfTotalOutfitsForSource
```lua
C_TransmogOutfitInfo.GetMaxNumberOfTotalOutfitsForSource(source: TransmogOutfitEntrySource) -> maxOutfitCount: number
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetMaxNumberOfUsableOutfits
```lua
C_TransmogOutfitInfo.GetMaxNumberOfUsableOutfits() -> maxOutfitCount: number
```

#### C_TransmogOutfitInfo.GetNextOutfitCost
```lua
C_TransmogOutfitInfo.GetNextOutfitCost() -> outfitCost: BigUInteger
```

#### C_TransmogOutfitInfo.GetNumberOfOutfitsUnlockedForSource
```lua
C_TransmogOutfitInfo.GetNumberOfOutfitsUnlockedForSource(source: TransmogOutfitEntrySource) -> unlockedOutfitCount: number
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetOptionsForSlot
```lua
C_TransmogOutfitInfo.GetOptionsForSlot(slot: TransmogOutfitSlot) -> options: TransmogOutfitOptionInfo[], artifactOptions: TransmogOutfitOptionInfo[]?
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetOutfitInfo
```lua
C_TransmogOutfitInfo.GetOutfitInfo(outfitID: number) -> outfitInfo: TransmogOutfitEntryInfo
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetOutfitInfoByName
```lua
C_TransmogOutfitInfo.GetOutfitInfoByName(name: cstring) -> outfitInfo: TransmogOutfitEntryInfo
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetOutfitInfoByPlayerFacingIndex
```lua
C_TransmogOutfitInfo.GetOutfitInfoByPlayerFacingIndex(playerFacingOutfitIndex: number) -> outfitInfo: TransmogOutfitEntryInfo
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetOutfitSituation
```lua
C_TransmogOutfitInfo.GetOutfitSituation(option: TransmogSituationOption) -> value: bool
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetOutfitSituationsEnabled
```lua
C_TransmogOutfitInfo.GetOutfitSituationsEnabled() -> enabled: bool
```

#### C_TransmogOutfitInfo.GetOutfitsInfo
```lua
C_TransmogOutfitInfo.GetOutfitsInfo() -> outfitsInfo: TransmogOutfitEntryInfo[]
```

#### C_TransmogOutfitInfo.GetPendingTransmogCost
```lua
C_TransmogOutfitInfo.GetPendingTransmogCost() -> cost: BigUInteger, modifierFlags: number
```

#### C_TransmogOutfitInfo.GetSecondarySlotState
```lua
C_TransmogOutfitInfo.GetSecondarySlotState(slot: TransmogOutfitSlot, option: TransmogOutfitSlotOption) -> state: bool
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetSetSourcesForSlot
```lua
C_TransmogOutfitInfo.GetSetSourcesForSlot(transmogSetID: number, slot: TransmogOutfitSlot) -> sources: AppearanceSourceInfo[]
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetSlotGroupInfo
```lua
C_TransmogOutfitInfo.GetSlotGroupInfo() -> slotGroups: TransmogOutfitSlotGroup[]
```

#### C_TransmogOutfitInfo.GetSourceIDsForSlot
```lua
C_TransmogOutfitInfo.GetSourceIDsForSlot(transmogSetID: number, slot: TransmogOutfitSlot) -> sources: number[]
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetTransmogOutfitSlotForInventoryType
```lua
C_TransmogOutfitInfo.GetTransmogOutfitSlotForInventoryType(inventoryType: luaIndex) -> slot: TransmogOutfitSlot
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetTransmogOutfitSlotFromInventorySlot
```lua
C_TransmogOutfitInfo.GetTransmogOutfitSlotFromInventorySlot(inventorySlot: InventorySlots) -> slot: TransmogOutfitSlot
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetUISituationCategoriesAndOptions
```lua
C_TransmogOutfitInfo.GetUISituationCategoriesAndOptions() -> categoryData: TransmogSituationCategory[]
```

#### C_TransmogOutfitInfo.GetUnassignedAtlasForSlot
```lua
C_TransmogOutfitInfo.GetUnassignedAtlasForSlot(slot: TransmogOutfitSlot) -> atlas: textureAtlas
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetUnassignedDisplayAtlasForSlot
```lua
C_TransmogOutfitInfo.GetUnassignedDisplayAtlasForSlot(slot: TransmogOutfitSlot) -> atlas: textureAtlas
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.GetViewedOutfitSlotInfo
```lua
C_TransmogOutfitInfo.GetViewedOutfitSlotInfo(slot: TransmogOutfitSlot, type: TransmogType, option: TransmogOutfitSlotOption) -> slotInfo: ViewedTransmogOutfitSlotInfo
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.HasPendingOutfitSituations
```lua
C_TransmogOutfitInfo.HasPendingOutfitSituations() -> hasPending: bool
```

#### C_TransmogOutfitInfo.HasPendingOutfitTransmogs
```lua
C_TransmogOutfitInfo.HasPendingOutfitTransmogs() -> hasPending: bool
```

#### C_TransmogOutfitInfo.InTransmogEvent
```lua
C_TransmogOutfitInfo.InTransmogEvent() -> inTransmogEvent: bool
```

#### C_TransmogOutfitInfo.IsEquippedGearOutfitDisplayed
```lua
C_TransmogOutfitInfo.IsEquippedGearOutfitDisplayed() -> isDisplayed: bool
```

#### C_TransmogOutfitInfo.IsEquippedGearOutfitLocked
```lua
C_TransmogOutfitInfo.IsEquippedGearOutfitLocked() -> isLocked: bool
```

#### C_TransmogOutfitInfo.IsLockedOutfit
```lua
C_TransmogOutfitInfo.IsLockedOutfit(outfitID: number) -> isLocked: bool
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.IsSlotWeaponSlot
```lua
C_TransmogOutfitInfo.IsSlotWeaponSlot(slot: TransmogOutfitSlot) -> isWeaponSlot: bool
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.IsTransmogEnabled
```lua
C_TransmogOutfitInfo.IsTransmogEnabled() -> enabled: bool
```

#### C_TransmogOutfitInfo.IsUsableDiscountAvailable
```lua
C_TransmogOutfitInfo.IsUsableDiscountAvailable() -> isAvailable: bool
```

#### C_TransmogOutfitInfo.IsValidTransmogOutfitName
```lua
C_TransmogOutfitInfo.IsValidTransmogOutfitName(name: cstring) -> isApproved: bool
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.PickupOutfit
```lua
C_TransmogOutfitInfo.PickupOutfit(outfitID: number)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.ResetOutfitSituations
```lua
C_TransmogOutfitInfo.ResetOutfitSituations()
```

#### C_TransmogOutfitInfo.RevertPendingTransmog
```lua
C_TransmogOutfitInfo.RevertPendingTransmog(slot: TransmogOutfitSlot, type: TransmogType, option: TransmogOutfitSlotOption)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.SetOutfitSituationsEnabled
```lua
C_TransmogOutfitInfo.SetOutfitSituationsEnabled(enabled: bool)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.SetOutfitToCustomSet
```lua
C_TransmogOutfitInfo.SetOutfitToCustomSet(transmogCustomSetID: number)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.SetOutfitToOutfit
```lua
C_TransmogOutfitInfo.SetOutfitToOutfit(outfitID: number)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.SetOutfitToSet
```lua
C_TransmogOutfitInfo.SetOutfitToSet(transmogSetID: number)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.SetPendingTransmog
```lua
C_TransmogOutfitInfo.SetPendingTransmog(slot: TransmogOutfitSlot, type: TransmogType, option: TransmogOutfitSlotOption, transmogID: number, displayType: TransmogOutfitDisplayType)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.SetPendingTransmogSheatheCategory
```lua
C_TransmogOutfitInfo.SetPendingTransmogSheatheCategory(slot: TransmogOutfitSlot, option: TransmogOutfitSlotOption, category: TransmogOutfitSlotOptionSheatheCategory)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.SetSecondarySlotState
```lua
C_TransmogOutfitInfo.SetSecondarySlotState(slot: TransmogOutfitSlot, option: TransmogOutfitSlotOption, state: bool)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.SetViewedOptionForSlot
```lua
C_TransmogOutfitInfo.SetViewedOptionForSlot(slot: TransmogOutfitSlot, option: TransmogOutfitSlotOption)
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.SlotHasSecondary
```lua
C_TransmogOutfitInfo.SlotHasSecondary(slot: TransmogOutfitSlot) -> hasSecondary: bool
```
Flags: secret args only when untainted

#### C_TransmogOutfitInfo.TransmogEventActive
```lua
C_TransmogOutfitInfo.TransmogEventActive() -> transmogEventActive: bool
```

#### C_TransmogOutfitInfo.UpdatePendingSituation
```lua
C_TransmogOutfitInfo.UpdatePendingSituation(option: TransmogSituationOption, value: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `TRANSMOG_DISPLAYED_OUTFIT_CHANGED` |  | ✅ | ✅ |  |
| `TRANSMOG_OUTFITS_CHANGED` | newOutfitID | ✅ | ✅ |  |
| `VIEWED_TRANSMOG_OUTFIT_CHANGED` |  | ✅ | ✅ |  |
| `VIEWED_TRANSMOG_OUTFIT_SECONDARY_SLOTS_CHANGED` |  | ✅ | ✅ |  |
| `VIEWED_TRANSMOG_OUTFIT_SITUATIONS_CHANGED` |  | ✅ | ✅ |  |
| `VIEWED_TRANSMOG_OUTFIT_SLOT_OPTION_CHANGED` | slot, option | ✅ | ✅ |  |
| `VIEWED_TRANSMOG_OUTFIT_SLOT_REFRESH` |  | ✅ | ✅ | unique |
| `VIEWED_TRANSMOG_OUTFIT_SLOT_SAVE_SUCCESS` | slot, type, option | ✅ | ✅ |  |

## Tables (enums and structures)

### TransmogOutfitCollectionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `isWeapon` | bool |  |
| `canHaveIllusions` | bool |  |

### TransmogOutfitEntryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `outfitID` | number |  |
| `name` | string |  |
| `situationCategories` | cstring[] |  |
| `icon` | fileID |  |
| `isEventOutfit` | bool |  |
| `isDisabled` | bool |  |
| `playerFacingOutfitIndex` | number |  |

### TransmogOutfitLinkedSlotInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `primarySlotInfo` | TransmogOutfitSlotInfo |  |
| `secondarySlotInfo` | TransmogOutfitSlotInfo |  |

### TransmogOutfitOptionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | TransmogOutfitSlotOption |  |
| `name` | cstring |  |
| `enabled` | bool |  |

### TransmogOutfitOptionSheatheCategoryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `sheatheCategory` | TransmogOutfitSlotOptionSheatheCategory |  |
| `categoryName` | cstring |  |

### TransmogOutfitSlotGroup (Structure)
| Field | Type | Notes |
|---|---|---|
| `position` | TransmogOutfitSlotPosition |  |
| `appearanceSlotInfo` | TransmogOutfitSlotInfo[] |  |
| `illusionSlotInfo` | TransmogOutfitSlotInfo[] |  |

### TransmogOutfitSlotInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `slot` | TransmogOutfitSlot |  |
| `type` | TransmogType |  |
| `collectionType` | TransmogCollectionType |  |
| `slotName` | cstring |  |
| `isSecondary` | bool |  |

### TransmogSituationCategory (Structure)
| Field | Type | Notes |
|---|---|---|
| `triggerID` | number |  |
| `name` | cstring |  |
| `description` | cstring |  |
| `isRadioButton` | bool |  |
| `groupData` | TransmogSituationGroup[] |  |

### TransmogSituationGroup (Structure)
| Field | Type | Notes |
|---|---|---|
| `groupID` | number |  |
| `secondaryID` | number |  |
| `optionData` | TransmogSituationOptionData[] |  |

### TransmogSituationOption (Structure)
| Field | Type | Notes |
|---|---|---|
| `situationID` | number |  |
| `specID` | number |  |
| `loadoutID` | number |  |
| `equipmentSetID` | number |  |

### TransmogSituationOptionData (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `value` | bool |  |
| `option` | TransmogSituationOption |  |

### ViewedTransmogOutfitSlotInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `transmogID` | number |  |
| `displayType` | TransmogOutfitDisplayType |  |
| `isAppearanceOverridden` | bool |  |
| `isTransmogrified` | bool |  |
| `hasPending` | bool |  |
| `isPendingCollected` | bool |  |
| `canTransmogrify` | bool |  |
| `warning` | TransmogOutfitSlotWarning |  |
| `warningText` | cstring |  |
| `error` | TransmogOutfitSlotError |  |
| `errorText` | cstring |  |
| `texture` | fileID? |  |
| `sheatheCategory` | TransmogOutfitSlotOptionSheatheCategory |  |

