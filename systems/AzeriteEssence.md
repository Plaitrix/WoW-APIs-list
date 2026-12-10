# AzeriteEssence (`C_AzeriteEssence`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AzeriteEssence.ActivateEssence(essenceID, milestoneID)` |  | ✅ | ✅ | restricted |
| `C_AzeriteEssence.CanActivateEssence(essenceID, milestoneID)` | canActivate | ✅ | ✅ |  |
| `C_AzeriteEssence.CanDeactivateEssence(milestoneID)` | canDeactivate | ✅ | ✅ |  |
| `C_AzeriteEssence.CanOpenUI()` | canOpen | ✅ | ✅ |  |
| `C_AzeriteEssence.ClearPendingActivationEssence()` |  | ✅ | ✅ |  |
| `C_AzeriteEssence.CloseForge()` |  | ✅ | ✅ |  |
| `C_AzeriteEssence.GetEssenceHyperlink(essenceID, rank)` | link | ✅ | ✅ |  |
| `C_AzeriteEssence.GetEssenceInfo(essenceID)` | info | ✅ | ✅ |  |
| `C_AzeriteEssence.GetEssences()` | essences | ✅ | ✅ |  |
| `C_AzeriteEssence.GetMilestoneEssence(milestoneID)` | essenceID | ✅ | ✅ |  |
| `C_AzeriteEssence.GetMilestoneInfo(milestoneID)` | info | ✅ | ✅ |  |
| `C_AzeriteEssence.GetMilestoneSpell(milestoneID)` | spellID | ✅ | ✅ |  |
| `C_AzeriteEssence.GetMilestones()` | milestones | ✅ | ✅ |  |
| `C_AzeriteEssence.GetNumUnlockedEssences()` | numUnlockedEssences | ✅ | ✅ |  |
| `C_AzeriteEssence.GetNumUsableEssences()` | numUsableEssences | ✅ | ✅ |  |
| `C_AzeriteEssence.GetPendingActivationEssence()` | essenceID | ✅ | ✅ |  |
| `C_AzeriteEssence.HasNeverActivatedAnyEssences()` | hasNeverActivatedAnyEssences | ✅ | ✅ |  |
| `C_AzeriteEssence.HasPendingActivationEssence()` | hasEssence | ✅ | ✅ |  |
| `C_AzeriteEssence.IsAtForge()` | isAtForge | ✅ | ✅ |  |
| `C_AzeriteEssence.SetPendingActivationEssence(essenceID)` |  | ✅ | ✅ | restricted |
| `C_AzeriteEssence.UnlockMilestone(milestoneID)` |  | ✅ | ✅ |  |

### Signatures

#### C_AzeriteEssence.ActivateEssence
```lua
C_AzeriteEssence.ActivateEssence(essenceID: number, milestoneID: number)
```
Flags: restricted, secret args only when untainted

#### C_AzeriteEssence.CanActivateEssence
```lua
C_AzeriteEssence.CanActivateEssence(essenceID: number, milestoneID: number) -> canActivate: bool
```
Flags: secret args only when untainted

#### C_AzeriteEssence.CanDeactivateEssence
```lua
C_AzeriteEssence.CanDeactivateEssence(milestoneID: number) -> canDeactivate: bool
```
Flags: secret args only when untainted

#### C_AzeriteEssence.CanOpenUI
```lua
C_AzeriteEssence.CanOpenUI() -> canOpen: bool
```

#### C_AzeriteEssence.ClearPendingActivationEssence
```lua
C_AzeriteEssence.ClearPendingActivationEssence()
```

#### C_AzeriteEssence.CloseForge
```lua
C_AzeriteEssence.CloseForge()
```

#### C_AzeriteEssence.GetEssenceHyperlink
```lua
C_AzeriteEssence.GetEssenceHyperlink(essenceID: number, rank: number) -> link: cstring
```
Flags: secret args only when untainted

#### C_AzeriteEssence.GetEssenceInfo
```lua
C_AzeriteEssence.GetEssenceInfo(essenceID: number) -> info: AzeriteEssenceInfo
```
Flags: secret args only when untainted

#### C_AzeriteEssence.GetEssences
```lua
C_AzeriteEssence.GetEssences() -> essences: AzeriteEssenceInfo[]
```

#### C_AzeriteEssence.GetMilestoneEssence
```lua
C_AzeriteEssence.GetMilestoneEssence(milestoneID: number) -> essenceID: number
```
Flags: secret args only when untainted

#### C_AzeriteEssence.GetMilestoneInfo
```lua
C_AzeriteEssence.GetMilestoneInfo(milestoneID: number) -> info: AzeriteMilestoneInfo
```
Flags: secret args only when untainted

#### C_AzeriteEssence.GetMilestoneSpell
```lua
C_AzeriteEssence.GetMilestoneSpell(milestoneID: number) -> spellID: number
```
Flags: secret args only when untainted

#### C_AzeriteEssence.GetMilestones
```lua
C_AzeriteEssence.GetMilestones() -> milestones: AzeriteMilestoneInfo[]
```

#### C_AzeriteEssence.GetNumUnlockedEssences
```lua
C_AzeriteEssence.GetNumUnlockedEssences() -> numUnlockedEssences: number
```

#### C_AzeriteEssence.GetNumUsableEssences
```lua
C_AzeriteEssence.GetNumUsableEssences() -> numUsableEssences: number
```

#### C_AzeriteEssence.GetPendingActivationEssence
```lua
C_AzeriteEssence.GetPendingActivationEssence() -> essenceID: number
```

#### C_AzeriteEssence.HasNeverActivatedAnyEssences
```lua
C_AzeriteEssence.HasNeverActivatedAnyEssences() -> hasNeverActivatedAnyEssences: bool
```

#### C_AzeriteEssence.HasPendingActivationEssence
```lua
C_AzeriteEssence.HasPendingActivationEssence() -> hasEssence: bool
```

#### C_AzeriteEssence.IsAtForge
```lua
C_AzeriteEssence.IsAtForge() -> isAtForge: bool
```

#### C_AzeriteEssence.SetPendingActivationEssence
```lua
C_AzeriteEssence.SetPendingActivationEssence(essenceID: number)
```
Flags: restricted, secret args only when untainted

#### C_AzeriteEssence.UnlockMilestone
```lua
C_AzeriteEssence.UnlockMilestone(milestoneID: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AZERITE_ESSENCE_ACTIVATED` | slot, essenceID | ✅ | ✅ |  |
| `AZERITE_ESSENCE_ACTIVATION_FAILED` | slot, essenceID | ✅ | ✅ |  |
| `AZERITE_ESSENCE_CHANGED` | essenceID, newRank | ✅ | ✅ |  |
| `AZERITE_ESSENCE_FORGE_CLOSE` |  | ✅ | ✅ |  |
| `AZERITE_ESSENCE_FORGE_OPEN` |  | ✅ | ✅ |  |
| `AZERITE_ESSENCE_MILESTONE_UNLOCKED` | milestoneID | ✅ | ✅ |  |
| `AZERITE_ESSENCE_UPDATE` |  | ✅ | ✅ | unique |
| `PENDING_AZERITE_ESSENCE_CHANGED` | essenceID | ✅ | ✅ |  |

## Tables (enums and structures)

### AzeriteEssenceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `name` | cstring |  |
| `rank` | number |  |
| `unlocked` | bool |  |
| `valid` | bool |  |
| `icon` | fileID |  |

### AzeriteMilestoneInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `requiredLevel` | number |  |
| `canUnlock` | bool |  |
| `unlocked` | bool |  |
| `rank` | number? |  |
| `slot` | AzeriteEssenceSlot? |  |

