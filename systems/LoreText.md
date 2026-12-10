# LoreText (`C_LoreText`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LoreText.RequestLoreTextForCampaignID(campaignID)` |  | ✅ | ✅ |  |

### Signatures

#### C_LoreText.RequestLoreTextForCampaignID
```lua
C_LoreText.RequestLoreTextForCampaignID(campaignID: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `LORE_TEXT_UPDATED_CAMPAIGN` | campaignID, textEntries | ✅ | ✅ |  |

## Tables (enums and structures)

### LoreTextEntry (Structure)
| Field | Type | Notes |
|---|---|---|
| `text` | string |  |
| `isHeader` | bool |  |

