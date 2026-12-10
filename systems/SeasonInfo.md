# SeasonInfo (`C_SeasonInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SeasonInfo.GetCurrentDisplaySeasonExpansion()` | expansionID | ✅ | ✅ |  |
| `C_SeasonInfo.GetCurrentDisplaySeasonID()` | seasonID | ✅ | ✅ |  |
| `C_SeasonInfo.GetTimeUntilCurrentPVPSeasonEnd()` | timeInSeconds | ✅ | ✅ |  |

### Signatures

#### C_SeasonInfo.GetCurrentDisplaySeasonExpansion
```lua
C_SeasonInfo.GetCurrentDisplaySeasonExpansion() -> expansionID: number?
```

#### C_SeasonInfo.GetCurrentDisplaySeasonID
```lua
C_SeasonInfo.GetCurrentDisplaySeasonID() -> seasonID: number
```

#### C_SeasonInfo.GetTimeUntilCurrentPVPSeasonEnd
```lua
C_SeasonInfo.GetTimeUntilCurrentPVPSeasonEnd() -> timeInSeconds: number
```

