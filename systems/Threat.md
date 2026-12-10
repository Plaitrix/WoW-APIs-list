# Threat (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetThreatStatusColor(gameErrorIndex)` | colorR, colorG, colorB |  |
| `IsThreatWarningEnabled()` | result |  |

### Signatures

#### GetThreatStatusColor
```lua
GetThreatStatusColor(gameErrorIndex: number) -> colorR: number, colorG: number, colorB: number
```
Flags: secret args only when untainted

#### IsThreatWarningEnabled
```lua
IsThreatWarningEnabled() -> result: bool
```

