# Totem (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `DestroyTotem(slot)` |  | ✅ | ✅ |  |
| `GetNumTotemSlots()` | numSlots | ✅ | ✅ |  |
| `GetTotemCannotDismiss(slot)` | cannotDismiss | ✅ | ✅ |  |
| `GetTotemDuration(slot)` | duration | ✅ | ✅ |  |
| `GetTotemInfo(slot)` | haveTotem, totemName, startTime, duration, icon, modRate, spellID | ✅ | ✅ |  |
| `GetTotemTimeLeft(slot)` | timeLeft | ✅ | ✅ |  |
| `TargetTotem(slot)` |  | ✅ | ✅ |  |

### Signatures

#### DestroyTotem
```lua
DestroyTotem(slot: luaIndex)
```
Flags: secret args only when untainted

#### GetNumTotemSlots
```lua
GetNumTotemSlots() -> numSlots: number
```

#### GetTotemCannotDismiss
```lua
GetTotemCannotDismiss(slot: luaIndex) -> cannotDismiss: bool?
```
Flags: secret args only when untainted

#### GetTotemDuration
```lua
GetTotemDuration(slot: luaIndex) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### GetTotemInfo
```lua
GetTotemInfo(slot: luaIndex) -> haveTotem: bool, totemName: cstring, startTime: number, duration: number, icon: fileID, modRate: number, spellID: number
```
Flags: secret args only when untainted

#### GetTotemTimeLeft
```lua
GetTotemTimeLeft(slot: luaIndex) -> timeLeft: number?
```
Flags: secret args only when untainted

#### TargetTotem
```lua
TargetTotem(slot: luaIndex)
```
Flags: secret args only when untainted

## Tables (enums and structures)

### TotemInfoScript (Structure)
| Field | Type | Notes |
|---|---|---|
| `haveTotem` | bool |  |
| `totemName` | cstring |  |
| `startTime` | number |  |
| `duration` | number |  |
| `icon` | fileID |  |
| `modRate` | number |  |
| `spellID` | number |  |

