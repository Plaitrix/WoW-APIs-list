# HousingLayoutUI (`C_HousingLayout`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HousingLayout.AnyRoomsOnFloor(floor)` | anyRooms | ✅ | ✅ |  |
| `C_HousingLayout.CanSetViewedFloor(floor)` | canSet | ✅ | ✅ |  |
| `C_HousingLayout.CancelActiveLayoutEditing()` |  | ✅ | ✅ |  |
| `C_HousingLayout.ConfirmStairChoice([choice])` |  | ✅ | ✅ |  |
| `C_HousingLayout.DeselectFloorplan()` |  | ✅ | ✅ |  |
| `C_HousingLayout.DeselectRoomOrDoor()` |  | ✅ | ✅ |  |
| `C_HousingLayout.GetBaseRoomFloor()` | floor | ✅ | ✅ |  |
| `C_HousingLayout.GetHighestOccupiedFloorIndex()` | highestFloorIndex | ✅ | ✅ |  |
| `C_HousingLayout.GetLowestOccupiedFloorIndex()` | lowestFloorIndex | ✅ | ✅ |  |
| `C_HousingLayout.GetNumActiveRooms()` | numRooms | ✅ | ✅ |  |
| `C_HousingLayout.GetRoomPlacementBudget()` | placementBudget | ✅ | ✅ |  |
| `C_HousingLayout.GetRoomPlayerIsIn()` | roomGUID | ✅ | ✅ |  |
| `C_HousingLayout.GetSelectedBlueprintFloorplan()` | roomID, shareCode | ✅ | ✅ |  |
| `C_HousingLayout.GetSelectedDoor()` | selectedDoorComponentID, roomGUID | ✅ | ✅ |  |
| `C_HousingLayout.GetSelectedFloorplan()` | roomID | ✅ | ✅ |  |
| `C_HousingLayout.GetSelectedRoom()` | roomGUID | ✅ | ✅ |  |
| `C_HousingLayout.GetSelectedStairwellRoomCount()` | stairwellRoomCount | ✅ | ✅ |  |
| `C_HousingLayout.GetSpentPlacementBudget()` | spentPlacementBudget | ✅ | ✅ |  |
| `C_HousingLayout.GetViewedFloor()` | floor | ✅ | ✅ |  |
| `C_HousingLayout.HasAnySelections()` | hasAnySelections | ✅ | ✅ |  |
| `C_HousingLayout.HasRoomPlacementBudget()` | hasBudget | ✅ | ✅ |  |
| `C_HousingLayout.HasSelectedBlueprintFloorplan()` | hasSelectedBlueprintFloorplan | ✅ | ✅ |  |
| `C_HousingLayout.HasSelectedDoor()` | hasSelectedDoor | ✅ | ✅ |  |
| `C_HousingLayout.HasSelectedFloorplan()` | hasSelectedFloorplan | ✅ | ✅ |  |
| `C_HousingLayout.HasSelectedRoom()` | hasSelectedRoom | ✅ | ✅ |  |
| `C_HousingLayout.HasStairs(roomRecordID)` | hasStairs | ✅ | ✅ |  |
| `C_HousingLayout.HasValidConnection(roomGUID, componentID, roomId)` | canPlace | ✅ | ✅ |  |
| `C_HousingLayout.IsBaseRoom(roomGUID)` | isBaseRoom | ✅ | ✅ |  |
| `C_HousingLayout.IsDraggingRoom()` | isDragging, isAccessibleDrag | ✅ | ✅ |  |
| `C_HousingLayout.MoveDraggedRoom(sourceDoorIndex, destRoom, destDoorIndex)` |  | ✅ | ✅ |  |
| `C_HousingLayout.MoveLayoutCamera(direction, isPressed)` |  | ✅ | ✅ |  |
| `C_HousingLayout.RemoveRoom(roomGUID)` |  | ✅ | ✅ |  |
| `C_HousingLayout.RoomHasStairs(roomGUID)` | hasStairs | ✅ | ✅ |  |
| `C_HousingLayout.RotateFocusedRoom(isLeft)` |  | ✅ | ✅ |  |
| `C_HousingLayout.RotateRoom(roomGUID, isLeft)` |  | ✅ | ✅ |  |
| `C_HousingLayout.SelectFloorplan(roomID)` |  | ✅ | ✅ |  |
| `C_HousingLayout.SetViewedFloor(floor)` |  | ✅ | ✅ |  |
| `C_HousingLayout.StartDrag()` |  | ✅ | ✅ |  |
| `C_HousingLayout.StopDrag()` |  | ✅ | ✅ |  |
| `C_HousingLayout.StopDraggingRoom()` |  | ✅ | ✅ |  |
| `C_HousingLayout.ZoomLayoutCamera(zoomIn)` | zoomChanged | ✅ | ✅ |  |

### Signatures

#### C_HousingLayout.AnyRoomsOnFloor
```lua
C_HousingLayout.AnyRoomsOnFloor(floor: number) -> anyRooms: bool
```
Flags: secret args only when untainted

#### C_HousingLayout.CanSetViewedFloor
```lua
C_HousingLayout.CanSetViewedFloor(floor: number) -> canSet: bool
```
Flags: secret args only when untainted

#### C_HousingLayout.CancelActiveLayoutEditing
```lua
C_HousingLayout.CancelActiveLayoutEditing()
```

#### C_HousingLayout.ConfirmStairChoice
```lua
C_HousingLayout.ConfirmStairChoice(choice: HousingLayoutStairDirection?)
```
Flags: secret args only when untainted

#### C_HousingLayout.DeselectFloorplan
```lua
C_HousingLayout.DeselectFloorplan()
```

#### C_HousingLayout.DeselectRoomOrDoor
```lua
C_HousingLayout.DeselectRoomOrDoor()
```

#### C_HousingLayout.GetBaseRoomFloor
```lua
C_HousingLayout.GetBaseRoomFloor() -> floor: number
```

#### C_HousingLayout.GetHighestOccupiedFloorIndex
```lua
C_HousingLayout.GetHighestOccupiedFloorIndex() -> highestFloorIndex: number
```

#### C_HousingLayout.GetLowestOccupiedFloorIndex
```lua
C_HousingLayout.GetLowestOccupiedFloorIndex() -> lowestFloorIndex: number
```

#### C_HousingLayout.GetNumActiveRooms
```lua
C_HousingLayout.GetNumActiveRooms() -> numRooms: number
```

#### C_HousingLayout.GetRoomPlacementBudget
> Returns the max room placement budget for the current owned house's interior; Can be increased via house level
```lua
C_HousingLayout.GetRoomPlacementBudget() -> placementBudget: number?
```

#### C_HousingLayout.GetRoomPlayerIsIn
> Returns the guid of the interior room the player is standing in, or nil if not currently standing in one
```lua
C_HousingLayout.GetRoomPlayerIsIn() -> roomGUID: WOWGUID
```

#### C_HousingLayout.GetSelectedBlueprintFloorplan
```lua
C_HousingLayout.GetSelectedBlueprintFloorplan() -> roomID: number, shareCode: cstring
```

#### C_HousingLayout.GetSelectedDoor
> If a door is selected, returns its component id and the guid of the room it belongs to; Otherwise returns nothing
```lua
C_HousingLayout.GetSelectedDoor() -> selectedDoorComponentID: number, roomGUID: WOWGUID
```

#### C_HousingLayout.GetSelectedFloorplan
```lua
C_HousingLayout.GetSelectedFloorplan() -> roomID: number?
```

#### C_HousingLayout.GetSelectedRoom
> If a Room is selected, returns the room's guid; Otherwise returns nothing
```lua
C_HousingLayout.GetSelectedRoom() -> roomGUID: WOWGUID
```

#### C_HousingLayout.GetSelectedStairwellRoomCount
```lua
C_HousingLayout.GetSelectedStairwellRoomCount() -> stairwellRoomCount: number
```

#### C_HousingLayout.GetSpentPlacementBudget
> Returns how much of the current owned house's room placement budget has been spent; Different kinds of rooms take up different budget amounts, so this value isn't an individual room count, see GetNumActiveRooms for that
```lua
C_HousingLayout.GetSpentPlacementBudget() -> spentPlacementBudget: number?
```

#### C_HousingLayout.GetViewedFloor
```lua
C_HousingLayout.GetViewedFloor() -> floor: number
```

#### C_HousingLayout.HasAnySelections
> Returns true if any room, door, or floorplan is currently selected or being dragged
```lua
C_HousingLayout.HasAnySelections() -> hasAnySelections: bool
```

#### C_HousingLayout.HasRoomPlacementBudget
> Returns whether there's a max room placement budget available and active for the current player, in the current house's interior
```lua
C_HousingLayout.HasRoomPlacementBudget() -> hasBudget: bool
```

#### C_HousingLayout.HasSelectedBlueprintFloorplan
```lua
C_HousingLayout.HasSelectedBlueprintFloorplan() -> hasSelectedBlueprintFloorplan: bool
```

#### C_HousingLayout.HasSelectedDoor
> Returns true if a door component is currently selected
```lua
C_HousingLayout.HasSelectedDoor() -> hasSelectedDoor: bool
```

#### C_HousingLayout.HasSelectedFloorplan
```lua
C_HousingLayout.HasSelectedFloorplan() -> hasSelectedFloorplan: bool
```

#### C_HousingLayout.HasSelectedRoom
> Returns true if a room is selected, will NOT return true if a door is selected
```lua
C_HousingLayout.HasSelectedRoom() -> hasSelectedRoom: bool
```

#### C_HousingLayout.HasStairs
```lua
C_HousingLayout.HasStairs(roomRecordID: number) -> hasStairs: bool
```
Flags: secret args only when untainted

#### C_HousingLayout.HasValidConnection
```lua
C_HousingLayout.HasValidConnection(roomGUID: WOWGUID, componentID: number, roomId: number) -> canPlace: bool
```
Flags: secret args only when untainted

#### C_HousingLayout.IsBaseRoom
```lua
C_HousingLayout.IsBaseRoom(roomGUID: WOWGUID) -> isBaseRoom: bool
```
Flags: secret args only when untainted

#### C_HousingLayout.IsDraggingRoom
```lua
C_HousingLayout.IsDraggingRoom() -> isDragging: bool, isAccessibleDrag: bool
```

#### C_HousingLayout.MoveDraggedRoom
> Attempt to move the room currently being dragged to a specific connection point on a specific other room
```lua
C_HousingLayout.MoveDraggedRoom(sourceDoorIndex: number, destRoom: WOWGUID, destDoorIndex: number)
```
Flags: secret args only when untainted

#### C_HousingLayout.MoveLayoutCamera
```lua
C_HousingLayout.MoveLayoutCamera(direction: HousingLayoutCameraDirection, isPressed: bool)
```
Flags: secret args only when untainted

#### C_HousingLayout.RemoveRoom
> Attempt to return a previously placed room to the House Chest
```lua
C_HousingLayout.RemoveRoom(roomGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_HousingLayout.RoomHasStairs
> Returns true of the provided roomGUID is a stairwell. Returns false if roomGUID is invalid
```lua
C_HousingLayout.RoomHasStairs(roomGUID: WOWGUID) -> hasStairs: bool
```
Flags: secret args only when untainted

#### C_HousingLayout.RotateFocusedRoom
> Rotates either the currently dragged or currently selected room, if either exist
```lua
C_HousingLayout.RotateFocusedRoom(isLeft: bool)
```
Flags: secret args only when untainted

#### C_HousingLayout.RotateRoom
> Attempt to rotate an already placed room
```lua
C_HousingLayout.RotateRoom(roomGUID: WOWGUID, isLeft: bool)
```
Flags: secret args only when untainted

#### C_HousingLayout.SelectFloorplan
```lua
C_HousingLayout.SelectFloorplan(roomID: number)
```
Flags: secret args only when untainted

#### C_HousingLayout.SetViewedFloor
```lua
C_HousingLayout.SetViewedFloor(floor: number)
```
Flags: secret args only when untainted

#### C_HousingLayout.StartDrag
```lua
C_HousingLayout.StartDrag()
```

#### C_HousingLayout.StopDrag
```lua
C_HousingLayout.StopDrag()
```

#### C_HousingLayout.StopDraggingRoom
```lua
C_HousingLayout.StopDraggingRoom()
```

#### C_HousingLayout.ZoomLayoutCamera
```lua
C_HousingLayout.ZoomLayoutCamera(zoomIn: bool) -> zoomChanged: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HOUSING_LAYOUT_DOOR_SELECTED` | roomGUID, componentID | ✅ | ✅ |  |
| `HOUSING_LAYOUT_DOOR_SELECTION_CHANGED` | hasSelection | ✅ | ✅ |  |
| `HOUSING_LAYOUT_DRAG_TARGET_CHANGED` | isDraggingRoom | ✅ | ✅ |  |
| `HOUSING_LAYOUT_FLOORPLAN_SELECTION_CHANGED` | hasSelection, roomID, blueprintShareCode | ✅ | ✅ |  |
| `HOUSING_LAYOUT_OCCUPIED_FLOOR_RANGE_CHANGED` | lowestFloor, highestFloor | ✅ | ✅ |  |
| `HOUSING_LAYOUT_PIN_FRAMES_RELEASED` |  | ✅ | ✅ |  |
| `HOUSING_LAYOUT_PIN_FRAME_ADDED` | pinFrame | ✅ | ✅ |  |
| `HOUSING_LAYOUT_PIN_FRAME_RELEASED` | pinFrame | ✅ | ✅ |  |
| `HOUSING_LAYOUT_ROOM_COMPONENT_THEME_SET_CHANGED` | roomGUID, componentID, newThemeSet, result | ✅ | ✅ |  |
| `HOUSING_LAYOUT_ROOM_MOVED` |  | ✅ | ✅ |  |
| `HOUSING_LAYOUT_ROOM_MOVE_INVALID` |  | ✅ | ✅ |  |
| `HOUSING_LAYOUT_ROOM_RECEIVED` | playAddedSound | ✅ | ✅ |  |
| `HOUSING_LAYOUT_ROOM_REMOVED` |  | ✅ | ✅ |  |
| `HOUSING_LAYOUT_ROOM_RETURNED` |  | ✅ | ✅ |  |
| `HOUSING_LAYOUT_ROOM_SELECTION_CHANGED` | hasSelection | ✅ | ✅ |  |
| `HOUSING_LAYOUT_ROOM_SNAPPED` |  | ✅ | ✅ |  |
| `HOUSING_LAYOUT_VIEWED_FLOOR_CHANGED` | floor | ✅ | ✅ |  |
| `SHOW_STAIR_DIRECTION_CONFIRMATION` |  | ✅ | ✅ |  |

