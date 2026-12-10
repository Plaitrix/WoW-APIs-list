# SimpleColorSelectAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ClearColorWheelTexture()` |  | ✅ | ✅ |  |
| `GetColorAlpha()` | alpha | ✅ | ✅ |  |
| `GetColorAlphaTexture()` | texture | ✅ | ✅ |  |
| `GetColorAlphaThumbTexture()` | texture | ✅ | ✅ |  |
| `GetColorHSV()` | hsvX, hsvY, hsvZ | ✅ | ✅ |  |
| `GetColorRGB()` | rgbR, rgbG, rgbB | ✅ | ✅ |  |
| `GetColorValueTexture()` | texture | ✅ | ✅ |  |
| `GetColorValueThumbTexture()` | texture | ✅ | ✅ |  |
| `GetColorWheelTexture()` | texture | ✅ | ✅ |  |
| `GetColorWheelThumbTexture()` | texture | ✅ | ✅ |  |
| `SetColorAlpha(alpha)` |  | ✅ | ✅ | no secret args |
| `SetColorAlphaTexture(texture)` |  | ✅ | ✅ |  |
| `SetColorAlphaThumbTexture(texture)` |  | ✅ | ✅ |  |
| `SetColorHSV(hsvX, hsvY, hsvZ)` |  | ✅ | ✅ | no secret args |
| `SetColorRGB(rgbR, rgbG, rgbB)` |  | ✅ | ✅ | no secret args |
| `SetColorValueTexture(texture)` |  | ✅ | ✅ |  |
| `SetColorValueThumbTexture(texture)` |  | ✅ | ✅ |  |
| `SetColorWheelTexture(texture)` |  | ✅ | ✅ |  |
| `SetColorWheelThumbTexture(texture)` |  | ✅ | ✅ |  |

### Signatures

#### ClearColorWheelTexture
```lua
ClearColorWheelTexture()
```

#### GetColorAlpha
```lua
GetColorAlpha() -> alpha: number
```

#### GetColorAlphaTexture
```lua
GetColorAlphaTexture() -> texture: SimpleTexture
```

#### GetColorAlphaThumbTexture
```lua
GetColorAlphaThumbTexture() -> texture: SimpleTexture
```

#### GetColorHSV
```lua
GetColorHSV() -> hsvX: number, hsvY: number, hsvZ: number
```

#### GetColorRGB
```lua
GetColorRGB() -> rgbR: number, rgbG: number, rgbB: number
```

#### GetColorValueTexture
```lua
GetColorValueTexture() -> texture: SimpleTexture
```

#### GetColorValueThumbTexture
```lua
GetColorValueThumbTexture() -> texture: SimpleTexture
```

#### GetColorWheelTexture
```lua
GetColorWheelTexture() -> texture: SimpleTexture
```

#### GetColorWheelThumbTexture
```lua
GetColorWheelThumbTexture() -> texture: SimpleTexture
```

#### SetColorAlpha
```lua
SetColorAlpha(alpha: number)
```
Flags: no secret args

#### SetColorAlphaTexture
```lua
SetColorAlphaTexture(texture: SimpleTexture)
```
Flags: secret args only when untainted

#### SetColorAlphaThumbTexture
```lua
SetColorAlphaThumbTexture(texture: TextureAsset)
```
Flags: secret args only when untainted

#### SetColorHSV
```lua
SetColorHSV(hsvX: number, hsvY: number, hsvZ: number)
```
Flags: no secret args

#### SetColorRGB
```lua
SetColorRGB(rgbR: number, rgbG: number, rgbB: number)
```
Flags: no secret args

#### SetColorValueTexture
```lua
SetColorValueTexture(texture: SimpleTexture)
```
Flags: secret args only when untainted

#### SetColorValueThumbTexture
```lua
SetColorValueThumbTexture(texture: TextureAsset)
```
Flags: secret args only when untainted

#### SetColorWheelTexture
```lua
SetColorWheelTexture(texture: SimpleTexture)
```
Flags: secret args only when untainted

#### SetColorWheelThumbTexture
```lua
SetColorWheelThumbTexture(texture: TextureAsset)
```
Flags: secret args only when untainted

