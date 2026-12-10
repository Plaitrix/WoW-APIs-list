# GenericWidgetDisplay (`C_GenericWidgetDisplay`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_GenericWidgetDisplay.Acknowledge()` |  | ✅ | ✅ |  |
| `C_GenericWidgetDisplay.Close()` |  | ✅ | ✅ |  |

### Signatures

#### C_GenericWidgetDisplay.Acknowledge
```lua
C_GenericWidgetDisplay.Acknowledge()
```

#### C_GenericWidgetDisplay.Close
```lua
C_GenericWidgetDisplay.Close()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `GENERIC_WIDGET_DISPLAY_SHOW` | info | ✅ | ✅ |  |

## Tables (enums and structures)

### GenericWidgetDisplayFrameInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `uiWidgetSetID` | number? |  |
| `uiTextureKit` | textureKit? |  |
| `title` | string? |  |
| `frameWidth` | number |  |
| `frameHeight` | number |  |
| `extraButtonText` | string? |  |
| `closeButtonText` | string? |  |

