# HousingLayoutPinFrameAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CanMove()` | moveRestriction | ✅ | ✅ |  |
| `CanRemove()` | removalRestriction | ✅ | ✅ |  |
| `CanRotate()` | rotateRestriction | ✅ | ✅ |  |
| `Drag(isAccessible)` |  | ✅ | ✅ |  |
| `GetDoorConnectionInfo()` | connectionInfo | ✅ | ✅ |  |
| `GetPinType()` | type | ✅ | ✅ |  |
| `GetRoomGUID()` | roomGUID | ✅ | ✅ |  |
| `GetRoomName()` | name | ✅ | ✅ |  |
| `IsAnyPartOfRoomSelected()` | isSelected | ✅ | ✅ |  |
| `IsConnectedToDraggingRoom()` | isConnectedToDraggingRoom | ✅ | ✅ |  |
| `IsOccupiedDoor()` | isOccupied | ✅ | ✅ |  |
| `IsPartOfDraggingRoom()` | isPartOfDraggingRoom | ✅ | ✅ |  |
| `IsSelected()` | isSelected | ✅ | ✅ |  |
| `IsValid()` | isValid | ✅ | ✅ |  |
| `IsValidForSelectedFloorplan()` | isValid | ✅ | ✅ |  |
| `Select()` |  | ✅ | ✅ |  |
| `SetUpdateCallback(cb)` |  | ✅ | ✅ |  |

### Signatures

#### CanMove
```lua
CanMove() -> moveRestriction: HousingLayoutRestriction
```

#### CanRemove
```lua
CanRemove() -> removalRestriction: HousingLayoutRestriction
```

#### CanRotate
```lua
CanRotate() -> rotateRestriction: HousingLayoutRestriction
```

#### Drag
```lua
Drag(isAccessible: bool)
```
Flags: secret args only when untainted

#### GetDoorConnectionInfo
```lua
GetDoorConnectionInfo() -> connectionInfo: DoorConnectionInfo?
```

#### GetPinType
```lua
GetPinType() -> type: HousingLayoutPinType
```

#### GetRoomGUID
```lua
GetRoomGUID() -> roomGUID: WOWGUID
```

#### GetRoomName
```lua
GetRoomName() -> name: cstring?
```

#### IsAnyPartOfRoomSelected
> Returns true if this pin's associated room, or anything attached to it, is selected. Ex: If pin is for a door, returns true if its room, or any other doors on that room, are selected
```lua
IsAnyPartOfRoomSelected() -> isSelected: bool
```

#### IsConnectedToDraggingRoom
```lua
IsConnectedToDraggingRoom() -> isConnectedToDraggingRoom: bool
```

#### IsOccupiedDoor
> Will be nil if pin is not a Door
```lua
IsOccupiedDoor() -> isOccupied: bool?
```

#### IsPartOfDraggingRoom
```lua
IsPartOfDraggingRoom() -> isPartOfDraggingRoom: bool
```

#### IsSelected
> Returns true if this pin's object is itself selected; See IsAnyPartOfRoomSelected for a broader Selected check
```lua
IsSelected() -> isSelected: bool
```

#### IsValid
```lua
IsValid() -> isValid: bool
```

#### IsValidForSelectedFloorplan
```lua
IsValidForSelectedFloorplan() -> isValid: bool
```

#### Select
```lua
Select()
```

#### SetUpdateCallback
```lua
SetUpdateCallback(cb: PinUpdatedCallback)
```
Flags: secret args only when untainted

