# BarberShop (`C_BarberShop`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_BarberShop.ApplyCustomizationChoices()` | success | ✅ | ✅ |  |
| `C_BarberShop.Cancel()` |  | ✅ | ✅ |  |
| `C_BarberShop.ClearPreviewChoices(clearSavedChoices)` |  | ✅ | ✅ |  |
| `C_BarberShop.GetAvailableCustomizations()` | categories | ✅ | ✅ |  |
| `C_BarberShop.GetCurrentCameraZoom()` | zoomLevel | ✅ | ✅ |  |
| `C_BarberShop.GetCurrentCharacterData()` | characterData | ✅ | ✅ |  |
| `C_BarberShop.GetCurrentCost()` | cost | ✅ | ✅ |  |
| `C_BarberShop.GetViewingChrModel()` | chrModelID | ✅ | ✅ |  |
| `C_BarberShop.HasAlteredForm()` | hasAlteredForm | ✅ | ✅ |  |
| `C_BarberShop.HasAnyChanges()` | hasChanges | ✅ | ✅ |  |
| `C_BarberShop.HasCustomizationFeature(featureMask)` | hasCustomizationFeature | ✅ | ✅ |  |
| `C_BarberShop.IsViewingAlteredForm()` | isViewingAlteredForm | ✅ | ✅ |  |
| `C_BarberShop.MarkCustomizationChoiceAsSeen(choiceID)` |  | ✅ | ✅ |  |
| `C_BarberShop.MarkCustomizationOptionAsSeen(optionID)` |  | ✅ | ✅ |  |
| `C_BarberShop.PreviewCustomizationChoice(optionID, choiceID)` |  | ✅ | ✅ |  |
| `C_BarberShop.RandomizeCustomizationChoices()` |  | ✅ | ✅ |  |
| `C_BarberShop.ResetCameraRotation()` |  | ✅ | ✅ |  |
| `C_BarberShop.ResetCustomizationChoices()` |  | ✅ | ✅ |  |
| `C_BarberShop.RotateCamera(diffDegrees)` |  | ✅ | ✅ |  |
| `C_BarberShop.SaveSeenChoices()` |  | ✅ | ✅ |  |
| `C_BarberShop.SetCameraDistanceOffset(offset)` |  | ✅ | ✅ |  |
| `C_BarberShop.SetCameraZoomLevel(zoomLevel, [keepCustomZoom])` |  | ✅ | ✅ |  |
| `C_BarberShop.SetCustomizationChoice(optionID, choiceID)` |  | ✅ | ✅ |  |
| `C_BarberShop.SetModelDressState(dressedState)` |  | ✅ | ✅ |  |
| `C_BarberShop.SetSelectedSex(sex)` |  | ✅ | ✅ |  |
| `C_BarberShop.SetViewingAlteredForm(isViewingAlteredForm)` |  | ✅ | ✅ |  |
| `C_BarberShop.SetViewingChrModel([chrModelID], [spellShapeshiftFormID])` |  | ✅ | ✅ |  |
| `C_BarberShop.SetViewingShapeshiftForm([shapeshiftFormID])` |  | ✅ | ✅ |  |
| `C_BarberShop.ZoomCamera(zoomAmount)` |  | ✅ | ✅ |  |

### Signatures

#### C_BarberShop.ApplyCustomizationChoices
```lua
C_BarberShop.ApplyCustomizationChoices() -> success: bool
```

#### C_BarberShop.Cancel
```lua
C_BarberShop.Cancel()
```

#### C_BarberShop.ClearPreviewChoices
```lua
C_BarberShop.ClearPreviewChoices(clearSavedChoices: bool)
```
Flags: secret args only when untainted

#### C_BarberShop.GetAvailableCustomizations
```lua
C_BarberShop.GetAvailableCustomizations() -> categories: CharCustomizationCategory[]
```

#### C_BarberShop.GetCurrentCameraZoom
```lua
C_BarberShop.GetCurrentCameraZoom() -> zoomLevel: number
```

#### C_BarberShop.GetCurrentCharacterData
```lua
C_BarberShop.GetCurrentCharacterData() -> characterData: PlayerInfoCharacterData
```

#### C_BarberShop.GetCurrentCost
```lua
C_BarberShop.GetCurrentCost() -> cost: number
```

#### C_BarberShop.GetViewingChrModel
```lua
C_BarberShop.GetViewingChrModel() -> chrModelID: number?
```

#### C_BarberShop.HasAlteredForm
```lua
C_BarberShop.HasAlteredForm() -> hasAlteredForm: bool
```

#### C_BarberShop.HasAnyChanges
```lua
C_BarberShop.HasAnyChanges() -> hasChanges: bool
```

#### C_BarberShop.HasCustomizationFeature
```lua
C_BarberShop.HasCustomizationFeature(featureMask: ChrModelFeatureFlags) -> hasCustomizationFeature: bool
```
Flags: secret args only when untainted

#### C_BarberShop.IsViewingAlteredForm
```lua
C_BarberShop.IsViewingAlteredForm() -> isViewingAlteredForm: bool
```

#### C_BarberShop.MarkCustomizationChoiceAsSeen
```lua
C_BarberShop.MarkCustomizationChoiceAsSeen(choiceID: number)
```
Flags: secret args only when untainted

#### C_BarberShop.MarkCustomizationOptionAsSeen
```lua
C_BarberShop.MarkCustomizationOptionAsSeen(optionID: number)
```
Flags: secret args only when untainted

#### C_BarberShop.PreviewCustomizationChoice
```lua
C_BarberShop.PreviewCustomizationChoice(optionID: number, choiceID: number)
```
Flags: secret args only when untainted

#### C_BarberShop.RandomizeCustomizationChoices
```lua
C_BarberShop.RandomizeCustomizationChoices()
```

#### C_BarberShop.ResetCameraRotation
```lua
C_BarberShop.ResetCameraRotation()
```

#### C_BarberShop.ResetCustomizationChoices
```lua
C_BarberShop.ResetCustomizationChoices()
```

#### C_BarberShop.RotateCamera
```lua
C_BarberShop.RotateCamera(diffDegrees: number)
```
Flags: secret args only when untainted

#### C_BarberShop.SaveSeenChoices
```lua
C_BarberShop.SaveSeenChoices()
```

#### C_BarberShop.SetCameraDistanceOffset
```lua
C_BarberShop.SetCameraDistanceOffset(offset: number)
```
Flags: secret args only when untainted

#### C_BarberShop.SetCameraZoomLevel
```lua
C_BarberShop.SetCameraZoomLevel(zoomLevel: number, keepCustomZoom: bool?)
```
Flags: secret args only when untainted

#### C_BarberShop.SetCustomizationChoice
```lua
C_BarberShop.SetCustomizationChoice(optionID: number, choiceID: number)
```
Flags: secret args only when untainted

#### C_BarberShop.SetModelDressState
```lua
C_BarberShop.SetModelDressState(dressedState: bool)
```
Flags: secret args only when untainted

#### C_BarberShop.SetSelectedSex
```lua
C_BarberShop.SetSelectedSex(sex: UnitSex)
```
Flags: secret args only when untainted

#### C_BarberShop.SetViewingAlteredForm
```lua
C_BarberShop.SetViewingAlteredForm(isViewingAlteredForm: bool)
```
Flags: secret args only when untainted

#### C_BarberShop.SetViewingChrModel
```lua
C_BarberShop.SetViewingChrModel(chrModelID: number?, spellShapeshiftFormID: number?)
```
Flags: secret args only when untainted

#### C_BarberShop.SetViewingShapeshiftForm
```lua
C_BarberShop.SetViewingShapeshiftForm(shapeshiftFormID: number?)
```
Flags: secret args only when untainted

#### C_BarberShop.ZoomCamera
```lua
C_BarberShop.ZoomCamera(zoomAmount: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BARBER_SHOP_APPEARANCE_APPLIED` |  | ✅ | ✅ | unique |
| `BARBER_SHOP_CAMERA_VALUES_UPDATED` |  | ✅ | ✅ |  |
| `BARBER_SHOP_CLOSE` |  | ✅ | ✅ |  |
| `BARBER_SHOP_COST_UPDATE` |  | ✅ | ✅ |  |
| `BARBER_SHOP_FORCE_CUSTOMIZATIONS_UPDATE` |  | ✅ | ✅ |  |
| `BARBER_SHOP_OPEN` |  | ✅ | ✅ |  |
| `BARBER_SHOP_RESULT` | success | ✅ | ✅ |  |

