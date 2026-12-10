# SpecializationInfo (`C_SpecializationInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SpecializationInfo.CanPlayerUsePVPTalentUI()` | canUse, failureReason | ✅ | ✅ |  |
| `C_SpecializationInfo.CanPlayerUseTalentSpecUI()` | canUse, failureReason | ✅ | ✅ |  |
| `C_SpecializationInfo.CanPlayerUseTalentUI()` | canUse, failureReason | ✅ | ✅ |  |
| `C_SpecializationInfo.GetActiveSpecGroup([isInspect], [isPet])` | groupIndex | ✅ | ✅ |  |
| `C_SpecializationInfo.GetAllClassIDs()` | allClassIDs | ✅ | ✅ |  |
| `C_SpecializationInfo.GetAllSelectedPvpTalentIDs()` | selectedPvpTalentIDs | ✅ | ✅ |  |
| `C_SpecializationInfo.GetClassIDFromSpecID(specID)` | classID | ✅ | ✅ |  |
| `C_SpecializationInfo.GetCombatConfigIDForSpecGroup(groupIndex)` | configID | ✅ | ✅ |  |
| `C_SpecializationInfo.GetInspectSelectedPvpTalent(inspectedUnit, talentIndex)` | selectedTalentID | ✅ | ✅ |  |
| `C_SpecializationInfo.GetInspectSpecialization(unit)` | specializationID | ✅ | ✅ | secret when unit identity restricted |
| `C_SpecializationInfo.GetNumSpecializationsForClassID(classID)` | specCount | ✅ | ✅ |  |
| `C_SpecializationInfo.GetPvpTalentAlertStatus()` | hasUnspentSlot, hasNewTalent | ✅ | ✅ |  |
| `C_SpecializationInfo.GetPvpTalentInfo(talentID)` | talentInfo | ✅ | ✅ |  |
| `C_SpecializationInfo.GetPvpTalentSlotInfo(talentIndex)` | slotInfo | ✅ | ✅ |  |
| `C_SpecializationInfo.GetPvpTalentSlotUnlockLevel(talentIndex)` | requiredLevel | ✅ | ✅ |  |
| `C_SpecializationInfo.GetPvpTalentUnlockLevel(talentID)` | requiredLevel | ✅ | ✅ |  |
| `C_SpecializationInfo.GetSpecIDs(specSetID)` | specIDs | ✅ | ✅ |  |
| `C_SpecializationInfo.GetSpecialization([isInspect], [isPet], [specGroupIndex])` | specializationIndex | ✅ | ✅ |  |
| `C_SpecializationInfo.GetSpecializationInfo(specializationIndex, isInspect, isPet, [inspectTarget], [sex], [groupIndex], [classID])` | specId, name, description, icon, role, primaryStat, pointsSpent, background, previewPointsSpent, isUnlocked | ✅ | ✅ |  |
| `C_SpecializationInfo.GetSpecializationMasterySpells(specializationIndex, [isInspect], [isPet])` | spellIDs | ✅ | ✅ |  |
| `C_SpecializationInfo.GetSpellsDisplay(specializationID)` | spellID | ✅ | ✅ |  |
| `C_SpecializationInfo.GetTalentInfo(query)` | result | ✅ | ✅ |  |
| `C_SpecializationInfo.HasPlayerEarnedATalentPoint()` | hasEarned | ✅ | ✅ |  |
| `C_SpecializationInfo.IsInitialized()` | isSpecializationDataInitialized | ✅ | ✅ |  |
| `C_SpecializationInfo.IsPvpTalentLocked(talentID)` | locked | ✅ | ✅ |  |
| `C_SpecializationInfo.IsSpecSelectionEnabled(classID)` | enabled | ✅ | ✅ |  |
| `C_SpecializationInfo.MatchesCurrentSpecSet(specSetID)` | matches | ✅ | ✅ |  |
| `C_SpecializationInfo.SetActiveSpecGroup(groupIndex)` |  | ✅ | ✅ |  |
| `C_SpecializationInfo.SetPetSpecialization(specIndex, [petNumber])` |  | ✅ | ✅ |  |
| `C_SpecializationInfo.SetPvpTalentLocked(talentID, locked)` |  | ✅ | ✅ |  |
| `C_SpecializationInfo.SetSpecialization(specIndex)` | success | ✅ | ✅ |  |

### Signatures

#### C_SpecializationInfo.CanPlayerUsePVPTalentUI
```lua
C_SpecializationInfo.CanPlayerUsePVPTalentUI() -> canUse: bool, failureReason: string
```

#### C_SpecializationInfo.CanPlayerUseTalentSpecUI
```lua
C_SpecializationInfo.CanPlayerUseTalentSpecUI() -> canUse: bool, failureReason: string
```

#### C_SpecializationInfo.CanPlayerUseTalentUI
```lua
C_SpecializationInfo.CanPlayerUseTalentUI() -> canUse: bool, failureReason: string
```

#### C_SpecializationInfo.GetActiveSpecGroup
```lua
C_SpecializationInfo.GetActiveSpecGroup(isInspect: bool?, isPet: bool?) -> groupIndex: luaIndex
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetAllClassIDs
```lua
C_SpecializationInfo.GetAllClassIDs() -> allClassIDs: number[]
```

#### C_SpecializationInfo.GetAllSelectedPvpTalentIDs
```lua
C_SpecializationInfo.GetAllSelectedPvpTalentIDs() -> selectedPvpTalentIDs: number[]
```

#### C_SpecializationInfo.GetClassIDFromSpecID
```lua
C_SpecializationInfo.GetClassIDFromSpecID(specID: number) -> classID: number?
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetCombatConfigIDForSpecGroup
```lua
C_SpecializationInfo.GetCombatConfigIDForSpecGroup(groupIndex: luaIndex) -> configID: number?
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetInspectSelectedPvpTalent
```lua
C_SpecializationInfo.GetInspectSelectedPvpTalent(inspectedUnit: UnitToken, talentIndex: number) -> selectedTalentID: number?
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetInspectSpecialization
```lua
C_SpecializationInfo.GetInspectSpecialization(unit: UnitToken) -> specializationID: number
```
Flags: secret when unit identity restricted, secret args only when untainted

#### C_SpecializationInfo.GetNumSpecializationsForClassID
```lua
C_SpecializationInfo.GetNumSpecializationsForClassID(classID: number) -> specCount: number
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetPvpTalentAlertStatus
```lua
C_SpecializationInfo.GetPvpTalentAlertStatus() -> hasUnspentSlot: bool, hasNewTalent: bool
```

#### C_SpecializationInfo.GetPvpTalentInfo
```lua
C_SpecializationInfo.GetPvpTalentInfo(talentID: number) -> talentInfo: PvpTalentInfo?
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetPvpTalentSlotInfo
```lua
C_SpecializationInfo.GetPvpTalentSlotInfo(talentIndex: number) -> slotInfo: PvpTalentSlotInfo?
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetPvpTalentSlotUnlockLevel
```lua
C_SpecializationInfo.GetPvpTalentSlotUnlockLevel(talentIndex: number) -> requiredLevel: number?
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetPvpTalentUnlockLevel
```lua
C_SpecializationInfo.GetPvpTalentUnlockLevel(talentID: number) -> requiredLevel: number?
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetSpecIDs
```lua
C_SpecializationInfo.GetSpecIDs(specSetID: number) -> specIDs: number[]
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetSpecialization
```lua
C_SpecializationInfo.GetSpecialization(isInspect: bool?, isPet: bool?, specGroupIndex: luaIndex?) -> specializationIndex: luaIndex
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetSpecializationInfo
```lua
C_SpecializationInfo.GetSpecializationInfo(specializationIndex: luaIndex, isInspect: bool, isPet: bool, inspectTarget: string?, sex: number?, groupIndex: luaIndex?, classID: number?) -> specId: number, name: string?, description: string?, icon: fileID?, role: string?, primaryStat: luaIndex?, pointsSpent: number, background: string?, previewPointsSpent: number, isUnlocked: bool
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetSpecializationMasterySpells
```lua
C_SpecializationInfo.GetSpecializationMasterySpells(specializationIndex: luaIndex, isInspect: bool?, isPet: bool?) -> spellIDs: number[]
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetSpellsDisplay
```lua
C_SpecializationInfo.GetSpellsDisplay(specializationID: number) -> spellID: number[]
```
Flags: secret args only when untainted

#### C_SpecializationInfo.GetTalentInfo
```lua
C_SpecializationInfo.GetTalentInfo(query: TalentInfoQuery) -> result: TalentInfoResult?
```
Flags: secret args only when untainted

#### C_SpecializationInfo.HasPlayerEarnedATalentPoint
```lua
C_SpecializationInfo.HasPlayerEarnedATalentPoint() -> hasEarned: bool
```

#### C_SpecializationInfo.IsInitialized
```lua
C_SpecializationInfo.IsInitialized() -> isSpecializationDataInitialized: bool
```

#### C_SpecializationInfo.IsPvpTalentLocked
```lua
C_SpecializationInfo.IsPvpTalentLocked(talentID: number) -> locked: bool
```
Flags: secret args only when untainted

#### C_SpecializationInfo.IsSpecSelectionEnabled
```lua
C_SpecializationInfo.IsSpecSelectionEnabled(classID: number) -> enabled: bool
```
Flags: secret args only when untainted

#### C_SpecializationInfo.MatchesCurrentSpecSet
```lua
C_SpecializationInfo.MatchesCurrentSpecSet(specSetID: number) -> matches: bool
```
Flags: secret args only when untainted

#### C_SpecializationInfo.SetActiveSpecGroup
```lua
C_SpecializationInfo.SetActiveSpecGroup(groupIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_SpecializationInfo.SetPetSpecialization
```lua
C_SpecializationInfo.SetPetSpecialization(specIndex: luaIndex, petNumber: number?)
```
Flags: secret args only when untainted

#### C_SpecializationInfo.SetPvpTalentLocked
```lua
C_SpecializationInfo.SetPvpTalentLocked(talentID: number, locked: bool)
```
Flags: secret args only when untainted

#### C_SpecializationInfo.SetSpecialization
```lua
C_SpecializationInfo.SetSpecialization(specIndex: luaIndex) -> success: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACTIVE_TALENT_GROUP_CHANGED` | curr, prev | ✅ | ✅ |  |
| `CONFIRM_PET_UNLEARN` | cost | ✅ | ✅ |  |
| `CONFIRM_TALENT_WIPE` | cost, respecType | ✅ | ✅ |  |
| `PET_SPECIALIZATION_CHANGED` |  | ✅ | ✅ |  |
| `PLAYER_LEARN_PVP_TALENT_FAILED` |  | ✅ | ✅ |  |
| `PLAYER_LEARN_TALENT_FAILED` |  | ✅ | ✅ |  |
| `PLAYER_PVP_TALENT_UPDATE` |  | ✅ | ✅ |  |
| `PLAYER_TALENT_UPDATE` |  | ✅ | ✅ |  |
| `SPEC_INVOLUNTARILY_CHANGED` | isPet | ✅ | ✅ |  |
| `TALENTS_INVOLUNTARILY_RESET` | isPetTalents | ✅ | ✅ |  |

## Tables (enums and structures)

### PvpTalentInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `talentID` | number |  |
| `name` | string |  |
| `icon` | number |  |
| `selected` | bool |  |
| `available` | bool |  |
| `spellID` | number |  |
| `unlocked` | bool |  |
| `known` | bool |  |
| `grantedByAura` | bool |  |
| `dependenciesUnmet` | bool |  |
| `dependenciesUnmetReason` | string? |  |

### PvpTalentSlotInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `enabled` | bool |  |
| `level` | number |  |
| `selectedTalentID` | number? |  |
| `availableTalentIDs` | number[] |  |

### SpecializationInfoOutput (Structure)
| Field | Type | Notes |
|---|---|---|
| `specId` | number | default 0 |
| `name` | string? |  |
| `description` | string? |  |
| `icon` | fileID? |  |
| `role` | string? |  |
| `primaryStat` | luaIndex? |  |
| `pointsSpent` | number | default 0 |
| `background` | string? |  |
| `previewPointsSpent` | number | default 0 |
| `isUnlocked` | bool | default True |

### SpecializationInfoQuery (Structure)
| Field | Type | Notes |
|---|---|---|
| `specializationIndex` | luaIndex |  |
| `isInspect` | bool | default False |
| `isPet` | bool | default False |
| `inspectTarget` | string? |  |
| `sex` | number? |  |
| `groupIndex` | luaIndex? |  |
| `classID` | number? |  |

### TalentInfoQuery (Structure)
| Field | Type | Notes |
|---|---|---|
| `groupIndex` | luaIndex? |  |
| `isInspect` | bool | default False |
| `tier` | luaIndex? |  |
| `column` | luaIndex? |  |
| `target` | UnitToken? |  |
| `specializationIndex` | luaIndex? |  |
| `talentIndex` | luaIndex? |  |
| `isPet` | bool | default False |

### TalentInfoResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `talentID` | number | default 0 |
| `name` | string |  |
| `icon` | fileID |  |
| `tier` | luaIndex |  |
| `column` | luaIndex |  |
| `selected` | bool | default False |
| `available` | bool | default False |
| `spellID` | number | default 0 |
| `isPVPTalentUnlocked` | bool | default False |
| `known` | bool | default False |
| `grantedByAura` | bool | default False |
| `rank` | luaIndex |  |
| `maxRank` | luaIndex |  |
| `meetsPrereq` | bool | default False |
| `previewRank` | luaIndex |  |
| `meetsPreviewPrereq` | bool | default False |
| `isExceptional` | bool | default False |
| `hasGoldBorder` | bool | default False |

