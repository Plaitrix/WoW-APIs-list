# MawBuffs (`C_MawBuffs`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_MawBuffs.GetMawBuff(index)` | aura |  |
| `C_MawBuffs.HasAnyMawBuffs()` | hasAny |  |

### Signatures

#### C_MawBuffs.GetMawBuff
> Returns the player's MAW buff at the given index, or nil if there is none.
```lua
C_MawBuffs.GetMawBuff(index: luaIndex) -> aura: AuraData?
```
Flags: secret args only when untainted

#### C_MawBuffs.HasAnyMawBuffs
> Returns whether the player currently has any MAW buffs.
```lua
C_MawBuffs.HasAnyMawBuffs() -> hasAny: bool
```

