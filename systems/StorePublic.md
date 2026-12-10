# StorePublic (`C_StorePublic`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_StorePublic.DoesGroupHavePurchaseableProducts(groupID)` | hasPurchaseableProducts | ✅ | ✅ |  |
| `C_StorePublic.EventStoreUISetShown(newShown, [contextKey])` |  | ✅ | ✅ |  |
| `C_StorePublic.IsEnabled()` | enabled | ✅ | ✅ |  |
| `C_StorePublic.IsRewardsShopEnabled()` | enabled | ✅ | ❌ |  |
| `C_StorePublic.IsRewardsShopOverrideEnabled()` | enabled | ✅ | ❌ |  |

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
Not in Forever.

#### C_StorePublic.IsRewardsShopOverrideEnabled
```lua
C_StorePublic.IsRewardsShopOverrideEnabled() -> enabled: bool
```
Not in Forever.

