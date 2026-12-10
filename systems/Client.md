# Client (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `FlashClientIcon(briefly)` |  |  |
| `GetBillingTimeRested()` | billingTimeRested |  |
| `GetFileIDFromPath(filePath)` | fileID |  |
| `GetFramerate()` | framerate |  |
| `IsCpuBound()` | isCpuBound |  |
| `PlatformIsHandheld()` | isHandheld |  |
| `ReportBug(description)` |  |  |
| `ReportSuggestion(description)` |  |  |
| `RestartGx()` |  |  |
| `Screenshot()` |  |  |
| `UIReload()` |  |  |
| `UpdateWindow()` |  |  |

### Signatures

#### FlashClientIcon
```lua
FlashClientIcon(briefly: bool)
```
Flags: secret args only when untainted

#### GetBillingTimeRested
```lua
GetBillingTimeRested() -> billingTimeRested: number
```

#### GetFileIDFromPath
```lua
GetFileIDFromPath(filePath: cstring) -> fileID: fileID
```
Flags: secret args only when untainted

#### GetFramerate
```lua
GetFramerate() -> framerate: number
```

#### IsCpuBound
```lua
IsCpuBound() -> isCpuBound: bool?
```

#### PlatformIsHandheld
```lua
PlatformIsHandheld() -> isHandheld: bool
```

#### ReportBug
```lua
ReportBug(description: cstring)
```
Flags: secret args only when untainted

#### ReportSuggestion
```lua
ReportSuggestion(description: cstring)
```
Flags: secret args only when untainted

#### RestartGx
```lua
RestartGx()
```

#### Screenshot
```lua
Screenshot()
```

#### UIReload
```lua
UIReload()
```

#### UpdateWindow
```lua
UpdateWindow()
```

