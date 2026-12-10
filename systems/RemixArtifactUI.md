# RemixArtifactUI (`C_RemixArtifactUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_RemixArtifactUI.ClearRemixArtifactItem()` |  | ✅ | ✅ |  |
| `C_RemixArtifactUI.GetAppearanceInfoByID(artifactAppearanceID)` | uiCameraID, altHandUICameraID | ✅ | ✅ |  |
| `C_RemixArtifactUI.GetArtifactArtInfo()` | artifactArtInfo | ✅ | ✅ |  |
| `C_RemixArtifactUI.GetArtifactItemInfo()` | itemID, altItemID, artifactAppearanceID, appearanceModID, itemAppearanceID, altItemAppearanceID, altOnTop | ✅ | ✅ |  |
| `C_RemixArtifactUI.GetCurrArtifactItemID()` | reqitemID | ✅ | ✅ |  |
| `C_RemixArtifactUI.GetCurrItemSpecIndex()` | specIndex | ✅ | ✅ |  |
| `C_RemixArtifactUI.GetCurrTraitTreeID()` | traitTreeID | ✅ | ✅ |  |
| `C_RemixArtifactUI.ItemInSlotIsRemixArtifact(invSlot)` | isRemixArtifact | ✅ | ✅ |  |

### Signatures

#### C_RemixArtifactUI.ClearRemixArtifactItem
```lua
C_RemixArtifactUI.ClearRemixArtifactItem()
```

#### C_RemixArtifactUI.GetAppearanceInfoByID
```lua
C_RemixArtifactUI.GetAppearanceInfoByID(artifactAppearanceID: number) -> uiCameraID: number, altHandUICameraID: number?
```
Flags: secret args only when untainted

#### C_RemixArtifactUI.GetArtifactArtInfo
```lua
C_RemixArtifactUI.GetArtifactArtInfo() -> artifactArtInfo: RemixArtifactArtInfo
```

#### C_RemixArtifactUI.GetArtifactItemInfo
```lua
C_RemixArtifactUI.GetArtifactItemInfo() -> itemID: number, altItemID: number?, artifactAppearanceID: number, appearanceModID: number, itemAppearanceID: number?, altItemAppearanceID: number?, altOnTop: bool
```

#### C_RemixArtifactUI.GetCurrArtifactItemID
```lua
C_RemixArtifactUI.GetCurrArtifactItemID() -> reqitemID: number?
```

#### C_RemixArtifactUI.GetCurrItemSpecIndex
```lua
C_RemixArtifactUI.GetCurrItemSpecIndex() -> specIndex: luaIndex?
```

#### C_RemixArtifactUI.GetCurrTraitTreeID
```lua
C_RemixArtifactUI.GetCurrTraitTreeID() -> traitTreeID: number?
```

#### C_RemixArtifactUI.ItemInSlotIsRemixArtifact
```lua
C_RemixArtifactUI.ItemInSlotIsRemixArtifact(invSlot: luaIndex) -> isRemixArtifact: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `REMIX_ARTIFACT_ITEM_SPECS_LOADED` | success | ✅ | ✅ |  |
| `REMIX_ARTIFACT_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### RemixArtifactAppearanceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `uiCameraID` | number |  |
| `altHandUICameraID` | number? |  |

### RemixArtifactArtInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `textureKit` | textureKit |  |
| `titleName` | string |  |
| `uiModelSceneID` | number |  |
| `spellVisualKitID` | number |  |

### RemixArtifactInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number |  |
| `altItemID` | number? |  |
| `artifactAppearanceID` | number |  |
| `appearanceModID` | number |  |
| `itemAppearanceID` | number? |  |
| `altItemAppearanceID` | number? |  |
| `altOnTop` | bool |  |

