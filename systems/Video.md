# Video (`C_VideoOptions`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_VideoOptions.AreHighResTexturesAvailable()` | areAvailable | ✅ | ✅ |  |
| `C_VideoOptions.GetCurrentGameWindowSize()` | size | ✅ | ✅ |  |
| `C_VideoOptions.GetDefaultGameWindowSize(monitor)` | size | ✅ | ✅ |  |
| `C_VideoOptions.GetGameWindowSizes(monitor, fullscreen)` | sizes | ✅ | ✅ |  |
| `C_VideoOptions.GetGxAdapterInfo()` | adapters | ✅ | ✅ |  |
| `C_VideoOptions.IsLinearEnabledOnStart()` | isEnabled | ✅ | ✅ |  |
| `C_VideoOptions.IsOutlineModeSupported()` | isSupported | ✅ | ✅ |  |
| `C_VideoOptions.IsPBRWaterSupported()` | isSupported | ✅ | ✅ |  |
| `C_VideoOptions.IsSecondaryLightingSupported()` | isSupported | ✅ | ✅ |  |
| `C_VideoOptions.IsSpellVisualDensitySystemSupported()` | isSupported | ✅ | ✅ |  |
| `C_VideoOptions.SetGameWindowSize(x, y)` |  | ✅ | ✅ |  |

### Signatures

#### C_VideoOptions.AreHighResTexturesAvailable
```lua
C_VideoOptions.AreHighResTexturesAvailable() -> areAvailable: bool
```

#### C_VideoOptions.GetCurrentGameWindowSize
```lua
C_VideoOptions.GetCurrentGameWindowSize() -> size: Vector2DMixin
```

#### C_VideoOptions.GetDefaultGameWindowSize
```lua
C_VideoOptions.GetDefaultGameWindowSize(monitor: number) -> size: Vector2DMixin
```
Flags: secret args only when untainted

#### C_VideoOptions.GetGameWindowSizes
```lua
C_VideoOptions.GetGameWindowSizes(monitor: number, fullscreen: bool) -> sizes: vector2[]
```
Flags: secret args only when untainted

#### C_VideoOptions.GetGxAdapterInfo
```lua
C_VideoOptions.GetGxAdapterInfo() -> adapters: GxAdapterInfoDetails[]
```

#### C_VideoOptions.IsLinearEnabledOnStart
```lua
C_VideoOptions.IsLinearEnabledOnStart() -> isEnabled: bool
```

#### C_VideoOptions.IsOutlineModeSupported
```lua
C_VideoOptions.IsOutlineModeSupported() -> isSupported: bool
```

#### C_VideoOptions.IsPBRWaterSupported
```lua
C_VideoOptions.IsPBRWaterSupported() -> isSupported: bool
```

#### C_VideoOptions.IsSecondaryLightingSupported
```lua
C_VideoOptions.IsSecondaryLightingSupported() -> isSupported: bool
```

#### C_VideoOptions.IsSpellVisualDensitySystemSupported
```lua
C_VideoOptions.IsSpellVisualDensitySystemSupported() -> isSupported: bool
```

#### C_VideoOptions.SetGameWindowSize
```lua
C_VideoOptions.SetGameWindowSize(x: number, y: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ADAPTER_LIST_CHANGED` |  | ✅ | ✅ |  |
| `DISPLAY_SIZE_CHANGED` |  | ✅ | ✅ |  |
| `GLUE_SCREENSHOT_FAILED` |  | ✅ | ✅ |  |
| `GLUE_SCREENSHOT_STARTED` |  | ✅ | ✅ |  |
| `GLUE_SCREENSHOT_SUCCEEDED` |  | ✅ | ✅ |  |
| `GX_RESTARTED` |  | ✅ | ✅ |  |
| `SCREENSHOT_FAILED` |  | ✅ | ✅ |  |
| `SCREENSHOT_STARTED` |  | ✅ | ✅ |  |
| `SCREENSHOT_SUCCEEDED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### GraphicsValidationResult (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Supported` | GraphicsValidationResult | = 0 |
| `Illegal` | GraphicsValidationResult | = 1 |
| `Unsupported` | GraphicsValidationResult | = 2 |
| `Graphics` | GraphicsValidationResult | = 3 |
| `DualCore` | GraphicsValidationResult | = 4 |
| `QuadCore` | GraphicsValidationResult | = 5 |
| `CpuMem_2` | GraphicsValidationResult | = 6 |
| `CpuMem_4` | GraphicsValidationResult | = 7 |
| `CpuMem_8` | GraphicsValidationResult | = 8 |
| `Needs_5_0` | GraphicsValidationResult | = 9 |
| `Needs_6_0` | GraphicsValidationResult | = 10 |
| `NeedsRt` | GraphicsValidationResult | = 11 |
| `NeedsDx12` | GraphicsValidationResult | = 12 |
| `NeedsDx12Vrs2` | GraphicsValidationResult | = 13 |
| `NeedsAppleGpu` | GraphicsValidationResult | = 14 |
| `NeedsAmdGpu` | GraphicsValidationResult | = 15 |
| `NeedsIntelGpu` | GraphicsValidationResult | = 16 |
| `NeedsNvidiaGpu` | GraphicsValidationResult | = 17 |
| `NeedsQualcommGpu` | GraphicsValidationResult | = 18 |
| `NeedsMacOs_10_13` | GraphicsValidationResult | = 19 |
| `NeedsMacOs_10_14` | GraphicsValidationResult | = 20 |
| `NeedsMacOs_10_15` | GraphicsValidationResult | = 21 |
| `NeedsMacOs_11_0` | GraphicsValidationResult | = 22 |
| `NeedsMacOs_12_0` | GraphicsValidationResult | = 23 |
| `NeedsMacOs_13_0` | GraphicsValidationResult | = 24 |
| `NeedsWindows_10` | GraphicsValidationResult | = 25 |
| `NeedsWindows_11` | GraphicsValidationResult | = 26 |
| `MacOsUnsupported` | GraphicsValidationResult | = 27 |
| `WindowsUnsupported` | GraphicsValidationResult | = 28 |
| `LegacyUnsupported` | GraphicsValidationResult | = 29 |
| `Dx11Unsupported` | GraphicsValidationResult | = 30 |
| `Dx12Win7Unsupported` | GraphicsValidationResult | = 31 |
| `RemoteDesktopUnsupported` | GraphicsValidationResult | = 32 |
| `WineUnsupported` | GraphicsValidationResult | = 33 |
| `NvapiWineUnsupported` | GraphicsValidationResult | = 34 |
| `AppleGpuUnsupported` | GraphicsValidationResult | = 35 |
| `AmdGpuUnsupported` | GraphicsValidationResult | = 36 |
| `IntelGpuUnsupported` | GraphicsValidationResult | = 37 |
| `NvidiaGpuUnsupported` | GraphicsValidationResult | = 38 |
| `QualcommGpuUnsupported` | GraphicsValidationResult | = 39 |
| `GpuDriver` | GraphicsValidationResult | = 40 |
| `CompatMode` | GraphicsValidationResult | = 41 |
| `Unknown` | GraphicsValidationResult | = 42 |

### GxAdapterInfoDetails (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `isLowPower` | bool |  |
| `isExternal` | bool |  |

