# SkillInfo (`C_SkillInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SkillInfo.AbandonSkill(skillLineID)` |  | ✅ | ✅ |  |
| `C_SkillInfo.CollapseSkillHeader(index)` |  | ✅ | ✅ |  |
| `C_SkillInfo.ExpandSkillHeader(index)` |  | ✅ | ✅ |  |
| `C_SkillInfo.GetNumSkillLines()` | numSkillLines | ✅ | ✅ |  |
| `C_SkillInfo.GetSelectedSkill()` | index | ✅ | ✅ |  |
| `C_SkillInfo.GetSkillLineInfo(index)` | skillLineAttributes | ✅ | ✅ |  |
| `C_SkillInfo.GetSkillLineInfoByID(ID)` | skillLineAttributes | ✅ | ✅ |  |
| `C_SkillInfo.SetSelectedSkill(index)` |  | ✅ | ✅ |  |

### Signatures

#### C_SkillInfo.AbandonSkill
```lua
C_SkillInfo.AbandonSkill(skillLineID: number)
```
Flags: secret args only when untainted

#### C_SkillInfo.CollapseSkillHeader
```lua
C_SkillInfo.CollapseSkillHeader(index: luaIndex)
```
Flags: secret args only when untainted

#### C_SkillInfo.ExpandSkillHeader
```lua
C_SkillInfo.ExpandSkillHeader(index: luaIndex)
```
Flags: secret args only when untainted

#### C_SkillInfo.GetNumSkillLines
```lua
C_SkillInfo.GetNumSkillLines() -> numSkillLines: number
```

#### C_SkillInfo.GetSelectedSkill
```lua
C_SkillInfo.GetSelectedSkill() -> index: luaIndex
```

#### C_SkillInfo.GetSkillLineInfo
```lua
C_SkillInfo.GetSkillLineInfo(index: luaIndex) -> skillLineAttributes: SkillLineAttributes?
```
Flags: secret args only when untainted

#### C_SkillInfo.GetSkillLineInfoByID
```lua
C_SkillInfo.GetSkillLineInfoByID(ID: number) -> skillLineAttributes: SkillLineAttributes?
```
Flags: secret args only when untainted

#### C_SkillInfo.SetSelectedSkill
```lua
C_SkillInfo.SetSelectedSkill(index: luaIndex)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SKILL_LINES_CHANGED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### SkillLineAttributes (Structure)
| Field | Type | Notes |
|---|---|---|
| `skillID` | number |  |
| `name` | cstring |  |
| `isHeader` | bool |  |
| `isCollapsed` | bool |  |
| `rank` | number |  |
| `tempPoints` | number |  |
| `modifier` | number |  |
| `maxRank` | number |  |
| `isAbandonable` | bool |  |
| `stepCost` | number |  |
| `rankCost` | number |  |
| `minLevel` | number |  |
| `costType` | number |  |
| `parentSkillLineID` | number |  |
| `skillLineCategoryID` | number |  |
| `description` | cstring |  |

