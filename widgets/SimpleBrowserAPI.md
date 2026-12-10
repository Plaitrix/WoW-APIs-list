# SimpleBrowserAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `ClearFocus()` |  |  |
| `CopyExternalLink()` |  |  |
| `DeleteCookies()` |  |  |
| `NavigateBack()` |  |  |
| `NavigateForward()` |  |  |
| `NavigateHome(urlType)` |  |  |
| `NavigateReload()` |  |  |
| `NavigateStop()` |  |  |
| `OpenExternalLink()` |  |  |
| `OpenTicket(index)` |  |  |
| `SetFocus()` |  |  |
| `SetZoom(zoom)` |  |  |

### Signatures

#### ClearFocus
```lua
ClearFocus()
```

#### CopyExternalLink
```lua
CopyExternalLink()
```

#### DeleteCookies
```lua
DeleteCookies()
```

#### NavigateBack
```lua
NavigateBack()
```

#### NavigateForward
```lua
NavigateForward()
```

#### NavigateHome
```lua
NavigateHome(urlType: cstring)
```
Flags: secret args only when untainted

#### NavigateReload
```lua
NavigateReload()
```

#### NavigateStop
```lua
NavigateStop()
```

#### OpenExternalLink
```lua
OpenExternalLink()
```

#### OpenTicket
```lua
OpenTicket(index: number)
```
Flags: secret args only when untainted

#### SetFocus
```lua
SetFocus()
```

#### SetZoom
```lua
SetZoom(zoom: number)
```
Flags: secret args only when untainted

