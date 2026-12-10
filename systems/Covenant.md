# Covenant (`C_Covenants`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Covenants.GetActiveCovenantID()` | covenantID | ✅ | ✅ |  |
| `C_Covenants.GetCovenantData(covenantID)` | data | ✅ | ✅ |  |
| `C_Covenants.GetCovenantIDs()` | covenantID | ✅ | ✅ |  |

### Signatures

#### C_Covenants.GetActiveCovenantID
```lua
C_Covenants.GetActiveCovenantID() -> covenantID: number
```

#### C_Covenants.GetCovenantData
```lua
C_Covenants.GetCovenantData(covenantID: number) -> data: CovenantData?
```
Flags: secret args only when untainted

#### C_Covenants.GetCovenantIDs
```lua
C_Covenants.GetCovenantIDs() -> covenantID: number[]
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `COVENANT_CHOSEN` | covenantID | ✅ | ✅ |  |

## Tables (enums and structures)

### CovenantData (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `textureKit` | textureKit |  |
| `celebrationSoundKit` | number |  |
| `animaChannelSelectSoundKit` | number |  |
| `animaChannelActiveSoundKit` | number |  |
| `animaGemsFullSoundKit` | number |  |
| `animaNewGemSoundKit` | number |  |
| `animaReinforceSelectSoundKit` | number |  |
| `upgradeTabSelectSoundKitID` | number |  |
| `reservoirFullSoundKitID` | number |  |
| `beginResearchSoundKitID` | number |  |
| `renownFanfareSoundKitID` | number |  |
| `factionID` | number |  |
| `name` | cstring |  |
| `soulbindIDs` | number[] |  |

