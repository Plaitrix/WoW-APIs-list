# MirrorTimer (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetMirrorTimerInfo(timerIndex)` | name, startValue, maxValue, scale, paused, label, spellID | ✅ | ✅ |  |
| `GetMirrorTimerProgress(timerName)` | progress | ✅ | ✅ |  |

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

