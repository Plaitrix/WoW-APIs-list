# FrameAPIQuestPOI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetNumTooltips()` | numObjectives | ✅ | ✅ |  |
| `GetTooltipIndex(index)` | objectiveIndex | ✅ | ✅ |  |
| `UpdateMouseOverTooltip(x, y)` | questID, numObjectives | ✅ | ✅ |  |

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

