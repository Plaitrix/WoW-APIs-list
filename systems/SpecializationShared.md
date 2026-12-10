# SpecializationShared (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetSpecializationInfoForClassID(classID, index, [gender])` | id, name, description, icon, role, recommended, allowedForBoost, masterySpell1, masterySpell2 | ✅ | ✅ |  |
| `GetSpecializationInfoForSpecID(specID, [gender])` | id, name, description, icon, role, recommended, allowedForBoost, masterySpell1, masterySpell2 | ✅ | ✅ |  |
| `GetSpecializationNameForSpecID(specID, [gender])` | name | ✅ | ✅ |  |
| `GetSpecializationSystem()` | system | ✅ | ✅ |  |
| `HasLootSpecializations()` | hasLootSpecializations | ✅ | ✅ |  |

### Signatures

#### GetSpecializationInfoForClassID
```lua
GetSpecializationInfoForClassID(classID: number, index: luaIndex, gender: UnitSex?) -> id: number, name: cstring, description: string, icon: fileID, role: cstring, recommended: bool, allowedForBoost: bool, masterySpell1: number?, masterySpell2: number?
```
Flags: secret args only when untainted

#### GetSpecializationInfoForSpecID
```lua
GetSpecializationInfoForSpecID(specID: number, gender: UnitSex?) -> id: number, name: cstring, description: string, icon: fileID, role: cstring, recommended: bool, allowedForBoost: bool, masterySpell1: number?, masterySpell2: number?
```
Flags: secret args only when untainted

#### GetSpecializationNameForSpecID
```lua
GetSpecializationNameForSpecID(specID: number, gender: UnitSex?) -> name: cstring?
```
Flags: secret args only when untainted

#### GetSpecializationSystem
```lua
GetSpecializationSystem() -> system: SpecializationSystem
```

#### HasLootSpecializations
```lua
HasLootSpecializations() -> hasLootSpecializations: bool
```

## Tables (enums and structures)

### SpecializationInfoResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `name` | cstring |  |
| `description` | string |  |
| `icon` | fileID |  |
| `role` | cstring |  |
| `recommended` | bool |  |
| `allowedForBoost` | bool |  |
| `masterySpell1` | number? |  |
| `masterySpell2` | number? |  |

### SpecializationSystem (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `TalentTab` | SpecializationSystem | = 0 |
| `ChrSpecialization` | SpecializationSystem | = 1 |

