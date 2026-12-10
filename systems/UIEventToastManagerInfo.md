# UIEventToastManagerInfo (`C_EventToastManager`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EventToastManager.GetLevelUpDisplayToastsFromLevel(level)` | toastInfo | ✅ | ✅ |  |
| `C_EventToastManager.GetNextToastToDisplay()` | toastInfo | ✅ | ✅ |  |
| `C_EventToastManager.RemoveCurrentToast()` |  | ✅ | ✅ |  |

### Signatures

#### C_EventToastManager.GetLevelUpDisplayToastsFromLevel
```lua
C_EventToastManager.GetLevelUpDisplayToastsFromLevel(level: number) -> toastInfo: EventToastInfo[]
```
Flags: secret args only when untainted

#### C_EventToastManager.GetNextToastToDisplay
```lua
C_EventToastManager.GetNextToastToDisplay() -> toastInfo: EventToastInfo
```

#### C_EventToastManager.RemoveCurrentToast
```lua
C_EventToastManager.RemoveCurrentToast()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `DISPLAY_EVENT_TOASTS` |  | ✅ | ✅ |  |
| `DISPLAY_EVENT_TOAST_LINK` | link | ✅ | ✅ |  |

## Tables (enums and structures)

### EventToastInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `eventToastID` | number |  |
| `title` | string |  |
| `subtitle` | string |  |
| `instructionText` | string |  |
| `iconFileID` | fileID |  |
| `subIcon` | textureAtlas? |  |
| `link` | string |  |
| `qualityString` | string? |  |
| `quality` | number? |  |
| `eventType` | EventToastEventType |  |
| `displayType` | EventToastDisplayType |  |
| `uiTextureKit` | textureKit |  |
| `sortOrder` | number |  |
| `time` | number? |  |
| `uiWidgetSetID` | number? |  |
| `extraUiWidgetSetID` | number? |  |
| `titleTooltip` | string? |  |
| `subtitleTooltip` | string? |  |
| `titleTooltipUiWidgetSetID` | number? |  |
| `subtitleTooltipUiWidgetSetID` | number? |  |
| `showSoundKitID` | number? |  |
| `hideSoundKitID` | number? |  |
| `colorTint` | ColorMixin? |  |
| `flags` | number |  |

