# HousingCustomizeModeUI (`C_HousingCustomizeMode`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HousingCustomizeMode.ApplyDyeToSelectedDecor(dyeSlotID, [dyeColorID])` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.ApplyPetToSelectedDecor([petID], petBehavior)` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.ApplyThemeToRoom(themeSetID)` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.ApplyThemeToSelectedRoomComponent(themeSetID)` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.ApplyWallpaperToAllWalls(roomComponentTextureRecID)` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.ApplyWallpaperToSelectedRoomComponent(roomComponentTextureRecID)` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.CancelActiveEditing()` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.ClearDyesForSelectedDecor()` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.ClearTargetRoomComponent()` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.CommitDyesForSelectedDecor()` | hasChanges | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetHoveredDecorInfo()` | info | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetHoveredRoomComponentInfo()` | info | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetNumDyesToRemoveOnSelectedDecor()` | numDyesToRemove | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetNumDyesToSpendOnSelectedDecor()` | numDyesToSpend | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetPreviewDyesOnSelectedDecor()` | previewDyes | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetRecentlyUsedDyes()` | recentDyes | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetRecentlyUsedThemeSets()` | recentThemeSets | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetRecentlyUsedWallpapers()` | recentWallpapers | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetSelectedDecorInfo()` | info | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetSelectedDecorPetInfo()` | petID, petBehavior | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetSelectedRoomComponentInfo()` | info | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetThemeSetInfo(themeSetID)` | name | ✅ | ✅ |  |
| `C_HousingCustomizeMode.GetWallpapersForRoomComponentType(type)` | availableWallpapers | ✅ | ✅ |  |
| `C_HousingCustomizeMode.IsDecorSelected()` | hasSelectedDecor | ✅ | ✅ |  |
| `C_HousingCustomizeMode.IsHouseExteriorDoorHovered()` | isHouseExteriorDoorHovered | ✅ | ✅ |  |
| `C_HousingCustomizeMode.IsHoveringDecor()` | isHoveringDecor | ✅ | ✅ |  |
| `C_HousingCustomizeMode.IsHoveringRoomComponent()` | isHovering | ✅ | ✅ |  |
| `C_HousingCustomizeMode.IsRoomComponentSelected()` | hasSelectedComponent | ✅ | ✅ |  |
| `C_HousingCustomizeMode.RoomComponentSupportsVariant(componentID, variant)` | variantSupported | ✅ | ✅ |  |
| `C_HousingCustomizeMode.RoomConnectionSupportsDoorType(roomGUID, componentID, newDoortype)` | doorTypeSupported | ✅ | ✅ |  |
| `C_HousingCustomizeMode.SetRoomComponentCeilingType(roomGUID, componentID, ceilingType)` |  | ✅ | ✅ |  |
| `C_HousingCustomizeMode.SetRoomComponentDoorType(roomGUID, componentID, newDoortype)` |  | ✅ | ✅ |  |

### Signatures

#### C_HousingCustomizeMode.ApplyDyeToSelectedDecor
> If a dyeable decor is selected, applies a specific dye color in a specific slot as a preview; See CommitDyesForSelectedDecor to actually save applied dye changes
```lua
C_HousingCustomizeMode.ApplyDyeToSelectedDecor(dyeSlotID: number, dyeColorID: number?)
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.ApplyPetToSelectedDecor
> If a decor is selected that supports pets, applies a specific petID to be shown on that decor
```lua
C_HousingCustomizeMode.ApplyPetToSelectedDecor(petID: WOWGUID?, petBehavior: HousingPetBehaviorType)
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.ApplyThemeToRoom
> Attempt to apply a specific theme set (aka style) to all applicable room components in the current room
```lua
C_HousingCustomizeMode.ApplyThemeToRoom(themeSetID: number)
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.ApplyThemeToSelectedRoomComponent
> Attempt to apply a specific theme set (aka style) to the currently selected room component only
```lua
C_HousingCustomizeMode.ApplyThemeToSelectedRoomComponent(themeSetID: number)
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.ApplyWallpaperToAllWalls
> Attempt to apply a specific wallpaper (aka material/texture) to all applicable room components in the current room
```lua
C_HousingCustomizeMode.ApplyWallpaperToAllWalls(roomComponentTextureRecID: number)
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.ApplyWallpaperToSelectedRoomComponent
> Attempt to apply a specific wallpaper (aka material/texture) to the currently selected room component only
```lua
C_HousingCustomizeMode.ApplyWallpaperToSelectedRoomComponent(roomComponentTextureRecID: number)
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.CancelActiveEditing
> Cancels all in-progress editing of the selected target, which will reset any unapplied customization changes and deselect the active target
```lua
C_HousingCustomizeMode.CancelActiveEditing()
```

#### C_HousingCustomizeMode.ClearDyesForSelectedDecor
> Clears all previewed dye changes on the selected decor; Does not clear any already saved dyes that were previously applied
```lua
C_HousingCustomizeMode.ClearDyesForSelectedDecor()
```

#### C_HousingCustomizeMode.ClearTargetRoomComponent
> Deselect the currently selected room component, if there is one
```lua
C_HousingCustomizeMode.ClearTargetRoomComponent()
```

#### C_HousingCustomizeMode.CommitDyesForSelectedDecor
> Attempt to save all previewed dye changes made to the selected decor
```lua
C_HousingCustomizeMode.CommitDyesForSelectedDecor() -> hasChanges: bool
```

#### C_HousingCustomizeMode.GetHoveredDecorInfo
> Returns info for the placed decor instance currently being hovered, if there is one
```lua
C_HousingCustomizeMode.GetHoveredDecorInfo() -> info: HousingDecorInstanceInfo?
```

#### C_HousingCustomizeMode.GetHoveredRoomComponentInfo
> Returns info for the room component currently being hovered, if there is one
```lua
C_HousingCustomizeMode.GetHoveredRoomComponentInfo() -> info: HousingRoomComponentInstanceInfo?
```

#### C_HousingCustomizeMode.GetNumDyesToRemoveOnSelectedDecor
> If a dyeable decor instance is selected, returns how many dye slots would be cleared on applying all currently previewed dye changes
```lua
C_HousingCustomizeMode.GetNumDyesToRemoveOnSelectedDecor() -> numDyesToRemove: number
```

#### C_HousingCustomizeMode.GetNumDyesToSpendOnSelectedDecor
> If a dyeable decor instance is selected, returns how many dye items would be spent on applying all currently previewed dye changes
```lua
C_HousingCustomizeMode.GetNumDyesToSpendOnSelectedDecor() -> numDyesToSpend: number
```

#### C_HousingCustomizeMode.GetPreviewDyesOnSelectedDecor
> If a dyeable decor instance is selected, returns info structs for each new/changed dye currently being previewed
```lua
C_HousingCustomizeMode.GetPreviewDyesOnSelectedDecor() -> previewDyes: PreviewDyeSlotInfo[]
```

#### C_HousingCustomizeMode.GetRecentlyUsedDyes
> Returns a list of ids for the dyes most recently applied by the player, if any
```lua
C_HousingCustomizeMode.GetRecentlyUsedDyes() -> recentDyes: number[]
```

#### C_HousingCustomizeMode.GetRecentlyUsedThemeSets
> Returns a list of ids for the theme sets (aka styles) most recently applied by the player, if any
```lua
C_HousingCustomizeMode.GetRecentlyUsedThemeSets() -> recentThemeSets: number[]
```

#### C_HousingCustomizeMode.GetRecentlyUsedWallpapers
> Returns a list of ids for the wallpapers most recently applied by the player, if any
```lua
C_HousingCustomizeMode.GetRecentlyUsedWallpapers() -> recentWallpapers: number[]
```

#### C_HousingCustomizeMode.GetSelectedDecorInfo
> Returns info for the decor instance that's currently selected, if there is one
```lua
C_HousingCustomizeMode.GetSelectedDecorInfo() -> info: HousingDecorInstanceInfo?
```

#### C_HousingCustomizeMode.GetSelectedDecorPetInfo
> If a decor is selected that supports pets, gets petID and behavior type from decor
```lua
C_HousingCustomizeMode.GetSelectedDecorPetInfo() -> petID: WOWGUID?, petBehavior: HousingPetBehaviorType
```

#### C_HousingCustomizeMode.GetSelectedRoomComponentInfo
> Returns info for the currently selected room component, if there is one
```lua
C_HousingCustomizeMode.GetSelectedRoomComponentInfo() -> info: HousingRoomComponentInstanceInfo?
```

#### C_HousingCustomizeMode.GetThemeSetInfo
> Returns the name of the specified theme set (aka style) if it exists
```lua
C_HousingCustomizeMode.GetThemeSetInfo(themeSetID: number) -> name: string?
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.GetWallpapersForRoomComponentType
> Get all wallpapers (aka materials/textures) available for the selected room component type, if any
```lua
C_HousingCustomizeMode.GetWallpapersForRoomComponentType(type: HousingRoomComponentType) -> availableWallpapers: RoomComponentWallpaper[]
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.IsDecorSelected
> Returns true if a decor instance is currently selected for customization
```lua
C_HousingCustomizeMode.IsDecorSelected() -> hasSelectedDecor: bool
```

#### C_HousingCustomizeMode.IsHouseExteriorDoorHovered
> Returns true if the entry door of the house's exterior is currently being hovered
```lua
C_HousingCustomizeMode.IsHouseExteriorDoorHovered() -> isHouseExteriorDoorHovered: bool
```

#### C_HousingCustomizeMode.IsHoveringDecor
> Returns true if a placed decor instance is currently being hovered
```lua
C_HousingCustomizeMode.IsHoveringDecor() -> isHoveringDecor: bool
```

#### C_HousingCustomizeMode.IsHoveringRoomComponent
> Returns true if a room component is currently being hovered
```lua
C_HousingCustomizeMode.IsHoveringRoomComponent() -> isHovering: bool
```

#### C_HousingCustomizeMode.IsRoomComponentSelected
> Returns true if a room component is currently selected for customization
```lua
C_HousingCustomizeMode.IsRoomComponentSelected() -> hasSelectedComponent: bool
```

#### C_HousingCustomizeMode.RoomComponentSupportsVariant
> Check whether a specific room component supports a particular variant; What kind of id or enum 'variant' equates to is complicated, as it depends on the component type
```lua
C_HousingCustomizeMode.RoomComponentSupportsVariant(componentID: number, variant: number) -> variantSupported: bool
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.RoomConnectionSupportsDoorType
> Check whether a specific room component, within a specific room, supports a particular doorType
```lua
C_HousingCustomizeMode.RoomConnectionSupportsDoorType(roomGUID: WOWGUID, componentID: number, newDoortype: HousingRoomComponentDoorType) -> doorTypeSupported: bool
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.SetRoomComponentCeilingType
> Attempt to set a specific ceiling component, within a specific room, to a specific new ceiling type
```lua
C_HousingCustomizeMode.SetRoomComponentCeilingType(roomGUID: WOWGUID, componentID: number, ceilingType: HousingRoomComponentCeilingType)
```
Flags: secret args only when untainted

#### C_HousingCustomizeMode.SetRoomComponentDoorType
> Attempt to set a specific door component, within a specific room, to a specific new door type
```lua
C_HousingCustomizeMode.SetRoomComponentDoorType(roomGUID: WOWGUID, componentID: number, newDoortype: HousingRoomComponentDoorType)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HOUSING_CUSTOMIZE_MODE_HOVERED_TARGET_CHANGED` | hasHoveredTarget, targetType | ✅ | ✅ |  |
| `HOUSING_CUSTOMIZE_MODE_SELECTED_TARGET_CHANGED` | hasSelectedTarget, targetType | ✅ | ✅ |  |
| `HOUSING_DECOR_CUSTOMIZATION_CHANGED` | decorGUID | ✅ | ✅ |  |
| `HOUSING_DECOR_DYE_FAILURE` | decorGUID, housingResult | ✅ | ✅ |  |
| `HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGED` | roomGUID, componentID | ✅ | ✅ |  |
| `HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGE_FAILED` | roomGUID, componentID, housingResult | ✅ | ✅ |  |

## Tables (enums and structures)

### HousingCustomizeModeTargetType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | HousingCustomizeModeTargetType | = 0 |
| `Decor` | HousingCustomizeModeTargetType | = 1 |
| `RoomComponent` | HousingCustomizeModeTargetType | = 2 |
| `ExteriorHouse` | HousingCustomizeModeTargetType | = 3 |

### HousingRoomComponentInstanceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `roomGUID` | WOWGUID |  |
| `type` | HousingRoomComponentType |  |
| `componentID` | number |  |
| `canBeCustomized` | bool |  |
| `currentThemeSet` | number? |  |
| `availableThemeSets` | number[] |  |
| `currentWallpaper` | number? |  |
| `currentRoomComponentTextureRecID` | number? |  |
| `ceilingType` | HousingRoomComponentCeilingType |  |
| `doorType` | HousingRoomComponentDoorType |  |

### PreviewDyeSlotInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `dyeColorID` | number |  |
| `dyeSlotID` | number |  |

### RoomComponentWallpaper (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `roomComponentTextureRecID` | number |  |

