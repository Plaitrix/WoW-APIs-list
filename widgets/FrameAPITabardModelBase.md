# FrameAPITabardModelBase (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CanSaveTabardNow()` | canSave | ✅ | ✅ |  |
| `CycleVariation(variationIndex, delta)` |  | ✅ | ✅ |  |
| `GetLowerEmblemTexture(texture)` |  | ✅ | ✅ |  |
| `GetUpperEmblemTexture(texture)` |  | ✅ | ✅ |  |
| `InitializeTabardColors()` |  | ✅ | ✅ |  |
| `IsGuildTabard()` | isGuildTabard | ✅ | ✅ |  |
| `Save()` |  | ✅ | ✅ |  |

### Signatures

#### CanSaveTabardNow
```lua
CanSaveTabardNow() -> canSave: bool
```

#### CycleVariation
```lua
CycleVariation(variationIndex: luaIndex, delta: number)
```
Flags: secret args only when untainted

#### GetLowerEmblemTexture
```lua
GetLowerEmblemTexture(texture: SimpleTexture)
```
Flags: secret args only when untainted

#### GetUpperEmblemTexture
```lua
GetUpperEmblemTexture(texture: SimpleTexture)
```
Flags: secret args only when untainted

#### InitializeTabardColors
```lua
InitializeTabardColors()
```

#### IsGuildTabard
```lua
IsGuildTabard() -> isGuildTabard: bool
```

#### Save
```lua
Save()
```

