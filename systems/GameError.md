# GameError (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetGameMessageInfo(gameErrorIndex)` | errorName, soundKitID, voiceID |  |
| `NotWhileDeadError()` |  |  |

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

