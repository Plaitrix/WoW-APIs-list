# AutoComplete (`C_AutoComplete`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AutoComplete.GetAutoCompletePresenceID(name)` | presenceID | ✅ | ✅ |  |
| `C_AutoComplete.GetAutoCompleteRealms()` | realms | ✅ | ✅ |  |
| `C_AutoComplete.GetAutoCompleteResults(name, numResults, cursorPosition, allowFullMatch, includeFlags, excludeFlags)` | results | ✅ | ✅ |  |
| `C_AutoComplete.IsRecognizedName(name, includeFlags, excludeFlags)` | isRecognizedName | ✅ | ✅ |  |

### Signatures

#### C_AutoComplete.GetAutoCompletePresenceID
```lua
C_AutoComplete.GetAutoCompletePresenceID(name: cstring) -> presenceID: number?
```
Flags: secret args only when untainted

#### C_AutoComplete.GetAutoCompleteRealms
```lua
C_AutoComplete.GetAutoCompleteRealms() -> realms: string[]
```

#### C_AutoComplete.GetAutoCompleteResults
```lua
C_AutoComplete.GetAutoCompleteResults(name: cstring, numResults: number, cursorPosition: number, allowFullMatch: bool, includeFlags: number, excludeFlags: number) -> results: AutoCompleteResult[]
```
Flags: secret args only when untainted

#### C_AutoComplete.IsRecognizedName
```lua
C_AutoComplete.IsRecognizedName(name: cstring, includeFlags: number, excludeFlags: number) -> isRecognizedName: bool
```
Flags: secret args only when untainted

## Tables (enums and structures)

### AutoCompleteResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `priority` | AutoCompletePriority |  |
| `bnetID` | number |  |

