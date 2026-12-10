# SimpleMapSceneAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetMaxCharacterSlotCount()` | maxCharacterSlotCount | ✅ | ✅ |  |
| `GetModelDrawLayer()` | layer, sublayer | ✅ | ✅ |  |
| `GetViewInsets()` | left, right, top, bottom | ✅ | ✅ |  |
| `SetModelDrawLayer(layer)` |  | ✅ | ✅ |  |
| `SetViewInsets(left, right, top, bottom)` |  | ✅ | ✅ |  |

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

