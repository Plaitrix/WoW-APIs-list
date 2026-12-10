# CreatureInfo (`C_CreatureInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CreatureInfo.GetClassInfo(classID)` | classInfo | ✅ | ✅ |  |
| `C_CreatureInfo.GetCreatureFamilyIDs()` | creatureFamilyIDs | ✅ | ✅ |  |
| `C_CreatureInfo.GetCreatureFamilyInfo(creatureFamilyID)` | creatureFamilyInfo | ✅ | ✅ |  |
| `C_CreatureInfo.GetCreatureID(creatureGUID)` | creatureID | ✅ | ✅ |  |
| `C_CreatureInfo.GetCreatureTypeIDs()` | creatureTypeIDs | ✅ | ✅ |  |
| `C_CreatureInfo.GetCreatureTypeInfo(creatureTypeID)` | creatureTypeInfo | ✅ | ✅ |  |
| `C_CreatureInfo.GetFactionInfo(raceID)` | factionInfo | ✅ | ✅ |  |
| `C_CreatureInfo.GetRaceInfo(raceID)` | raceInfo | ✅ | ✅ |  |

### Signatures

#### C_CreatureInfo.GetClassInfo
```lua
C_CreatureInfo.GetClassInfo(classID: number) -> classInfo: ClassInfo?
```
Flags: secret args only when untainted

#### C_CreatureInfo.GetCreatureFamilyIDs
```lua
C_CreatureInfo.GetCreatureFamilyIDs() -> creatureFamilyIDs: number[]
```

#### C_CreatureInfo.GetCreatureFamilyInfo
```lua
C_CreatureInfo.GetCreatureFamilyInfo(creatureFamilyID: number) -> creatureFamilyInfo: CreatureFamilyInfo?
```
Flags: secret args only when untainted

#### C_CreatureInfo.GetCreatureID
```lua
C_CreatureInfo.GetCreatureID(creatureGUID: WOWGUID) -> creatureID: number?
```
Flags: secret args only when untainted

#### C_CreatureInfo.GetCreatureTypeIDs
```lua
C_CreatureInfo.GetCreatureTypeIDs() -> creatureTypeIDs: number[]
```

#### C_CreatureInfo.GetCreatureTypeInfo
```lua
C_CreatureInfo.GetCreatureTypeInfo(creatureTypeID: number) -> creatureTypeInfo: CreatureTypeInfo?
```
Flags: secret args only when untainted

#### C_CreatureInfo.GetFactionInfo
```lua
C_CreatureInfo.GetFactionInfo(raceID: number) -> factionInfo: FactionInfo?
```
Flags: secret args only when untainted

#### C_CreatureInfo.GetRaceInfo
```lua
C_CreatureInfo.GetRaceInfo(raceID: number) -> raceInfo: RaceInfo?
```
Flags: secret args only when untainted

## Tables (enums and structures)

### ClassInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `className` | string |  |
| `classFile` | string |  |
| `classID` | number |  |

### CreatureFamilyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `name` | cstring |  |
| `iconFile` | fileID? |  |

### CreatureTypeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `name` | cstring |  |

### FactionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `groupTag` | cstring |  |

### RaceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `raceName` | string |  |
| `clientFileString` | string |  |
| `raceID` | number |  |

