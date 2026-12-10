# FrameAPISimpleCheckout (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `CancelOpenCheckout()` |  | restricted |
| `ClearFocus()` |  |  |
| `CloseCheckout()` |  | restricted |
| `CopyExternalLink()` |  |  |
| `OpenCheckout(checkoutID)` | wasOpened | restricted |
| `OpenExternalLink()` |  |  |
| `SetFocus()` |  |  |
| `SetZoom(zoomLevel)` |  | restricted |

### Signatures

#### CancelOpenCheckout
```lua
CancelOpenCheckout()
```
Flags: restricted

#### ClearFocus
```lua
ClearFocus()
```

#### CloseCheckout
```lua
CloseCheckout()
```
Flags: restricted

#### CopyExternalLink
```lua
CopyExternalLink()
```

#### OpenCheckout
```lua
OpenCheckout(checkoutID: number) -> wasOpened: bool
```
Flags: restricted, secret args only when untainted

#### OpenExternalLink
```lua
OpenExternalLink()
```

#### SetFocus
```lua
SetFocus()
```

#### SetZoom
```lua
SetZoom(zoomLevel: number)
```
Flags: restricted, secret args only when untainted

