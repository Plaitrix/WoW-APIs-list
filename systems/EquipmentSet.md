# EquipmentSet (`C_EquipmentSet`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EquipmentSet.AssignSpecToEquipmentSet(equipmentSetID, specIndex)` |  | ✅ | ✅ |  |
| `C_EquipmentSet.CanUseEquipmentSets()` | canUseEquipmentSets | ✅ | ✅ |  |
| `C_EquipmentSet.ClearIgnoredSlotsForSave()` |  | ✅ | ✅ |  |
| `C_EquipmentSet.CreateEquipmentSet(equipmentSetName, [icon])` |  | ✅ | ✅ |  |
| `C_EquipmentSet.DeleteEquipmentSet(equipmentSetID)` |  | ✅ | ✅ |  |
| `C_EquipmentSet.EquipmentSetContainsLockedItems(equipmentSetID)` | hasLockedItems | ✅ | ✅ |  |
| `C_EquipmentSet.GetEquipmentSetAssignedSpec(equipmentSetID)` | specIndex | ✅ | ✅ |  |
| `C_EquipmentSet.GetEquipmentSetForSpec(specIndex)` | equipmentSetID | ✅ | ✅ |  |
| `C_EquipmentSet.GetEquipmentSetID(equipmentSetName)` | equipmentSetID | ✅ | ✅ |  |
| `C_EquipmentSet.GetEquipmentSetIDs()` | equipmentSetIDs | ✅ | ✅ |  |
| `C_EquipmentSet.GetEquipmentSetInfo(equipmentSetID)` | name, iconFileID, setID, isEquipped, numItems, numEquipped, numInInventory, numLost, numIgnored | ✅ | ✅ |  |
| `C_EquipmentSet.GetIgnoredSlots(equipmentSetID)` | slotIgnored | ✅ | ✅ |  |
| `C_EquipmentSet.GetItemIDs(equipmentSetID)` | itemIDs | ✅ | ✅ |  |
| `C_EquipmentSet.GetItemLocations(equipmentSetID)` | locations | ✅ | ✅ |  |
| `C_EquipmentSet.GetNumEquipmentSets()` | numEquipmentSets | ✅ | ✅ |  |
| `C_EquipmentSet.IgnoreSlotForSave(slot)` |  | ✅ | ✅ |  |
| `C_EquipmentSet.IsSlotIgnoredForSave(slot)` | isSlotIgnored | ✅ | ✅ |  |
| `C_EquipmentSet.ModifyEquipmentSet(equipmentSetID, newName, [newIcon])` |  | ✅ | ✅ |  |
| `C_EquipmentSet.PickupEquipmentSet(equipmentSetID)` |  | ✅ | ✅ |  |
| `C_EquipmentSet.SaveEquipmentSet(equipmentSetID, [icon])` |  | ✅ | ✅ |  |
| `C_EquipmentSet.UnassignEquipmentSetSpec(equipmentSetID)` |  | ✅ | ✅ |  |
| `C_EquipmentSet.UnignoreSlotForSave(slot)` |  | ✅ | ✅ |  |
| `C_EquipmentSet.UseEquipmentSet(equipmentSetID)` | setWasEquipped | ✅ | ✅ |  |

### Signatures

#### C_EquipmentSet.AssignSpecToEquipmentSet
```lua
C_EquipmentSet.AssignSpecToEquipmentSet(equipmentSetID: number, specIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_EquipmentSet.CanUseEquipmentSets
```lua
C_EquipmentSet.CanUseEquipmentSets() -> canUseEquipmentSets: bool
```

#### C_EquipmentSet.ClearIgnoredSlotsForSave
```lua
C_EquipmentSet.ClearIgnoredSlotsForSave()
```

#### C_EquipmentSet.CreateEquipmentSet
```lua
C_EquipmentSet.CreateEquipmentSet(equipmentSetName: cstring, icon: cstring?)
```
Flags: secret args only when untainted

#### C_EquipmentSet.DeleteEquipmentSet
```lua
C_EquipmentSet.DeleteEquipmentSet(equipmentSetID: number)
```
Flags: secret args only when untainted

#### C_EquipmentSet.EquipmentSetContainsLockedItems
```lua
C_EquipmentSet.EquipmentSetContainsLockedItems(equipmentSetID: number) -> hasLockedItems: bool
```
Flags: secret args only when untainted

#### C_EquipmentSet.GetEquipmentSetAssignedSpec
```lua
C_EquipmentSet.GetEquipmentSetAssignedSpec(equipmentSetID: number) -> specIndex: luaIndex
```
Flags: secret args only when untainted

#### C_EquipmentSet.GetEquipmentSetForSpec
```lua
C_EquipmentSet.GetEquipmentSetForSpec(specIndex: luaIndex) -> equipmentSetID: number
```
Flags: secret args only when untainted

#### C_EquipmentSet.GetEquipmentSetID
```lua
C_EquipmentSet.GetEquipmentSetID(equipmentSetName: cstring) -> equipmentSetID: number
```
Flags: secret args only when untainted

#### C_EquipmentSet.GetEquipmentSetIDs
```lua
C_EquipmentSet.GetEquipmentSetIDs() -> equipmentSetIDs: number[]
```

#### C_EquipmentSet.GetEquipmentSetInfo
```lua
C_EquipmentSet.GetEquipmentSetInfo(equipmentSetID: number) -> name: string, iconFileID: number, setID: number, isEquipped: bool, numItems: number, numEquipped: number, numInInventory: number, numLost: number, numIgnored: number
```
Flags: secret args only when untainted

#### C_EquipmentSet.GetIgnoredSlots
```lua
C_EquipmentSet.GetIgnoredSlots(equipmentSetID: number) -> slotIgnored: bool[]
```
Flags: secret args only when untainted

#### C_EquipmentSet.GetItemIDs
```lua
C_EquipmentSet.GetItemIDs(equipmentSetID: number) -> itemIDs: number[]
```
Flags: secret args only when untainted

#### C_EquipmentSet.GetItemLocations
```lua
C_EquipmentSet.GetItemLocations(equipmentSetID: number) -> locations: number[]
```
Flags: secret args only when untainted

#### C_EquipmentSet.GetNumEquipmentSets
```lua
C_EquipmentSet.GetNumEquipmentSets() -> numEquipmentSets: number
```

#### C_EquipmentSet.IgnoreSlotForSave
```lua
C_EquipmentSet.IgnoreSlotForSave(slot: luaIndex)
```
Flags: secret args only when untainted

#### C_EquipmentSet.IsSlotIgnoredForSave
```lua
C_EquipmentSet.IsSlotIgnoredForSave(slot: luaIndex) -> isSlotIgnored: bool
```
Flags: secret args only when untainted

#### C_EquipmentSet.ModifyEquipmentSet
```lua
C_EquipmentSet.ModifyEquipmentSet(equipmentSetID: number, newName: cstring, newIcon: cstring?)
```
Flags: secret args only when untainted

#### C_EquipmentSet.PickupEquipmentSet
```lua
C_EquipmentSet.PickupEquipmentSet(equipmentSetID: number)
```
Flags: secret args only when untainted

#### C_EquipmentSet.SaveEquipmentSet
```lua
C_EquipmentSet.SaveEquipmentSet(equipmentSetID: number, icon: cstring?)
```
Flags: secret args only when untainted

#### C_EquipmentSet.UnassignEquipmentSetSpec
```lua
C_EquipmentSet.UnassignEquipmentSetSpec(equipmentSetID: number)
```
Flags: secret args only when untainted

#### C_EquipmentSet.UnignoreSlotForSave
```lua
C_EquipmentSet.UnignoreSlotForSave(slot: luaIndex)
```
Flags: secret args only when untainted

#### C_EquipmentSet.UseEquipmentSet
```lua
C_EquipmentSet.UseEquipmentSet(equipmentSetID: number) -> setWasEquipped: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `EQUIPMENT_SETS_CHANGED` |  | ✅ | ✅ |  |
| `EQUIPMENT_SWAP_FINISHED` | result, setID | ✅ | ✅ |  |
| `EQUIPMENT_SWAP_PENDING` |  | ✅ | ✅ |  |
| `TRANSMOG_CUSTOM_SETS_CHANGED` |  | ✅ | ✅ |  |

