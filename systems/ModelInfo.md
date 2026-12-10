# ModelInfo (`C_ModelInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ModelInfo.AddActiveModelScene(modelSceneFrame, modelSceneID)` |  | ✅ | ✅ |  |
| `C_ModelInfo.AddActiveModelSceneActor(modelSceneFrameActor, modelSceneActorID)` |  | ✅ | ✅ |  |
| `C_ModelInfo.ClearActiveModelScene(modelSceneFrame)` |  | ✅ | ✅ |  |
| `C_ModelInfo.ClearActiveModelSceneActor(modelSceneFrameActor)` |  | ✅ | ✅ |  |
| `C_ModelInfo.GetModelSceneActorDisplayInfoByID(modelActorDisplayID)` | actorDisplayInfo | ✅ | ✅ |  |
| `C_ModelInfo.GetModelSceneActorInfoByID(modelActorID)` | actorInfo | ✅ | ✅ |  |
| `C_ModelInfo.GetModelSceneCameraInfoByID(modelSceneCameraID)` | modelSceneCameraInfo | ✅ | ✅ |  |
| `C_ModelInfo.GetModelSceneInfoByID(modelSceneID)` | modelSceneType, modelCameraIDs, modelActorsIDs, flags | ✅ | ✅ |  |

### Signatures

#### C_ModelInfo.AddActiveModelScene
> This function does nothing in public clients
```lua
C_ModelInfo.AddActiveModelScene(modelSceneFrame: ModelSceneFrame, modelSceneID: number)
```
Flags: secret args only when untainted

#### C_ModelInfo.AddActiveModelSceneActor
> This function does nothing in public clients
```lua
C_ModelInfo.AddActiveModelSceneActor(modelSceneFrameActor: ModelSceneFrameActor, modelSceneActorID: number)
```
Flags: secret args only when untainted

#### C_ModelInfo.ClearActiveModelScene
> This function does nothing in public clients
```lua
C_ModelInfo.ClearActiveModelScene(modelSceneFrame: ModelSceneFrame)
```
Flags: secret args only when untainted

#### C_ModelInfo.ClearActiveModelSceneActor
> This function does nothing in public clients
```lua
C_ModelInfo.ClearActiveModelSceneActor(modelSceneFrameActor: ModelSceneFrameActor)
```
Flags: secret args only when untainted

#### C_ModelInfo.GetModelSceneActorDisplayInfoByID
```lua
C_ModelInfo.GetModelSceneActorDisplayInfoByID(modelActorDisplayID: number) -> actorDisplayInfo: UIModelSceneActorDisplayInfo
```
Flags: secret args only when untainted

#### C_ModelInfo.GetModelSceneActorInfoByID
```lua
C_ModelInfo.GetModelSceneActorInfoByID(modelActorID: number) -> actorInfo: UIModelSceneActorInfo
```
Flags: secret args only when untainted

#### C_ModelInfo.GetModelSceneCameraInfoByID
```lua
C_ModelInfo.GetModelSceneCameraInfoByID(modelSceneCameraID: number) -> modelSceneCameraInfo: UIModelSceneCameraInfo
```
Flags: secret args only when untainted

#### C_ModelInfo.GetModelSceneInfoByID
```lua
C_ModelInfo.GetModelSceneInfoByID(modelSceneID: number) -> modelSceneType: ModelSceneType, modelCameraIDs: number[], modelActorsIDs: number[], flags: number
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `UI_MODEL_SCENE_INFO_UPDATED` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### UIModelSceneActorDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `animation` | number |  |
| `animationVariation` | number |  |
| `animSpeed` | number |  |
| `animationKitID` | number? |  |
| `spellVisualKitID` | number? |  |
| `alpha` | number |  |
| `scale` | number |  |

### UIModelSceneActorInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `modelActorID` | number |  |
| `scriptTag` | cstring |  |
| `position` | Vector3DMixin |  |
| `yaw` | number |  |
| `pitch` | number |  |
| `roll` | number |  |
| `normalizeScaleAggressiveness` | number? |  |
| `useCenterForOriginX` | bool |  |
| `useCenterForOriginY` | bool |  |
| `useCenterForOriginZ` | bool |  |
| `addDropShadowAtM2Feet` | bool |  |
| `showFloatingProjectedTextures` | bool |  |
| `modelActorDisplayID` | number? |  |

### UIModelSceneCameraInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `modelSceneCameraID` | number |  |
| `scriptTag` | cstring |  |
| `cameraType` | cstring |  |
| `target` | Vector3DMixin |  |
| `yaw` | number |  |
| `pitch` | number |  |
| `roll` | number |  |
| `zoomDistance` | number |  |
| `minZoomDistance` | number |  |
| `maxZoomDistance` | number |  |
| `zoomedTargetOffset` | Vector3DMixin |  |
| `zoomedYawOffset` | number |  |
| `zoomedPitchOffset` | number |  |
| `zoomedRollOffset` | number |  |
| `flags` | ModelSceneSetting |  |

