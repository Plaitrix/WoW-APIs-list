# Title (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetCurrentTitle()` | result |  |
| `GetNumTitles()` | result |  |
| `GetTitleName(titleMaskID)` | titleString, playerTitle |  |
| `IsTitleKnown(titleMaskID)` | result |  |
| `SetCurrentTitle(titleMaskID)` |  |  |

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

