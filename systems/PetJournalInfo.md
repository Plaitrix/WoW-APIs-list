# PetJournalInfo (`C_PetJournal`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PetJournal.ClearHoveredBattlePet()` |  | ✅ | ✅ |  |
| `C_PetJournal.ClearSearchFilter()` |  | ✅ | ✅ |  |
| `C_PetJournal.DismissSummonedPet(petID)` |  | ✅ | ✅ |  |
| `C_PetJournal.GetDisplayIDByIndex(speciesID, index)` | displayID | ✅ | ✅ |  |
| `C_PetJournal.GetDisplayProbabilityByIndex(speciesID, index)` | displayProbability | ✅ | ✅ |  |
| `C_PetJournal.GetNonBattlePetLinkByIndex(index)` | link | ✅ | ✅ |  |
| `C_PetJournal.GetNumDisplays(speciesID)` | numDisplays | ✅ | ✅ |  |
| `C_PetJournal.GetNumPetsInJournal(creatureID)` | maxAllowed, numPets | ✅ | ✅ |  |
| `C_PetJournal.GetOwnedPetIDs()` | ownedPetIDs | ✅ | ✅ |  |
| `C_PetJournal.GetPetAbilityInfo(abilityID)` | name, icon, petType | ✅ | ✅ |  |
| `C_PetJournal.GetPetAbilityListTable(speciesID)` | info | ✅ | ✅ |  |
| `C_PetJournal.GetPetInfoTableByPetID(petID)` | info | ✅ | ✅ |  |
| `C_PetJournal.GetPetInfoTableBySpeciesID(speciesID)` | petInfo | ✅ | ✅ |  |
| `C_PetJournal.GetPetLoadOutInfo(slot)` | petID, ability1ID, ability2ID, ability3ID, locked | ✅ | ✅ |  |
| `C_PetJournal.GetPetSummonInfo(battlePetGUID)` | isSummonable, error, errorText | ✅ | ✅ |  |
| `C_PetJournal.GetSearchFilter()` | filterText | ✅ | ✅ |  |
| `C_PetJournal.HasFavoritePets()` | hasFavorites | ✅ | ✅ |  |
| `C_PetJournal.IsCurrentlySummoned(petID)` | isSummoned | ✅ | ✅ |  |
| `C_PetJournal.IsUsingDefaultFilters()` | isUsingDefaultFilters | ✅ | ✅ |  |
| `C_PetJournal.PetIsSummonable(battlePetGUID)` | isSummonable | ✅ | ✅ |  |
| `C_PetJournal.PetUsesRandomDisplay(speciesID)` | usesRandomDisplay | ✅ | ✅ |  |
| `C_PetJournal.SetDefaultFilters()` |  | ✅ | ✅ |  |
| `C_PetJournal.SetHoveredBattlePet(battlePetGUID)` |  | ✅ | ✅ |  |
| `C_PetJournal.SetSearchFilter(filterText)` |  | ✅ | ✅ |  |
| `C_PetJournal.SpellTargetBattlePet(battlePetGUID)` |  | ✅ | ✅ |  |

### Signatures

#### C_PetJournal.ClearHoveredBattlePet
```lua
C_PetJournal.ClearHoveredBattlePet()
```

#### C_PetJournal.ClearSearchFilter
```lua
C_PetJournal.ClearSearchFilter()
```

#### C_PetJournal.DismissSummonedPet
```lua
C_PetJournal.DismissSummonedPet(petID: WOWGUID)
```
Flags: secret args only when untainted

#### C_PetJournal.GetDisplayIDByIndex
```lua
C_PetJournal.GetDisplayIDByIndex(speciesID: number, index: luaIndex) -> displayID: number?
```
Flags: secret args only when untainted

#### C_PetJournal.GetDisplayProbabilityByIndex
```lua
C_PetJournal.GetDisplayProbabilityByIndex(speciesID: number, index: luaIndex) -> displayProbability: number?
```
Flags: secret args only when untainted

#### C_PetJournal.GetNonBattlePetLinkByIndex
```lua
C_PetJournal.GetNonBattlePetLinkByIndex(index: luaIndex) -> link: cstring
```
Flags: secret args only when untainted

#### C_PetJournal.GetNumDisplays
```lua
C_PetJournal.GetNumDisplays(speciesID: number) -> numDisplays: number?
```
Flags: secret args only when untainted

#### C_PetJournal.GetNumPetsInJournal
```lua
C_PetJournal.GetNumPetsInJournal(creatureID: number) -> maxAllowed: number, numPets: number
```
Flags: secret args only when untainted

#### C_PetJournal.GetOwnedPetIDs
```lua
C_PetJournal.GetOwnedPetIDs() -> ownedPetIDs: WOWGUID[]
```

#### C_PetJournal.GetPetAbilityInfo
```lua
C_PetJournal.GetPetAbilityInfo(abilityID: number) -> name: string, icon: fileID, petType: number
```
Flags: secret args only when untainted

#### C_PetJournal.GetPetAbilityListTable
```lua
C_PetJournal.GetPetAbilityListTable(speciesID: number) -> info: PetAbilityLevelInfo[]
```
Flags: secret args only when untainted

#### C_PetJournal.GetPetInfoTableByPetID
```lua
C_PetJournal.GetPetInfoTableByPetID(petID: WOWGUID) -> info: PetJournalPetInfo
```
Flags: secret args only when untainted

#### C_PetJournal.GetPetInfoTableBySpeciesID
```lua
C_PetJournal.GetPetInfoTableBySpeciesID(speciesID: number) -> petInfo: PetJournalPetInfo
```
Flags: secret args only when untainted

#### C_PetJournal.GetPetLoadOutInfo
```lua
C_PetJournal.GetPetLoadOutInfo(slot: luaIndex) -> petID: WOWGUID?, ability1ID: number, ability2ID: number, ability3ID: number, locked: bool
```
Flags: secret args only when untainted

#### C_PetJournal.GetPetSummonInfo
```lua
C_PetJournal.GetPetSummonInfo(battlePetGUID: WOWGUID) -> isSummonable: bool, error: PetJournalError, errorText: cstring
```
Flags: secret args only when untainted

#### C_PetJournal.GetSearchFilter
```lua
C_PetJournal.GetSearchFilter() -> filterText: cstring
```

#### C_PetJournal.HasFavoritePets
```lua
C_PetJournal.HasFavoritePets() -> hasFavorites: bool
```

#### C_PetJournal.IsCurrentlySummoned
```lua
C_PetJournal.IsCurrentlySummoned(petID: WOWGUID) -> isSummoned: bool
```
Flags: secret args only when untainted

#### C_PetJournal.IsUsingDefaultFilters
```lua
C_PetJournal.IsUsingDefaultFilters() -> isUsingDefaultFilters: bool
```

#### C_PetJournal.PetIsSummonable
```lua
C_PetJournal.PetIsSummonable(battlePetGUID: WOWGUID) -> isSummonable: bool
```
Flags: secret args only when untainted

#### C_PetJournal.PetUsesRandomDisplay
```lua
C_PetJournal.PetUsesRandomDisplay(speciesID: number) -> usesRandomDisplay: bool?
```
Flags: secret args only when untainted

#### C_PetJournal.SetDefaultFilters
```lua
C_PetJournal.SetDefaultFilters()
```

#### C_PetJournal.SetHoveredBattlePet
```lua
C_PetJournal.SetHoveredBattlePet(battlePetGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_PetJournal.SetSearchFilter
```lua
C_PetJournal.SetSearchFilter(filterText: cstring)
```
Flags: secret args only when untainted

#### C_PetJournal.SpellTargetBattlePet
```lua
C_PetJournal.SpellTargetBattlePet(battlePetGUID: WOWGUID)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BATTLEPET_FORCE_NAME_DECLENSION` | name, battlePetGUID | ✅ | ✅ |  |
| `COMPANION_LEARNED` |  | ✅ | ✅ |  |
| `COMPANION_UNLEARNED` |  | ✅ | ✅ |  |
| `COMPANION_UPDATE` | companionType | ✅ | ✅ |  |
| `NEW_PET_ADDED` | battlePetGUID | ✅ | ✅ |  |
| `PET_JOURNAL_AUTO_SLOTTED_PET` | slotIndex, battlePetGUID | ✅ | ✅ |  |
| `PET_JOURNAL_CAGE_FAILED` |  | ✅ | ✅ |  |
| `PET_JOURNAL_LIST_UPDATE` |  | ✅ | ✅ | unique |
| `PET_JOURNAL_NEW_BATTLE_SLOT` |  | ✅ | ✅ |  |
| `PET_JOURNAL_PETS_HEALED` |  | ✅ | ✅ |  |
| `PET_JOURNAL_PET_DELETED` | battlePetGUID | ✅ | ✅ |  |
| `PET_JOURNAL_PET_RESTORED` | battlePetGUID | ✅ | ✅ |  |
| `PET_JOURNAL_PET_REVOKED` | battlePetGUID | ✅ | ✅ |  |
| `PET_JOURNAL_TRAP_LEVEL_SET` | trapLevel | ✅ | ✅ |  |
| `UPDATE_SUMMONPETS_ACTION` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### PetAbilityLevelInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `abilityID` | number |  |
| `level` | number |  |

### PetJournalError (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | PetJournalError | = 0 |
| `PetIsDead` | PetJournalError | = 1 |
| `JournalIsLocked` | PetJournalError | = 2 |
| `InvalidFaction` | PetJournalError | = 3 |
| `NoFavoritesToSummon` | PetJournalError | = 4 |
| `NoValidRandomSummon` | PetJournalError | = 5 |

### PetJournalPetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `speciesID` | number |  |
| `customName` | cstring? |  |
| `petLevel` | number? |  |
| `xp` | number? |  |
| `maxXP` | number? |  |
| `displayID` | number? |  |
| `isFavorite` | bool? |  |
| `icon` | fileID |  |
| `petType` | luaIndex |  |
| `creatureID` | number |  |
| `name` | cstring? |  |
| `sourceText` | cstring |  |
| `description` | cstring |  |
| `isWild` | bool? |  |
| `canBattle` | bool |  |
| `tradable` | bool |  |
| `unique` | bool |  |
| `obtainable` | bool |  |
| `canAttachToDecor` | bool |  |
| `creatureModelScale` | number? |  |

