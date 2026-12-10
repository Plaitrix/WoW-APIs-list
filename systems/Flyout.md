# Flyout (`C_Flyout`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Flyout.FlyoutHasSpell(flyoutID, spellID)` | hasSpell | ✅ | ✅ | secret args ok |
| `C_Flyout.GetFlyoutID(index)` | flyoutID | ✅ | ✅ | secret args ok |
| `C_Flyout.GetFlyoutInfo(flyoutID)` | info | ✅ | ✅ | secret args ok |
| `C_Flyout.GetFlyoutSlotInfo(flyoutID, slotIndex)` | slotInfo | ✅ | ✅ | secret args ok |
| `C_Flyout.GetFlyoutTexture(flyoutID)` | textureID | ✅ | ✅ | secret args ok |
| `C_Flyout.GetNumFlyouts()` | numFlyouts | ✅ | ✅ |  |

### Signatures

#### C_Flyout.FlyoutHasSpell
```lua
C_Flyout.FlyoutHasSpell(flyoutID: number, spellID: number) -> hasSpell: bool
```
Flags: secret args ok

#### C_Flyout.GetFlyoutID
```lua
C_Flyout.GetFlyoutID(index: luaIndex) -> flyoutID: number
```
Flags: secret args ok

#### C_Flyout.GetFlyoutInfo
```lua
C_Flyout.GetFlyoutInfo(flyoutID: number) -> info: FlyoutInfo
```
Flags: secret args ok

#### C_Flyout.GetFlyoutSlotInfo
```lua
C_Flyout.GetFlyoutSlotInfo(flyoutID: number, slotIndex: luaIndex) -> slotInfo: FlyoutSlotInfo
```
Flags: secret args ok

#### C_Flyout.GetFlyoutTexture
```lua
C_Flyout.GetFlyoutTexture(flyoutID: number) -> textureID: fileID
```
Flags: secret args ok

#### C_Flyout.GetNumFlyouts
```lua
C_Flyout.GetNumFlyouts() -> numFlyouts: number
```

## Tables (enums and structures)

### FlyoutInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `description` | string |  |
| `numSlots` | number |  |
| `isKnown` | bool |  |

### FlyoutSlotInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `overrideSpellID` | number |  |
| `isKnown` | bool |  |
| `name` | string? |  |
| `specID` | number? |  |

