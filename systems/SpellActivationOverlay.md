# SpellActivationOverlay (`C_SpellActivationOverlay`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_SpellActivationOverlay.IsSpellOverlayed(spellID)` | isSpellOverlayed |  |

### Signatures

#### C_SpellActivationOverlay.IsSpellOverlayed
```lua
C_SpellActivationOverlay.IsSpellOverlayed(spellID: number) -> isSpellOverlayed: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `SPELL_ACTIVATION_OVERLAY_GLOW_HIDE` | spellID |  |
| `SPELL_ACTIVATION_OVERLAY_GLOW_SHOW` | spellID |  |
| `SPELL_ACTIVATION_OVERLAY_HIDE` | spellID |  |
| `SPELL_ACTIVATION_OVERLAY_SHOW` | spellID, overlayFileDataID, locationType, scale, r, g, b |  |

