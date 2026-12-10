# ReportSystem (`C_ReportSystem`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ReportSystem.CanReportPlayer(playerLocation)` | canReport | ✅ | ✅ |  |
| `C_ReportSystem.CanReportPlayerForLanguage(playerLocation)` | canReport | ✅ | ✅ |  |
| `C_ReportSystem.GetMajorCategoriesForReportType(reportType)` | majorCategories | ✅ | ✅ |  |
| `C_ReportSystem.GetMajorCategoryString(majorCategory)` | majorCategoryString | ✅ | ✅ |  |
| `C_ReportSystem.GetMinorCategoriesForReportTypeAndMajorCategory(reportType, majorCategory)` | minorCategories | ✅ | ✅ |  |
| `C_ReportSystem.GetMinorCategoryString(minorCategory)` | minorCategoryString | ✅ | ✅ |  |
| `C_ReportSystem.ReportServerLag()` |  | ✅ | ✅ |  |
| `C_ReportSystem.ReportStuckInCombat()` |  | ✅ | ✅ |  |
| `C_ReportSystem.RequiresScreenshotForReportType(reportType, majorCategory)` | requiresScreenshot | ✅ | ✅ |  |
| `C_ReportSystem.SendReport(reportInfo, [playerLocation])` |  | ✅ | ✅ | restricted |
| `C_ReportSystem.SetScreenshotPreviewTexture(textureObject)` |  | ✅ | ✅ |  |
| `C_ReportSystem.TakeReportScreenshot()` |  | ✅ | ✅ |  |

### Signatures

#### C_ReportSystem.CanReportPlayer
```lua
C_ReportSystem.CanReportPlayer(playerLocation: PlayerLocationMixin) -> canReport: bool
```
Flags: secret args only when untainted

#### C_ReportSystem.CanReportPlayerForLanguage
```lua
C_ReportSystem.CanReportPlayerForLanguage(playerLocation: PlayerLocationMixin) -> canReport: bool
```
Flags: secret args only when untainted

#### C_ReportSystem.GetMajorCategoriesForReportType
```lua
C_ReportSystem.GetMajorCategoriesForReportType(reportType: ReportType) -> majorCategories: ReportMajorCategory[]
```
Flags: secret args only when untainted

#### C_ReportSystem.GetMajorCategoryString
```lua
C_ReportSystem.GetMajorCategoryString(majorCategory: ReportMajorCategory) -> majorCategoryString: cstring
```
Flags: secret args only when untainted

#### C_ReportSystem.GetMinorCategoriesForReportTypeAndMajorCategory
```lua
C_ReportSystem.GetMinorCategoriesForReportTypeAndMajorCategory(reportType: ReportType, majorCategory: ReportMajorCategory) -> minorCategories: ReportMinorCategory[]
```
Flags: secret args only when untainted

#### C_ReportSystem.GetMinorCategoryString
```lua
C_ReportSystem.GetMinorCategoryString(minorCategory: ReportMinorCategory) -> minorCategoryString: cstring
```
Flags: secret args only when untainted

#### C_ReportSystem.ReportServerLag
```lua
C_ReportSystem.ReportServerLag()
```

#### C_ReportSystem.ReportStuckInCombat
```lua
C_ReportSystem.ReportStuckInCombat()
```

#### C_ReportSystem.RequiresScreenshotForReportType
```lua
C_ReportSystem.RequiresScreenshotForReportType(reportType: ReportType, majorCategory: ReportMajorCategory) -> requiresScreenshot: bool
```
Flags: secret args only when untainted

#### C_ReportSystem.SendReport
> Not allowed to be called by addons
```lua
C_ReportSystem.SendReport(reportInfo: ReportInfoMixin, playerLocation: PlayerLocationMixin?)
```
Flags: restricted, secret args only when untainted

#### C_ReportSystem.SetScreenshotPreviewTexture
```lua
C_ReportSystem.SetScreenshotPreviewTexture(textureObject: SimpleTexture)
```
Flags: secret args only when untainted

#### C_ReportSystem.TakeReportScreenshot
```lua
C_ReportSystem.TakeReportScreenshot()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `REPORT_PLAYER_RESULT` | result, reportType | ✅ | ✅ |  |
| `REPORT_SCREENSHOT_READY` |  | ✅ | ✅ |  |

