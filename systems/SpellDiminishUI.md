# SpellDiminishUI (`C_SpellDiminish`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SpellDiminish.GetAllSpellDiminishCategories([ruleset])` | categories | ✅ | ✅ |  |
| `C_SpellDiminish.GetSpellDiminishCategoryInfo(category)` | categoryInfo | ✅ | ✅ |  |
| `C_SpellDiminish.IsSystemSupported()` | isSystemSupported | ✅ | ✅ |  |
| `C_SpellDiminish.ShouldTrackSpellDiminishCategory(category, ruleset)` | isTracked | ✅ | ✅ | secret returns |

### Signatures

#### C_SpellDiminish.GetAllSpellDiminishCategories
```lua
C_SpellDiminish.GetAllSpellDiminishCategories(ruleset: SpellDiminishRuleset?) -> categories: SpellDiminishCategoryInfo[]
```
Flags: secret args only when untainted

#### C_SpellDiminish.GetSpellDiminishCategoryInfo
```lua
C_SpellDiminish.GetSpellDiminishCategoryInfo(category: SpellDiminishCategory) -> categoryInfo: SpellDiminishCategoryInfo?
```
Flags: secret args only when untainted

#### C_SpellDiminish.IsSystemSupported
```lua
C_SpellDiminish.IsSystemSupported() -> isSystemSupported: bool
```

#### C_SpellDiminish.ShouldTrackSpellDiminishCategory
```lua
C_SpellDiminish.ShouldTrackSpellDiminishCategory(category: SpellDiminishCategory, ruleset: SpellDiminishRuleset) -> isTracked: bool
```
Flags: secret returns, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `UNIT_SPELL_DIMINISH_CATEGORY_STATE_UPDATED` | unitTarget, trackerInfo | ✅ | ✅ |  |

## Tables (enums and structures)

### SpellDiminishCategoryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `category` | SpellDiminishCategory |  |
| `name` | cstring |  |
| `icon` | fileID? |  |

### SpellDiminishTrackerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `category` | SpellDiminishCategory |  |
| `startTime` | number |  |
| `duration` | number |  |
| `showCountdown` | bool |  |
| `isImmune` | bool |  |

