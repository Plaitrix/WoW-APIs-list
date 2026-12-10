# PartyPose (`C_PartyPose`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PartyPose.ExtraAction(partyPoseID)` |  | ✅ | ✅ |  |
| `C_PartyPose.GetPartyPoseInfoByID(mapID)` | info | ✅ | ✅ |  |
| `C_PartyPose.GetPartyPoseInfoByMapID(mapID)` | info | ✅ | ✅ |  |
| `C_PartyPose.HasExtraAction(partyPoseID)` | hasExtraAction | ✅ | ✅ |  |

### Signatures

#### C_PartyPose.ExtraAction
```lua
C_PartyPose.ExtraAction(partyPoseID: number)
```
Flags: secret args only when untainted

#### C_PartyPose.GetPartyPoseInfoByID
```lua
C_PartyPose.GetPartyPoseInfoByID(mapID: number) -> info: PartyPoseInfo
```
Flags: secret args only when untainted

#### C_PartyPose.GetPartyPoseInfoByMapID
```lua
C_PartyPose.GetPartyPoseInfoByMapID(mapID: number) -> info: PartyPoseInfo
```
Flags: secret args only when untainted

#### C_PartyPose.HasExtraAction
```lua
C_PartyPose.HasExtraAction(partyPoseID: number) -> hasExtraAction: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SHOW_PARTY_POSE_UI` | mapID, won | ✅ | ✅ |  |

## Tables (enums and structures)

### PartyPoseInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `partyPoseID` | number |  |
| `mapID` | number |  |
| `widgetSetID` | number? |  |
| `victoryModelSceneID` | number |  |
| `defeatModelSceneID` | number |  |
| `victorySoundKitID` | number |  |
| `defeatSoundKitID` | number |  |
| `uiTextureKit` | textureKit? |  |
| `titleText` | string? |  |
| `extraButtonText` | string? |  |
| `flags` | PartyPoseFlags |  |

