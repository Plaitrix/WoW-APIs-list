# HeirloomInfo (`C_HeirloomInfo`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_HeirloomInfo.AreAllCollectionFiltersChecked()` | areAllCollectionFiltersChecked |  |
| `C_HeirloomInfo.AreAllSourceFiltersChecked()` | areAllSourceFiltersChecked |  |
| `C_HeirloomInfo.HeirloomsAvailable()` | areHeirloomsAvailable |  |
| `C_HeirloomInfo.IsHeirloomSourceValid(source)` | isHeirloomSourceValid |  |
| `C_HeirloomInfo.IsUsingDefaultFilters()` | isUsingDefaultFilters |  |
| `C_HeirloomInfo.SetAllCollectionFilters(checked)` |  |  |
| `C_HeirloomInfo.SetAllSourceFilters(checked)` |  |  |
| `C_HeirloomInfo.SetDefaultFilters()` |  |  |

### Signatures

#### C_HeirloomInfo.AreAllCollectionFiltersChecked
```lua
C_HeirloomInfo.AreAllCollectionFiltersChecked() -> areAllCollectionFiltersChecked: bool
```

#### C_HeirloomInfo.AreAllSourceFiltersChecked
```lua
C_HeirloomInfo.AreAllSourceFiltersChecked() -> areAllSourceFiltersChecked: bool
```

#### C_HeirloomInfo.HeirloomsAvailable
```lua
C_HeirloomInfo.HeirloomsAvailable() -> areHeirloomsAvailable: bool
```

#### C_HeirloomInfo.IsHeirloomSourceValid
```lua
C_HeirloomInfo.IsHeirloomSourceValid(source: luaIndex) -> isHeirloomSourceValid: bool
```
Flags: secret args only when untainted

#### C_HeirloomInfo.IsUsingDefaultFilters
```lua
C_HeirloomInfo.IsUsingDefaultFilters() -> isUsingDefaultFilters: bool
```

#### C_HeirloomInfo.SetAllCollectionFilters
```lua
C_HeirloomInfo.SetAllCollectionFilters(checked: bool)
```
Flags: secret args only when untainted

#### C_HeirloomInfo.SetAllSourceFilters
```lua
C_HeirloomInfo.SetAllSourceFilters(checked: bool)
```
Flags: secret args only when untainted

#### C_HeirloomInfo.SetDefaultFilters
```lua
C_HeirloomInfo.SetDefaultFilters()
```

## Events

| Event | Payload | Notes |
|---|---|---|
| `HEIRLOOMS_UPDATED` | itemID, updateReason, hideUntilLearned | unique |
| `HEIRLOOM_UPGRADE_TARGETING_CHANGED` | pendingHeirloomUpgradeSpellcast |  |

