# ResearchInfo (`C_ResearchInfo`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_ResearchInfo.GetDigSitesForMap(uiMapID)` | digSites |  |

### Signatures

#### C_ResearchInfo.GetDigSitesForMap
```lua
C_ResearchInfo.GetDigSitesForMap(uiMapID: number) -> digSites: DigSiteMapInfo[]
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `ARCHAEOLOGY_CLOSED` |  |  |
| `ARCHAEOLOGY_FIND_COMPLETE` | numFindsCompleted, totalFinds, researchBranchID |  |
| `ARCHAEOLOGY_SURVEY_CAST` | numFindsCompleted, totalFinds, researchBranchID, successfulFind |  |
| `ARCHAEOLOGY_TOGGLE` |  |  |
| `ARTIFACT_DIGSITE_COMPLETE` | researchBranchID |  |
| `RESEARCH_ARTIFACT_COMPLETE` | name |  |
| `RESEARCH_ARTIFACT_DIG_SITE_UPDATED` |  |  |
| `RESEARCH_ARTIFACT_UPDATE` |  |  |

## Tables (enums and structures)

### DigSiteMapInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `researchSiteID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `poiBlobID` | number |  |
| `textureIndex` | number |  |

