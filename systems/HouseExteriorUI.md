# HouseExteriorUI (`C_HouseExterior`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HouseExterior.CancelActiveExteriorEditing()` |  | ✅ | ✅ |  |
| `C_HouseExterior.GetCoreFixtureOptionsInfo(coreFixtureType)` | coreFixtureOptionsInfo | ✅ | ✅ |  |
| `C_HouseExterior.GetCurrentHouseExteriorSize()` | houseExteriorSize | ✅ | ✅ |  |
| `C_HouseExterior.GetCurrentHouseExteriorType()` | houseExteriorTypeID, houseExteriorTypeName | ✅ | ✅ |  |
| `C_HouseExterior.GetHouseExteriorSizeOptions()` | options | ✅ | ✅ |  |
| `C_HouseExterior.GetHouseExteriorTypeOptions()` | options | ✅ | ✅ |  |
| `C_HouseExterior.GetSelectedFixturePointInfo()` | fixturePointInfo | ✅ | ✅ |  |
| `C_HouseExterior.HasHoveredFixture()` | anyHoveredFixture | ✅ | ✅ |  |
| `C_HouseExterior.HasSelectedFixturePoint()` | anySelectedFixturePoint | ✅ | ✅ |  |
| `C_HouseExterior.IsAnyDecorAttachedToCoreFixture(coreFixtureType)` | anyAttachedDecor | ✅ | ✅ |  |
| `C_HouseExterior.IsAnyDecorAttachedToDoor()` | anyAttachedDecor | ✅ | ✅ |  |
| `C_HouseExterior.IsAnyDecorAttachedToHouseExterior()` | anyAttachedDecor | ✅ | ✅ |  |
| `C_HouseExterior.IsAnyDecorAttachedToSelectedFixturePoint()` | anyAttachedDecor | ✅ | ✅ |  |
| `C_HouseExterior.IsExteriorDecorHidden()` | decorHidden | ✅ | ✅ |  |
| `C_HouseExterior.RemoveFixtureFromSelectedPoint(attachedDecorAction)` |  | ✅ | ✅ |  |
| `C_HouseExterior.SelectCoreFixtureOption(fixtureID, attachedDecorAction)` |  | ✅ | ✅ |  |
| `C_HouseExterior.SelectFixtureOption(fixtureID, attachedDecorAction)` |  | ✅ | ✅ |  |
| `C_HouseExterior.SetExteriorDecorHidden(decorHidden)` |  | ✅ | ✅ |  |
| `C_HouseExterior.SetHouseExteriorSize(size, attachedDecorAction)` |  | ✅ | ✅ |  |
| `C_HouseExterior.SetHouseExteriorType(houseExteriorTypeID, attachedDecorAction)` |  | ✅ | ✅ |  |

### Signatures

#### C_HouseExterior.CancelActiveExteriorEditing
> Cancels all in-progress editing of house exterior fixtures, which will deselect any active targets
```lua
C_HouseExterior.CancelActiveExteriorEditing()
```

#### C_HouseExterior.GetCoreFixtureOptionsInfo
```lua
C_HouseExterior.GetCoreFixtureOptionsInfo(coreFixtureType: HousingFixtureType) -> coreFixtureOptionsInfo: HousingCoreFixtureInfo?
```
Flags: secret args only when untainted

#### C_HouseExterior.GetCurrentHouseExteriorSize
```lua
C_HouseExterior.GetCurrentHouseExteriorSize() -> houseExteriorSize: HousingFixtureSize?
```

#### C_HouseExterior.GetCurrentHouseExteriorType
```lua
C_HouseExterior.GetCurrentHouseExteriorType() -> houseExteriorTypeID: number?, houseExteriorTypeName: cstring?
```

#### C_HouseExterior.GetHouseExteriorSizeOptions
```lua
C_HouseExterior.GetHouseExteriorSizeOptions() -> options: HouseExteriorSizeOptionsInfo?
```

#### C_HouseExterior.GetHouseExteriorTypeOptions
```lua
C_HouseExterior.GetHouseExteriorTypeOptions() -> options: HouseExteriorTypeOptionsInfo?
```

#### C_HouseExterior.GetSelectedFixturePointInfo
```lua
C_HouseExterior.GetSelectedFixturePointInfo() -> fixturePointInfo: HousingFixturePointInfo?
```

#### C_HouseExterior.HasHoveredFixture
```lua
C_HouseExterior.HasHoveredFixture() -> anyHoveredFixture: bool
```

#### C_HouseExterior.HasSelectedFixturePoint
```lua
C_HouseExterior.HasSelectedFixturePoint() -> anySelectedFixturePoint: bool
```

#### C_HouseExterior.IsAnyDecorAttachedToCoreFixture
> Returns true if any decor is attached to the specified core fixture type, OR any child fixtures attached to it; Will also return false if the type provided is not a core fixture type, or if not in Exterior Customization mode on an owned plot
```lua
C_HouseExterior.IsAnyDecorAttachedToCoreFixture(coreFixtureType: HousingFixtureType) -> anyAttachedDecor: bool
```
Flags: secret args only when untainted

#### C_HouseExterior.IsAnyDecorAttachedToDoor
> Returns true if any decor is attached to the current House Exterior's door; Will also return false if not in Exterior Customization mode on an owned plot
```lua
C_HouseExterior.IsAnyDecorAttachedToDoor() -> anyAttachedDecor: bool
```

#### C_HouseExterior.IsAnyDecorAttachedToHouseExterior
> Returns true if any decor is attached to any component of the current House Exterior; Will also return false if not in House Exterior Customization mode on an owned Plot
```lua
C_HouseExterior.IsAnyDecorAttachedToHouseExterior() -> anyAttachedDecor: bool
```

#### C_HouseExterior.IsAnyDecorAttachedToSelectedFixturePoint
> Returns true if any decor is attached to the Fixture occupying the currently selected fixture point; Will also return false if no point is currently selected, or if there is currently no Fixture there
```lua
C_HouseExterior.IsAnyDecorAttachedToSelectedFixturePoint() -> anyAttachedDecor: bool
```

#### C_HouseExterior.IsExteriorDecorHidden
```lua
C_HouseExterior.IsExteriorDecorHidden() -> decorHidden: bool
```

#### C_HouseExterior.RemoveFixtureFromSelectedPoint
```lua
C_HouseExterior.RemoveFixtureFromSelectedPoint(attachedDecorAction: HousingFixtureDecorAction)
```
Flags: secret args only when untainted

#### C_HouseExterior.SelectCoreFixtureOption
```lua
C_HouseExterior.SelectCoreFixtureOption(fixtureID: number, attachedDecorAction: HousingFixtureDecorAction)
```
Flags: secret args only when untainted

#### C_HouseExterior.SelectFixtureOption
```lua
C_HouseExterior.SelectFixtureOption(fixtureID: number, attachedDecorAction: HousingFixtureDecorAction)
```
Flags: secret args only when untainted

#### C_HouseExterior.SetExteriorDecorHidden
```lua
C_HouseExterior.SetExteriorDecorHidden(decorHidden: bool)
```
Flags: secret args only when untainted

#### C_HouseExterior.SetHouseExteriorSize
```lua
C_HouseExterior.SetHouseExteriorSize(size: HousingFixtureSize, attachedDecorAction: HousingFixtureDecorAction)
```
Flags: secret args only when untainted

#### C_HouseExterior.SetHouseExteriorType
```lua
C_HouseExterior.SetHouseExteriorType(houseExteriorTypeID: number, attachedDecorAction: HousingFixtureDecorAction)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HOUSE_EXTERIOR_DECOR_HIDDEN_CHANGED` | isDecorHidden | ✅ | ✅ |  |
| `HOUSE_EXTERIOR_TYPE_UNLOCKED` | fixtureID | ✅ | ✅ | unique |
| `HOUSING_CORE_FIXTURE_CHANGED` | coreFixtureType | ✅ | ✅ | unique |
| `HOUSING_FIXTURE_HOVER_CHANGED` | anyHovered | ✅ | ✅ |  |
| `HOUSING_FIXTURE_POINT_FRAMES_RELEASED` |  | ✅ | ✅ |  |
| `HOUSING_FIXTURE_POINT_FRAME_ADDED` | pointFrame | ✅ | ✅ |  |
| `HOUSING_FIXTURE_POINT_FRAME_RELEASED` | pointFrame | ✅ | ✅ |  |
| `HOUSING_FIXTURE_POINT_SELECTION_CHANGED` | hasSelection | ✅ | ✅ |  |
| `HOUSING_FIXTURE_UNLOCKED` | fixtureID | ✅ | ✅ | unique |
| `HOUSING_SET_EXTERIOR_HOUSE_SIZE_RESPONSE` | result | ✅ | ✅ |  |
| `HOUSING_SET_EXTERIOR_HOUSE_TYPE_RESPONSE` | result | ✅ | ✅ |  |
| `HOUSING_SET_FIXTURE_RESPONSE` | result | ✅ | ✅ |  |

