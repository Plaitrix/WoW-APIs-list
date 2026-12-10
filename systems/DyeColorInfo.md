# DyeColorInfo (`C_DyeColor`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_DyeColor.GetAllDyeColorCategories()` | dyeColorCategoryIDs |  |
| `C_DyeColor.GetAllDyeColors(ownedColorsOnly)` | dyeColorIDs |  |
| `C_DyeColor.GetDyeColorCategoryInfo(dyeColorCategoryID)` | dyeColorCategoryInfo |  |
| `C_DyeColor.GetDyeColorInfo(dyeColorID)` | dyeColorInfo |  |
| `C_DyeColor.GetDyeColorsForItem(itemLinkOrID)` | dyeColorIDs |  |
| `C_DyeColor.GetDyeColorsForItemLocation(itemLocation)` | dyeColorIDs |  |
| `C_DyeColor.GetDyeColorsInCategory(dyeColorCategory, ownedColorsOnly)` | dyeColorIDs |  |
| `C_DyeColor.IsDyeColorOwned(dyeColorID)` | isOwned |  |

### Signatures

#### C_DyeColor.GetAllDyeColorCategories
```lua
C_DyeColor.GetAllDyeColorCategories() -> dyeColorCategoryIDs: number[]
```

#### C_DyeColor.GetAllDyeColors
```lua
C_DyeColor.GetAllDyeColors(ownedColorsOnly: bool) -> dyeColorIDs: number[]
```
Flags: secret args only when untainted

#### C_DyeColor.GetDyeColorCategoryInfo
```lua
C_DyeColor.GetDyeColorCategoryInfo(dyeColorCategoryID: number) -> dyeColorCategoryInfo: DyeColorCategoryDisplayInfo?
```
Flags: secret args only when untainted

#### C_DyeColor.GetDyeColorInfo
```lua
C_DyeColor.GetDyeColorInfo(dyeColorID: number) -> dyeColorInfo: DyeColorDisplayInfo?
```
Flags: secret args only when untainted

#### C_DyeColor.GetDyeColorsForItem
```lua
C_DyeColor.GetDyeColorsForItem(itemLinkOrID: ItemInfo) -> dyeColorIDs: number[]
```
Flags: secret args only when untainted

#### C_DyeColor.GetDyeColorsForItemLocation
```lua
C_DyeColor.GetDyeColorsForItemLocation(itemLocation: ItemLocationMixin) -> dyeColorIDs: number[]
```
Flags: secret args only when untainted

#### C_DyeColor.GetDyeColorsInCategory
```lua
C_DyeColor.GetDyeColorsInCategory(dyeColorCategory: number, ownedColorsOnly: bool) -> dyeColorIDs: number[]
```
Flags: secret args only when untainted

#### C_DyeColor.IsDyeColorOwned
> True if the player owns any of the consumable item used to apply the specified dye
```lua
C_DyeColor.IsDyeColorOwned(dyeColorID: number) -> isOwned: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `DYE_COLOR_CATEGORY_UPDATED` | dyeColorCategoryID |  |
| `DYE_COLOR_UPDATED` | dyeColorID |  |

