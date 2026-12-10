# Transmogrify (`C_Transmog`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Transmog.CanHaveSecondaryAppearanceForSlotID(slotID)` | canHaveSecondaryAppearance | ✅ | ✅ |  |
| `C_Transmog.ExtractTransmogIDList(input)` | transmogIDList | ✅ | ✅ |  |
| `C_Transmog.GetAllSetAppearancesByID(setID)` | setItems | ✅ | ✅ |  |
| `C_Transmog.GetItemIDForSource(itemModifiedAppearanceID)` | itemID | ✅ | ✅ |  |
| `C_Transmog.GetSlotForInventoryType(inventoryType)` | slot | ✅ | ✅ |  |
| `C_Transmog.GetSlotVisualInfo(transmogLocation)` | slotVisualInfo | ✅ | ✅ |  |
| `C_Transmog.IsAtTransmogNPC()` | isAtNPC | ✅ | ✅ |  |

### Signatures

#### C_Transmog.CanHaveSecondaryAppearanceForSlotID
```lua
C_Transmog.CanHaveSecondaryAppearanceForSlotID(slotID: luaIndex) -> canHaveSecondaryAppearance: bool
```
Flags: secret args only when untainted

#### C_Transmog.ExtractTransmogIDList
```lua
C_Transmog.ExtractTransmogIDList(input: cstring) -> transmogIDList: number[]
```
Flags: secret args only when untainted

#### C_Transmog.GetAllSetAppearancesByID
```lua
C_Transmog.GetAllSetAppearancesByID(setID: number) -> setItems: TransmogSetItemInfo[]?
```
Flags: secret args only when untainted

#### C_Transmog.GetItemIDForSource
```lua
C_Transmog.GetItemIDForSource(itemModifiedAppearanceID: number) -> itemID: number?
```
Flags: secret args only when untainted

#### C_Transmog.GetSlotForInventoryType
```lua
C_Transmog.GetSlotForInventoryType(inventoryType: luaIndex) -> slot: luaIndex
```
Flags: secret args only when untainted

#### C_Transmog.GetSlotVisualInfo
```lua
C_Transmog.GetSlotVisualInfo(transmogLocation: TransmogLocationMixin) -> slotVisualInfo: TransmogSlotVisualInfo
```
Flags: secret args only when untainted

#### C_Transmog.IsAtTransmogNPC
```lua
C_Transmog.IsAtTransmogNPC() -> isAtNPC: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `TRANSMOGRIFY_CLOSE` |  | ✅ | ✅ |  |
| `TRANSMOGRIFY_ITEM_UPDATE` |  | ✅ | ✅ | unique |
| `TRANSMOGRIFY_OPEN` |  | ✅ | ✅ |  |
| `TRANSMOGRIFY_SUCCESS` | transmogLocation | ✅ | ✅ |  |
| `TRANSMOGRIFY_UPDATE` | transmogLocation, action | ✅ | ✅ |  |
| `TRANSMOG_COLLECTION_CAMERA_UPDATE` |  | ✅ | ✅ |  |
| `TRANSMOG_COLLECTION_ITEM_FAVORITE_UPDATE` | itemAppearanceID, isFavorite | ✅ | ✅ |  |
| `TRANSMOG_COLLECTION_ITEM_UPDATE` |  | ✅ | ✅ | unique |
| `TRANSMOG_COLLECTION_SOURCE_ADDED` | itemModifiedAppearanceID | ✅ | ✅ |  |
| `TRANSMOG_COLLECTION_SOURCE_REMOVED` | itemModifiedAppearanceID | ✅ | ✅ |  |
| `TRANSMOG_COLLECTION_UPDATED` | collectionIndex, modID, itemAppearanceID, reason | ✅ | ✅ | unique |
| `TRANSMOG_COSMETIC_COLLECTION_SOURCE_ADDED` | itemModifiedAppearanceID | ✅ | ✅ |  |
| `TRANSMOG_SEARCH_UPDATED` | searchType, collectionType | ✅ | ✅ |  |
| `TRANSMOG_SETS_UPDATE_FAVORITE` |  | ✅ | ✅ |  |
| `TRANSMOG_SOURCE_COLLECTABILITY_UPDATE` | itemModifiedAppearanceID, collectable | ✅ | ✅ |  |

## Tables (enums and structures)

### TransmogApplyWarningInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemLink` | string |  |
| `text` | string |  |

### TransmogPendingType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Apply` | TransmogPendingType | = 0 |
| `Revert` | TransmogPendingType | = 1 |
| `ToggleOn` | TransmogPendingType | = 2 |
| `ToggleOff` | TransmogPendingType | = 3 |

### TransmogSetItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number |  |
| `itemModifiedAppearanceID` | number |  |
| `invSlot` | number |  |
| `invType` | string |  |

### TransmogSlotInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `isTransmogrified` | bool |  |
| `hasPending` | bool |  |
| `isPendingCollected` | bool |  |
| `canTransmogrify` | bool |  |
| `cannotTransmogrifyReason` | number |  |
| `hasUndo` | bool |  |
| `isHideVisual` | bool |  |
| `texture` | fileID? |  |

### TransmogSlotVisualInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `baseSourceID` | number |  |
| `baseVisualID` | number |  |
| `appliedSourceID` | number |  |
| `appliedVisualID` | number |  |
| `pendingSourceID` | number |  |
| `pendingVisualID` | number |  |
| `hasUndo` | bool |  |
| `isHideVisual` | bool |  |
| `itemSubclass` | number |  |

