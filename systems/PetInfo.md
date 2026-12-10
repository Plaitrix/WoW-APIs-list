# PetInfo (`C_PetInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PetInfo.CanPetEatItem(itemID)` | canEat | ✅ | ✅ |  |
| `C_PetInfo.GetPetFoodTypes()` | foodTypes | ✅ | ✅ |  |
| `C_PetInfo.GetPetHappiness()` | happiness, damagePercentage, loyaltyRate | ✅ | ✅ |  |
| `C_PetInfo.GetPetLoyalty()` | loyaltyName | ✅ | ✅ |  |
| `C_PetInfo.GetPetTalentTree()` | talentTreeName | ✅ | ✅ |  |
| `C_PetInfo.GetPetTamersForMap(uiMapID)` | petTamers | ✅ | ✅ |  |
| `C_PetInfo.GetPetTrainingPoints()` | totalPoints, usedPoints | ✅ | ✅ |  |
| `C_PetInfo.GetPetUIModelSceneID()` | modelSceneID | ✅ | ✅ |  |
| `C_PetInfo.GetSpellForPetAction(actionID)` | spellID | ✅ | ✅ |  |
| `C_PetInfo.IsPetActionPassive(actionID)` | isPassive | ✅ | ✅ |  |
| `C_PetInfo.IsPetOrderMoveToPending()` | isPetOrderMoveToPending | ✅ | ✅ |  |
| `C_PetInfo.PetAbandon([petNumber])` |  | ✅ | ✅ |  |
| `C_PetInfo.PetAssistMode()` |  | ✅ | ✅ |  |
| `C_PetInfo.PetRename(name, [petNumber], [declensions])` |  | ✅ | ✅ |  |

### Signatures

#### C_PetInfo.CanPetEatItem
```lua
C_PetInfo.CanPetEatItem(itemID: number) -> canEat: bool
```
Flags: secret args only when untainted

#### C_PetInfo.GetPetFoodTypes
```lua
C_PetInfo.GetPetFoodTypes() -> foodTypes: string[]
```

#### C_PetInfo.GetPetHappiness
```lua
C_PetInfo.GetPetHappiness() -> happiness: number, damagePercentage: number, loyaltyRate: number
```

#### C_PetInfo.GetPetLoyalty
```lua
C_PetInfo.GetPetLoyalty() -> loyaltyName: string
```

#### C_PetInfo.GetPetTalentTree
```lua
C_PetInfo.GetPetTalentTree() -> talentTreeName: stringView
```

#### C_PetInfo.GetPetTamersForMap
```lua
C_PetInfo.GetPetTamersForMap(uiMapID: number) -> petTamers: PetTamerMapInfo[]
```
Flags: secret args only when untainted

#### C_PetInfo.GetPetTrainingPoints
```lua
C_PetInfo.GetPetTrainingPoints() -> totalPoints: number, usedPoints: number
```

#### C_PetInfo.GetPetUIModelSceneID
```lua
C_PetInfo.GetPetUIModelSceneID() -> modelSceneID: number
```

#### C_PetInfo.GetSpellForPetAction
```lua
C_PetInfo.GetSpellForPetAction(actionID: number) -> spellID: number?
```
Flags: secret args only when untainted

#### C_PetInfo.IsPetActionPassive
```lua
C_PetInfo.IsPetActionPassive(actionID: number) -> isPassive: bool
```
Flags: secret args only when untainted

#### C_PetInfo.IsPetOrderMoveToPending
```lua
C_PetInfo.IsPetOrderMoveToPending() -> isPetOrderMoveToPending: bool
```

#### C_PetInfo.PetAbandon
```lua
C_PetInfo.PetAbandon(petNumber: number?)
```
Flags: secret args only when untainted

#### C_PetInfo.PetAssistMode
```lua
C_PetInfo.PetAssistMode()
```

#### C_PetInfo.PetRename
```lua
C_PetInfo.PetRename(name: cstring, petNumber: number?, declensions: cstring[]?)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PET_ATTACK_START` |  | ✅ | ✅ |  |
| `PET_ATTACK_STOP` |  | ✅ | ✅ |  |
| `PET_BAR_HIDEGRID` |  | ✅ | ✅ |  |
| `PET_BAR_SHOWGRID` |  | ✅ | ✅ |  |
| `PET_BAR_UPDATE_COOLDOWN` |  | ✅ | ✅ |  |
| `PET_DISMISS_START` | delay | ✅ | ✅ |  |
| `PET_FORCE_NAME_DECLENSION` | name, petNumber, declinedName1, declinedName2, declinedName3, declinedName4, declinedName5 | ✅ | ✅ |  |
| `PET_ORDER_MOVE_TO_PENDING_CHANGED` | isPetOrderMoveToPending | ✅ | ✅ |  |
| `PET_UI_CLOSE` |  | ✅ | ✅ |  |
| `RAISED_AS_GHOUL` |  | ✅ | ✅ |  |
| `UPDATE_POSSESS_BAR` |  | ✅ | ✅ |  |
| `UPDATE_VEHICLE_ACTIONBAR` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### PetTamerMapInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `atlasName` | string? |  |
| `textureIndex` | number? |  |

