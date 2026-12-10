# ClassTalents (`C_ClassTalents`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ClassTalents.CanChangeTalents()` | canChange, canAdd, changeError | ✅ | ✅ |  |
| `C_ClassTalents.CanCreateNewConfig()` | canCreate | ✅ | ✅ |  |
| `C_ClassTalents.CanEditTalents()` | canEdit, changeError | ✅ | ✅ |  |
| `C_ClassTalents.CommitConfig([savedConfigID])` | success | ✅ | ✅ |  |
| `C_ClassTalents.DeleteConfig(configID)` | success | ✅ | ✅ |  |
| `C_ClassTalents.GetActiveConfigID()` | activeConfigID | ✅ | ✅ |  |
| `C_ClassTalents.GetActiveHeroTalentSpec()` | heroSpecID | ✅ | ✅ |  |
| `C_ClassTalents.GetConfigIDsBySpecID([specID])` | configIDs | ✅ | ✅ |  |
| `C_ClassTalents.GetHasStarterBuild()` | hasStarterBuild | ✅ | ✅ |  |
| `C_ClassTalents.GetHeroTalentSpecsForClassSpec([configID], [classSpecID])` | subTreeIDs, requiredPlayerLevel | ✅ | ✅ |  |
| `C_ClassTalents.GetLastSelectedSavedConfigID(specID)` | configID | ✅ | ✅ |  |
| `C_ClassTalents.GetNextStarterBuildPurchase()` | nodeID, entryID | ✅ | ✅ |  |
| `C_ClassTalents.GetStarterBuildActive()` | isActive | ✅ | ✅ |  |
| `C_ClassTalents.GetTraitTreeForSpec(specID)` | treeID | ✅ | ✅ |  |
| `C_ClassTalents.HasUnspentHeroTalentPoints()` | hasUnspentPoints, numHeroPoints | ✅ | ✅ |  |
| `C_ClassTalents.HasUnspentTalentPoints()` | hasUnspentPoints, numClassPoints, numSpecPoints | ✅ | ✅ |  |
| `C_ClassTalents.ImportLoadout(configID, entries, name, [importString])` | success, importError | ✅ | ✅ |  |
| `C_ClassTalents.InitializeViewLoadout(specID, level)` |  | ✅ | ✅ |  |
| `C_ClassTalents.IsConfigPopulated(configID)` | isPopulated | ✅ | ✅ |  |
| `C_ClassTalents.LoadConfig(configID, autoApply)` | result, changeError, newLearnedNodeIDs | ✅ | ✅ |  |
| `C_ClassTalents.RenameConfig(configID, name)` | success | ✅ | ✅ |  |
| `C_ClassTalents.RequestNewConfig(name)` | success | ✅ | ✅ |  |
| `C_ClassTalents.SaveConfig(configID)` | success | ✅ | ✅ |  |
| `C_ClassTalents.SetStarterBuildActive(active)` | result | ✅ | ✅ |  |
| `C_ClassTalents.SetUsesSharedActionBars(configID, usesShared)` |  | ✅ | ✅ |  |
| `C_ClassTalents.SwitchToLoadoutByIndex(loadoutIndex)` |  | ✅ | ✅ | restricted |
| `C_ClassTalents.SwitchToLoadoutByName(loadoutName)` |  | ✅ | ✅ | restricted |
| `C_ClassTalents.SwitchToSpecializationByIndex(specIndex)` |  | ✅ | ✅ | restricted |
| `C_ClassTalents.SwitchToSpecializationByName(specName)` |  | ✅ | ✅ | restricted |
| `C_ClassTalents.UpdateLastSelectedSavedConfigID(specID, [configID])` |  | ✅ | ✅ |  |
| `C_ClassTalents.ViewLoadout(entries, [importString])` | success | ✅ | ✅ |  |

### Signatures

#### C_ClassTalents.CanChangeTalents
> Returns true only if the player has staged changes and can commit their talents in their current state.
```lua
C_ClassTalents.CanChangeTalents() -> canChange: bool, canAdd: bool, changeError: string?
```

#### C_ClassTalents.CanCreateNewConfig
```lua
C_ClassTalents.CanCreateNewConfig() -> canCreate: bool
```

#### C_ClassTalents.CanEditTalents
> Returns true if the player could switch talents if they staged a proper loadout.
```lua
C_ClassTalents.CanEditTalents() -> canEdit: bool, changeError: cstring
```

#### C_ClassTalents.CommitConfig
```lua
C_ClassTalents.CommitConfig(savedConfigID: number?) -> success: bool
```
Flags: secret args only when untainted

#### C_ClassTalents.DeleteConfig
```lua
C_ClassTalents.DeleteConfig(configID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_ClassTalents.GetActiveConfigID
```lua
C_ClassTalents.GetActiveConfigID() -> activeConfigID: number?
```

#### C_ClassTalents.GetActiveHeroTalentSpec
> Returns the SubTreeID of the player's active Hero Talent Specialization SubTree.
```lua
C_ClassTalents.GetActiveHeroTalentSpec() -> heroSpecID: number?
```

#### C_ClassTalents.GetConfigIDsBySpecID
```lua
C_ClassTalents.GetConfigIDsBySpecID(specID: number?) -> configIDs: number[]
```
Flags: secret args only when untainted

#### C_ClassTalents.GetHasStarterBuild
```lua
C_ClassTalents.GetHasStarterBuild() -> hasStarterBuild: bool
```

#### C_ClassTalents.GetHeroTalentSpecsForClassSpec
> Returns the SubTreeIDs of the Hero Talent Specializations available to a Class Specialization and config; Returns nothing if none available
```lua
C_ClassTalents.GetHeroTalentSpecsForClassSpec(configID: number?, classSpecID: number?) -> subTreeIDs: number[]?, requiredPlayerLevel: number?
```
Flags: secret args only when untainted

#### C_ClassTalents.GetLastSelectedSavedConfigID
```lua
C_ClassTalents.GetLastSelectedSavedConfigID(specID: number) -> configID: number?
```
Flags: secret args only when untainted

#### C_ClassTalents.GetNextStarterBuildPurchase
```lua
C_ClassTalents.GetNextStarterBuildPurchase() -> nodeID: number?, entryID: number?
```

#### C_ClassTalents.GetStarterBuildActive
```lua
C_ClassTalents.GetStarterBuildActive() -> isActive: bool
```

#### C_ClassTalents.GetTraitTreeForSpec
```lua
C_ClassTalents.GetTraitTreeForSpec(specID: number) -> treeID: number?
```
Flags: secret args only when untainted

#### C_ClassTalents.HasUnspentHeroTalentPoints
> Returns whether the player has any unspent talent points in their active hero talent tree. If hasUnspentPoints is true, numHeroPoints will be greater than zero.
```lua
C_ClassTalents.HasUnspentHeroTalentPoints() -> hasUnspentPoints: bool, numHeroPoints: number
```

#### C_ClassTalents.HasUnspentTalentPoints
> Returns whether the player has any unspent talent points in their class or spec talent trees. If hasUnspentPoints is true, the number of unspent points for at least one of the trees will be greater than zero. Hero talent points are not included by this function.
```lua
C_ClassTalents.HasUnspentTalentPoints() -> hasUnspentPoints: bool, numClassPoints: number, numSpecPoints: number
```

#### C_ClassTalents.ImportLoadout
```lua
C_ClassTalents.ImportLoadout(configID: number, entries: ImportLoadoutEntryInfo[], name: string, importString: string?) -> success: bool, importError: cstring
```
Flags: secret args only when untainted

#### C_ClassTalents.InitializeViewLoadout
```lua
C_ClassTalents.InitializeViewLoadout(specID: number, level: number)
```
Flags: secret args only when untainted

#### C_ClassTalents.IsConfigPopulated
> New configs may or may not be populated and ready to load immediately after creation. Avoid calling for configs intentionally created empty.
```lua
C_ClassTalents.IsConfigPopulated(configID: number) -> isPopulated: bool
```
Flags: secret args only when untainted

#### C_ClassTalents.LoadConfig
```lua
C_ClassTalents.LoadConfig(configID: number, autoApply: bool) -> result: LoadConfigResult, changeError: string?, newLearnedNodeIDs: number[]
```
Flags: secret args only when untainted

#### C_ClassTalents.RenameConfig
```lua
C_ClassTalents.RenameConfig(configID: number, name: string) -> success: bool
```
Flags: secret args only when untainted

#### C_ClassTalents.RequestNewConfig
```lua
C_ClassTalents.RequestNewConfig(name: string) -> success: bool
```
Flags: secret args only when untainted

#### C_ClassTalents.SaveConfig
```lua
C_ClassTalents.SaveConfig(configID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_ClassTalents.SetStarterBuildActive
```lua
C_ClassTalents.SetStarterBuildActive(active: bool) -> result: LoadConfigResult
```
Flags: secret args only when untainted

#### C_ClassTalents.SetUsesSharedActionBars
```lua
C_ClassTalents.SetUsesSharedActionBars(configID: number, usesShared: bool)
```
Flags: secret args only when untainted

#### C_ClassTalents.SwitchToLoadoutByIndex
> Loads loadout for the current specialization by dropdown index. Indices start at 1.
```lua
C_ClassTalents.SwitchToLoadoutByIndex(loadoutIndex: number)
```
Flags: restricted, secret args only when untainted

#### C_ClassTalents.SwitchToLoadoutByName
> Loads loadout for the current specialization by name. Loads the first one found in the case of duplicate names.
```lua
C_ClassTalents.SwitchToLoadoutByName(loadoutName: cstring)
```
Flags: restricted, secret args only when untainted

#### C_ClassTalents.SwitchToSpecializationByIndex
> Activates specialization for the current class by index in the order within the Specializations tab. Indices start at 1.
```lua
C_ClassTalents.SwitchToSpecializationByIndex(specIndex: number)
```
Flags: restricted, secret args only when untainted

#### C_ClassTalents.SwitchToSpecializationByName
> Activates specialization for the current class by spec name.
```lua
C_ClassTalents.SwitchToSpecializationByName(specName: cstring)
```
Flags: restricted, secret args only when untainted

#### C_ClassTalents.UpdateLastSelectedSavedConfigID
```lua
C_ClassTalents.UpdateLastSelectedSavedConfigID(specID: number, configID: number?)
```
Flags: secret args only when untainted

#### C_ClassTalents.ViewLoadout
```lua
C_ClassTalents.ViewLoadout(entries: ImportLoadoutEntryInfo[], importString: string?) -> success: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACTIVE_COMBAT_CONFIG_CHANGED` | configID | ✅ | ✅ |  |
| `CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_INDEX` | loadoutIndex | ✅ | ✅ | callback |
| `CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_NAME` | loadoutName | ✅ | ✅ | callback |
| `CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_INDEX` | specIndex | ✅ | ✅ | callback |
| `CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_NAME` | specName | ✅ | ✅ | callback |
| `SELECTED_LOADOUT_CHANGED` |  | ✅ | ✅ |  |
| `SPECIALIZATION_CHANGE_CAST_FAILED` |  | ✅ | ✅ |  |
| `STARTER_BUILD_ACTIVATION_FAILED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### ImportLoadoutEntryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `nodeID` | number |  |
| `ranksGranted` | number |  |
| `ranksPurchased` | number |  |
| `selectionEntryID` | number |  |

### LoadConfigResult (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Error` | LoadConfigResult | = 0 |
| `NoChangesNecessary` | LoadConfigResult | = 1 |
| `LoadInProgress` | LoadConfigResult | = 2 |
| `Ready` | LoadConfigResult | = 3 |

