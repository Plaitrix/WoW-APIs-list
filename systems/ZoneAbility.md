# ZoneAbility (`C_ZoneAbility`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_ZoneAbility.GetActiveAbilities()` | zoneAbilities |  |
| `C_ZoneAbility.GetZoneAbilityIcon(zoneAbilitySpellID)` | zoneAbilityIconID |  |

### Signatures

#### C_ZoneAbility.GetActiveAbilities
```lua
C_ZoneAbility.GetActiveAbilities() -> zoneAbilities: ZoneAbilityInfo[]
```

#### C_ZoneAbility.GetZoneAbilityIcon
```lua
C_ZoneAbility.GetZoneAbilityIcon(zoneAbilitySpellID: number) -> zoneAbilityIconID: number?
```
Flags: secret args only when untainted

## Tables (enums and structures)

### ZoneAbilityInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `zoneAbilityID` | number |  |
| `uiPriority` | number |  |
| `spellID` | number |  |
| `textureKit` | textureKit |  |
| `tutorialText` | cstring? |  |

