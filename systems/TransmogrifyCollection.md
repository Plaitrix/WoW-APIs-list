# TransmogrifyCollection (`C_TransmogCollection`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TransmogCollection.AccountCanCollectSource(sourceID)` | hasItemData, canCollect | ✅ | ✅ |  |
| `C_TransmogCollection.AreAllCollectionTypeFiltersChecked()` | areAllCollectionTypeFiltersChecked | ✅ | ✅ |  |
| `C_TransmogCollection.AreAllSourceTypeFiltersChecked()` | areAllSourceTypeFiltersChecked | ✅ | ✅ |  |
| `C_TransmogCollection.CanAppearanceHaveIllusion(appearanceID)` | canHaveIllusion | ✅ | ✅ |  |
| `C_TransmogCollection.ClearNewAppearance(visualID)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.ClearSearch(searchType)` | completed | ✅ | ✅ |  |
| `C_TransmogCollection.DeleteCustomSet(customSetID)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.EndSearch()` |  | ✅ | ✅ |  |
| `C_TransmogCollection.GetAllAppearanceSources(itemAppearanceID)` | itemModifiedAppearanceIDs | ✅ | ✅ |  |
| `C_TransmogCollection.GetAllFactionsShown()` | shown | ✅ | ✅ |  |
| `C_TransmogCollection.GetAllRacesShown()` | shown | ✅ | ✅ |  |
| `C_TransmogCollection.GetAppearanceCameraID(itemAppearanceID, [variation])` | cameraID | ✅ | ✅ |  |
| `C_TransmogCollection.GetAppearanceCameraIDBySource(itemModifiedAppearanceID, [variation])` | cameraID | ✅ | ✅ |  |
| `C_TransmogCollection.GetAppearanceInfoBySource(itemModifiedAppearanceID)` | info | ✅ | ✅ |  |
| `C_TransmogCollection.GetAppearanceSourceDrops(itemModifiedAppearanceID)` | encounterInfo | ✅ | ✅ |  |
| `C_TransmogCollection.GetAppearanceSourceInfo(itemModifiedAppearanceID)` | info | ✅ | ✅ |  |
| `C_TransmogCollection.GetAppearanceSources(appearanceID, [categoryType], [transmogLocation])` | sources | ✅ | ✅ |  |
| `C_TransmogCollection.GetArtifactAppearanceStrings(appearanceID)` | name, hyperlink | ✅ | ✅ |  |
| `C_TransmogCollection.GetCategoryAppearances(category, [transmogLocation], [option])` | appearances | ✅ | ✅ |  |
| `C_TransmogCollection.GetCategoryCollectedCount(category)` | count | ✅ | ✅ |  |
| `C_TransmogCollection.GetCategoryForItem(itemModifiedAppearanceID)` | collectionCategory | ✅ | ✅ |  |
| `C_TransmogCollection.GetCategoryInfo(category)` | name, isWeapon, canHaveIllusions, canMainHand, canOffHand, canRanged | ✅ | ✅ |  |
| `C_TransmogCollection.GetCategoryTotal(category)` | total | ✅ | ✅ |  |
| `C_TransmogCollection.GetClassFilter()` | classID | ✅ | ✅ |  |
| `C_TransmogCollection.GetCollectedShown()` | shown | ✅ | ✅ |  |
| `C_TransmogCollection.GetCustomSetHyperlinkFromItemTransmogInfoList(itemTransmogInfoList)` | hyperlink | ✅ | ✅ |  |
| `C_TransmogCollection.GetCustomSetInfo(customSetID)` | name, icon | ✅ | ✅ |  |
| `C_TransmogCollection.GetCustomSetItemTransmogInfoList(customSetID)` | list | ✅ | ✅ |  |
| `C_TransmogCollection.GetCustomSets()` | customSetID | ✅ | ✅ |  |
| `C_TransmogCollection.GetFallbackWeaponAppearance()` | appearanceID | ✅ | ✅ |  |
| `C_TransmogCollection.GetFilteredCategoryCollectedCount(category)` | count | ✅ | ✅ |  |
| `C_TransmogCollection.GetFilteredCategoryTotal(category)` | total | ✅ | ✅ |  |
| `C_TransmogCollection.GetIllusionInfo(illusionID)` | info | ✅ | ✅ |  |
| `C_TransmogCollection.GetIllusionStrings(illusionID)` | name, hyperlink, sourceText | ✅ | ✅ |  |
| `C_TransmogCollection.GetIllusions([category])` | illusions | ✅ | ✅ |  |
| `C_TransmogCollection.GetInspectItemTransmogInfoList()` | list | ✅ | ✅ |  |
| `C_TransmogCollection.GetIsAppearanceFavorite(itemAppearanceID)` | isFavorite | ✅ | ✅ |  |
| `C_TransmogCollection.GetItemInfo(itemInfo)` | itemAppearanceID, itemModifiedAppearanceID | ✅ | ✅ |  |
| `C_TransmogCollection.GetItemTransmogInfoListFromCustomSetHyperlink(hyperlink)` | list | ✅ | ✅ |  |
| `C_TransmogCollection.GetLatestAppearance()` | visualID, category | ✅ | ✅ |  |
| `C_TransmogCollection.GetNumMaxCustomSets()` | maxCustomSets | ✅ | ✅ |  |
| `C_TransmogCollection.GetNumTransmogSources()` | count | ✅ | ✅ |  |
| `C_TransmogCollection.GetPairedArtifactAppearance(itemModifiedAppearanceID)` | pairedItemModifiedAppearanceID | ✅ | ✅ |  |
| `C_TransmogCollection.GetSourceIcon(itemModifiedAppearanceID)` | icon | ✅ | ✅ |  |
| `C_TransmogCollection.GetSourceInfo(sourceID)` | sourceInfo | ✅ | ✅ |  |
| `C_TransmogCollection.GetSourceItemID(itemModifiedAppearanceID)` | itemID | ✅ | ✅ |  |
| `C_TransmogCollection.GetSourceRequiredHoliday(itemModifiedAppearanceID)` | holidayName | ✅ | ✅ |  |
| `C_TransmogCollection.GetUncollectedShown()` | shown | ✅ | ✅ |  |
| `C_TransmogCollection.GetValidAppearanceSourcesForClass(appearanceID, classID, [categoryType], [transmogLocation])` | sources | ✅ | ✅ |  |
| `C_TransmogCollection.HasAnyAppearance()` | hasAnyAppearance | ✅ | ✅ |  |
| `C_TransmogCollection.HasFavorites()` | hasFavorites | ✅ | ✅ |  |
| `C_TransmogCollection.IsAppearanceHiddenVisual(appearanceID)` | isHiddenVisual | ✅ | ✅ |  |
| `C_TransmogCollection.IsCategoryValidForItem(category, itemInfo)` | isValid | ✅ | ✅ |  |
| `C_TransmogCollection.IsNewAppearance(visualID)` | isNew | ✅ | ✅ |  |
| `C_TransmogCollection.IsSearchDBLoading()` | isLoading | ✅ | ✅ |  |
| `C_TransmogCollection.IsSearchInProgress(searchType)` | inProgress | ✅ | ✅ |  |
| `C_TransmogCollection.IsSourceTypeFilterChecked(index)` | checked | ✅ | ✅ |  |
| `C_TransmogCollection.IsSpellItemEnchantmentHiddenVisual(spellItemEnchantmentID)` | isHiddenVisual | ✅ | ✅ |  |
| `C_TransmogCollection.IsUsingDefaultFilters()` | isUsingDefaultFilters | ✅ | ✅ |  |
| `C_TransmogCollection.IsValidCustomSetName(name)` | isApproved | ✅ | ✅ |  |
| `C_TransmogCollection.IsValidTransmogSource(source)` | valid | ✅ | ✅ |  |
| `C_TransmogCollection.ModifyCustomSet(customSetID, itemTransmogInfoList)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.NewCustomSet(name, icon, itemTransmogInfoList)` | customSetID | ✅ | ✅ |  |
| `C_TransmogCollection.PlayerCanCollectSource(sourceID)` | hasItemData, canCollect | ✅ | ✅ |  |
| `C_TransmogCollection.PlayerHasTransmog(itemID, itemAppearanceModID)` | hasTransmog | ✅ | ✅ |  |
| `C_TransmogCollection.PlayerHasTransmogByItemInfo(itemInfo)` | hasTransmog | ✅ | ✅ |  |
| `C_TransmogCollection.PlayerHasTransmogItemModifiedAppearance(itemModifiedAppearanceID)` | hasTransmog | ✅ | ✅ |  |
| `C_TransmogCollection.PlayerKnowsSource(sourceID)` | isKnown | ✅ | ✅ |  |
| `C_TransmogCollection.RenameCustomSet(customSetID, name)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SearchProgress(searchType)` | progress | ✅ | ✅ |  |
| `C_TransmogCollection.SearchSize(searchType)` | size | ✅ | ✅ |  |
| `C_TransmogCollection.SetAllCollectionTypeFilters(checked)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetAllFactionsShown(shown)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetAllRacesShown(shown)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetAllSourceTypeFilters(checked)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetClassFilter(classID)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetCollectedShown(shown)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetDefaultFilters()` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetIsAppearanceFavorite(itemAppearanceID, isFavorite)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetSearch(searchType, searchText)` | completed | ✅ | ✅ |  |
| `C_TransmogCollection.SetSearchAndFilterCategory(category)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetSourceTypeFilter(index, checked)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.SetUncollectedShown(shown)` |  | ✅ | ✅ |  |
| `C_TransmogCollection.UpdateUsableAppearances()` |  | ✅ | ✅ |  |

### Signatures

#### C_TransmogCollection.AccountCanCollectSource
```lua
C_TransmogCollection.AccountCanCollectSource(sourceID: number) -> hasItemData: bool, canCollect: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.AreAllCollectionTypeFiltersChecked
```lua
C_TransmogCollection.AreAllCollectionTypeFiltersChecked() -> areAllCollectionTypeFiltersChecked: bool
```

#### C_TransmogCollection.AreAllSourceTypeFiltersChecked
```lua
C_TransmogCollection.AreAllSourceTypeFiltersChecked() -> areAllSourceTypeFiltersChecked: bool
```

#### C_TransmogCollection.CanAppearanceHaveIllusion
```lua
C_TransmogCollection.CanAppearanceHaveIllusion(appearanceID: number) -> canHaveIllusion: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.ClearNewAppearance
```lua
C_TransmogCollection.ClearNewAppearance(visualID: number)
```
Flags: secret args only when untainted

#### C_TransmogCollection.ClearSearch
```lua
C_TransmogCollection.ClearSearch(searchType: TransmogSearchType) -> completed: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.DeleteCustomSet
```lua
C_TransmogCollection.DeleteCustomSet(customSetID: number)
```
Flags: secret args only when untainted

#### C_TransmogCollection.EndSearch
```lua
C_TransmogCollection.EndSearch()
```

#### C_TransmogCollection.GetAllAppearanceSources
```lua
C_TransmogCollection.GetAllAppearanceSources(itemAppearanceID: number) -> itemModifiedAppearanceIDs: number[]
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetAllFactionsShown
```lua
C_TransmogCollection.GetAllFactionsShown() -> shown: bool
```

#### C_TransmogCollection.GetAllRacesShown
```lua
C_TransmogCollection.GetAllRacesShown() -> shown: bool
```

#### C_TransmogCollection.GetAppearanceCameraID
```lua
C_TransmogCollection.GetAppearanceCameraID(itemAppearanceID: number, variation: TransmogCameraVariation?) -> cameraID: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetAppearanceCameraIDBySource
```lua
C_TransmogCollection.GetAppearanceCameraIDBySource(itemModifiedAppearanceID: number, variation: TransmogCameraVariation?) -> cameraID: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetAppearanceInfoBySource
```lua
C_TransmogCollection.GetAppearanceInfoBySource(itemModifiedAppearanceID: number) -> info: TransmogAppearanceInfoBySourceData
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetAppearanceSourceDrops
```lua
C_TransmogCollection.GetAppearanceSourceDrops(itemModifiedAppearanceID: number) -> encounterInfo: TransmogAppearanceJournalEncounterInfo[]
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetAppearanceSourceInfo
```lua
C_TransmogCollection.GetAppearanceSourceInfo(itemModifiedAppearanceID: number) -> info: TransmogAppearanceSourceInfoData
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetAppearanceSources
```lua
C_TransmogCollection.GetAppearanceSources(appearanceID: number, categoryType: TransmogCollectionType?, transmogLocation: TransmogLocationMixin?) -> sources: AppearanceSourceInfo[]
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetArtifactAppearanceStrings
```lua
C_TransmogCollection.GetArtifactAppearanceStrings(appearanceID: number) -> name: cstring, hyperlink: cstring
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetCategoryAppearances
```lua
C_TransmogCollection.GetCategoryAppearances(category: TransmogCollectionType, transmogLocation: TransmogLocationMixin?, option: TransmogOutfitSlotOption?) -> appearances: TransmogCategoryAppearanceInfo[]
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetCategoryCollectedCount
```lua
C_TransmogCollection.GetCategoryCollectedCount(category: TransmogCollectionType) -> count: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetCategoryForItem
```lua
C_TransmogCollection.GetCategoryForItem(itemModifiedAppearanceID: number) -> collectionCategory: TransmogCollectionType
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetCategoryInfo
```lua
C_TransmogCollection.GetCategoryInfo(category: TransmogCollectionType) -> name: cstring, isWeapon: bool, canHaveIllusions: bool, canMainHand: bool, canOffHand: bool, canRanged: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetCategoryTotal
```lua
C_TransmogCollection.GetCategoryTotal(category: TransmogCollectionType) -> total: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetClassFilter
```lua
C_TransmogCollection.GetClassFilter() -> classID: number
```

#### C_TransmogCollection.GetCollectedShown
```lua
C_TransmogCollection.GetCollectedShown() -> shown: bool
```

#### C_TransmogCollection.GetCustomSetHyperlinkFromItemTransmogInfoList
```lua
C_TransmogCollection.GetCustomSetHyperlinkFromItemTransmogInfoList(itemTransmogInfoList: ItemTransmogInfo[]) -> hyperlink: cstring
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetCustomSetInfo
```lua
C_TransmogCollection.GetCustomSetInfo(customSetID: number) -> name: cstring, icon: fileID
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetCustomSetItemTransmogInfoList
```lua
C_TransmogCollection.GetCustomSetItemTransmogInfoList(customSetID: number) -> list: ItemTransmogInfo[]
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetCustomSets
```lua
C_TransmogCollection.GetCustomSets() -> customSetID: number[]
```

#### C_TransmogCollection.GetFallbackWeaponAppearance
```lua
C_TransmogCollection.GetFallbackWeaponAppearance() -> appearanceID: number?
```

#### C_TransmogCollection.GetFilteredCategoryCollectedCount
```lua
C_TransmogCollection.GetFilteredCategoryCollectedCount(category: TransmogCollectionType) -> count: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetFilteredCategoryTotal
```lua
C_TransmogCollection.GetFilteredCategoryTotal(category: TransmogCollectionType) -> total: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetIllusionInfo
```lua
C_TransmogCollection.GetIllusionInfo(illusionID: number) -> info: TransmogIllusionInfo
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetIllusionStrings
```lua
C_TransmogCollection.GetIllusionStrings(illusionID: number) -> name: string, hyperlink: string, sourceText: string?
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetIllusions
```lua
C_TransmogCollection.GetIllusions(category: TransmogCollectionType?) -> illusions: TransmogIllusionInfo[]
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetInspectItemTransmogInfoList
```lua
C_TransmogCollection.GetInspectItemTransmogInfoList() -> list: ItemTransmogInfo[]
```

#### C_TransmogCollection.GetIsAppearanceFavorite
```lua
C_TransmogCollection.GetIsAppearanceFavorite(itemAppearanceID: number) -> isFavorite: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetItemInfo
```lua
C_TransmogCollection.GetItemInfo(itemInfo: ItemInfo) -> itemAppearanceID: number, itemModifiedAppearanceID: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetItemTransmogInfoListFromCustomSetHyperlink
```lua
C_TransmogCollection.GetItemTransmogInfoListFromCustomSetHyperlink(hyperlink: cstring) -> list: ItemTransmogInfo[]
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetLatestAppearance
```lua
C_TransmogCollection.GetLatestAppearance() -> visualID: number, category: TransmogCollectionType
```

#### C_TransmogCollection.GetNumMaxCustomSets
```lua
C_TransmogCollection.GetNumMaxCustomSets() -> maxCustomSets: number
```

#### C_TransmogCollection.GetNumTransmogSources
```lua
C_TransmogCollection.GetNumTransmogSources() -> count: number
```

#### C_TransmogCollection.GetPairedArtifactAppearance
```lua
C_TransmogCollection.GetPairedArtifactAppearance(itemModifiedAppearanceID: number) -> pairedItemModifiedAppearanceID: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetSourceIcon
```lua
C_TransmogCollection.GetSourceIcon(itemModifiedAppearanceID: number) -> icon: fileID
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetSourceInfo
```lua
C_TransmogCollection.GetSourceInfo(sourceID: number) -> sourceInfo: AppearanceSourceInfo
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetSourceItemID
```lua
C_TransmogCollection.GetSourceItemID(itemModifiedAppearanceID: number) -> itemID: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetSourceRequiredHoliday
```lua
C_TransmogCollection.GetSourceRequiredHoliday(itemModifiedAppearanceID: number) -> holidayName: string
```
Flags: secret args only when untainted

#### C_TransmogCollection.GetUncollectedShown
```lua
C_TransmogCollection.GetUncollectedShown() -> shown: bool
```

#### C_TransmogCollection.GetValidAppearanceSourcesForClass
```lua
C_TransmogCollection.GetValidAppearanceSourcesForClass(appearanceID: number, classID: number, categoryType: TransmogCollectionType?, transmogLocation: TransmogLocationMixin?) -> sources: AppearanceSourceInfo[]
```
Flags: secret args only when untainted

#### C_TransmogCollection.HasAnyAppearance
```lua
C_TransmogCollection.HasAnyAppearance() -> hasAnyAppearance: bool
```

#### C_TransmogCollection.HasFavorites
```lua
C_TransmogCollection.HasFavorites() -> hasFavorites: bool
```

#### C_TransmogCollection.IsAppearanceHiddenVisual
```lua
C_TransmogCollection.IsAppearanceHiddenVisual(appearanceID: number) -> isHiddenVisual: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.IsCategoryValidForItem
```lua
C_TransmogCollection.IsCategoryValidForItem(category: TransmogCollectionType, itemInfo: ItemInfo) -> isValid: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.IsNewAppearance
```lua
C_TransmogCollection.IsNewAppearance(visualID: number) -> isNew: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.IsSearchDBLoading
```lua
C_TransmogCollection.IsSearchDBLoading() -> isLoading: bool
```

#### C_TransmogCollection.IsSearchInProgress
```lua
C_TransmogCollection.IsSearchInProgress(searchType: TransmogSearchType) -> inProgress: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.IsSourceTypeFilterChecked
```lua
C_TransmogCollection.IsSourceTypeFilterChecked(index: luaIndex) -> checked: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.IsSpellItemEnchantmentHiddenVisual
```lua
C_TransmogCollection.IsSpellItemEnchantmentHiddenVisual(spellItemEnchantmentID: number) -> isHiddenVisual: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.IsUsingDefaultFilters
```lua
C_TransmogCollection.IsUsingDefaultFilters() -> isUsingDefaultFilters: bool
```

#### C_TransmogCollection.IsValidCustomSetName
```lua
C_TransmogCollection.IsValidCustomSetName(name: cstring) -> isApproved: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.IsValidTransmogSource
```lua
C_TransmogCollection.IsValidTransmogSource(source: TransmogSource) -> valid: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.ModifyCustomSet
```lua
C_TransmogCollection.ModifyCustomSet(customSetID: number, itemTransmogInfoList: ItemTransmogInfo[])
```
Flags: secret args only when untainted

#### C_TransmogCollection.NewCustomSet
```lua
C_TransmogCollection.NewCustomSet(name: cstring, icon: fileID, itemTransmogInfoList: ItemTransmogInfo[]) -> customSetID: number?
```
Flags: secret args only when untainted

#### C_TransmogCollection.PlayerCanCollectSource
```lua
C_TransmogCollection.PlayerCanCollectSource(sourceID: number) -> hasItemData: bool, canCollect: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.PlayerHasTransmog
```lua
C_TransmogCollection.PlayerHasTransmog(itemID: number, itemAppearanceModID: number) -> hasTransmog: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.PlayerHasTransmogByItemInfo
```lua
C_TransmogCollection.PlayerHasTransmogByItemInfo(itemInfo: ItemInfo) -> hasTransmog: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.PlayerHasTransmogItemModifiedAppearance
```lua
C_TransmogCollection.PlayerHasTransmogItemModifiedAppearance(itemModifiedAppearanceID: number) -> hasTransmog: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.PlayerKnowsSource
```lua
C_TransmogCollection.PlayerKnowsSource(sourceID: number) -> isKnown: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.RenameCustomSet
```lua
C_TransmogCollection.RenameCustomSet(customSetID: number, name: cstring)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SearchProgress
```lua
C_TransmogCollection.SearchProgress(searchType: TransmogSearchType) -> progress: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.SearchSize
```lua
C_TransmogCollection.SearchSize(searchType: TransmogSearchType) -> size: number
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetAllCollectionTypeFilters
```lua
C_TransmogCollection.SetAllCollectionTypeFilters(checked: bool)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetAllFactionsShown
```lua
C_TransmogCollection.SetAllFactionsShown(shown: bool)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetAllRacesShown
```lua
C_TransmogCollection.SetAllRacesShown(shown: bool)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetAllSourceTypeFilters
```lua
C_TransmogCollection.SetAllSourceTypeFilters(checked: bool)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetClassFilter
```lua
C_TransmogCollection.SetClassFilter(classID: number)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetCollectedShown
```lua
C_TransmogCollection.SetCollectedShown(shown: bool)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetDefaultFilters
```lua
C_TransmogCollection.SetDefaultFilters()
```

#### C_TransmogCollection.SetIsAppearanceFavorite
```lua
C_TransmogCollection.SetIsAppearanceFavorite(itemAppearanceID: number, isFavorite: bool)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetSearch
```lua
C_TransmogCollection.SetSearch(searchType: TransmogSearchType, searchText: string) -> completed: bool
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetSearchAndFilterCategory
```lua
C_TransmogCollection.SetSearchAndFilterCategory(category: TransmogCollectionType)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetSourceTypeFilter
```lua
C_TransmogCollection.SetSourceTypeFilter(index: luaIndex, checked: bool)
```
Flags: secret args only when untainted

#### C_TransmogCollection.SetUncollectedShown
```lua
C_TransmogCollection.SetUncollectedShown(shown: bool)
```
Flags: secret args only when untainted

#### C_TransmogCollection.UpdateUsableAppearances
```lua
C_TransmogCollection.UpdateUsableAppearances()
```

## Tables (enums and structures)

### TransmogAppearanceInfoBySourceData (Structure)
| Field | Type | Notes |
|---|---|---|
| `appearanceID` | number |  |
| `appearanceIsCollected` | bool |  |
| `sourceIsCollected` | bool |  |
| `sourceIsCollectedPermanent` | bool |  |
| `sourceIsCollectedConditional` | bool |  |
| `meetsTransmogPlayerCondition` | bool |  |
| `appearanceHasAnyNonLevelRequirements` | bool |  |
| `appearanceMeetsNonLevelRequirements` | bool |  |
| `appearanceIsUsable` | bool |  |
| `appearanceNumSources` | number |  |
| `sourceIsKnown` | bool |  |
| `canDisplayOnPlayer` | bool |  |
| `isAnySourceValidForPlayer` | bool |  |

### TransmogAppearanceJournalEncounterInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `instance` | string |  |
| `instanceType` | number |  |
| `tiers` | string[] |  |
| `encounter` | string |  |
| `difficulties` | string[] |  |

### TransmogAppearanceSourceInfoData (Structure)
| Field | Type | Notes |
|---|---|---|
| `category` | TransmogCollectionType |  |
| `itemAppearanceID` | number |  |
| `canHaveIllusion` | bool |  |
| `icon` | fileID |  |
| `isCollected` | bool |  |
| `itemLink` | string |  |
| `transmoglink` | string |  |
| `sourceType` | luaIndex? |  |
| `itemSubclass` | number |  |
| `ignoreModelAttachmentChecksForIllusion` | bool |  |

### TransmogCameraVariation (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | TransmogCameraVariation | = 0 |
| `RightShoulder` | TransmogCameraVariation | = 1 |
| `CloakBackpack` | TransmogCameraVariation | = 1 |

### TransmogCategoryAppearanceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `visualID` | number |  |
| `isCollected` | bool |  |
| `isFavorite` | bool |  |
| `isHideVisual` | bool |  |
| `canDisplayOnPlayer` | bool |  |
| `uiOrder` | number |  |
| `exclusions` | number |  |
| `isUsable` | bool |  |
| `hasRequiredHoliday` | bool |  |
| `hasActiveRequiredHoliday` | bool |  |
| `minIlvl` | number |  |
| `isValidForEquippedItem` | bool |  |
| `alwaysShowItem` | bool? | For internal testing only |

### TransmogCategoryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `isWeapon` | bool | default False |
| `canHaveIllusions` | bool | default False |
| `canMainHand` | bool | default False |
| `canOffHand` | bool | default False |
| `canRanged` | bool | default False |

### TransmogCustomSetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `icon` | fileID |  |

### TransmogIllusionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `visualID` | number |  |
| `sourceID` | number |  |
| `icon` | fileID |  |
| `isCollected` | bool |  |
| `isUsable` | bool |  |
| `isHideVisual` | bool |  |

