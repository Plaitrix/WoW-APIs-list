# Build (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetBuildInfo()` | buildVersion, buildNumber, buildDate, interfaceVersion, localizedVersion, buildInfo |  |
| `GetBuildOption(name)` | isSet |  |
| `GetGameFamily()` | gameFamily |  |
| `GetGameType()` | gameType |  |
| `Is64BitClient()` | is64Bit |  |
| `IsBetaBuild()` | isBetaBuild |  |
| `IsDebugBuild()` | isDebugBuild |  |
| `IsLinuxClient()` | isLinux |  |
| `IsMacClient()` | isMac |  |
| `IsPublicBuild()` | isPublicBuild |  |
| `IsPublicTestClient()` | isPublicTestClient |  |
| `IsTestBuild()` | isTestBuild |  |
| `IsWindowsClient()` | isWindows |  |
| `SupportsClipCursor()` | supportsClipCursor |  |

### Signatures

#### GetBuildInfo
```lua
GetBuildInfo() -> buildVersion: cstring, buildNumber: cstring, buildDate: cstring, interfaceVersion: number, localizedVersion: cstring, buildInfo: string
```

#### GetBuildOption
```lua
GetBuildOption(name: cstring) -> isSet: bool?
```
Flags: secret args only when untainted

#### GetGameFamily
> Returns the game family as used by the AllowLoadGameType/ExcludeLoadGameType TOC directives, e.g. mainline or classic
```lua
GetGameFamily() -> gameFamily: cstring
```

#### GetGameType
> Returns the game type as used by the AllowLoadGameType/ExcludeLoadGameType TOC directives
```lua
GetGameType() -> gameType: cstring
```

#### Is64BitClient
```lua
Is64BitClient() -> is64Bit: bool
```

#### IsBetaBuild
```lua
IsBetaBuild() -> isBetaBuild: bool
```

#### IsDebugBuild
```lua
IsDebugBuild() -> isDebugBuild: bool
```

#### IsLinuxClient
```lua
IsLinuxClient() -> isLinux: bool
```

#### IsMacClient
```lua
IsMacClient() -> isMac: bool
```

#### IsPublicBuild
```lua
IsPublicBuild() -> isPublicBuild: bool
```

#### IsPublicTestClient
> Reflects the state of the OnlyBetaAndPTR TOC directive
```lua
IsPublicTestClient() -> isPublicTestClient: bool
```

#### IsTestBuild
```lua
IsTestBuild() -> isTestBuild: bool
```

#### IsWindowsClient
```lua
IsWindowsClient() -> isWindows: bool
```

#### SupportsClipCursor
```lua
SupportsClipCursor() -> supportsClipCursor: bool
```

