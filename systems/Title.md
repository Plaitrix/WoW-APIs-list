# Title (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetCurrentTitle()` | result | ✅ | ✅ |  |
| `GetNumTitles()` | result | ✅ | ✅ |  |
| `GetTitleName(titleMaskID)` | titleString, playerTitle | ✅ | ✅ |  |
| `IsTitleKnown(titleMaskID)` | result | ✅ | ✅ |  |
| `SetCurrentTitle(titleMaskID)` |  | ✅ | ✅ |  |

### Signatures

#### GetCurrentTitle
```lua
GetCurrentTitle() -> result: number
```

#### GetNumTitles
```lua
GetNumTitles() -> result: number
```

#### GetTitleName
```lua
GetTitleName(titleMaskID: number) -> titleString: string, playerTitle: bool
```
Flags: secret args only when untainted

#### IsTitleKnown
```lua
IsTitleKnown(titleMaskID: number) -> result: bool
```
Flags: secret args only when untainted

#### SetCurrentTitle
```lua
SetCurrentTitle(titleMaskID: number)
```
Flags: secret args only when untainted

