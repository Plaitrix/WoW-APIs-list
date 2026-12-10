# HousingCatalogSearcherAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetAllSearchItems()` | matchingEntryVariantIDs | ✅ | ✅ |  |
| `GetCatalogSearchResults()` | matchingEntryVariantIDs | ✅ | ✅ |  |
| `GetEditorModeContext()` | editorModeContext | ✅ | ✅ |  |
| `GetFilterTagStatus(groupID, tagID)` | active | ✅ | ✅ |  |
| `GetFilteredCategoryID()` | categoryID | ✅ | ✅ |  |
| `GetFilteredSubcategoryID()` | subcategoryID | ✅ | ✅ |  |
| `GetNumSearchItems()` | numSearchItems | ✅ | ✅ |  |
| `GetSearchCount()` | searchCount | ✅ | ✅ |  |
| `GetSearchText()` | searchText | ✅ | ✅ |  |
| `GetSortType()` | sortType | ✅ | ✅ |  |
| `IsAllowedIndoorsActive()` | isActive | ✅ | ✅ |  |
| `IsAllowedOutdoorsActive()` | isActive | ✅ | ✅ |  |
| `IsBaseVariantOnlyActive()` | isActive | ✅ | ✅ |  |
| `IsCollectedActive()` | isActive | ✅ | ✅ |  |
| `IsCustomizableOnlyActive()` | isActive | ✅ | ✅ |  |
| `IsFirstAcquisitionBonusOnlyActive()` | isActive | ✅ | ✅ |  |
| `IsSearchInProgress()` | isSearchInProgress | ✅ | ✅ |  |
| `IsStoredOnlyActive()` | isActive | ✅ | ✅ |  |
| `IsUncollectedActive()` | isActive | ✅ | ✅ |  |
| `RunSearch()` |  | ✅ | ✅ |  |
| `SetAllInFilterTagGroup(groupID, active)` |  | ✅ | ✅ |  |
| `SetAllowedIndoors(isActive)` |  | ✅ | ✅ |  |
| `SetAllowedOutdoors(isActive)` |  | ✅ | ✅ |  |
| `SetAutoUpdateOnParamChanges(autoUpdateActive)` |  | ✅ | ✅ |  |
| `SetBaseVariantOnly(isActive)` |  | ✅ | ✅ |  |
| `SetCollected(isActive)` |  | ✅ | ✅ |  |
| `SetCustomizableOnly(isActive)` |  | ✅ | ✅ |  |
| `SetEditorModeContext([editorModeContext])` |  | ✅ | ✅ |  |
| `SetFilterTagStatus(groupID, tagID, active)` |  | ✅ | ✅ |  |
| `SetFilteredCategoryID([categoryID])` |  | ✅ | ✅ |  |
| `SetFilteredSubcategoryID([subcategoryID])` |  | ✅ | ✅ |  |
| `SetFirstAcquisitionBonusOnly(isActive)` |  | ✅ | ✅ |  |
| `SetResultsUpdatedCallback(callback)` |  | ✅ | ✅ |  |
| `SetSearchText([searchText])` |  | ✅ | ✅ |  |
| `SetSortType(sortType)` |  | ✅ | ✅ |  |
| `SetStoredOnly(isActive)` |  | ✅ | ✅ |  |
| `SetUncollected(isActive)` |  | ✅ | ✅ |  |
| `ToggleAllowedIndoors()` |  | ✅ | ✅ |  |
| `ToggleAllowedOutdoors()` |  | ✅ | ✅ |  |
| `ToggleBaseVariantOnly()` |  | ✅ | ✅ |  |
| `ToggleCollected()` |  | ✅ | ✅ |  |
| `ToggleCustomizableOnly()` |  | ✅ | ✅ |  |
| `ToggleFilterTag(groupID, tagID)` |  | ✅ | ✅ |  |
| `ToggleFirstAcquisitionBonusOnly()` |  | ✅ | ✅ |  |
| `ToggleStoredOnly()` |  | ✅ | ✅ |  |
| `ToggleUncollected()` |  | ✅ | ✅ |  |

### Signatures

#### GetAllSearchItems
> Returns all catalog entries being searched (note these are NOT search results, this is the source collection of what's being searched)
```lua
GetAllSearchItems() -> matchingEntryVariantIDs: HousingCatalogEntryVariantID[]
```

#### GetCatalogSearchResults
> Returns the most recent search result entries
```lua
GetCatalogSearchResults() -> matchingEntryVariantIDs: HousingCatalogEntryVariantID[]
```

#### GetEditorModeContext
```lua
GetEditorModeContext() -> editorModeContext: HouseEditorMode?
```

#### GetFilterTagStatus
```lua
GetFilterTagStatus(groupID: number, tagID: number) -> active: bool
```
Flags: secret args only when untainted

#### GetFilteredCategoryID
```lua
GetFilteredCategoryID() -> categoryID: number?
```

#### GetFilteredSubcategoryID
```lua
GetFilteredSubcategoryID() -> subcategoryID: number?
```

#### GetNumSearchItems
> Returns the total number of entries being searched through
```lua
GetNumSearchItems() -> numSearchItems: number
```

#### GetSearchCount
> Returns the total number of owned instances across all most recent search result entries
```lua
GetSearchCount() -> searchCount: number
```

#### GetSearchText
```lua
GetSearchText() -> searchText: string?
```

#### GetSortType
```lua
GetSortType() -> sortType: HousingCatalogSortType
```

#### IsAllowedIndoorsActive
```lua
IsAllowedIndoorsActive() -> isActive: bool
```

#### IsAllowedOutdoorsActive
```lua
IsAllowedOutdoorsActive() -> isActive: bool
```

#### IsBaseVariantOnlyActive
```lua
IsBaseVariantOnlyActive() -> isActive: bool
```

#### IsCollectedActive
```lua
IsCollectedActive() -> isActive: bool
```

#### IsCustomizableOnlyActive
```lua
IsCustomizableOnlyActive() -> isActive: bool
```

#### IsFirstAcquisitionBonusOnlyActive
```lua
IsFirstAcquisitionBonusOnlyActive() -> isActive: bool
```

#### IsSearchInProgress
```lua
IsSearchInProgress() -> isSearchInProgress: bool
```

#### IsStoredOnlyActive
```lua
IsStoredOnlyActive() -> isActive: bool
```

#### IsUncollectedActive
```lua
IsUncollectedActive() -> isActive: bool
```

#### RunSearch
> Run search with all current param values
```lua
RunSearch()
```

#### SetAllInFilterTagGroup
> Set the toggle state of all filter tags within a specific group; If active, only entries that match Any of the tags in the group will be included in search results
```lua
SetAllInFilterTagGroup(groupID: number, active: bool)
```
Flags: secret args only when untainted

#### SetAllowedIndoors
> Search parameter; If true, entries that can be placed in house interiors will be included in the search; Note many decor objects can be placed both indoors and outdoors, so having only this toggled on may still include decor that can also be placed outdoors
```lua
SetAllowedIndoors(isActive: bool)
```
Flags: secret args only when untainted

#### SetAllowedOutdoors
> Search parameter; If true, entries that can be placed outside in plots will be included in the search; Note many decor objects can be placed both indoors and outdoors, so having only this toggled on may still include decor that can also be placed indoors
```lua
SetAllowedOutdoors(isActive: bool)
```
Flags: secret args only when untainted

#### SetAutoUpdateOnParamChanges
> If true, searcher automatically updates results whenever search param values are changed
```lua
SetAutoUpdateOnParamChanges(autoUpdateActive: bool)
```
Flags: secret args only when untainted

#### SetBaseVariantOnly
> Search parameter; If true, only the base variant of each decor entry will be included
```lua
SetBaseVariantOnly(isActive: bool)
```
Flags: secret args only when untainted

#### SetCollected
> Search parameter; If true, includes all owned entries, including those that are in storage OR placed in an owned house or plot; See IsStoredOnlyActive for a more exclusive toggle
```lua
SetCollected(isActive: bool)
```
Flags: secret args only when untainted

#### SetCustomizableOnly
> Search parameter; If true, catalog entries that cannot be customized (ie dyed) will be excluded from the search
```lua
SetCustomizableOnly(isActive: bool)
```
Flags: secret args only when untainted

#### SetEditorModeContext
> Search parameter; If set, limits search results to only entries that are used/valid in the specified editor mode
```lua
SetEditorModeContext(editorModeContext: HouseEditorMode?)
```
Flags: secret args only when untainted

#### SetFilterTagStatus
> Set the toggle state of a single filter tag within a specific group
```lua
SetFilterTagStatus(groupID: number, tagID: number, active: bool)
```
Flags: secret args only when untainted

#### SetFilteredCategoryID
> Search parameter; If set, limits search results to only those within the specified category
```lua
SetFilteredCategoryID(categoryID: number?)
```
Flags: secret args only when untainted

#### SetFilteredSubcategoryID
> Search parameter; If set, limits search results to only those within the specified subcategory
```lua
SetFilteredSubcategoryID(subcategoryID: number?)
```
Flags: secret args only when untainted

#### SetFirstAcquisitionBonusOnly
> Search parameter; If true, excludes any entries that do not reward house xp when acquired for the first time
```lua
SetFirstAcquisitionBonusOnly(isActive: bool)
```
Flags: secret args only when untainted

#### SetResultsUpdatedCallback
```lua
SetResultsUpdatedCallback(callback: HousingCatalogSearchResultsUpdatedCallback)
```
Flags: secret args only when untainted

#### SetSearchText
> Search parameter; If set, multiple text fields are checked for instances of the text, including name, category, subcategory, and data tags
```lua
SetSearchText(searchText: string?)
```
Flags: secret args only when untainted

#### SetSortType
```lua
SetSortType(sortType: HousingCatalogSortType)
```
Flags: secret args only when untainted

#### SetStoredOnly
> Search parameter; If true, only entries that you have instances of available in storage will be included; This does not include entries that you own but have all been placed in a house; See IsCollectedActive for param that includes placed entries
```lua
SetStoredOnly(isActive: bool)
```
Flags: secret args only when untainted

#### SetUncollected
> Search parameter; If true, includes entries that are not owned, meaning not available in storage nor placed in any owned houses or plots
```lua
SetUncollected(isActive: bool)
```
Flags: secret args only when untainted

#### ToggleAllowedIndoors
```lua
ToggleAllowedIndoors()
```

#### ToggleAllowedOutdoors
```lua
ToggleAllowedOutdoors()
```

#### ToggleBaseVariantOnly
```lua
ToggleBaseVariantOnly()
```

#### ToggleCollected
```lua
ToggleCollected()
```

#### ToggleCustomizableOnly
```lua
ToggleCustomizableOnly()
```

#### ToggleFilterTag
```lua
ToggleFilterTag(groupID: number, tagID: number)
```
Flags: secret args only when untainted

#### ToggleFirstAcquisitionBonusOnly
```lua
ToggleFirstAcquisitionBonusOnly()
```

#### ToggleStoredOnly
```lua
ToggleStoredOnly()
```

#### ToggleUncollected
```lua
ToggleUncollected()
```

## Tables (enums and structures)

### HousingCatalogSearchResultsUpdatedCallback (CallbackType)

