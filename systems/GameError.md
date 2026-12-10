# GameError (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetGameMessageInfo(gameErrorIndex)` | errorName, soundKitID, voiceID | ✅ | ✅ |  |
| `NotWhileDeadError()` |  | ✅ | ✅ |  |

### Signatures

#### GetGameMessageInfo
```lua
GetGameMessageInfo(gameErrorIndex: luaIndex) -> errorName: cstring, soundKitID: number?, voiceID: number?
```
Flags: secret args only when untainted

#### NotWhileDeadError
```lua
NotWhileDeadError()
```

