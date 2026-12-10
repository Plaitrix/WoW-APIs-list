# HousingFixturePointFrameAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `HasAttachedFixture()` | hasAttachedFixture | ✅ | ✅ |  |
| `IsSelected()` | isSelected | ✅ | ✅ |  |
| `IsValid()` | isValid | ✅ | ✅ |  |
| `Select()` |  | ✅ | ✅ |  |
| `SetUpdateCallback(cb)` |  | ✅ | ✅ |  |

### Signatures

#### HasAttachedFixture
```lua
HasAttachedFixture() -> hasAttachedFixture: bool
```

#### IsSelected
```lua
IsSelected() -> isSelected: bool
```

#### IsValid
```lua
IsValid() -> isValid: bool
```

#### Select
```lua
Select()
```

#### SetUpdateCallback
```lua
SetUpdateCallback(cb: FixturePointUpdatedCallback)
```
Flags: secret args only when untainted

## Tables (enums and structures)

### FixturePointUpdatedCallback (CallbackType)

