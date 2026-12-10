# SimpleRegionAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetAlpha()` | alpha | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Alpha |
| `GetDrawLayer()` | layer, sublayer | ✅ | ✅ |  |
| `GetEffectiveScale()` | effectiveScale | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Scale |
| `GetScale()` | scale | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Scale |
| `GetVertexColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ | secret for aspect: Enum.SecretAspect.VertexColor, Enum.SecretAspect.Alpha |
| `IsIgnoringParentAlpha()` | isIgnoring | ✅ | ✅ |  |
| `IsIgnoringParentScale()` | isIgnoring | ✅ | ✅ |  |
| `IsObjectLoaded()` | isLoaded | ✅ | ✅ |  |
| `SetAlpha(alpha)` |  | ✅ | ✅ | secret args ok |
| `SetAlphaFromBoolean(value, alphaIfTrue, alphaIfFalse)` |  | ✅ | ✅ | secret args ok |
| `SetDrawLayer(layer, sublevel)` |  | ✅ | ✅ |  |
| `SetIgnoreParentAlpha(ignore)` |  | ✅ | ✅ |  |
| `SetIgnoreParentScale(ignore)` |  | ✅ | ✅ | no secret args, protected |
| `SetScale(scale)` |  | ✅ | ✅ | protected |
| `SetVertexColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ | secret args ok |
| `SetVertexColorFromBoolean(value, colorIfTrue, colorIfFalse)` |  | ✅ | ✅ | secret args ok |

### Signatures

#### GetAlpha
```lua
GetAlpha() -> alpha: SingleColorValue
```
Flags: secret for aspect: Enum.SecretAspect.Alpha

#### GetDrawLayer
```lua
GetDrawLayer() -> layer: DrawLayer, sublayer: number
```

#### GetEffectiveScale
```lua
GetEffectiveScale() -> effectiveScale: number
```
Flags: secret for aspect: Enum.SecretAspect.Scale

#### GetScale
```lua
GetScale() -> scale: number
```
Flags: secret for aspect: Enum.SecretAspect.Scale

#### GetVertexColor
```lua
GetVertexColor() -> colorR: number, colorG: number, colorB: number, colorA: number
```
Flags: secret for aspect: Enum.SecretAspect.VertexColor, Enum.SecretAspect.Alpha

#### IsIgnoringParentAlpha
```lua
IsIgnoringParentAlpha() -> isIgnoring: bool
```

#### IsIgnoringParentScale
```lua
IsIgnoringParentScale() -> isIgnoring: bool
```

#### IsObjectLoaded
```lua
IsObjectLoaded() -> isLoaded: bool
```

#### SetAlpha
```lua
SetAlpha(alpha: SingleColorValue)
```
Flags: secret args ok

#### SetAlphaFromBoolean
```lua
SetAlphaFromBoolean(value: bool, alphaIfTrue: SingleColorValue, alphaIfFalse: SingleColorValue)
```
Flags: secret args ok

#### SetDrawLayer
```lua
SetDrawLayer(layer: DrawLayer, sublevel: number)
```
Flags: secret args only when untainted

#### SetIgnoreParentAlpha
```lua
SetIgnoreParentAlpha(ignore: bool)
```
Flags: secret args only when untainted

#### SetIgnoreParentScale
```lua
SetIgnoreParentScale(ignore: bool)
```
Flags: no secret args, protected

#### SetScale
```lua
SetScale(scale: number)
```
Flags: protected, secret args only when untainted

#### SetVertexColor
```lua
SetVertexColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args ok

#### SetVertexColorFromBoolean
```lua
SetVertexColorFromBoolean(value: bool, colorIfTrue: ColorMixin, colorIfFalse: ColorMixin)
```
Flags: secret args ok

