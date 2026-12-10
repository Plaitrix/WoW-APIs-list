# SimpleSliderAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `Disable()` |  |  |
| `Enable()` |  |  |
| `GetMinMaxValues()` | minValue, maxValue |  |
| `GetObeyStepOnDrag()` | isObeyStepOnDrag |  |
| `GetOrientation()` | orientation |  |
| `GetStepsPerPage()` | stepsPerPage |  |
| `GetThumbTexture()` | texture |  |
| `GetValue()` | value |  |
| `GetValueStep()` | valueStep |  |
| `IsDraggingThumb()` | isDraggingThumb |  |
| `IsEnabled()` | enabled |  |
| `SetEnabled(enabled)` |  |  |
| `SetMinMaxValues(minValue, maxValue)` |  |  |
| `SetObeyStepOnDrag(obeyStepOnDrag)` |  |  |
| `SetOrientation(orientation)` |  |  |
| `SetStepsPerPage(stepsPerPage)` |  |  |
| `SetThumbTexture(asset)` |  |  |
| `SetValue(value, treatAsMouseEvent)` |  |  |
| `SetValueStep(valueStep)` |  |  |

### Signatures

#### Disable
```lua
Disable()
```

#### Enable
```lua
Enable()
```

#### GetMinMaxValues
```lua
GetMinMaxValues() -> minValue: number, maxValue: number
```

#### GetObeyStepOnDrag
```lua
GetObeyStepOnDrag() -> isObeyStepOnDrag: bool
```

#### GetOrientation
```lua
GetOrientation() -> orientation: Orientation
```

#### GetStepsPerPage
```lua
GetStepsPerPage() -> stepsPerPage: number
```

#### GetThumbTexture
```lua
GetThumbTexture() -> texture: SimpleTexture
```

#### GetValue
```lua
GetValue() -> value: number
```

#### GetValueStep
```lua
GetValueStep() -> valueStep: number
```

#### IsDraggingThumb
```lua
IsDraggingThumb() -> isDraggingThumb: bool
```

#### IsEnabled
```lua
IsEnabled() -> enabled: bool
```

#### SetEnabled
```lua
SetEnabled(enabled: bool)
```
Flags: secret args only when untainted

#### SetMinMaxValues
```lua
SetMinMaxValues(minValue: number, maxValue: number)
```
Flags: secret args only when untainted

#### SetObeyStepOnDrag
```lua
SetObeyStepOnDrag(obeyStepOnDrag: bool)
```
Flags: secret args only when untainted

#### SetOrientation
```lua
SetOrientation(orientation: Orientation)
```
Flags: secret args only when untainted

#### SetStepsPerPage
```lua
SetStepsPerPage(stepsPerPage: number)
```
Flags: secret args only when untainted

#### SetThumbTexture
```lua
SetThumbTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetValue
```lua
SetValue(value: number, treatAsMouseEvent: bool)
```
Flags: secret args only when untainted

#### SetValueStep
```lua
SetValueStep(valueStep: number)
```
Flags: secret args only when untainted

