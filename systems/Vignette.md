# Vignette (`C_VignetteInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_VignetteInfo.FindBestUniqueVignette(vignetteGUIDs)` | bestUniqueVignetteIndex | ✅ | ✅ |  |
| `C_VignetteInfo.GetHealthPercent(vignetteGUID)` | healthPct | ✅ | ✅ |  |
| `C_VignetteInfo.GetRecommendedGroupSize(vignetteGUID)` | minGroupSize, maxGroupSize | ✅ | ✅ |  |
| `C_VignetteInfo.GetVignetteInfo(vignetteGUID)` | vignetteInfo | ✅ | ✅ |  |
| `C_VignetteInfo.GetVignettePosition(vignetteGUID, uiMapID)` | vignettePosition, vignetteFacing | ✅ | ✅ |  |
| `C_VignetteInfo.GetVignettes()` | vignetteGUIDs | ✅ | ✅ |  |

### Signatures

#### C_VignetteInfo.FindBestUniqueVignette
```lua
C_VignetteInfo.FindBestUniqueVignette(vignetteGUIDs: WOWGUID[]) -> bestUniqueVignetteIndex: luaIndex?
```
Flags: secret args only when untainted

#### C_VignetteInfo.GetHealthPercent
```lua
C_VignetteInfo.GetHealthPercent(vignetteGUID: WOWGUID) -> healthPct: number?
```
Flags: secret args only when untainted

#### C_VignetteInfo.GetRecommendedGroupSize
```lua
C_VignetteInfo.GetRecommendedGroupSize(vignetteGUID: WOWGUID) -> minGroupSize: number, maxGroupSize: number
```
Flags: secret args only when untainted

#### C_VignetteInfo.GetVignetteInfo
```lua
C_VignetteInfo.GetVignetteInfo(vignetteGUID: WOWGUID) -> vignetteInfo: VignetteInfo?
```
Flags: secret args only when untainted

#### C_VignetteInfo.GetVignettePosition
```lua
C_VignetteInfo.GetVignettePosition(vignetteGUID: WOWGUID, uiMapID: number) -> vignettePosition: Vector2DMixin, vignetteFacing: number?
```
Flags: secret args only when untainted

#### C_VignetteInfo.GetVignettes
```lua
C_VignetteInfo.GetVignettes() -> vignetteGUIDs: WOWGUID[]
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `VIGNETTES_UPDATED` |  | ✅ | ✅ |  |
| `VIGNETTE_MINIMAP_UPDATED` | vignetteGUID, onMinimap | ✅ | ✅ | unique |

## Tables (enums and structures)

### VignetteInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `vignetteGUID` | WOWGUID |  |
| `objectGUID` | WOWGUID |  |
| `name` | cstring |  |
| `isDead` | bool |  |
| `onWorldMap` | bool |  |
| `zoneInfiniteAOI` | bool |  |
| `onMinimap` | bool |  |
| `isUnique` | bool |  |
| `inFogOfWar` | bool |  |
| `atlasName` | textureAtlas |  |
| `hasTooltip` | bool |  |
| `vignetteID` | number |  |
| `type` | VignetteType |  |
| `rewardQuestID` | number |  |
| `tooltipWidgetSet` | number? |  |
| `iconWidgetSet` | number? |  |
| `addPaddingAboveTooltipWidgets` | bool? |  |
| `mapPin` | UIMapPinInfo? |  |
| `objectiveType` | VignetteObjectiveType? |  |

