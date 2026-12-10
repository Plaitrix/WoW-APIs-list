# SimpleScrollFrameAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetHorizontalScroll()` | offset | ✅ | ✅ | secret for aspect: 4194304 |
| `GetHorizontalScrollRange()` | range | ✅ | ✅ | secret for aspect: 512 |
| `GetScrollChild()` | scrollChild | ✅ | ✅ |  |
| `GetVerticalScroll()` | offset | ✅ | ✅ | secret for aspect: 4194304 |
| `GetVerticalScrollRange()` | range | ✅ | ✅ | secret for aspect: 512 |
| `SetHorizontalScroll(offset)` |  | ✅ | ✅ | protected |
| `SetScrollChild(scrollChild)` |  | ✅ | ✅ | protected |
| `SetVerticalScroll(offset)` |  | ✅ | ✅ | protected |
| `UpdateScrollChildRect()` |  | ✅ | ✅ |  |

### Signatures

#### GetHorizontalScroll
```lua
GetHorizontalScroll() -> offset: uiUnit
```
Flags: secret for aspect: 4194304

#### GetHorizontalScrollRange
```lua
GetHorizontalScrollRange() -> range: uiUnit
```
Flags: secret for aspect: 512

#### GetScrollChild
```lua
GetScrollChild() -> scrollChild: SimpleFrame
```

#### GetVerticalScroll
```lua
GetVerticalScroll() -> offset: uiUnit
```
Flags: secret for aspect: 4194304

#### GetVerticalScrollRange
```lua
GetVerticalScrollRange() -> range: uiUnit
```
Flags: secret for aspect: 512

#### SetHorizontalScroll
```lua
SetHorizontalScroll(offset: uiUnit)
```
Flags: protected, secret args only when untainted

#### SetScrollChild
```lua
SetScrollChild(scrollChild: SimpleFrame)
```
Flags: protected, secret args only when untainted

#### SetVerticalScroll
```lua
SetVerticalScroll(offset: uiUnit)
```
Flags: protected, secret args only when untainted

#### UpdateScrollChildRect
```lua
UpdateScrollChildRect()
```

