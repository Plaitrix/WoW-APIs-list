# FrameAPIQuestPOI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetNumTooltips()` | numObjectives |  |
| `GetTooltipIndex(index)` | objectiveIndex |  |
| `UpdateMouseOverTooltip(x, y)` | questID, numObjectives |  |

### Signatures

#### GetNumTooltips
```lua
GetNumTooltips() -> numObjectives: number
```

#### GetTooltipIndex
```lua
GetTooltipIndex(index: luaIndex) -> objectiveIndex: number
```
Flags: secret args only when untainted

#### UpdateMouseOverTooltip
```lua
UpdateMouseOverTooltip(x: number, y: number) -> questID: number?, numObjectives: number?
```
Flags: secret args only when untainted

