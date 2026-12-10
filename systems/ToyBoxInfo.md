# ToyBoxInfo (`C_ToyBoxInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ToyBoxInfo.ClearFanfare(itemID)` |  | ✅ | ✅ |  |
| `C_ToyBoxInfo.HasAnyToy()` | hasToy | ✅ | ✅ |  |
| `C_ToyBoxInfo.IsToySourceValid(source)` | isToySourceValid | ✅ | ✅ |  |
| `C_ToyBoxInfo.IsUsingDefaultFilters()` | isUsingDefaultFilters | ✅ | ✅ |  |
| `C_ToyBoxInfo.NeedsFanfare(itemID)` | needsFanfare | ✅ | ✅ |  |
| `C_ToyBoxInfo.SetDefaultFilters()` |  | ✅ | ✅ |  |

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

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `NEW_TOY_ADDED` | itemID | ✅ | ✅ |  |
| `TOYS_UPDATED` | itemID, isNew, hasFanfare | ✅ | ✅ | unique |

