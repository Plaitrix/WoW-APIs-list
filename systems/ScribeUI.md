# ScribeUI (`C_ScribeUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ❌ not in Forever

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ScribeUI.GetClassInfoFromClassID(classID)` | classInfo | ✅ | ❌ |  |
| `C_ScribeUI.GetCurrClassID()` | classID | ✅ | ❌ |  |
| `C_ScribeUI.SetCurrClassID(classID)` |  | ✅ | ❌ |  |

### Signatures

#### C_ScribeUI.GetClassInfoFromClassID
```lua
C_ScribeUI.GetClassInfoFromClassID(classID: ScribeClassID) -> classInfo: ScribeClassInfo?
```
Not in Forever.
Flags: secret args only when untainted

#### C_ScribeUI.GetCurrClassID
```lua
C_ScribeUI.GetCurrClassID() -> classID: ScribeClassID
```
Not in Forever.

#### C_ScribeUI.SetCurrClassID
```lua
C_ScribeUI.SetCurrClassID(classID: ScribeClassID)
```
Not in Forever.
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SCRIBE_CLASS_CHANGED` | classID | ✅ | ❌ |  |

## Tables (enums and structures)

### ScribeClassID (Enumeration)
Retail ✅ · Forever ❌
| Field | Type | Notes |
|---|---|---|
| `None` | ScribeClassID | = 1492 |
| `Witch` | ScribeClassID | = 1496 |
| `Slayer` | ScribeClassID | = 1497 |
| `Inquisitor` | ScribeClassID | = 1498 |

### ScribeClassInfo (Structure)
Retail ✅ · Forever ❌
| Field | Type | Notes |
|---|---|---|
| `className` | string |  |
| `classDescription` | string |  |
| `classTextureAtlasName` | string |  |
| `traitTreeID` | number |  |

