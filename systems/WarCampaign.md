# WarCampaign (`C_CampaignInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CampaignInfo.GetAvailableCampaigns()` | campaignIDs | ✅ | ✅ |  |
| `C_CampaignInfo.GetCampaignChapterInfo(campaignChapterID)` | campaignChapterInfo | ✅ | ✅ |  |
| `C_CampaignInfo.GetCampaignID(questID)` | campaignID | ✅ | ✅ |  |
| `C_CampaignInfo.GetCampaignInfo(campaignID)` | campaignInfo | ✅ | ✅ |  |
| `C_CampaignInfo.GetChapterIDs(campaignID)` | chapterIDs | ✅ | ✅ |  |
| `C_CampaignInfo.GetCurrentChapterID(campaignID)` | currentChapterID | ✅ | ✅ |  |
| `C_CampaignInfo.GetFailureReason(campaignID)` | failureReason | ✅ | ✅ |  |
| `C_CampaignInfo.GetState(campaignID)` | state | ✅ | ✅ |  |
| `C_CampaignInfo.IsCampaignQuest(questID)` | isCampaignQuest | ✅ | ✅ |  |
| `C_CampaignInfo.SortAsNormalQuest(campaignID)` | sortAsNormalQuest | ✅ | ✅ |  |

### Signatures

#### C_CampaignInfo.GetAvailableCampaigns
```lua
C_CampaignInfo.GetAvailableCampaigns() -> campaignIDs: number[]
```

#### C_CampaignInfo.GetCampaignChapterInfo
```lua
C_CampaignInfo.GetCampaignChapterInfo(campaignChapterID: number) -> campaignChapterInfo: CampaignChapterInfo?
```
Flags: secret args only when untainted

#### C_CampaignInfo.GetCampaignID
```lua
C_CampaignInfo.GetCampaignID(questID: number) -> campaignID: number
```
Flags: secret args only when untainted

#### C_CampaignInfo.GetCampaignInfo
```lua
C_CampaignInfo.GetCampaignInfo(campaignID: number) -> campaignInfo: CampaignInfo?
```
Flags: secret args only when untainted

#### C_CampaignInfo.GetChapterIDs
```lua
C_CampaignInfo.GetChapterIDs(campaignID: number) -> chapterIDs: number[]?
```
Flags: secret args only when untainted

#### C_CampaignInfo.GetCurrentChapterID
```lua
C_CampaignInfo.GetCurrentChapterID(campaignID: number) -> currentChapterID: number?
```
Flags: secret args only when untainted

#### C_CampaignInfo.GetFailureReason
```lua
C_CampaignInfo.GetFailureReason(campaignID: number) -> failureReason: CampaignFailureReason?
```
Flags: secret args only when untainted

#### C_CampaignInfo.GetState
```lua
C_CampaignInfo.GetState(campaignID: number) -> state: CampaignState
```
Flags: secret args only when untainted

#### C_CampaignInfo.IsCampaignQuest
```lua
C_CampaignInfo.IsCampaignQuest(questID: number) -> isCampaignQuest: bool
```
Flags: secret args only when untainted

#### C_CampaignInfo.SortAsNormalQuest
```lua
C_CampaignInfo.SortAsNormalQuest(campaignID: number) -> sortAsNormalQuest: bool
```
Flags: secret args only when untainted

## Tables (enums and structures)

### CampaignChapterInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `description` | cstring |  |
| `rewardQuestID` | number |  |

### CampaignFailureReason (Structure)
| Field | Type | Notes |
|---|---|---|
| `text` | string |  |
| `questID` | number? |  |
| `mapID` | number? |  |

### CampaignInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `description` | cstring |  |
| `uiTextureKit` | textureKit |  |
| `isWarCampaign` | bool |  |
| `usesNormalQuestIcons` | bool |  |
| `isContainerCampaign` | bool |  |
| `sortAsNormalQuest` | bool |  |
| `hideFutureChapters` | bool |  |

### CampaignState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Invalid` | CampaignState | = 0 |
| `Complete` | CampaignState | = 1 |
| `InProgress` | CampaignState | = 2 |
| `Stalled` | CampaignState | = 3 |

