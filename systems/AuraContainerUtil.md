# AuraContainerUtil (`C_AuraContainerUtil`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AuraContainerUtil.ProcessAuraTooltipBackdropOptions(options)` | result | ✅ | ✅ |  |
| `C_AuraContainerUtil.ProcessAuraTooltipNineSliceOptions(options)` | result | ✅ | ✅ |  |
| `C_AuraContainerUtil.ProcessAuraTooltipTextureSliceOptions(options)` | result | ✅ | ✅ |  |
| `C_AuraContainerUtil.ProcessCustomAuraButtonApplicationBarOptions(options)` | result | ✅ | ✅ |  |
| `C_AuraContainerUtil.ProcessCustomAuraButtonApplicationCountOptions([options])` | result | ✅ | ✅ |  |
| `C_AuraContainerUtil.ProcessCustomAuraButtonCasterNameOptions([options])` | result | ✅ | ✅ |  |
| `C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextOptions([options])` | result | ✅ | ✅ |  |
| `C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextureOptions([options])` | result | ✅ | ✅ |  |
| `C_AuraContainerUtil.ProcessCustomAuraButtonDurationBarOptions([options])` | result | ✅ | ✅ |  |
| `C_AuraContainerUtil.ProcessCustomAuraButtonDurationTextOptions([options])` | result | ✅ | ✅ |  |

### Signatures

#### C_AuraContainerUtil.ProcessAuraTooltipBackdropOptions
```lua
C_AuraContainerUtil.ProcessAuraTooltipBackdropOptions(options: AuraContainerTooltipBackdropOptions) -> result: AuraContainerTooltipBackdropOptions
```
Flags: secret args only when untainted

#### C_AuraContainerUtil.ProcessAuraTooltipNineSliceOptions
```lua
C_AuraContainerUtil.ProcessAuraTooltipNineSliceOptions(options: AuraContainerTooltipNineSliceOptions) -> result: AuraContainerTooltipNineSliceOptions
```
Flags: secret args only when untainted

#### C_AuraContainerUtil.ProcessAuraTooltipTextureSliceOptions
```lua
C_AuraContainerUtil.ProcessAuraTooltipTextureSliceOptions(options: AuraContainerTooltipTextureSliceOptions) -> result: AuraContainerTooltipTextureSliceOptions
```
Flags: secret args only when untainted

#### C_AuraContainerUtil.ProcessCustomAuraButtonApplicationBarOptions
```lua
C_AuraContainerUtil.ProcessCustomAuraButtonApplicationBarOptions(options: CustomAuraButtonApplicationBarOptions) -> result: CustomAuraButtonApplicationBarOptions
```
Flags: secret args only when untainted

#### C_AuraContainerUtil.ProcessCustomAuraButtonApplicationCountOptions
```lua
C_AuraContainerUtil.ProcessCustomAuraButtonApplicationCountOptions(options: CustomAuraButtonApplicationCountOptions?) -> result: CustomAuraButtonApplicationCountOptions
```
Flags: secret args only when untainted

#### C_AuraContainerUtil.ProcessCustomAuraButtonCasterNameOptions
```lua
C_AuraContainerUtil.ProcessCustomAuraButtonCasterNameOptions(options: CustomAuraButtonCasterNameOptions?) -> result: CustomAuraButtonCasterNameOptions
```
Flags: secret args only when untainted

#### C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextOptions
```lua
C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextOptions(options: CustomAuraButtonDispelTypeTextOptions?) -> result: CustomAuraButtonDispelTypeTextOptions
```
Flags: secret args only when untainted

#### C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextureOptions
```lua
C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextureOptions(options: CustomAuraButtonDispelTypeTextureOptions?) -> result: CustomAuraButtonDispelTypeTextureOptions
```
Flags: secret args only when untainted

#### C_AuraContainerUtil.ProcessCustomAuraButtonDurationBarOptions
```lua
C_AuraContainerUtil.ProcessCustomAuraButtonDurationBarOptions(options: CustomAuraButtonDurationBarOptions?) -> result: CustomAuraButtonDurationBarOptions
```
Flags: secret args only when untainted

#### C_AuraContainerUtil.ProcessCustomAuraButtonDurationTextOptions
```lua
C_AuraContainerUtil.ProcessCustomAuraButtonDurationTextOptions(options: CustomAuraButtonDurationTextOptions?) -> result: CustomAuraButtonDurationTextOptions
```
Flags: secret args only when untainted

## Tables (enums and structures)

### AuraContainerTooltipAnchorOffsets (Structure)
| Field | Type | Notes |
|---|---|---|
| `left` | number | default 0 |
| `right` | number | default 0 |
| `top` | number | default 0 |
| `bottom` | number | default 0 |

### AuraContainerTooltipBackdropInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `bgFile` | TextureAssetDisk? | Optional background texture asset. |
| `edgeFile` | TextureAssetDisk? | Optional edge texture asset. |
| `edgeSize` | number? | Optional edge size. |
| `insets` | AuraContainerTooltipBackdropInsets? | Optional backdrop insets. |
| `tile` | bool? | If true, tiles the background texture. |
| `tileEdge` | bool? | If true, tiles the edge texture. |
| `tileSize` | number? | Optional tile size used when tiling the background texture. |

### AuraContainerTooltipBackdropInsets (Structure)
| Field | Type | Notes |
|---|---|---|
| `left` | number | default 0 |
| `right` | number | default 0 |
| `top` | number | default 0 |
| `bottom` | number | default 0 |

### AuraContainerTooltipBackdropOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `backdropInfo` | AuraContainerTooltipBackdropInfo | Backdrop information used to construct the tooltip backdrop. |
| `borderColor` | ColorMixin? | Optional color applied to the backdrop border. |
| `centerColor` | ColorMixin? | Optional color applied to the backdrop background. |
| `anchorOffsets` | AuraContainerTooltipAnchorOffsets? | Optional offsets applied to the backdrop's TOPLEFT and BOTTOMRIGHT anchor points. |

### AuraContainerTooltipNineSliceOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `layoutName` | cstring | Name of the NineSlice layout template to apply, such as 'TooltipDefaultLayout'. |
| `borderColor` | ColorMixin? | Optional color applied to the NineSlice border. |
| `centerColor` | ColorMixin? | Optional color applied to the NineSlice center region. |
| `anchorOffsets` | AuraContainerTooltipAnchorOffsets? | Optional offsets applied to the NineSlice's TOPLEFT and BOTTOMRIGHT anchor points. |

### AuraContainerTooltipTextureSliceOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `asset` | TextureAssetDisk | Texture asset (file path or atlas name) displayed by the slice. |
| `sliceMargins` | UITextureSliceMargins? | Optional texture slice margins. See Texture:SetTextureSliceMargins. |
| `sliceMode` | UITextureSliceMode? | Optional texture slice mode. See Texture:SetTextureSliceMode. |
| `color` | ColorMixin? | Optional vertex color applied to the texture. |
| `anchorOffsets` | AuraContainerTooltipAnchorOffsets? | Optional offsets applied to the slice's TOPLEFT and BOTTOMRIGHT anchor points. |
| `drawLayer` | DrawLayer? | Draw layer used when displaying the texture. |
| `drawLayerSublevel` | number | default 0; Draw layer sublevel used when displaying the texture. |

### CustomAuraButtonApplicationBarOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `maxApplications` | number | The maximum number of aura applications represented by the bar. |
| `minApplications` | number | default 0; The minimum number of aura applications represented by the bar. |
| `interpolation` | StatusBarInterpolation? | Optional interpolation method used when updating the bar value. |

### CustomAuraButtonApplicationCountOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `formatter` | NumericFormatter? | Optional formatter used to display aura application counts. |

### CustomAuraButtonCasterNameOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `showRealmName` | bool | default False; If true, append realm names to the displayed string. |
| `useClassColors` | bool | default False; If true, apply class coloring to the text. |

### CustomAuraButtonDispelTypeTextOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `showWhenHarmful` | bool | default True; Shows the dispel type text for harmful auras. |
| `showWhenHelpful` | bool | default False; Shows the dispel type text for helpful auras. |
| `showWithoutDispelType` | bool | default False; Shows the dispel type text for auras that do not have a dispel type. |
| `customDispelTextMap` | stringView[]? | Optional map of dispel type names to custom texts. An empty key can be used for auras without a dispel type. |

### CustomAuraButtonDispelTypeTextureAsset (Structure)
| Field | Type | Notes |
|---|---|---|
| `asset` | TextureAssetDisk | The texture file or atlas to use. |
| `useAtlasSize` | bool | default False; Resizes the texture to the atlas dimensions. Ignored when asset does not name an atlas. |
| `texCoords` | CustomAuraButtonDispelTypeTextureTexCoords? | Optional texture coordinates used when asset does not name an atlas. |

### CustomAuraButtonDispelTypeTextureOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `showAlways` | bool | default False; Shows the dispel type texture always, ignoring all other criteria. |
| `showWhenHarmful` | bool | default True; Shows the dispel type texture for harmful auras. |
| `showWhenHelpful` | bool | default False; Shows the dispel type texture for helpful auras. |
| `showWithoutDispelType` | bool | default False; Shows the dispel type texture for auras that do not have a dispel type. |
| `stealableFilter` | CustomAuraButtonDispelTypeStealableFilter? | Restricts display of the dispel type texture to either stealable or non-stealable auras. If omitted, the dispel type texture may be shown for both. |
| `style` | CustomAuraButtonDispelTypeTextureStyle | default BorderWithIcon; The texture style to use. |
| `customDispelAssetMap` | CustomAuraButtonDispelTypeTextureAsset[]? | Optional map of dispel type names to custom texture assets. The "None" key represents auras without a dispel type. Only applies when using the CustomAsset style. |
| `customDispelColorMap` | colorRGB[]? | Optional map of dispel type names to custom vertex colors. The "None" key represents auras without a dispel type. |
| `customDispelColorCurve` | LuaColorCurveObject? | Optional curve used to determine vertex colors from the aura's dispel type. |

### CustomAuraButtonDispelTypeTextureTexCoords (Structure)
| Field | Type | Notes |
|---|---|---|
| `left` | number | default 0 |
| `right` | number | default 1 |
| `top` | number | default 0 |
| `bottom` | number | default 1 |

### CustomAuraButtonDurationBarOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `interpolation` | StatusBarInterpolation? | The interpolation method used when updating the duration bar. |
| `direction` | StatusBarTimerDirection? | The direction in which the duration bar progresses. |

### CustomAuraButtonDurationTextOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `binding` | DurationTextBinding? | Optional duration text binding to use. The binding is copied before being associated with the aura button. |
| `textFormatter` | NumericFormatter? | Optional formatter used to display remaining duration values. Ignored if textFormat is specified. |
| `textFormat` | DurationTextBindingFormatOptions? | Optional text format configuration applied to the duration text binding. Overrides textFormatter when specified. |
| `textColor` | DurationTextBindingColorOptions? | Optional text color configuration applied to the duration text binding. |

