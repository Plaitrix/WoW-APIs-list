# UIWidgetManager (`C_UIWidgetManager`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_UIWidgetManager.GetAllWidgetsBySetID(setID)` | widgets | ✅ | ✅ |  |
| `C_UIWidgetManager.GetBelowMinimapWidgetSetID()` | setID | ✅ | ✅ |  |
| `C_UIWidgetManager.GetBulletTextListWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetButtonHeaderWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetCaptureBarWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetCaptureZoneVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetDiscreteProgressStepsVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetDoubleIconAndTextWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetDoubleStateIconRowVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetDoubleStatusBarWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetFillUpFramesWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetHorizontalCurrenciesWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetIconAndTextWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetIconTextAndBackgroundWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetIconTextAndCurrenciesWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetItemDisplayVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetMapPinAnimationWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetObjectiveTrackerWidgetSetID()` | setID | ✅ | ✅ |  |
| `C_UIWidgetManager.GetPowerBarWidgetSetID()` | setID | ✅ | ✅ |  |
| `C_UIWidgetManager.GetPreyHuntProgressWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetScenarioHeaderDelvesWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetScenarioHeaderTimerWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetSpacerVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetSpellDisplayVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetStackedResourceTrackerWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetStatusBarWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetTextColumnRowVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetTextWithStateWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetTextWithSubtextWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetTextureAndTextRowVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetTextureAndTextVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetTextureWithAnimationVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetTopCenterWidgetSetID()` | setID | ✅ | ✅ |  |
| `C_UIWidgetManager.GetTugOfWarWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetUnitPowerBarWidgetVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetWidgetSetInfo(widgetSetID)` | widgetSetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.GetZoneControlVisualizationInfo(widgetID)` | widgetInfo | ✅ | ✅ |  |
| `C_UIWidgetManager.RegisterUnitForWidgetUpdates(unitToken, isGuid)` |  | ✅ | ✅ |  |
| `C_UIWidgetManager.SetProcessingUnit([unit])` |  | ✅ | ✅ |  |
| `C_UIWidgetManager.SetProcessingUnitGuid([unit])` |  | ✅ | ✅ |  |
| `C_UIWidgetManager.UnregisterUnitForWidgetUpdates(unitToken, isGuid)` |  | ✅ | ✅ |  |

### Signatures

#### C_UIWidgetManager.GetAllWidgetsBySetID
```lua
C_UIWidgetManager.GetAllWidgetsBySetID(setID: number) -> widgets: UIWidgetInfo[]
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetBelowMinimapWidgetSetID
```lua
C_UIWidgetManager.GetBelowMinimapWidgetSetID() -> setID: number
```

#### C_UIWidgetManager.GetBulletTextListWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetBulletTextListWidgetVisualizationInfo(widgetID: number) -> widgetInfo: BulletTextListWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetButtonHeaderWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetButtonHeaderWidgetVisualizationInfo(widgetID: number) -> widgetInfo: ButtonHeaderWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetCaptureBarWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetCaptureBarWidgetVisualizationInfo(widgetID: number) -> widgetInfo: CaptureBarWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetCaptureZoneVisualizationInfo
```lua
C_UIWidgetManager.GetCaptureZoneVisualizationInfo(widgetID: number) -> widgetInfo: CaptureZoneVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetDiscreteProgressStepsVisualizationInfo
```lua
C_UIWidgetManager.GetDiscreteProgressStepsVisualizationInfo(widgetID: number) -> widgetInfo: DiscreteProgressStepsVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetDoubleIconAndTextWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetDoubleIconAndTextWidgetVisualizationInfo(widgetID: number) -> widgetInfo: DoubleIconAndTextWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetDoubleStateIconRowVisualizationInfo
```lua
C_UIWidgetManager.GetDoubleStateIconRowVisualizationInfo(widgetID: number) -> widgetInfo: DoubleStateIconRowVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetDoubleStatusBarWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetDoubleStatusBarWidgetVisualizationInfo(widgetID: number) -> widgetInfo: DoubleStatusBarWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetFillUpFramesWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetFillUpFramesWidgetVisualizationInfo(widgetID: number) -> widgetInfo: FillUpFramesWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetHorizontalCurrenciesWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetHorizontalCurrenciesWidgetVisualizationInfo(widgetID: number) -> widgetInfo: HorizontalCurrenciesWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetIconAndTextWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetIconAndTextWidgetVisualizationInfo(widgetID: number) -> widgetInfo: IconAndTextWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetIconTextAndBackgroundWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetIconTextAndBackgroundWidgetVisualizationInfo(widgetID: number) -> widgetInfo: IconTextAndBackgroundWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetIconTextAndCurrenciesWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetIconTextAndCurrenciesWidgetVisualizationInfo(widgetID: number) -> widgetInfo: IconTextAndCurrenciesWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetItemDisplayVisualizationInfo
```lua
C_UIWidgetManager.GetItemDisplayVisualizationInfo(widgetID: number) -> widgetInfo: ItemDisplayVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetMapPinAnimationWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetMapPinAnimationWidgetVisualizationInfo(widgetID: number) -> widgetInfo: MapPinAnimationWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetObjectiveTrackerWidgetSetID
```lua
C_UIWidgetManager.GetObjectiveTrackerWidgetSetID() -> setID: number
```

#### C_UIWidgetManager.GetPowerBarWidgetSetID
```lua
C_UIWidgetManager.GetPowerBarWidgetSetID() -> setID: number
```

#### C_UIWidgetManager.GetPreyHuntProgressWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetPreyHuntProgressWidgetVisualizationInfo(widgetID: number) -> widgetInfo: PreyHuntProgressWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo(widgetID: number) -> widgetInfo: ScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetScenarioHeaderDelvesWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetScenarioHeaderDelvesWidgetVisualizationInfo(widgetID: number) -> widgetInfo: ScenarioHeaderDelvesWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetScenarioHeaderTimerWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetScenarioHeaderTimerWidgetVisualizationInfo(widgetID: number) -> widgetInfo: ScenarioHeaderTimerWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetSpacerVisualizationInfo
```lua
C_UIWidgetManager.GetSpacerVisualizationInfo(widgetID: number) -> widgetInfo: SpacerVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetSpellDisplayVisualizationInfo
```lua
C_UIWidgetManager.GetSpellDisplayVisualizationInfo(widgetID: number) -> widgetInfo: SpellDisplayVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetStackedResourceTrackerWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetStackedResourceTrackerWidgetVisualizationInfo(widgetID: number) -> widgetInfo: StackedResourceTrackerWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetStatusBarWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetStatusBarWidgetVisualizationInfo(widgetID: number) -> widgetInfo: StatusBarWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetTextColumnRowVisualizationInfo
```lua
C_UIWidgetManager.GetTextColumnRowVisualizationInfo(widgetID: number) -> widgetInfo: TextColumnRowVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetTextWithStateWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetTextWithStateWidgetVisualizationInfo(widgetID: number) -> widgetInfo: TextWithStateWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetTextWithSubtextWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetTextWithSubtextWidgetVisualizationInfo(widgetID: number) -> widgetInfo: TextWithSubtextWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetTextureAndTextRowVisualizationInfo
```lua
C_UIWidgetManager.GetTextureAndTextRowVisualizationInfo(widgetID: number) -> widgetInfo: TextureAndTextRowVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetTextureAndTextVisualizationInfo
```lua
C_UIWidgetManager.GetTextureAndTextVisualizationInfo(widgetID: number) -> widgetInfo: TextureAndTextVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetTextureWithAnimationVisualizationInfo
```lua
C_UIWidgetManager.GetTextureWithAnimationVisualizationInfo(widgetID: number) -> widgetInfo: TextureWithAnimationVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetTopCenterWidgetSetID
```lua
C_UIWidgetManager.GetTopCenterWidgetSetID() -> setID: number
```

#### C_UIWidgetManager.GetTugOfWarWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetTugOfWarWidgetVisualizationInfo(widgetID: number) -> widgetInfo: TugOfWarWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetUnitPowerBarWidgetVisualizationInfo
```lua
C_UIWidgetManager.GetUnitPowerBarWidgetVisualizationInfo(widgetID: number) -> widgetInfo: UnitPowerBarWidgetVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetWidgetSetInfo
```lua
C_UIWidgetManager.GetWidgetSetInfo(widgetSetID: number) -> widgetSetInfo: UIWidgetSetInfo
```
Flags: secret args only when untainted

#### C_UIWidgetManager.GetZoneControlVisualizationInfo
```lua
C_UIWidgetManager.GetZoneControlVisualizationInfo(widgetID: number) -> widgetInfo: ZoneControlVisualizationInfo?
```
Flags: secret args only when untainted

#### C_UIWidgetManager.RegisterUnitForWidgetUpdates
```lua
C_UIWidgetManager.RegisterUnitForWidgetUpdates(unitToken: string, isGuid: bool)
```
Flags: secret args only when untainted

#### C_UIWidgetManager.SetProcessingUnit
```lua
C_UIWidgetManager.SetProcessingUnit(unit: UnitToken?)
```
Flags: secret args only when untainted

#### C_UIWidgetManager.SetProcessingUnitGuid
```lua
C_UIWidgetManager.SetProcessingUnitGuid(unit: WOWGUID?)
```
Flags: secret args only when untainted

#### C_UIWidgetManager.UnregisterUnitForWidgetUpdates
```lua
C_UIWidgetManager.UnregisterUnitForWidgetUpdates(unitToken: string, isGuid: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `UPDATE_ALL_UI_WIDGETS` |  | ✅ | ✅ |  |
| `UPDATE_UI_WIDGET` | widgetInfo | ✅ | ✅ |  |

## Tables (enums and structures)

### BulletTextListWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `enabledState` | WidgetEnabledState |  |
| `lines` | string[] |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### ButtonHeaderWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `headerText` | string |  |
| `tooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `buttons` | UIWidgetSpellButtonInfo[] |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### CaptureBarWidgetFillDirectionType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `RightToLeft` | CaptureBarWidgetFillDirectionType | = 0 |
| `LeftToRight` | CaptureBarWidgetFillDirectionType | = 1 |

### CaptureBarWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `barValue` | number |  |
| `barMinValue` | number |  |
| `barMaxValue` | number |  |
| `neutralZoneSize` | number |  |
| `neutralZoneCenter` | number |  |
| `tooltip` | string |  |
| `glowAnimType` | WidgetGlowAnimType |  |
| `fillDirectionType` | CaptureBarWidgetFillDirectionType |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### CaptureZoneVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `mode` | ZoneControlMode |  |
| `leadingEdgeType` | ZoneControlLeadingEdgeType |  |
| `dangerFlashType` | ZoneControlDangerFlashType |  |
| `zoneInfo` | ZoneEntry |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### DiscreteProgressStepsVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `tooltip` | string |  |
| `progressMin` | number |  |
| `progressMax` | number |  |
| `progressVal` | number |  |
| `numSteps` | number |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### DoubleIconAndTextWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `label` | string |  |
| `leftText` | string |  |
| `leftTooltip` | string |  |
| `rightText` | string |  |
| `rightTooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### DoubleStateIconRowVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `leftIcons` | UIWidgetStateIconInfo[] |  |
| `rightIcons` | UIWidgetStateIconInfo[] |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### DoubleStatusBarWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `leftBarMin` | number |  |
| `leftBarMax` | number |  |
| `leftBarValue` | number |  |
| `leftBarTooltip` | string |  |
| `rightBarMin` | number |  |
| `rightBarMax` | number |  |
| `rightBarValue` | number |  |
| `rightBarTooltip` | string |  |
| `barValueTextType` | StatusBarValueTextType |  |
| `text` | string |  |
| `leftBarTooltipLoc` | UIWidgetTooltipLocation |  |
| `rightBarTooltipLoc` | UIWidgetTooltipLocation |  |
| `fillMotionType` | UIWidgetMotionType |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### FillUpFramesWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `fillMin` | number |  |
| `fillMax` | number |  |
| `fillValue` | number |  |
| `numTotalFrames` | number |  |
| `numFullFrames` | number |  |
| `pulseFillingFrame` | bool |  |
| `tooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### HorizontalCurrenciesWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `currencies` | UIWidgetCurrencyInfo[] |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### IconAndTextShiftTextType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | IconAndTextShiftTextType | = 0 |
| `ShiftText` | IconAndTextShiftTextType | = 1 |

### IconAndTextWidgetState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Hidden` | IconAndTextWidgetState | = 0 |
| `Shown` | IconAndTextWidgetState | = 1 |
| `ShownWithDynamicIconFlashing` | IconAndTextWidgetState | = 2 |
| `ShownWithDynamicIconNotFlashing` | IconAndTextWidgetState | = 3 |

### IconAndTextWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `state` | IconAndTextWidgetState |  |
| `text` | string |  |
| `tooltip` | string |  |
| `dynamicTooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `shiftTextType` | IconAndTextShiftTextType |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### IconState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Hidden` | IconState | = 0 |
| `ShowState1` | IconState | = 1 |
| `ShowState2` | IconState | = 2 |

### IconTextAndBackgroundWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `text` | string |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### IconTextAndCurrenciesWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `enabledState` | WidgetEnabledState |  |
| `descriptionShownState` | WidgetShownState |  |
| `descriptionEnabledState` | WidgetEnabledState |  |
| `text` | string |  |
| `description` | string |  |
| `currencies` | UIWidgetCurrencyInfo[] |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### ItemDisplayTextDisplayStyle (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `WorldQuestReward` | ItemDisplayTextDisplayStyle | = 0 |
| `ItemNameAndInfoText` | ItemDisplayTextDisplayStyle | = 1 |
| `ItemNameOnlyCentered` | ItemDisplayTextDisplayStyle | = 2 |
| `PlayerChoiceReward` | ItemDisplayTextDisplayStyle | = 3 |

### ItemDisplayTooltipEnabledType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Enabled` | ItemDisplayTooltipEnabledType | = 0 |
| `Disabled` | ItemDisplayTooltipEnabledType | = 1 |

### ItemDisplayVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `itemInfo` | UIWidgetItemInfo |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### MapPinAnimationType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | MapPinAnimationType | = 0 |
| `Pulse` | MapPinAnimationType | = 1 |

### MapPinAnimationWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `animType` | MapPinAnimationType |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### PreyHuntProgressState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Cold` | PreyHuntProgressState | = 0 |
| `Warm` | PreyHuntProgressState | = 1 |
| `Hot` | PreyHuntProgressState | = 2 |
| `Final` | PreyHuntProgressState | = 3 |

### PreyHuntProgressWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `progressState` | PreyHuntProgressState |  |
| `tooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### ScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `currencies` | UIWidgetCurrencyInfo[] |  |
| `headerText` | string |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### ScenarioHeaderDelvesWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `headerText` | string |  |
| `tooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `tierText` | string |  |
| `tierTooltipSpellID` | number? |  |
| `currencies` | UIWidgetCurrencyInfo[] |  |
| `spells` | UIWidgetSpellInfo[] |  |
| `rewardInfo` | UIWidgetRewardInfo |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### ScenarioHeaderTimerWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `timerMin` | number |  |
| `timerMax` | number |  |
| `timerValue` | number |  |
| `headerText` | string |  |
| `timerTooltip` | string |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### SpacerVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `widgetWidth` | number |  |
| `widgetHeight` | number |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### SpellDisplayIconDisplayType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Buff` | SpellDisplayIconDisplayType | = 0 |
| `Debuff` | SpellDisplayIconDisplayType | = 1 |
| `Circular` | SpellDisplayIconDisplayType | = 2 |
| `NoBorder` | SpellDisplayIconDisplayType | = 3 |

### SpellDisplayTextShownStateType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Shown` | SpellDisplayTextShownStateType | = 0 |
| `Hidden` | SpellDisplayTextShownStateType | = 1 |

### SpellDisplayTint (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | SpellDisplayTint | = 0 |
| `Red` | SpellDisplayTint | = 1 |

### SpellDisplayVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellInfo` | UIWidgetSpellInfo |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### StackedResourceTrackerWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `resources` | UIWidgetCurrencyInfo[] |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### StatusBarColorTintValue (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | StatusBarColorTintValue | = 0 |
| `Black` | StatusBarColorTintValue | = 1 |
| `White` | StatusBarColorTintValue | = 2 |
| `Red` | StatusBarColorTintValue | = 3 |
| `Yellow` | StatusBarColorTintValue | = 4 |
| `Orange` | StatusBarColorTintValue | = 5 |
| `Purple` | StatusBarColorTintValue | = 6 |
| `Green` | StatusBarColorTintValue | = 7 |
| `Blue` | StatusBarColorTintValue | = 8 |

### StatusBarOverrideBarTextShownType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Never` | StatusBarOverrideBarTextShownType | = 0 |
| `Always` | StatusBarOverrideBarTextShownType | = 1 |
| `OnlyOnMouseover` | StatusBarOverrideBarTextShownType | = 2 |
| `OnlyNotOnMouseover` | StatusBarOverrideBarTextShownType | = 3 |

### StatusBarValueTextType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Hidden` | StatusBarValueTextType | = 0 |
| `Percentage` | StatusBarValueTextType | = 1 |
| `Value` | StatusBarValueTextType | = 2 |
| `Time` | StatusBarValueTextType | = 3 |
| `TimeShowOneLevelOnly` | StatusBarValueTextType | = 4 |
| `ValueOverMax` | StatusBarValueTextType | = 5 |
| `ValueOverMaxNormalized` | StatusBarValueTextType | = 6 |

### StatusBarWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `barMin` | number |  |
| `barMax` | number |  |
| `barValue` | number |  |
| `text` | string |  |
| `tooltip` | string |  |
| `barValueTextType` | StatusBarValueTextType |  |
| `overrideBarText` | string |  |
| `overrideBarTextShownType` | StatusBarOverrideBarTextShownType |  |
| `colorTint` | StatusBarColorTintValue |  |
| `partitionValues` | number[] |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `fillMotionType` | UIWidgetMotionType |  |
| `barTextEnabledState` | WidgetEnabledState |  |
| `barTextFontType` | UIWidgetFontType |  |
| `barTextSizeType` | UIWidgetTextSizeType |  |
| `textEnabledState` | WidgetEnabledState |  |
| `textFontType` | UIWidgetFontType |  |
| `textSizeType` | UIWidgetTextSizeType |  |
| `glowAnimType` | WidgetGlowAnimType |  |
| `showGlowState` | WidgetShowGlowState |  |
| `fillMinOpacity` | WidgetOpacityType |  |
| `fillMaxOpacity` | WidgetOpacityType |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### TextColumnRowEntryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `text` | string |  |
| `enabledState` | WidgetEnabledState |  |
| `hAlign` | WidgetTextHorizontalAlignmentType |  |
| `columnWidth` | number |  |

### TextColumnRowVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `entries` | TextColumnRowEntryInfo[] |  |
| `textSizeType` | UIWidgetTextSizeType |  |
| `fontType` | UIWidgetFontType |  |
| `tooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `bottomPadding` | number |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### TextWithStateWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `enabledState` | WidgetEnabledState |  |
| `text` | string |  |
| `tooltip` | string |  |
| `textSizeType` | UIWidgetTextSizeType |  |
| `fontType` | UIWidgetFontType |  |
| `bottomPadding` | number |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `hAlign` | WidgetTextHorizontalAlignmentType |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### TextWithSubtextWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `enabledState` | WidgetEnabledState |  |
| `text` | string |  |
| `widgetWidth` | number |  |
| `tooltip` | string |  |
| `textSizeType` | UIWidgetTextSizeType |  |
| `fontType` | UIWidgetFontType |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `hAlign` | WidgetTextHorizontalAlignmentType |  |
| `subText` | string |  |
| `subTextSizeType` | UIWidgetTextSizeType |  |
| `subTextFontType` | UIWidgetFontType |  |
| `subTextHAlign` | WidgetTextHorizontalAlignmentType |  |
| `subTextEnabledState` | WidgetEnabledState |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |
| `spacing` | number |  |

### TextureAndTextEntryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `text` | string |  |
| `tooltip` | string |  |

### TextureAndTextRowVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `entries` | TextureAndTextEntryInfo[] |  |
| `textSizeType` | UIWidgetTextureAndTextSizeType |  |
| `groupAlignment` | UIWidgetHorizontalDirection |  |
| `fixedWidth` | number? |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### TextureAndTextVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `text` | string |  |
| `tooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `textSizeType` | UIWidgetTextureAndTextSizeType |  |
| `textFormatType` | UIWidgetTextFormatType |  |
| `updateAnimType` | UIWidgetUpdateAnimType |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### TextureWithAnimationVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `tooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### TugOfWarMarkerArrowShownState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Never` | TugOfWarMarkerArrowShownState | = 0 |
| `Always` | TugOfWarMarkerArrowShownState | = 1 |
| `FlashOnMove` | TugOfWarMarkerArrowShownState | = 2 |

### TugOfWarStyleValue (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `DefaultYellow` | TugOfWarStyleValue | = 0 |
| `ArchaeologyBrown` | TugOfWarStyleValue | = 1 |

### TugOfWarWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `minValue` | number |  |
| `maxValue` | number |  |
| `currentValue` | number |  |
| `neutralZoneCenter` | number |  |
| `neutralZoneSize` | number |  |
| `leftIconInfo` | UIWidgetIconInfo |  |
| `rightIconInfo` | UIWidgetIconInfo |  |
| `glowAnimType` | WidgetGlowAnimType |  |
| `tooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `neutralFillStyle` | TugOfWarStyleValue |  |
| `markerArrowShownState` | TugOfWarMarkerArrowShownState |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### UIWidgetBlendModeType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Opaque` | UIWidgetBlendModeType | = 0 |
| `Additive` | UIWidgetBlendModeType | = 1 |

### UIWidgetButtonEnabledState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Disabled` | UIWidgetButtonEnabledState | = 0 |
| `Enabled` | UIWidgetButtonEnabledState | = 1 |

### UIWidgetButtonIconType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Exit` | UIWidgetButtonIconType | = 0 |
| `Speak` | UIWidgetButtonIconType | = 1 |
| `Undo` | UIWidgetButtonIconType | = 2 |
| `Checkmark` | UIWidgetButtonIconType | = 3 |
| `RedX` | UIWidgetButtonIconType | = 4 |

### UIWidgetCurrencyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `iconFileID` | fileID |  |
| `leadingText` | string |  |
| `text` | string |  |
| `tooltip` | string |  |
| `isCurrencyMaxed` | bool |  |
| `textFontType` | UIWidgetFontType |  |
| `textSizeType` | UIWidgetTextSizeType |  |
| `textEnabledState` | WidgetEnabledState |  |
| `iconSizeType` | WidgetIconSizeType |  |
| `updateAnimType` | UIWidgetUpdateAnimType |  |

### UIWidgetFontType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Normal` | UIWidgetFontType | = 0 |
| `Shadow` | UIWidgetFontType | = 1 |
| `Outline` | UIWidgetFontType | = 2 |

### UIWidgetIconInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `sourceType` | WidgetIconSourceType |  |
| `sourceID` | number |  |
| `sizeType` | WidgetIconSizeType |  |
| `tooltip` | string |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |

### UIWidgetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `widgetID` | number |  |
| `widgetSetID` | number |  |
| `widgetType` | UIWidgetVisualizationType |  |
| `unitToken` | string? |  |

### UIWidgetItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number |  |
| `stackCount` | number? |  |
| `overrideItemName` | string? |  |
| `infoText` | string? |  |
| `overrideTooltip` | string? |  |
| `textDisplayStyle` | ItemDisplayTextDisplayStyle |  |
| `tooltipEnabled` | bool |  |
| `iconSizeType` | WidgetIconSizeType |  |
| `infoTextEnabledState` | WidgetEnabledState |  |
| `showAsEarned` | bool |  |
| `itemNameTextFontType` | UIWidgetFontType |  |
| `itemNameTextSizeType` | UIWidgetTextSizeType |  |
| `infoTextFontType` | UIWidgetFontType |  |
| `infoTextSizeType` | UIWidgetTextSizeType |  |
| `itemNameCustomColor` | WidgetEnabledState |  |
| `itemNameCustomColorOverrideState` | UIWidgetOverrideState |  |

### UIWidgetMotionType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Instant` | UIWidgetMotionType | = 0 |
| `Smooth` | UIWidgetMotionType | = 1 |

### UIWidgetOverrideState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Inactive` | UIWidgetOverrideState | = 0 |
| `Active` | UIWidgetOverrideState | = 1 |

### UIWidgetRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | UIWidgetRewardShownState |  |
| `earnedTooltip` | string |  |
| `unearnedTooltip` | string |  |

### UIWidgetRewardShownState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Hidden` | UIWidgetRewardShownState | = 0 |
| `ShownEarned` | UIWidgetRewardShownState | = 1 |
| `ShownUnearned` | UIWidgetRewardShownState | = 2 |

### UIWidgetSetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `layoutDirection` | UIWidgetSetLayoutDirection |  |
| `verticalPadding` | number |  |

### UIWidgetSpellButtonCooldownType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `HideCooldown` | UIWidgetSpellButtonCooldownType | = 0 |
| `ShowCooldown` | UIWidgetSpellButtonCooldownType | = 1 |
| `ShowCooldownAndDisableOnCooldown` | UIWidgetSpellButtonCooldownType | = 2 |

### UIWidgetSpellButtonInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `tooltip` | string |  |
| `icon` | UIWidgetButtonIconType |  |
| `enabledState` | UIWidgetButtonEnabledState |  |
| `cooldownType` | UIWidgetSpellButtonCooldownType |  |

### UIWidgetSpellInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `shownState` | WidgetShownState |  |
| `enabledState` | WidgetEnabledState |  |
| `tooltip` | string |  |
| `text` | string |  |
| `stackDisplay` | number |  |
| `iconSizeType` | WidgetIconSizeType |  |
| `iconDisplayType` | SpellDisplayIconDisplayType |  |
| `textShownState` | SpellDisplayTextShownStateType |  |
| `borderColor` | SpellDisplayBorderColor |  |
| `textFontType` | UIWidgetFontType |  |
| `textSizeType` | UIWidgetTextSizeType |  |
| `hAlignType` | WidgetTextHorizontalAlignmentType |  |
| `tint` | SpellDisplayTint |  |
| `showGlowState` | WidgetShowGlowState |  |
| `showAsEarned` | bool |  |

### UIWidgetStateIconInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `iconState` | IconState |  |
| `state1Tooltip` | string |  |
| `state2Tooltip` | string |  |

### UIWidgetTextFormatType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | UIWidgetTextFormatType | = 0 |
| `TimeOneLevel` | UIWidgetTextFormatType | = 1 |
| `TimeTwoLevel` | UIWidgetTextFormatType | = 2 |
| `LeadingZeroesWithSixDigits` | UIWidgetTextFormatType | = 3 |

### UIWidgetTextSizeType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Small12Pt` | UIWidgetTextSizeType | = 0 |
| `Medium16Pt` | UIWidgetTextSizeType | = 1 |
| `Large24Pt` | UIWidgetTextSizeType | = 2 |
| `Huge27Pt` | UIWidgetTextSizeType | = 3 |
| `Standard14Pt` | UIWidgetTextSizeType | = 4 |
| `Small10Pt` | UIWidgetTextSizeType | = 5 |
| `Small11Pt` | UIWidgetTextSizeType | = 6 |
| `Medium18Pt` | UIWidgetTextSizeType | = 7 |
| `Large20Pt` | UIWidgetTextSizeType | = 8 |

### UIWidgetTextTooltipPair (Structure)
| Field | Type | Notes |
|---|---|---|
| `text` | string |  |
| `tooltip` | string |  |

### UIWidgetTextureAndTextSizeType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Small` | UIWidgetTextureAndTextSizeType | = 0 |
| `Medium` | UIWidgetTextureAndTextSizeType | = 1 |
| `Large` | UIWidgetTextureAndTextSizeType | = 2 |
| `Huge` | UIWidgetTextureAndTextSizeType | = 3 |
| `Standard` | UIWidgetTextureAndTextSizeType | = 4 |
| `Medium2` | UIWidgetTextureAndTextSizeType | = 5 |

### UIWidgetTooltipLocation (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Default` | UIWidgetTooltipLocation | = 0 |
| `BottomLeft` | UIWidgetTooltipLocation | = 1 |
| `Left` | UIWidgetTooltipLocation | = 2 |
| `TopLeft` | UIWidgetTooltipLocation | = 3 |
| `Top` | UIWidgetTooltipLocation | = 4 |
| `TopRight` | UIWidgetTooltipLocation | = 5 |
| `Right` | UIWidgetTooltipLocation | = 6 |
| `BottomRight` | UIWidgetTooltipLocation | = 7 |
| `Bottom` | UIWidgetTooltipLocation | = 8 |

### UIWidgetUpdateAnimType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | UIWidgetUpdateAnimType | = 0 |
| `Flash` | UIWidgetUpdateAnimType | = 1 |
| `FlashAndAnimateNumber` | UIWidgetUpdateAnimType | = 2 |

### UnitPowerBarWidgetVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `barMin` | number |  |
| `barMax` | number |  |
| `barValue` | number |  |
| `tooltip` | string |  |
| `barValueTextType` | StatusBarValueTextType |  |
| `overrideBarText` | string |  |
| `overrideBarTextShownType` | StatusBarOverrideBarTextShownType |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `fillMotionType` | UIWidgetMotionType |  |
| `flashBlendModeType` | UIWidgetBlendModeType |  |
| `sparkBlendModeType` | UIWidgetBlendModeType |  |
| `flashMomentType` | WidgetUnitPowerBarFlashMomentType |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### WidgetAnimationType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | WidgetAnimationType | = 0 |
| `Fade` | WidgetAnimationType | = 1 |

### WidgetCurrencyClass (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Currency` | WidgetCurrencyClass | = 0 |
| `Item` | WidgetCurrencyClass | = 1 |

### WidgetEnabledState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Disabled` | WidgetEnabledState | = 0 |
| `Yellow` | WidgetEnabledState | = 1 |
| `Red` | WidgetEnabledState | = 2 |
| `White` | WidgetEnabledState | = 3 |
| `Green` | WidgetEnabledState | = 4 |
| `Artifact` | WidgetEnabledState | = 5 |
| `Black` | WidgetEnabledState | = 6 |
| `BrightBlue` | WidgetEnabledState | = 7 |

### WidgetGlowAnimType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | WidgetGlowAnimType | = 0 |
| `Pulse` | WidgetGlowAnimType | = 1 |

### WidgetIconSizeType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Small` | WidgetIconSizeType | = 0 |
| `Medium` | WidgetIconSizeType | = 1 |
| `Large` | WidgetIconSizeType | = 2 |
| `Standard` | WidgetIconSizeType | = 3 |

### WidgetIconSourceType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Spell` | WidgetIconSourceType | = 0 |
| `Item` | WidgetIconSourceType | = 1 |

### WidgetOpacityType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `OneHundred` | WidgetOpacityType | = 0 |
| `Ninety` | WidgetOpacityType | = 1 |
| `Eighty` | WidgetOpacityType | = 2 |
| `Seventy` | WidgetOpacityType | = 3 |
| `Sixty` | WidgetOpacityType | = 4 |
| `Fifty` | WidgetOpacityType | = 5 |
| `Forty` | WidgetOpacityType | = 6 |
| `Thirty` | WidgetOpacityType | = 7 |
| `Twenty` | WidgetOpacityType | = 8 |
| `Ten` | WidgetOpacityType | = 9 |
| `Zero` | WidgetOpacityType | = 10 |

### WidgetShowGlowState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `HideGlow` | WidgetShowGlowState | = 0 |
| `ShowGlow` | WidgetShowGlowState | = 1 |

### WidgetShownState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Hidden` | WidgetShownState | = 0 |
| `Shown` | WidgetShownState | = 1 |

### WidgetTextHorizontalAlignmentType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Left` | WidgetTextHorizontalAlignmentType | = 0 |
| `Center` | WidgetTextHorizontalAlignmentType | = 1 |
| `Right` | WidgetTextHorizontalAlignmentType | = 2 |

### WidgetUnitPowerBarFlashMomentType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `FlashWhenMax` | WidgetUnitPowerBarFlashMomentType | = 0 |
| `FlashWhenMin` | WidgetUnitPowerBarFlashMomentType | = 1 |
| `NeverFlash` | WidgetUnitPowerBarFlashMomentType | = 2 |

### ZoneControlActiveState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Inactive` | ZoneControlActiveState | = 0 |
| `Active` | ZoneControlActiveState | = 1 |

### ZoneControlDangerFlashType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `ShowOnGoodStates` | ZoneControlDangerFlashType | = 0 |
| `ShowOnBadStates` | ZoneControlDangerFlashType | = 1 |
| `ShowOnBoth` | ZoneControlDangerFlashType | = 2 |
| `ShowOnNeither` | ZoneControlDangerFlashType | = 3 |

### ZoneControlFillType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `SingleFillClockwise` | ZoneControlFillType | = 0 |
| `SingleFillCounterClockwise` | ZoneControlFillType | = 1 |
| `DoubleFillClockwise` | ZoneControlFillType | = 2 |
| `DoubleFillCounterClockwise` | ZoneControlFillType | = 3 |

### ZoneControlLeadingEdgeType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `NoLeadingEdge` | ZoneControlLeadingEdgeType | = 0 |
| `UseLeadingEdge` | ZoneControlLeadingEdgeType | = 1 |

### ZoneControlMode (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `BothStatesAreGood` | ZoneControlMode | = 0 |
| `State1IsGood` | ZoneControlMode | = 1 |
| `State2IsGood` | ZoneControlMode | = 2 |
| `NeitherStateIsGood` | ZoneControlMode | = 3 |

### ZoneControlState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `State1` | ZoneControlState | = 0 |
| `State2` | ZoneControlState | = 1 |

### ZoneControlVisualizationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `shownState` | WidgetShownState |  |
| `mode` | ZoneControlMode |  |
| `leadingEdgeType` | ZoneControlLeadingEdgeType |  |
| `dangerFlashType` | ZoneControlDangerFlashType |  |
| `zoneEntries` | ZoneEntry[] |  |
| `tooltipLoc` | UIWidgetTooltipLocation |  |
| `widgetSizeSetting` | number |  |
| `textureKit` | textureKit |  |
| `frameTextureKit` | textureKit |  |
| `hasTimer` | bool |  |
| `orderIndex` | number |  |
| `widgetTag` | string |  |
| `inAnimType` | WidgetAnimationType |  |
| `outAnimType` | WidgetAnimationType |  |
| `widgetScale` | UIWidgetScale |  |
| `layoutDirection` | UIWidgetLayoutDirection |  |
| `modelSceneLayer` | UIWidgetModelSceneLayer |  |
| `scriptedAnimationEffectID` | number |  |

### ZoneEntry (Structure)
| Field | Type | Notes |
|---|---|---|
| `state` | ZoneControlState |  |
| `activeState` | ZoneControlActiveState |  |
| `fillType` | ZoneControlFillType |  |
| `min` | number |  |
| `max` | number |  |
| `current` | number |  |
| `capturePoint` | number |  |
| `tooltip` | string |  |

