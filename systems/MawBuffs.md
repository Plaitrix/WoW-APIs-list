# MawBuffs (`C_MawBuffs`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ❌ not in Forever

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_MawBuffs.GetMawBuff(index)` | aura | ✅ | ❌ |  |
| `C_MawBuffs.HasAnyMawBuffs()` | hasAny | ✅ | ❌ |  |

### Signatures

#### C_MawBuffs.GetMawBuff
> Returns the player's MAW buff at the given index, or nil if there is none.
```lua
C_MawBuffs.GetMawBuff(index: luaIndex) -> aura: AuraData?
```
Not in Forever.
Flags: secret args only when untainted

#### C_MawBuffs.HasAnyMawBuffs
> Returns whether the player currently has any MAW buffs.
```lua
C_MawBuffs.HasAnyMawBuffs() -> hasAny: bool
```
Not in Forever.

