# Input (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetCursorCenterPosition()` | posX, posY | ✅ | ✅ |  |
| `GetCursorDelta()` | deltaX, deltaY | ✅ | ✅ |  |
| `GetCursorPosition()` | posX, posY | ✅ | ✅ |  |
| `GetMouseButtonClicked()` | buttonName | ✅ | ✅ |  |
| `GetMouseButtonName(button)` | buttonName | ✅ | ✅ |  |
| `GetMouseFoci()` | region | ✅ | ✅ |  |
| `GetStringFromModifiers(modifiers)` | modifierString | ✅ | ✅ |  |
| `IsAltKeyDown()` | down | ✅ | ✅ |  |
| `IsControlKeyDown()` | down | ✅ | ✅ |  |
| `IsCursorVisible()` | visible | ✅ | ✅ |  |
| `IsKeyDown(keyOrMouseName, excludeBindingState)` | down | ✅ | ✅ |  |
| `IsLeftAltKeyDown()` | down | ✅ | ✅ |  |
| `IsLeftControlKeyDown()` | down | ✅ | ✅ |  |
| `IsLeftMetaKeyDown()` | down | ✅ | ✅ |  |
| `IsLeftShiftKeyDown()` | down | ✅ | ✅ |  |
| `IsMetaKeyDown()` | down | ✅ | ✅ |  |
| `IsModifierKeyDown()` | down | ✅ | ✅ |  |
| `IsMouseButtonDown([button])` | down | ✅ | ✅ |  |
| `IsRightAltKeyDown()` | down | ✅ | ✅ |  |
| `IsRightControlKeyDown()` | down | ✅ | ✅ |  |
| `IsRightMetaKeyDown()` | down | ✅ | ✅ |  |
| `IsRightShiftKeyDown()` | down | ✅ | ✅ |  |
| `IsShiftKeyDown()` | down | ✅ | ✅ |  |
| `IsUsingGamepad()` | down | ✅ | ✅ |  |
| `IsUsingMouse()` | down | ✅ | ✅ |  |
| `MakeModifiers()` | modifiers | ✅ | ✅ |  |
| `SetCursorPosition(xPosition, yPosition)` |  | ✅ | ✅ |  |
| `SimulateMouseClick(button)` |  | ✅ | ✅ |  |
| `SimulateMouseDown(button)` |  | ✅ | ✅ |  |
| `SimulateMouseUp(button)` |  | ✅ | ✅ |  |
| `SimulateMouseWheel(delta)` |  | ✅ | ✅ |  |

### Signatures

#### GetCursorCenterPosition
```lua
GetCursorCenterPosition() -> posX: number, posY: number
```

#### GetCursorDelta
```lua
GetCursorDelta() -> deltaX: number, deltaY: number
```

#### GetCursorPosition
```lua
GetCursorPosition() -> posX: number, posY: number
```

#### GetMouseButtonClicked
```lua
GetMouseButtonClicked() -> buttonName: cstring
```

#### GetMouseButtonName
```lua
GetMouseButtonName(button: mouseButton) -> buttonName: cstring
```
Flags: secret args only when untainted

#### GetMouseFoci
```lua
GetMouseFoci() -> region: ScriptRegion[]
```

#### GetStringFromModifiers
```lua
GetStringFromModifiers(modifiers: number) -> modifierString: string
```
Flags: secret args only when untainted

#### IsAltKeyDown
```lua
IsAltKeyDown() -> down: bool
```

#### IsControlKeyDown
```lua
IsControlKeyDown() -> down: bool
```

#### IsCursorVisible
```lua
IsCursorVisible() -> visible: bool
```

#### IsKeyDown
```lua
IsKeyDown(keyOrMouseName: cstring, excludeBindingState: bool) -> down: bool?
```
Flags: secret args only when untainted

#### IsLeftAltKeyDown
```lua
IsLeftAltKeyDown() -> down: bool
```

#### IsLeftControlKeyDown
```lua
IsLeftControlKeyDown() -> down: bool
```

#### IsLeftMetaKeyDown
```lua
IsLeftMetaKeyDown() -> down: bool
```

#### IsLeftShiftKeyDown
```lua
IsLeftShiftKeyDown() -> down: bool
```

#### IsMetaKeyDown
```lua
IsMetaKeyDown() -> down: bool
```

#### IsModifierKeyDown
```lua
IsModifierKeyDown() -> down: bool
```

#### IsMouseButtonDown
```lua
IsMouseButtonDown(button: mouseButton?) -> down: bool
```
Flags: secret args only when untainted

#### IsRightAltKeyDown
```lua
IsRightAltKeyDown() -> down: bool
```

#### IsRightControlKeyDown
```lua
IsRightControlKeyDown() -> down: bool
```

#### IsRightMetaKeyDown
```lua
IsRightMetaKeyDown() -> down: bool
```

#### IsRightShiftKeyDown
```lua
IsRightShiftKeyDown() -> down: bool
```

#### IsShiftKeyDown
```lua
IsShiftKeyDown() -> down: bool
```

#### IsUsingGamepad
```lua
IsUsingGamepad() -> down: bool
```

#### IsUsingMouse
```lua
IsUsingMouse() -> down: bool
```

#### MakeModifiers
```lua
MakeModifiers() -> modifiers: number
```

#### SetCursorPosition
> Insecure code can only call this once in response to gamepad input hardware events.
```lua
SetCursorPosition(xPosition: uiUnit, yPosition: uiUnit)
```
Flags: secret args only when untainted

#### SimulateMouseClick
> Effectively the same as SimulateMouseDown plus SimulateMouseUp and consumes limited input for both.
```lua
SimulateMouseClick(button: mouseButton)
```
Flags: secret args only when untainted

#### SimulateMouseDown
> Insecure code can only call this once in response to gamepad input hardware events.
```lua
SimulateMouseDown(button: mouseButton)
```
Flags: secret args only when untainted

#### SimulateMouseUp
> Insecure code can only call this once in response to gamepad input hardware events.
```lua
SimulateMouseUp(button: mouseButton)
```
Flags: secret args only when untainted

#### SimulateMouseWheel
> Insecure code can only call this once in response to gamepad input hardware events.
```lua
SimulateMouseWheel(delta: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `INPUT_DEVICE_INTERFACE_TRANSITION` | newMode, oldMode | ✅ | ✅ |  |

