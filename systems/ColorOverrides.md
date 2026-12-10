# ColorOverrides (`C_ColorOverrides`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ColorOverrides.ClearColorOverrides()` |  | ✅ | ✅ |  |
| `C_ColorOverrides.GetColorForQuality(quality)` | color | ✅ | ✅ |  |
| `C_ColorOverrides.GetColorOverrideInfo(overrideType)` | overrideInfo | ✅ | ✅ |  |
| `C_ColorOverrides.GetDefaultColorForQuality(quality)` | color | ✅ | ✅ |  |
| `C_ColorOverrides.RemoveColorOverride(overrideType)` |  | ✅ | ✅ |  |
| `C_ColorOverrides.SetColorOverride(overrideType, color)` |  | ✅ | ✅ |  |

### Signatures

#### C_ColorOverrides.ClearColorOverrides
```lua
C_ColorOverrides.ClearColorOverrides()
```

#### C_ColorOverrides.GetColorForQuality
```lua
C_ColorOverrides.GetColorForQuality(quality: ItemQuality) -> color: ColorMixin
```
Flags: secret args only when untainted

#### C_ColorOverrides.GetColorOverrideInfo
```lua
C_ColorOverrides.GetColorOverrideInfo(overrideType: ColorOverride) -> overrideInfo: ColorOverrideInfo?
```
Flags: secret args only when untainted

#### C_ColorOverrides.GetDefaultColorForQuality
```lua
C_ColorOverrides.GetDefaultColorForQuality(quality: ItemQuality) -> color: ColorMixin
```
Flags: secret args only when untainted

#### C_ColorOverrides.RemoveColorOverride
```lua
C_ColorOverrides.RemoveColorOverride(overrideType: ColorOverride)
```
Flags: secret args only when untainted

#### C_ColorOverrides.SetColorOverride
```lua
C_ColorOverrides.SetColorOverride(overrideType: ColorOverride, color: ColorMixin)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `COLOR_OVERRIDES_RESET` |  | ✅ | ✅ |  |
| `COLOR_OVERRIDE_UPDATED` | overrideType | ✅ | ✅ |  |

## Tables (enums and structures)

### ColorOverrideInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `overrideType` | ColorOverride |  |
| `overrideColor` | ColorMixin |  |
| `overrideColorString` | string |  |

