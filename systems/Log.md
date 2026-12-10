# Log (`C_Log`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_Log.LogErrorMessage(message)` |  |  |
| `C_Log.LogMessage(message)` |  |  |
| `C_Log.LogMessageWithPriority(priority, message)` |  |  |
| `C_Log.LogWarningMessage(message)` |  |  |

### Signatures

#### C_Log.LogErrorMessage
```lua
C_Log.LogErrorMessage(message: cstring)
```
Flags: secret args only when untainted

#### C_Log.LogMessage
```lua
C_Log.LogMessage(message: cstring)
```
Flags: secret args only when untainted

#### C_Log.LogMessageWithPriority
```lua
C_Log.LogMessageWithPriority(priority: LogPriority, message: cstring)
```
Flags: secret args only when untainted

#### C_Log.LogWarningMessage
```lua
C_Log.LogWarningMessage(message: cstring)
```
Flags: secret args only when untainted

