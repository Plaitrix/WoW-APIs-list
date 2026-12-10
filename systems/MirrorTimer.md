# MirrorTimer (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetMirrorTimerInfo(timerIndex)` | name, startValue, maxValue, scale, paused, label, spellID |  |
| `GetMirrorTimerProgress(timerName)` | progress |  |

### Signatures

#### GetMirrorTimerInfo
```lua
GetMirrorTimerInfo(timerIndex: luaIndex) -> name: cstring, startValue: number, maxValue: number, scale: number, paused: number, label: cstring, spellID: number
```
Flags: secret args only when untainted

#### GetMirrorTimerProgress
```lua
GetMirrorTimerProgress(timerName: cstring) -> progress: number?
```
Flags: secret args only when untainted

## Tables (enums and structures)

### MirrorTimerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `startValue` | number |  |
| `maxValue` | number |  |
| `scale` | number |  |
| `paused` | number |  |
| `label` | cstring |  |
| `spellID` | number |  |

