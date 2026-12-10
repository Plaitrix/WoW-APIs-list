# SimpleMapSceneAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetMaxCharacterSlotCount()` | maxCharacterSlotCount |  |
| `GetModelDrawLayer()` | layer, sublayer |  |
| `GetViewInsets()` | left, right, top, bottom |  |
| `SetModelDrawLayer(layer)` |  |  |
| `SetViewInsets(left, right, top, bottom)` |  |  |

### Signatures

#### GetMaxCharacterSlotCount
```lua
GetMaxCharacterSlotCount() -> maxCharacterSlotCount: number
```

#### GetModelDrawLayer
```lua
GetModelDrawLayer() -> layer: DrawLayer, sublayer: number
```

#### GetViewInsets
```lua
GetViewInsets() -> left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit
```

#### SetModelDrawLayer
```lua
SetModelDrawLayer(layer: DrawLayer)
```
Flags: secret args only when untainted

#### SetViewInsets
```lua
SetViewInsets(left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit)
```
Flags: secret args only when untainted

