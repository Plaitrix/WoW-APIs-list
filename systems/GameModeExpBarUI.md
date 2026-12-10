# GameModeExpBarUI (`C_GameModeExpBar`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ❌ not in Forever

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_GameModeExpBar.GetCurrentLevel()` | level | ✅ | ❌ |  |
| `C_GameModeExpBar.GetCurrentXP()` | xp | ✅ | ❌ |  |
| `C_GameModeExpBar.GetMaxXPForLevel()` | maxXP | ✅ | ❌ |  |

### Signatures

#### C_GameModeExpBar.GetCurrentLevel
```lua
C_GameModeExpBar.GetCurrentLevel() -> level: number
```
Not in Forever.

#### C_GameModeExpBar.GetCurrentXP
```lua
C_GameModeExpBar.GetCurrentXP() -> xp: number
```
Not in Forever.

#### C_GameModeExpBar.GetMaxXPForLevel
```lua
C_GameModeExpBar.GetMaxXPForLevel() -> maxXP: number
```
Not in Forever.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `GAME_MODE_EXP_BAR_DATA_UPDATED` |  | ✅ | ❌ |  |

