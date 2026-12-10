# PetBattles (`C_PetBattles`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_PetBattles.GetBreedQuality(petOwner, slot)` | quality |  |
| `C_PetBattles.GetIcon(petOwner, slot)` | iconFileID |  |
| `C_PetBattles.GetName(petOwner, slot)` | customName, speciesName |  |
| `C_PetBattles.IsPlayerNPC()` | isPlayerNPC |  |
| `C_PetBattles.IsWildBattle()` | isWildBattle |  |

### Signatures

#### C_PetBattles.GetBreedQuality
```lua
C_PetBattles.GetBreedQuality(petOwner: BattlePetOwner, slot: number) -> quality: BattlePetBreedQuality
```
Flags: secret args only when untainted

#### C_PetBattles.GetIcon
```lua
C_PetBattles.GetIcon(petOwner: BattlePetOwner, slot: number) -> iconFileID: fileID
```
Flags: secret args only when untainted

#### C_PetBattles.GetName
```lua
C_PetBattles.GetName(petOwner: BattlePetOwner, slot: number) -> customName: string, speciesName: string
```
Flags: secret args only when untainted

#### C_PetBattles.IsPlayerNPC
```lua
C_PetBattles.IsPlayerNPC() -> isPlayerNPC: bool
```

#### C_PetBattles.IsWildBattle
```lua
C_PetBattles.IsWildBattle() -> isWildBattle: bool
```

