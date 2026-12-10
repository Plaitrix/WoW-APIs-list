# TransmogrifySets (`C_TransmogSets`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TransmogSets.ClearLatestSource()` |  | ✅ | ✅ |  |
| `C_TransmogSets.ClearNewSource(sourceID)` |  | ✅ | ✅ |  |
| `C_TransmogSets.ClearSetNewSourcesForSlot(transmogSetID, slot)` |  | ✅ | ✅ |  |
| `C_TransmogSets.GetAllSets()` | sets | ✅ | ✅ |  |
| `C_TransmogSets.GetAllSourceIDs(transmogSetID)` | sources | ✅ | ✅ |  |
| `C_TransmogSets.GetAvailableSets()` | sets | ✅ | ✅ |  |
| `C_TransmogSets.GetBaseSetID(transmogSetID)` | baseTransmogSetID | ✅ | ✅ |  |
| `C_TransmogSets.GetBaseSets()` | sets | ✅ | ✅ |  |
| `C_TransmogSets.GetBaseSetsFilter(index)` | isChecked | ✅ | ✅ |  |
| `C_TransmogSets.GetCameraIDs()` | detailsCameraID, vendorCameraID | ✅ | ✅ |  |
| `C_TransmogSets.GetFilteredBaseSetsCounts()` | numCollected, numTotal | ✅ | ✅ |  |
| `C_TransmogSets.GetFullBaseSetsCounts()` | numCollected, numTotal | ✅ | ✅ |  |
| `C_TransmogSets.GetIsFavorite(transmogSetID)` | isFavorite, isGroupFavorite | ✅ | ✅ |  |
| `C_TransmogSets.GetLatestSource()` | sourceID | ✅ | ✅ |  |
| `C_TransmogSets.GetSetInfo(transmogSetID)` | set | ✅ | ✅ |  |
| `C_TransmogSets.GetSetNewSources(transmogSetID)` | sourceIDs | ✅ | ✅ |  |
| `C_TransmogSets.GetSetPrimaryAppearances(transmogSetID)` | apppearances | ✅ | ✅ |  |
| `C_TransmogSets.GetSetsContainingSourceID(sourceID)` | setIDs | ✅ | ✅ |  |
| `C_TransmogSets.GetSetsFilter(index)` | isChecked | ✅ | ✅ |  |
| `C_TransmogSets.GetSourceIDsForSlot(transmogSetID, slot)` | sources | ✅ | ✅ |  |
| `C_TransmogSets.GetSourcesForSlot(transmogSetID, slot)` | sources | ✅ | ✅ |  |
| `C_TransmogSets.GetTransmogSetsClassFilter()` | classID | ✅ | ✅ |  |
| `C_TransmogSets.GetUsableSets()` | sets | ✅ | ✅ |  |
| `C_TransmogSets.GetValidBaseSetsCountsForCharacter()` | numCollected, numTotal | ✅ | ✅ |  |
| `C_TransmogSets.GetValidClassForSet(transmogSetID)` | classID | ✅ | ✅ |  |
| `C_TransmogSets.GetVariantSets(transmogSetID)` | sets | ✅ | ✅ |  |
| `C_TransmogSets.HasAnyValidSets()` | hasAnyValidSets | ✅ | ✅ |  |
| `C_TransmogSets.HasAvailableSets()` | hasAvailableSets | ✅ | ✅ |  |
| `C_TransmogSets.HasUsableSets()` | hasUsableSets | ✅ | ✅ |  |
| `C_TransmogSets.IsBaseSetCollected(transmogSetID)` | isCollected | ✅ | ✅ |  |
| `C_TransmogSets.IsNewSource(sourceID)` | isNew | ✅ | ✅ |  |
| `C_TransmogSets.IsSetVisible(transmogSetID)` | isVisible | ✅ | ✅ |  |
| `C_TransmogSets.IsUsingDefaultBaseSetsFilters()` | isUsingDefaultBaseSetsFilters | ✅ | ✅ |  |
| `C_TransmogSets.IsUsingDefaultSetsFilters()` | isUsingDefaultSetsFilters | ✅ | ✅ |  |
| `C_TransmogSets.SetBaseSetsFilter(index, isChecked)` |  | ✅ | ✅ |  |
| `C_TransmogSets.SetDefaultBaseSetsFilters()` |  | ✅ | ✅ |  |
| `C_TransmogSets.SetDefaultSetsFilters()` |  | ✅ | ✅ |  |
| `C_TransmogSets.SetHasNewSources(transmogSetID)` | hasNewSources | ✅ | ✅ |  |
| `C_TransmogSets.SetHasNewSourcesForSlot(transmogSetID, slot)` | hasNewSources | ✅ | ✅ |  |
| `C_TransmogSets.SetIsFavorite(transmogSetID, isFavorite)` |  | ✅ | ✅ |  |
| `C_TransmogSets.SetSetsFilter(index, isChecked)` |  | ✅ | ✅ |  |
| `C_TransmogSets.SetTransmogSetsClassFilter(classID)` |  | ✅ | ✅ |  |

### Signatures

#### C_TransmogSets.ClearLatestSource
```lua
C_TransmogSets.ClearLatestSource()
```

#### C_TransmogSets.ClearNewSource
```lua
C_TransmogSets.ClearNewSource(sourceID: number)
```
Flags: secret args only when untainted

#### C_TransmogSets.ClearSetNewSourcesForSlot
```lua
C_TransmogSets.ClearSetNewSourcesForSlot(transmogSetID: number, slot: luaIndex)
```
Flags: secret args only when untainted

#### C_TransmogSets.GetAllSets
```lua
C_TransmogSets.GetAllSets() -> sets: TransmogSetInfo[]
```

#### C_TransmogSets.GetAllSourceIDs
```lua
C_TransmogSets.GetAllSourceIDs(transmogSetID: number) -> sources: number[]
```
Flags: secret args only when untainted

#### C_TransmogSets.GetAvailableSets
```lua
C_TransmogSets.GetAvailableSets() -> sets: TransmogSetInfo[]
```

#### C_TransmogSets.GetBaseSetID
```lua
C_TransmogSets.GetBaseSetID(transmogSetID: number) -> baseTransmogSetID: number
```
Flags: secret args only when untainted

#### C_TransmogSets.GetBaseSets
```lua
C_TransmogSets.GetBaseSets() -> sets: TransmogSetInfo[]
```

#### C_TransmogSets.GetBaseSetsFilter
```lua
C_TransmogSets.GetBaseSetsFilter(index: luaIndex) -> isChecked: bool
```
Flags: secret args only when untainted

#### C_TransmogSets.GetCameraIDs
```lua
C_TransmogSets.GetCameraIDs() -> detailsCameraID: number?, vendorCameraID: number?
```

#### C_TransmogSets.GetFilteredBaseSetsCounts
```lua
C_TransmogSets.GetFilteredBaseSetsCounts() -> numCollected: number, numTotal: number
```

#### C_TransmogSets.GetFullBaseSetsCounts
```lua
C_TransmogSets.GetFullBaseSetsCounts() -> numCollected: number, numTotal: number
```

#### C_TransmogSets.GetIsFavorite
```lua
C_TransmogSets.GetIsFavorite(transmogSetID: number) -> isFavorite: bool, isGroupFavorite: bool
```
Flags: secret args only when untainted

#### C_TransmogSets.GetLatestSource
```lua
C_TransmogSets.GetLatestSource() -> sourceID: number
```

#### C_TransmogSets.GetSetInfo
```lua
C_TransmogSets.GetSetInfo(transmogSetID: number) -> set: TransmogSetInfo
```
Flags: secret args only when untainted

#### C_TransmogSets.GetSetNewSources
```lua
C_TransmogSets.GetSetNewSources(transmogSetID: number) -> sourceIDs: number[]
```
Flags: secret args only when untainted

#### C_TransmogSets.GetSetPrimaryAppearances
```lua
C_TransmogSets.GetSetPrimaryAppearances(transmogSetID: number) -> apppearances: TransmogSetPrimaryAppearanceInfo[]
```
Flags: secret args only when untainted

#### C_TransmogSets.GetSetsContainingSourceID
```lua
C_TransmogSets.GetSetsContainingSourceID(sourceID: number) -> setIDs: number[]
```
Flags: secret args only when untainted

#### C_TransmogSets.GetSetsFilter
```lua
C_TransmogSets.GetSetsFilter(index: luaIndex) -> isChecked: bool
```
Flags: secret args only when untainted

#### C_TransmogSets.GetSourceIDsForSlot
```lua
C_TransmogSets.GetSourceIDsForSlot(transmogSetID: number, slot: luaIndex) -> sources: number[]
```
Flags: secret args only when untainted

#### C_TransmogSets.GetSourcesForSlot
```lua
C_TransmogSets.GetSourcesForSlot(transmogSetID: number, slot: luaIndex) -> sources: AppearanceSourceInfo[]
```
Flags: secret args only when untainted

#### C_TransmogSets.GetTransmogSetsClassFilter
```lua
C_TransmogSets.GetTransmogSetsClassFilter() -> classID: number
```

#### C_TransmogSets.GetUsableSets
```lua
C_TransmogSets.GetUsableSets() -> sets: TransmogSetInfo[]
```

#### C_TransmogSets.GetValidBaseSetsCountsForCharacter
```lua
C_TransmogSets.GetValidBaseSetsCountsForCharacter() -> numCollected: number, numTotal: number
```

#### C_TransmogSets.GetValidClassForSet
```lua
C_TransmogSets.GetValidClassForSet(transmogSetID: number) -> classID: number?
```
Flags: secret args only when untainted

#### C_TransmogSets.GetVariantSets
```lua
C_TransmogSets.GetVariantSets(transmogSetID: number) -> sets: TransmogSetInfo[]
```
Flags: secret args only when untainted

#### C_TransmogSets.HasAnyValidSets
```lua
C_TransmogSets.HasAnyValidSets() -> hasAnyValidSets: bool
```

#### C_TransmogSets.HasAvailableSets
```lua
C_TransmogSets.HasAvailableSets() -> hasAvailableSets: bool
```

#### C_TransmogSets.HasUsableSets
```lua
C_TransmogSets.HasUsableSets() -> hasUsableSets: bool
```

#### C_TransmogSets.IsBaseSetCollected
```lua
C_TransmogSets.IsBaseSetCollected(transmogSetID: number) -> isCollected: bool
```
Flags: secret args only when untainted

#### C_TransmogSets.IsNewSource
```lua
C_TransmogSets.IsNewSource(sourceID: number) -> isNew: bool
```
Flags: secret args only when untainted

#### C_TransmogSets.IsSetVisible
```lua
C_TransmogSets.IsSetVisible(transmogSetID: number) -> isVisible: bool
```
Flags: secret args only when untainted

#### C_TransmogSets.IsUsingDefaultBaseSetsFilters
```lua
C_TransmogSets.IsUsingDefaultBaseSetsFilters() -> isUsingDefaultBaseSetsFilters: bool
```

#### C_TransmogSets.IsUsingDefaultSetsFilters
```lua
C_TransmogSets.IsUsingDefaultSetsFilters() -> isUsingDefaultSetsFilters: bool
```

#### C_TransmogSets.SetBaseSetsFilter
```lua
C_TransmogSets.SetBaseSetsFilter(index: luaIndex, isChecked: bool)
```
Flags: secret args only when untainted

#### C_TransmogSets.SetDefaultBaseSetsFilters
```lua
C_TransmogSets.SetDefaultBaseSetsFilters()
```

#### C_TransmogSets.SetDefaultSetsFilters
```lua
C_TransmogSets.SetDefaultSetsFilters()
```

#### C_TransmogSets.SetHasNewSources
```lua
C_TransmogSets.SetHasNewSources(transmogSetID: number) -> hasNewSources: bool
```
Flags: secret args only when untainted

#### C_TransmogSets.SetHasNewSourcesForSlot
```lua
C_TransmogSets.SetHasNewSourcesForSlot(transmogSetID: number, slot: luaIndex) -> hasNewSources: bool
```
Flags: secret args only when untainted

#### C_TransmogSets.SetIsFavorite
```lua
C_TransmogSets.SetIsFavorite(transmogSetID: number, isFavorite: bool)
```
Flags: secret args only when untainted

#### C_TransmogSets.SetSetsFilter
```lua
C_TransmogSets.SetSetsFilter(index: luaIndex, isChecked: bool)
```
Flags: secret args only when untainted

#### C_TransmogSets.SetTransmogSetsClassFilter
```lua
C_TransmogSets.SetTransmogSetsClassFilter(classID: number)
```
Flags: secret args only when untainted

## Tables (enums and structures)

### TransmogSetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `setID` | number |  |
| `name` | string |  |
| `baseSetID` | number? |  |
| `description` | cstring? |  |
| `label` | cstring? |  |
| `expansionID` | number |  |
| `patchID` | number |  |
| `uiOrder` | number |  |
| `classMask` | number |  |
| `hiddenUntilCollected` | bool |  |
| `requiredFaction` | cstring? |  |
| `collected` | bool |  |
| `favorite` | bool |  |
| `limitedTimeSet` | bool |  |
| `validForCharacter` | bool |  |
| `grantAsPrecedingVariant` | bool |  |

### TransmogSetPrimaryAppearanceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `appearanceID` | number |  |
| `collected` | bool |  |

