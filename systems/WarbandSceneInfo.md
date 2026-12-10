# WarbandSceneInfo (`C_WarbandScene`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_WarbandScene.GetRandomEntryID()` | warbandSceneID |  |
| `C_WarbandScene.GetWarbandSceneEntry(warbandSceneID)` | warbandSceneEntry |  |
| `C_WarbandScene.HasWarbandScene(warbandSceneID)` | owned |  |
| `C_WarbandScene.IsFavorite(warbandSceneID)` | favorite |  |
| `C_WarbandScene.SearchWarbandSceneEntries(searchParams)` | matchingEntryIDs |  |
| `C_WarbandScene.SetFavorite(warbandSceneID, favorite)` |  |  |
| `C_WarbandScene.WarbandScenesAvailable()` | areWarbandScenesAvailable |  |

### Signatures

#### C_WarbandScene.GetRandomEntryID
```lua
C_WarbandScene.GetRandomEntryID() -> warbandSceneID: number
```

#### C_WarbandScene.GetWarbandSceneEntry
```lua
C_WarbandScene.GetWarbandSceneEntry(warbandSceneID: number) -> warbandSceneEntry: WarbandSceneEntry
```
Flags: secret args only when untainted

#### C_WarbandScene.HasWarbandScene
```lua
C_WarbandScene.HasWarbandScene(warbandSceneID: number) -> owned: bool
```
Flags: secret args only when untainted

#### C_WarbandScene.IsFavorite
```lua
C_WarbandScene.IsFavorite(warbandSceneID: number) -> favorite: bool
```
Flags: secret args only when untainted

#### C_WarbandScene.SearchWarbandSceneEntries
```lua
C_WarbandScene.SearchWarbandSceneEntries(searchParams: WarbandSceneSearchInfo) -> matchingEntryIDs: number[]
```
Flags: secret args only when untainted

#### C_WarbandScene.SetFavorite
```lua
C_WarbandScene.SetFavorite(warbandSceneID: number, favorite: bool)
```
Flags: secret args only when untainted

#### C_WarbandScene.WarbandScenesAvailable
```lua
C_WarbandScene.WarbandScenesAvailable() -> areWarbandScenesAvailable: bool
```

## Events

| Event | Payload | Notes |
|---|---|---|
| `NEW_WARBAND_SCENE_ADDED` | warbandScenID |  |
| `WARBAND_SCENE_FAVORITES_UPDATED` |  |  |

## Tables (enums and structures)

### WarbandSceneEntry (Structure)
| Field | Type | Notes |
|---|---|---|
| `warbandSceneID` | number | default 0 |
| `name` | cstring |  |
| `description` | cstring |  |
| `source` | cstring |  |
| `quality` | number |  |
| `textureKit` | textureKit |  |
| `isFavorite` | bool | default False |
| `hasFanfare` | bool | default False |
| `sourceType` | number | default 0 |

### WarbandSceneSearchInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ownedOnly` | bool | default False |
| `favoritesOnly` | bool | default False |

