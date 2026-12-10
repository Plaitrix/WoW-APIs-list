# SimpleBrowserAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ClearFocus()` |  | ✅ | ✅ |  |
| `CopyExternalLink()` |  | ✅ | ✅ |  |
| `DeleteCookies()` |  | ✅ | ✅ |  |
| `NavigateBack()` |  | ✅ | ✅ |  |
| `NavigateForward()` |  | ✅ | ✅ |  |
| `NavigateHome(urlType)` |  | ✅ | ✅ |  |
| `NavigateReload()` |  | ✅ | ✅ |  |
| `NavigateStop()` |  | ✅ | ✅ |  |
| `OpenExternalLink()` |  | ✅ | ✅ |  |
| `OpenTicket(index)` |  | ✅ | ✅ |  |
| `SetFocus()` |  | ✅ | ✅ |  |
| `SetZoom(zoom)` |  | ✅ | ✅ |  |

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

