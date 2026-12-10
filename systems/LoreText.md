# LoreText (`C_LoreText`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_LoreText.RequestLoreTextForCampaignID(campaignID)` |  |  |

### Signatures

#### C_LoreText.RequestLoreTextForCampaignID
```lua
C_LoreText.RequestLoreTextForCampaignID(campaignID: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `LORE_TEXT_UPDATED_CAMPAIGN` | campaignID, textEntries |  |

## Tables (enums and structures)

### LoreTextEntry (Structure)
| Field | Type | Notes |
|---|---|---|
| `text` | string |  |
| `isHeader` | bool |  |

