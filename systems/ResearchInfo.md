# ResearchInfo (`C_ResearchInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ResearchInfo.GetDigSitesForMap(uiMapID)` | digSites | ✅ | ✅ |  |

### Signatures

#### C_ResearchInfo.GetDigSitesForMap
```lua
C_ResearchInfo.GetDigSitesForMap(uiMapID: number) -> digSites: DigSiteMapInfo[]
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ARCHAEOLOGY_CLOSED` |  | ✅ | ✅ |  |
| `ARCHAEOLOGY_FIND_COMPLETE` | numFindsCompleted, totalFinds, researchBranchID | ✅ | ✅ |  |
| `ARCHAEOLOGY_SURVEY_CAST` | numFindsCompleted, totalFinds, researchBranchID, successfulFind | ✅ | ✅ |  |
| `ARCHAEOLOGY_TOGGLE` |  | ✅ | ✅ |  |
| `ARTIFACT_DIGSITE_COMPLETE` | researchBranchID | ✅ | ✅ |  |
| `RESEARCH_ARTIFACT_COMPLETE` | name | ✅ | ✅ |  |
| `RESEARCH_ARTIFACT_DIG_SITE_UPDATED` |  | ✅ | ✅ |  |
| `RESEARCH_ARTIFACT_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### DigSiteMapInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `researchSiteID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `poiBlobID` | number |  |
| `textureIndex` | number |  |

