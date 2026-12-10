# EndOfMatchUI (`C_EndOfMatchUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EndOfMatchUI.GetEndOfMatchDetails()` | matchDetails | ✅ | ✅ |  |

### Signatures

#### C_EndOfMatchUI.GetEndOfMatchDetails
```lua
C_EndOfMatchUI.GetEndOfMatchDetails() -> matchDetails: MatchDetails?
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SHOW_END_OF_MATCH_UI` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### EndOfMatchType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | EndOfMatchType | = 0 |
| `Plunderstorm` | EndOfMatchType | = 1 |

### MatchDetail (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | MatchDetailType |  |
| `value` | number |  |

### MatchDetailType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Placement` | MatchDetailType | = 0 |
| `Kills` | MatchDetailType | = 1 |
| `PlunderAcquired` | MatchDetailType | = 2 |

### MatchDetails (Structure)
| Field | Type | Notes |
|---|---|---|
| `matchType` | EndOfMatchType |  |
| `matchEnded` | bool |  |
| `detailsList` | MatchDetail[] |  |

