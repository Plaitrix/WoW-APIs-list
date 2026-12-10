# ClientScene (`C_ClientScene`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ClientScene.IsSceneTypeActive([desiredSceneType])` | isPlaying | ✅ | ✅ |  |

### Signatures

#### C_ClientScene.IsSceneTypeActive
```lua
C_ClientScene.IsSceneTypeActive(desiredSceneType: ClientSceneType?) -> isPlaying: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CLIENT_SCENE_CLOSED` |  | ✅ | ✅ |  |
| `CLIENT_SCENE_OPENED` | sceneType | ✅ | ✅ |  |

## Tables (enums and structures)

### ClientSceneType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `DefaultSceneType` | ClientSceneType | = 0 |
| `MinigameSceneType` | ClientSceneType | = 1 |

