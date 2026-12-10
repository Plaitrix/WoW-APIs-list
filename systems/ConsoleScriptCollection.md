# ConsoleScriptCollection (`C_ConsoleScriptCollection`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ConsoleScriptCollection.GetCollectionDataByID(collectionID)` | data | ✅ | ✅ |  |
| `C_ConsoleScriptCollection.GetCollectionDataByTag(collectionTag)` | data | ✅ | ✅ |  |
| `C_ConsoleScriptCollection.GetElements(collectionID)` | elementIDs | ✅ | ✅ |  |
| `C_ConsoleScriptCollection.GetScriptData(consoleScriptID)` | data | ✅ | ✅ |  |

### Signatures

#### C_ConsoleScriptCollection.GetCollectionDataByID
```lua
C_ConsoleScriptCollection.GetCollectionDataByID(collectionID: number) -> data: ConsoleScriptCollectionData?
```
Flags: secret args only when untainted

#### C_ConsoleScriptCollection.GetCollectionDataByTag
```lua
C_ConsoleScriptCollection.GetCollectionDataByTag(collectionTag: string) -> data: ConsoleScriptCollectionData?
```
Flags: secret args only when untainted

#### C_ConsoleScriptCollection.GetElements
```lua
C_ConsoleScriptCollection.GetElements(collectionID: number) -> elementIDs: ConsoleScriptCollectionElementData[]
```
Flags: secret args only when untainted

#### C_ConsoleScriptCollection.GetScriptData
```lua
C_ConsoleScriptCollection.GetScriptData(consoleScriptID: number) -> data: ConsoleScriptData
```
Flags: secret args only when untainted

## Tables (enums and structures)

### ConsoleScriptCollectionData (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `name` | cstring |  |

### ConsoleScriptCollectionElementData (Structure)
| Field | Type | Notes |
|---|---|---|
| `collectionID` | number? |  |
| `consoleScriptID` | number? |  |

### ConsoleScriptData (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `name` | cstring |  |
| `help` | cstring |  |
| `script` | cstring |  |
| `params` | cstring |  |
| `isLuaScript` | bool |  |

### ConsoleScriptParameter (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `description` | string |  |

