# SimpleScrollFrameAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetHorizontalScroll()` | offset | secret for aspect: Enum.SecretAspect.ScrollOffset |
| `GetHorizontalScrollRange()` | range | secret for aspect: Enum.SecretAspect.ScrollRange |
| `GetScrollChild()` | scrollChild |  |
| `GetVerticalScroll()` | offset | secret for aspect: Enum.SecretAspect.ScrollOffset |
| `GetVerticalScrollRange()` | range | secret for aspect: Enum.SecretAspect.ScrollRange |
| `SetHorizontalScroll(offset)` |  | protected |
| `SetScrollChild(scrollChild)` |  | protected |
| `SetVerticalScroll(offset)` |  | protected |
| `UpdateScrollChildRect()` |  |  |

### Signatures

#### GetHorizontalScroll
```lua
GetHorizontalScroll() -> offset: uiUnit
```
Flags: secret for aspect: Enum.SecretAspect.ScrollOffset

#### GetHorizontalScrollRange
```lua
GetHorizontalScrollRange() -> range: uiUnit
```
Flags: secret for aspect: Enum.SecretAspect.ScrollRange

#### GetScrollChild
```lua
GetScrollChild() -> scrollChild: SimpleFrame
```

#### GetVerticalScroll
```lua
GetVerticalScroll() -> offset: uiUnit
```
Flags: secret for aspect: Enum.SecretAspect.ScrollOffset

#### GetVerticalScrollRange
```lua
GetVerticalScrollRange() -> range: uiUnit
```
Flags: secret for aspect: Enum.SecretAspect.ScrollRange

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

