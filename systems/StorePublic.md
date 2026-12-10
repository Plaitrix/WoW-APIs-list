# StorePublic (`C_StorePublic`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_StorePublic.DoesGroupHavePurchaseableProducts(groupID)` | hasPurchaseableProducts |  |
| `C_StorePublic.EventStoreUISetShown(newShown, [contextKey])` |  |  |
| `C_StorePublic.IsEnabled()` | enabled |  |
| `C_StorePublic.IsRewardsShopEnabled()` | enabled |  |
| `C_StorePublic.IsRewardsShopOverrideEnabled()` | enabled |  |

### Signatures

#### C_StorePublic.DoesGroupHavePurchaseableProducts
```lua
C_StorePublic.DoesGroupHavePurchaseableProducts(groupID: number) -> hasPurchaseableProducts: bool
```
Flags: secret args only when untainted

#### C_StorePublic.EventStoreUISetShown
```lua
C_StorePublic.EventStoreUISetShown(newShown: bool, contextKey: string?)
```
Flags: secret args only when untainted

#### C_StorePublic.IsEnabled
```lua
C_StorePublic.IsEnabled() -> enabled: bool
```

#### C_StorePublic.IsRewardsShopEnabled
```lua
C_StorePublic.IsRewardsShopEnabled() -> enabled: bool
```

#### C_StorePublic.IsRewardsShopOverrideEnabled
```lua
C_StorePublic.IsRewardsShopOverrideEnabled() -> enabled: bool
```

