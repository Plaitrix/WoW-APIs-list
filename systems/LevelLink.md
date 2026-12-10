# LevelLink (`C_LevelLink`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LevelLink.IsActionLocked(actionID)` | isLocked | ✅ | ✅ |  |
| `C_LevelLink.IsSpellLocked(spellID)` | isLocked | ✅ | ✅ |  |

### Signatures

#### C_LevelLink.IsActionLocked
```lua
C_LevelLink.IsActionLocked(actionID: luaIndex) -> isLocked: bool
```
Flags: secret args only when untainted

#### C_LevelLink.IsSpellLocked
```lua
C_LevelLink.IsSpellLocked(spellID: number) -> isLocked: bool
```
Flags: secret args only when untainted

