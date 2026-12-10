# StableInfo (`C_StableInfo`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_StableInfo.BuyStableSlot()` |  |  |
| `C_StableInfo.ClosePetStables()` |  |  |
| `C_StableInfo.GetActivePetList()` | activePets |  |
| `C_StableInfo.GetAvailablePetSpecInfos()` | petSpecInfos |  |
| `C_StableInfo.GetNextStableSlotCost()` | cost |  |
| `C_StableInfo.GetNumActivePets()` | numActivePets |  |
| `C_StableInfo.GetNumStablePets()` | numStablePets |  |
| `C_StableInfo.GetNumStableSlots()` | numSlots |  |
| `C_StableInfo.GetStablePetFoodTypes(index)` | foodTypes |  |
| `C_StableInfo.GetStablePetInfo(index)` | petInfo |  |
| `C_StableInfo.GetStabledPetList()` | stabledPets |  |
| `C_StableInfo.IsAtStableMaster()` | isAtStableMaster |  |
| `C_StableInfo.IsBonusPetSlotAvailable()` | isAvailable |  |
| `C_StableInfo.IsPetFavorite(slot)` | isFavorite |  |
| `C_StableInfo.PickupStablePet(index)` |  |  |
| `C_StableInfo.SetPetFavorite(slot, isFavorite)` |  |  |
| `C_StableInfo.SetPetSlot(index, slot)` |  |  |

### Signatures

#### C_StableInfo.BuyStableSlot
```lua
C_StableInfo.BuyStableSlot()
```

#### C_StableInfo.ClosePetStables
```lua
C_StableInfo.ClosePetStables()
```

#### C_StableInfo.GetActivePetList
```lua
C_StableInfo.GetActivePetList() -> activePets: PetInfo[]
```

#### C_StableInfo.GetAvailablePetSpecInfos
```lua
C_StableInfo.GetAvailablePetSpecInfos() -> petSpecInfos: PetSpecInfo[]
```

#### C_StableInfo.GetNextStableSlotCost
```lua
C_StableInfo.GetNextStableSlotCost() -> cost: number
```

#### C_StableInfo.GetNumActivePets
```lua
C_StableInfo.GetNumActivePets() -> numActivePets: number
```

#### C_StableInfo.GetNumStablePets
```lua
C_StableInfo.GetNumStablePets() -> numStablePets: number
```

#### C_StableInfo.GetNumStableSlots
```lua
C_StableInfo.GetNumStableSlots() -> numSlots: number
```

#### C_StableInfo.GetStablePetFoodTypes
```lua
C_StableInfo.GetStablePetFoodTypes(index: luaIndex) -> foodTypes: string[]
```
Flags: secret args only when untainted

#### C_StableInfo.GetStablePetInfo
```lua
C_StableInfo.GetStablePetInfo(index: luaIndex) -> petInfo: PetInfo?
```
Flags: secret args only when untainted

#### C_StableInfo.GetStabledPetList
```lua
C_StableInfo.GetStabledPetList() -> stabledPets: PetInfo[]
```

#### C_StableInfo.IsAtStableMaster
```lua
C_StableInfo.IsAtStableMaster() -> isAtStableMaster: bool
```

#### C_StableInfo.IsBonusPetSlotAvailable
```lua
C_StableInfo.IsBonusPetSlotAvailable() -> isAvailable: bool
```

#### C_StableInfo.IsPetFavorite
```lua
C_StableInfo.IsPetFavorite(slot: luaIndex) -> isFavorite: bool
```
Flags: secret args only when untainted

#### C_StableInfo.PickupStablePet
```lua
C_StableInfo.PickupStablePet(index: luaIndex)
```
Flags: secret args only when untainted

#### C_StableInfo.SetPetFavorite
```lua
C_StableInfo.SetPetFavorite(slot: luaIndex, isFavorite: bool)
```
Flags: secret args only when untainted

#### C_StableInfo.SetPetSlot
```lua
C_StableInfo.SetPetSlot(index: luaIndex, slot: luaIndex)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `PET_INFO_UPDATE` |  | unique |
| `PET_STABLE_CLOSED` |  |  |
| `PET_STABLE_FAVORITES_UPDATED` |  |  |
| `PET_STABLE_SHOW` |  |  |
| `PET_STABLE_UPDATE` |  |  |

## Tables (enums and structures)

### PetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `slotID` | number |  |
| `icon` | fileID |  |
| `name` | string |  |
| `level` | number |  |
| `familyName` | string |  |
| `specialization` | string |  |
| `type` | string |  |
| `petAbilities` | number[] |  |
| `specAbilities` | number[] |  |
| `displayID` | number |  |
| `isFavorite` | bool |  |
| `isExotic` | bool |  |
| `uiModelSceneID` | number | default 718 |
| `petNumber` | number |  |
| `creatureID` | number |  |
| `specID` | number |  |
| `loyaltyLevel` | number |  |
| `loyaltyName` | string |  |
| `happinessLevel` | number |  |
| `experience` | number |  |
| `experienceNeeded` | number |  |

### PetSpecInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `specID` | number |  |
| `specIndex` | luaIndex |  |
| `specializationName` | string |  |

