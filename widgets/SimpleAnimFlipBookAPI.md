# SimpleAnimFlipBookAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetFlipBookColumns()` | columns | ✅ | ✅ |  |
| `GetFlipBookFrameHeight()` | height | ✅ | ✅ |  |
| `GetFlipBookFrameWidth()` | width | ✅ | ✅ |  |
| `GetFlipBookFrames()` | frames | ✅ | ✅ |  |
| `GetFlipBookRows()` | rows | ✅ | ✅ |  |
| `SetFlipBookColumns(columns)` |  | ✅ | ✅ |  |
| `SetFlipBookFrameHeight(height)` |  | ✅ | ✅ |  |
| `SetFlipBookFrameWidth(width)` |  | ✅ | ✅ |  |
| `SetFlipBookFrames(frames)` |  | ✅ | ✅ |  |
| `SetFlipBookRows(rows)` |  | ✅ | ✅ |  |

### Signatures

#### GetFlipBookColumns
```lua
GetFlipBookColumns() -> columns: number
```

#### GetFlipBookFrameHeight
```lua
GetFlipBookFrameHeight() -> height: number
```

#### GetFlipBookFrameWidth
```lua
GetFlipBookFrameWidth() -> width: number
```

#### GetFlipBookFrames
```lua
GetFlipBookFrames() -> frames: number
```

#### GetFlipBookRows
```lua
GetFlipBookRows() -> rows: number
```

#### SetFlipBookColumns
```lua
SetFlipBookColumns(columns: number)
```
Flags: secret args only when untainted

#### SetFlipBookFrameHeight
```lua
SetFlipBookFrameHeight(height: number)
```
Flags: secret args only when untainted

#### SetFlipBookFrameWidth
```lua
SetFlipBookFrameWidth(width: number)
```
Flags: secret args only when untainted

#### SetFlipBookFrames
```lua
SetFlipBookFrames(frames: number)
```
Flags: secret args only when untainted

#### SetFlipBookRows
```lua
SetFlipBookRows(rows: number)
```
Flags: secret args only when untainted

