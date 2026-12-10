# ZoneAbility (`C_ZoneAbility`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ZoneAbility.GetActiveAbilities()` | zoneAbilities | ✅ | ✅ |  |
| `C_ZoneAbility.GetZoneAbilityIcon(zoneAbilitySpellID)` | zoneAbilityIconID | ✅ | ✅ |  |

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

