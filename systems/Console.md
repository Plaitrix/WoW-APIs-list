# Console (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CalculateStringEditDistance(firstString, secondString)` | distance | ✅ | ✅ |  |
| `ConsoleEcho(command, addToHistory, [prefix])` | result | ✅ | ✅ |  |
| `ConsoleExec(command, addToHistory)` | result | ✅ | ✅ |  |
| `ConsoleGetAllCommands()` | commands | ✅ | ✅ |  |
| `ConsoleGetColorFromType(colorType)` | color | ✅ | ✅ |  |
| `ConsoleGetFontHeight()` | fontHeightInPixels | ✅ | ✅ |  |
| `ConsoleIsActive()` | consoleIsActive | ✅ | ✅ |  |
| `ConsolePrintAllMatchingCommands(partialCommandText)` |  | ✅ | ✅ |  |
| `ConsoleSetFontHeight(fontHeightInPixels)` |  | ✅ | ✅ |  |
| `SetConsoleKey(keystring)` |  | ✅ | ✅ |  |

### Signatures

#### CalculateStringEditDistance
```lua
CalculateStringEditDistance(firstString: stringView, secondString: stringView) -> distance: number
```
Flags: secret args only when untainted

#### ConsoleEcho
```lua
ConsoleEcho(command: cstring, addToHistory: bool, prefix: cstring?) -> result: bool
```
Flags: secret args only when untainted

#### ConsoleExec
```lua
ConsoleExec(command: cstring, addToHistory: bool) -> result: bool
```
Flags: secret args only when untainted

#### ConsoleGetAllCommands
```lua
ConsoleGetAllCommands() -> commands: ConsoleCommandInfo[]
```

#### ConsoleGetColorFromType
```lua
ConsoleGetColorFromType(colorType: ConsoleColorType) -> color: ColorMixin
```
Flags: secret args only when untainted

#### ConsoleGetFontHeight
```lua
ConsoleGetFontHeight() -> fontHeightInPixels: number
```

#### ConsoleIsActive
```lua
ConsoleIsActive() -> consoleIsActive: bool
```

#### ConsolePrintAllMatchingCommands
```lua
ConsolePrintAllMatchingCommands(partialCommandText: cstring)
```
Flags: secret args only when untainted

#### ConsoleSetFontHeight
```lua
ConsoleSetFontHeight(fontHeightInPixels: number)
```
Flags: secret args only when untainted

#### SetConsoleKey
```lua
SetConsoleKey(keystring: cstring)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CONSOLE_CLEAR` |  | ✅ | ✅ | unique |
| `CONSOLE_COLORS_CHANGED` |  | ✅ | ✅ | unique |
| `CONSOLE_FONT_SIZE_CHANGED` |  | ✅ | ✅ | unique |
| `CONSOLE_LOG` | message | ✅ | ✅ |  |
| `CONSOLE_MESSAGE` | message, colorType | ✅ | ✅ |  |
| `CVAR_UPDATE` | eventName, value | ✅ | ✅ |  |
| `TOGGLE_CONSOLE` | showConsole | ✅ | ✅ |  |

## Tables (enums and structures)

### ConsoleCategory (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Debug` | ConsoleCategory | = 0 |
| `Graphics` | ConsoleCategory | = 1 |
| `Console` | ConsoleCategory | = 2 |
| `Combat` | ConsoleCategory | = 3 |
| `Game` | ConsoleCategory | = 4 |
| `Default` | ConsoleCategory | = 5 |
| `Net` | ConsoleCategory | = 6 |
| `Sound` | ConsoleCategory | = 7 |
| `Gm` | ConsoleCategory | = 8 |
| `Reveal` | ConsoleCategory | = 9 |
| `None` | ConsoleCategory | = 10 |

### ConsoleColorType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `DefaultColor` | ConsoleColorType | = 0 |
| `InputColor` | ConsoleColorType | = 1 |
| `EchoColor` | ConsoleColorType | = 2 |
| `ErrorColor` | ConsoleColorType | = 3 |
| `WarningColor` | ConsoleColorType | = 4 |
| `GlobalColor` | ConsoleColorType | = 5 |
| `AdminColor` | ConsoleColorType | = 6 |
| `HighlightColor` | ConsoleColorType | = 7 |
| `BackgroundColor` | ConsoleColorType | = 8 |
| `ClickbufferColor` | ConsoleColorType | = 9 |
| `PrivateColor` | ConsoleColorType | = 10 |
| `DefaultGreen` | ConsoleColorType | = 11 |

### ConsoleCommandInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `command` | cstring |  |
| `help` | cstring |  |
| `category` | ConsoleCategory |  |
| `commandType` | ConsoleCommandType |  |
| `scriptContents` | cstring |  |
| `scriptParameters` | cstring |  |

### ConsoleCommandType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Cvar` | ConsoleCommandType | = 0 |
| `Command` | ConsoleCommandType | = 1 |
| `Macro` | ConsoleCommandType | = 2 |
| `Script` | ConsoleCommandType | = 3 |

