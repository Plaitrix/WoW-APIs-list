# SpellActivationOverlay (`C_SpellActivationOverlay`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SpellActivationOverlay.IsSpellOverlayed(spellID)` | isSpellOverlayed | ✅ | ✅ |  |

### Signatures

#### C_SpellActivationOverlay.IsSpellOverlayed
```lua
C_SpellActivationOverlay.IsSpellOverlayed(spellID: number) -> isSpellOverlayed: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SPELL_ACTIVATION_OVERLAY_GLOW_HIDE` | spellID | ✅ | ✅ |  |
| `SPELL_ACTIVATION_OVERLAY_GLOW_SHOW` | spellID | ✅ | ✅ |  |
| `SPELL_ACTIVATION_OVERLAY_HIDE` | spellID | ✅ | ✅ |  |
| `SPELL_ACTIVATION_OVERLAY_SHOW` | spellID, overlayFileDataID, locationType, scale, r, g, b | ✅ | ✅ |  |

