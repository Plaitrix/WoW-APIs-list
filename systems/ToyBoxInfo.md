# ToyBoxInfo (`C_ToyBoxInfo`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_ToyBoxInfo.ClearFanfare(itemID)` |  |  |
| `C_ToyBoxInfo.HasAnyToy()` | hasToy |  |
| `C_ToyBoxInfo.IsToySourceValid(source)` | isToySourceValid |  |
| `C_ToyBoxInfo.IsUsingDefaultFilters()` | isUsingDefaultFilters |  |
| `C_ToyBoxInfo.NeedsFanfare(itemID)` | needsFanfare |  |
| `C_ToyBoxInfo.SetDefaultFilters()` |  |  |

### Signatures

#### C_ToyBoxInfo.ClearFanfare
```lua
C_ToyBoxInfo.ClearFanfare(itemID: number)
```
Flags: secret args only when untainted

#### C_ToyBoxInfo.HasAnyToy
```lua
C_ToyBoxInfo.HasAnyToy() -> hasToy: bool
```

#### C_ToyBoxInfo.IsToySourceValid
```lua
C_ToyBoxInfo.IsToySourceValid(source: luaIndex) -> isToySourceValid: bool
```
Flags: secret args only when untainted

#### C_ToyBoxInfo.IsUsingDefaultFilters
```lua
C_ToyBoxInfo.IsUsingDefaultFilters() -> isUsingDefaultFilters: bool
```

#### C_ToyBoxInfo.NeedsFanfare
```lua
C_ToyBoxInfo.NeedsFanfare(itemID: number) -> needsFanfare: bool
```
Flags: secret args only when untainted

#### C_ToyBoxInfo.SetDefaultFilters
```lua
C_ToyBoxInfo.SetDefaultFilters()
```

## Events

| Event | Payload | Notes |
|---|---|---|
| `NEW_TOY_ADDED` | itemID |  |
| `TOYS_UPDATED` | itemID, isNew, hasFanfare | unique |

