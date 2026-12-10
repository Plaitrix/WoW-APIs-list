# AdventureMap (`C_AdventureMap`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AdventureMap.GetAdventureMapTextureKit()` | adventureMapTextureKit | ✅ | ✅ |  |
| `C_AdventureMap.GetNumMapInsets()` | numMapInsets | ✅ | ✅ |  |
| `C_AdventureMap.GetNumQuestOffers()` | numQuestOffers | ✅ | ✅ |  |
| `C_AdventureMap.GetNumZoneChoices()` | numZoneChoices | ✅ | ✅ |  |
| `C_AdventureMap.GetQuestPortraitInfo(questID)` | info | ✅ | ✅ |  |

### Signatures

#### C_AdventureMap.GetAdventureMapTextureKit
```lua
C_AdventureMap.GetAdventureMapTextureKit() -> adventureMapTextureKit: textureKit
```

#### C_AdventureMap.GetNumMapInsets
```lua
C_AdventureMap.GetNumMapInsets() -> numMapInsets: number
```

#### C_AdventureMap.GetNumQuestOffers
```lua
C_AdventureMap.GetNumQuestOffers() -> numQuestOffers: number
```

#### C_AdventureMap.GetNumZoneChoices
```lua
C_AdventureMap.GetNumZoneChoices() -> numZoneChoices: number
```

#### C_AdventureMap.GetQuestPortraitInfo
```lua
C_AdventureMap.GetQuestPortraitInfo(questID: number) -> info: AdventureMapQuestPortraitInfo
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ADVENTURE_MAP_CLOSE` |  | ✅ | ✅ |  |
| `ADVENTURE_MAP_OPEN` | followerTypeID | ✅ | ✅ |  |
| `ADVENTURE_MAP_QUEST_UPDATE` | questID | ✅ | ✅ |  |
| `ADVENTURE_MAP_UPDATE_INSETS` |  | ✅ | ✅ | unique |
| `ADVENTURE_MAP_UPDATE_POIS` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### AdventureMapQuestPortraitInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `portraitDisplayID` | number |  |
| `mountPortraitDisplayID` | number |  |
| `name` | string |  |
| `text` | string |  |
| `modelSceneID` | number? |  |

