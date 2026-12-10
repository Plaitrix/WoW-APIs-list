# ScribeUI (`C_ScribeUI`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_ScribeUI.GetClassInfoFromClassID(classID)` | classInfo |  |
| `C_ScribeUI.GetCurrClassID()` | classID |  |
| `C_ScribeUI.SetCurrClassID(classID)` |  |  |

### Signatures

#### C_ScribeUI.GetClassInfoFromClassID
```lua
C_ScribeUI.GetClassInfoFromClassID(classID: ScribeClassID) -> classInfo: ScribeClassInfo?
```
Flags: secret args only when untainted

#### C_ScribeUI.GetCurrClassID
```lua
C_ScribeUI.GetCurrClassID() -> classID: ScribeClassID
```

#### C_ScribeUI.SetCurrClassID
```lua
C_ScribeUI.SetCurrClassID(classID: ScribeClassID)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `SCRIBE_CLASS_CHANGED` | classID |  |

## Tables (enums and structures)

### ScribeClassID (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ScribeClassID | = 1492 |
| `Witch` | ScribeClassID | = 1496 |
| `Slayer` | ScribeClassID | = 1497 |
| `Inquisitor` | ScribeClassID | = 1498 |

### ScribeClassInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `className` | string |  |
| `classDescription` | string |  |
| `classTextureAtlasName` | string |  |
| `traitTreeID` | number |  |

