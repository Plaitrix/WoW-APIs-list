# ColorUtil (`C_ColorUtil`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ColorUtil.ConvertHSLToHSV(hslH, hslS, hslL)` | hsvH, hsvS, hsvV | ✅ | ✅ |  |
| `C_ColorUtil.ConvertHSVToHSL(hsvH, hsvS, hsvV)` | hslH, hslS, hslL | ✅ | ✅ |  |
| `C_ColorUtil.ConvertHSVToRGB(hsvH, hsvS, hsvV)` | rgbR, rgbG, rgbB | ✅ | ✅ |  |
| `C_ColorUtil.ConvertRGBToHSV(rgbR, rgbG, rgbB)` | hsvH, hsvS, hsvV | ✅ | ✅ |  |
| `C_ColorUtil.GenerateTextColorCode(color)` | textColorCode | ✅ | ✅ | secret args ok |
| `C_ColorUtil.WrapTextInColor(text, color)` | coloredText | ✅ | ✅ | secret args ok |
| `C_ColorUtil.WrapTextInColorCode(text, textColorCode)` | coloredText | ✅ | ✅ | secret args ok |

### Signatures

#### C_ColorUtil.ConvertHSLToHSV
> Converts an unpacked HSL color to HSV.
```lua
C_ColorUtil.ConvertHSLToHSV(hslH: number, hslS: number, hslL: number) -> hsvH: number, hsvS: number, hsvV: number
```
Flags: secret args only when untainted

#### C_ColorUtil.ConvertHSVToHSL
> Converts an unpacked HSV color to HSL.
```lua
C_ColorUtil.ConvertHSVToHSL(hsvH: number, hsvS: number, hsvV: number) -> hslH: number, hslS: number, hslL: number
```
Flags: secret args only when untainted

#### C_ColorUtil.ConvertHSVToRGB
> Converts an unpacked HSV color to RGB.
```lua
C_ColorUtil.ConvertHSVToRGB(hsvH: number, hsvS: number, hsvV: number) -> rgbR: number, rgbG: number, rgbB: number
```
Flags: secret args only when untainted

#### C_ColorUtil.ConvertRGBToHSV
> Converts an unpacked RGB color to HSV. For achromatic inputs, the returned hue will be -1.
```lua
C_ColorUtil.ConvertRGBToHSV(rgbR: number, rgbG: number, rgbB: number) -> hsvH: number, hsvS: number, hsvV: number
```
Flags: secret args only when untainted

#### C_ColorUtil.GenerateTextColorCode
> Generates a hex color code suitable for use in text color code markup.
```lua
C_ColorUtil.GenerateTextColorCode(color: ColorMixin) -> textColorCode: string
```
Flags: secret args ok

#### C_ColorUtil.WrapTextInColor
> Wraps a given string with color code markup.
```lua
C_ColorUtil.WrapTextInColor(text: cstring, color: ColorMixin) -> coloredText: string
```
Flags: secret args ok

#### C_ColorUtil.WrapTextInColorCode
> Wraps a given string with color code markup.
```lua
C_ColorUtil.WrapTextInColorCode(text: cstring, textColorCode: cstring) -> coloredText: string
```
Flags: secret args ok

