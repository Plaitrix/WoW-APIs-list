# ClientScene (`C_ClientScene`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_ClientScene.IsSceneTypeActive([desiredSceneType])` | isPlaying |  |

### Signatures

#### C_ClientScene.IsSceneTypeActive
```lua
C_ClientScene.IsSceneTypeActive(desiredSceneType: ClientSceneType?) -> isPlaying: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `CLIENT_SCENE_CLOSED` |  |  |
| `CLIENT_SCENE_OPENED` | sceneType |  |

## Tables (enums and structures)

### ClientSceneType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `DefaultSceneType` | ClientSceneType | = 0 |
| `MinigameSceneType` | ClientSceneType | = 1 |

