# CooldownViewer (`C_CooldownViewer`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CooldownViewer.GetCooldownViewerCategorySet(category, allowUnlearned)` | cooldownIDs | ✅ | ✅ |  |
| `C_CooldownViewer.GetCooldownViewerCooldownInfo(cooldownID)` | cooldownInfo | ✅ | ✅ |  |
| `C_CooldownViewer.GetGroupBuffItems()` | groupBuffItems | ✅ | ✅ |  |
| `C_CooldownViewer.GetLayoutData()` | data | ✅ | ✅ |  |
| `C_CooldownViewer.GetValidAlertTypes(cooldownID)` | validAlertTypes | ✅ | ✅ |  |
| `C_CooldownViewer.IsCooldownViewerAvailable()` | isAvailable, failureReason | ✅ | ✅ |  |
| `C_CooldownViewer.SetLayoutData(data)` |  | ✅ | ✅ |  |

### Signatures

#### C_CooldownViewer.GetCooldownViewerCategorySet
```lua
C_CooldownViewer.GetCooldownViewerCategorySet(category: CooldownViewerCategory, allowUnlearned: bool) -> cooldownIDs: number[]
```
Flags: secret args only when untainted

#### C_CooldownViewer.GetCooldownViewerCooldownInfo
```lua
C_CooldownViewer.GetCooldownViewerCooldownInfo(cooldownID: number) -> cooldownInfo: CooldownViewerCooldown
```
Flags: secret args only when untainted

#### C_CooldownViewer.GetGroupBuffItems
```lua
C_CooldownViewer.GetGroupBuffItems() -> groupBuffItems: GroupBuffItem[]
```

#### C_CooldownViewer.GetLayoutData
```lua
C_CooldownViewer.GetLayoutData() -> data: cstring
```

#### C_CooldownViewer.GetValidAlertTypes
```lua
C_CooldownViewer.GetValidAlertTypes(cooldownID: number) -> validAlertTypes: CooldownViewerAlertEventType[]
```
Flags: secret args only when untainted

#### C_CooldownViewer.IsCooldownViewerAvailable
```lua
C_CooldownViewer.IsCooldownViewerAvailable() -> isAvailable: bool, failureReason: string
```

#### C_CooldownViewer.SetLayoutData
```lua
C_CooldownViewer.SetLayoutData(data: cstring)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `COOLDOWN_VIEWER_DATA_LOADED` |  | ✅ | ✅ |  |
| `COOLDOWN_VIEWER_SPELL_OVERRIDE_UPDATED` | baseSpellID, overrideSpellID | ✅ | ✅ |  |
| `COOLDOWN_VIEWER_TABLE_HOTFIXED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### CooldownViewerCooldown (Structure)
| Field | Type | Notes |
|---|---|---|
| `cooldownID` | number |  |
| `spellID` | number? |  |
| `spellCategoryID` | number? |  |
| `overrideSpellID` | number? |  |
| `overrideTooltipSpellID` | number? |  |
| `equipSlot` | luaIndex? |  |
| `buffSlot` | luaIndex? |  |
| `linkedSpellIDs` | number[] |  |
| `selfAura` | bool |  |
| `hasAura` | bool |  |
| `charges` | bool |  |
| `isKnown` | bool |  |
| `isInvisible` | bool |  |
| `flags` | CooldownSetSpellFlags |  |
| `category` | CooldownViewerCategory |  |

### GroupBuffItem (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number | The persisted key for this item, shared by every rank of the spell. |
| `displaySpellID` | number | The spell used for name, icon and tooltip: the highest known rank, or the lowest rank if none are known. |
| `name` | cstring |  |
| `iconID` | fileID |  |
| `flags` | GroupBuffItemFlags |  |
| `isKnown` | bool |  |

