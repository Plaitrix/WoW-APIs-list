# LevelSquish (`C_LevelSquish`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LevelSquish.ConvertFollowerLevel(level, maxFollowerLevel)` | squishedLevel | ✅ | ✅ |  |
| `C_LevelSquish.ConvertPlayerLevel(level)` | squishedLevel | ✅ | ✅ |  |

### Signatures

#### C_LevelSquish.ConvertFollowerLevel
```lua
C_LevelSquish.ConvertFollowerLevel(level: number, maxFollowerLevel: number) -> squishedLevel: number
```
Flags: secret args only when untainted

#### C_LevelSquish.ConvertPlayerLevel
```lua
C_LevelSquish.ConvertPlayerLevel(level: number) -> squishedLevel: number
```
Flags: secret args only when untainted

