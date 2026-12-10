# UnitAuras (`C_UnitAuras`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_UnitAuras.AddAuraSound(trigger, sound)` | auraSoundID | ✅ | ✅ | restricted |
| `C_UnitAuras.AddBlockedAura(unit, auraInstanceID)` |  | ✅ | ✅ |  |
| `C_UnitAuras.AddPrivateAuraAnchor(args)` | anchorID | ✅ | ✅ |  |
| `C_UnitAuras.AuraIsBigDefensive(spellID)` | isBigDefensive | ✅ | ✅ | secret args ok |
| `C_UnitAuras.AuraIsPrivate(spellID)` | isPrivate | ✅ | ✅ | secret args ok |
| `C_UnitAuras.CancelAuraByInstanceID(unit, auraInstanceID)` |  | ✅ | ✅ | restricted |
| `C_UnitAuras.ClearBlockedAuras(unit)` |  | ✅ | ✅ |  |
| `C_UnitAuras.DoesAuraHaveExpirationTime(auraInstanceUnit, auraInstanceID)` | hasExpirationTime | ✅ | ✅ | secret when aura restricted |
| `C_UnitAuras.GetAuraApplicationDisplayCount(auraInstanceUnit, auraInstanceID, minDisplayCount, [maxDisplayCount])` | count | ✅ | ✅ | secret when aura restricted |
| `C_UnitAuras.GetAuraBaseDuration(auraInstanceUnit, auraInstanceID, [spellID])` | newDuration | ✅ | ✅ | secret args ok, secret when aura restricted |
| `C_UnitAuras.GetAuraCasterGUID(auraInstanceUnit, auraInstanceID)` | casterGUID | ✅ | ✅ | secret args ok, secret when aura restricted |
| `C_UnitAuras.GetAuraDataByAuraInstanceID(unit, auraInstanceID)` | aura | ✅ | ✅ | secret when aura restricted |
| `C_UnitAuras.GetAuraDataByIndex(unit, index, [filter])` | aura | ✅ | ✅ | secret when aura restricted |
| `C_UnitAuras.GetAuraDataBySlot(unit, slot)` | aura | ✅ | ✅ | secret when aura restricted |
| `C_UnitAuras.GetAuraDataBySpellName(unit, spellName, [filter])` | aura | ✅ | ✅ | secret when aura restricted |
| `C_UnitAuras.GetAuraDispelTypeColor(auraInstanceUnit, auraInstanceID, curve)` | dispelTypeColor | ✅ | ✅ | secret when aura restricted |
| `C_UnitAuras.GetAuraDuration(auraInstanceUnit, auraInstanceID)` | duration | ✅ | ✅ |  |
| `C_UnitAuras.GetAuraSlots(unit, [filter], [maxSlots], [continuationToken])` | outContinuationToken, slots | ✅ | ✅ |  |
| `C_UnitAuras.GetBuffDataByIndex(unit, index, [filter])` | aura | ✅ | ✅ | secret when aura restricted |
| `C_UnitAuras.GetCooldownAuraBySpellID(spellID)` | cooldownSpellID | ✅ | ✅ | secret args ok |
| `C_UnitAuras.GetDebuffDataByIndex(unit, index, [filter])` | aura | ✅ | ✅ | secret when aura restricted |
| `C_UnitAuras.GetGroupBuffVisualAlerts()` | visualAlerts | ✅ | ✅ |  |
| `C_UnitAuras.GetHiddenGroupBuffs()` | spellIDs | ✅ | ✅ |  |
| `C_UnitAuras.GetPlayerAuraBySpellID(spellID)` | aura | ✅ | ✅ | secret args ok, secret when aura restricted |
| `C_UnitAuras.GetRefreshCarryOverDuration(auraInstanceUnit, auraInstanceID, [spellID])` | newDuration | ✅ | ✅ | secret args ok, secret when aura restricted |
| `C_UnitAuras.GetRefreshExtendedDuration(auraInstanceUnit, auraInstanceID, [spellID])` | newDuration | ✅ | ✅ | secret args ok, secret when aura restricted |
| `C_UnitAuras.GetUnitAuraBySpellID(unit, spellID)` | aura | ✅ | ✅ | secret args ok, secret when aura restricted |
| `C_UnitAuras.GetUnitAuraInstanceIDs(unit, filter, [maxCount], sortRule, sortDirection)` | auraInstanceIDs | ✅ | ✅ |  |
| `C_UnitAuras.GetUnitAuras(unit, filter, [maxCount], sortRule, sortDirection)` | auras | ✅ | ✅ |  |
| `C_UnitAuras.IsAuraFilteredOutByInstanceID(unit, auraInstanceID, filter)` | isFiltered | ✅ | ✅ |  |
| `C_UnitAuras.RemoveAuraSound(auraSoundID)` |  | ✅ | ✅ |  |
| `C_UnitAuras.RemovePrivateAuraAnchor(anchorID)` |  | ✅ | ✅ |  |
| `C_UnitAuras.ResetAuraDataProvider()` |  | ✅ | ✅ |  |
| `C_UnitAuras.SetGroupBuffVisualAlerts(visualAlerts)` |  | ✅ | ✅ | restricted |
| `C_UnitAuras.SetHiddenGroupBuffs(spellIDs)` |  | ✅ | ✅ | restricted |
| `C_UnitAuras.SetPrivateWarningTextAnchor(parent, [anchor])` |  | ✅ | ✅ |  |
| `C_UnitAuras.SwitchAuraDataProvider()` |  | ✅ | ✅ |  |
| `C_UnitAuras.WantsAlteredForm(unit)` | wantsAlteredForm | ✅ | ✅ |  |

### Signatures

#### C_UnitAuras.AddAuraSound
> Registers a sound for an aura event. The sound is stopped after five seconds of playback. The throttleSeconds value must be between 0 and 5 seconds, inclusive.
```lua
C_UnitAuras.AddAuraSound(trigger: UnitAuraSoundTrigger, sound: UnitAuraSoundInfo) -> auraSoundID: number?
```
Flags: restricted, secret args only when untainted

#### C_UnitAuras.AddBlockedAura
```lua
C_UnitAuras.AddBlockedAura(unit: UnitTokenRestrictedForAddOns, auraInstanceID: number)
```
Flags: secret args only when untainted

#### C_UnitAuras.AddPrivateAuraAnchor
```lua
C_UnitAuras.AddPrivateAuraAnchor(args: AddPrivateAuraAnchorArgs) -> anchorID: number?
```
Flags: secret args only when untainted

#### C_UnitAuras.AuraIsBigDefensive
```lua
C_UnitAuras.AuraIsBigDefensive(spellID: SpellIdentifier) -> isBigDefensive: bool
```
Flags: secret args ok

#### C_UnitAuras.AuraIsPrivate
```lua
C_UnitAuras.AuraIsPrivate(spellID: SpellIdentifier) -> isPrivate: bool
```
Flags: secret args ok

#### C_UnitAuras.CancelAuraByInstanceID
```lua
C_UnitAuras.CancelAuraByInstanceID(unit: UnitTokenRestrictedForAddOns, auraInstanceID: number)
```
Flags: restricted, secret args only when untainted

#### C_UnitAuras.ClearBlockedAuras
```lua
C_UnitAuras.ClearBlockedAuras(unit: UnitTokenRestrictedForAddOns)
```
Flags: secret args only when untainted

#### C_UnitAuras.DoesAuraHaveExpirationTime
> Returns true if an aura instance will expire after a certain amount of time.
```lua
C_UnitAuras.DoesAuraHaveExpirationTime(auraInstanceUnit: UnitToken, auraInstanceID: number) -> hasExpirationTime: bool
```
Flags: secret when aura restricted, secret args only when untainted

#### C_UnitAuras.GetAuraApplicationDisplayCount
> Formats a string for displaying the number of applications an aura has present.
```lua
C_UnitAuras.GetAuraApplicationDisplayCount(auraInstanceUnit: UnitToken, auraInstanceID: number, minDisplayCount: number, maxDisplayCount: number?) -> count: string
```
Flags: secret when aura restricted, secret args only when untainted

#### C_UnitAuras.GetAuraBaseDuration
> Returns the base duration of the given spell (or aura). Takes an optional spellID to use as the new duration if that cannot be derived from the aura, if that value isn't supplied the aura's spellID will be used
```lua
C_UnitAuras.GetAuraBaseDuration(auraInstanceUnit: UnitToken, auraInstanceID: number, spellID: SpellIdentifier?) -> newDuration: number?
```
Flags: secret args ok, secret when aura restricted

#### C_UnitAuras.GetAuraCasterGUID
```lua
C_UnitAuras.GetAuraCasterGUID(auraInstanceUnit: UnitToken, auraInstanceID: number) -> casterGUID: WOWGUID?
```
Flags: secret args ok, secret when aura restricted

#### C_UnitAuras.GetAuraDataByAuraInstanceID
```lua
C_UnitAuras.GetAuraDataByAuraInstanceID(unit: UnitTokenRestrictedForAddOns, auraInstanceID: number) -> aura: AuraData?
```
Flags: secret when aura restricted, secret args only when untainted

#### C_UnitAuras.GetAuraDataByIndex
```lua
C_UnitAuras.GetAuraDataByIndex(unit: UnitTokenRestrictedForAddOns, index: luaIndex, filter: AuraFilters?) -> aura: AuraData?
```
Flags: secret when aura restricted, secret args only when untainted

#### C_UnitAuras.GetAuraDataBySlot
```lua
C_UnitAuras.GetAuraDataBySlot(unit: UnitTokenRestrictedForAddOns, slot: number) -> aura: AuraData?
```
Flags: secret when aura restricted, secret args only when untainted

#### C_UnitAuras.GetAuraDataBySpellName
```lua
C_UnitAuras.GetAuraDataBySpellName(unit: UnitTokenRestrictedForAddOns, spellName: cstring, filter: AuraFilters?) -> aura: AuraData?
```
Flags: secret when aura restricted, secret args only when untainted

#### C_UnitAuras.GetAuraDispelTypeColor
> Queries the dispel type associated with an aura instance and remaps it to a color via a curve, with the dispel type ID used as the 'x' value.
```lua
C_UnitAuras.GetAuraDispelTypeColor(auraInstanceUnit: UnitToken, auraInstanceID: number, curve: LuaColorCurveObject) -> dispelTypeColor: ColorMixin
```
Flags: secret when aura restricted, secret args only when untainted

#### C_UnitAuras.GetAuraDuration
```lua
C_UnitAuras.GetAuraDuration(auraInstanceUnit: UnitToken, auraInstanceID: number) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### C_UnitAuras.GetAuraSlots
```lua
C_UnitAuras.GetAuraSlots(unit: UnitTokenRestrictedForAddOns, filter: AuraFilters?, maxSlots: number?, continuationToken: number?) -> outContinuationToken: number?, slots: number
```
Flags: secret args only when untainted

#### C_UnitAuras.GetBuffDataByIndex
```lua
C_UnitAuras.GetBuffDataByIndex(unit: UnitTokenRestrictedForAddOns, index: luaIndex, filter: AuraFilters?) -> aura: AuraData?
```
Flags: secret when aura restricted, secret args only when untainted

#### C_UnitAuras.GetCooldownAuraBySpellID
```lua
C_UnitAuras.GetCooldownAuraBySpellID(spellID: SpellIdentifier) -> cooldownSpellID: number?
```
Flags: secret args ok

#### C_UnitAuras.GetDebuffDataByIndex
```lua
C_UnitAuras.GetDebuffDataByIndex(unit: UnitTokenRestrictedForAddOns, index: luaIndex, filter: AuraFilters?) -> aura: AuraData?
```
Flags: secret when aura restricted, secret args only when untainted

#### C_UnitAuras.GetGroupBuffVisualAlerts
> Returns the alerts passed to SetGroupBuffVisualAlerts plus an entry for every linked rank spell of those group buffs.
```lua
C_UnitAuras.GetGroupBuffVisualAlerts() -> visualAlerts: GroupBuffVisualAlertInfo[]
```

#### C_UnitAuras.GetHiddenGroupBuffs
> Returns the spell IDs passed to SetHiddenGroupBuffs plus every linked rank spell of those group buffs.
```lua
C_UnitAuras.GetHiddenGroupBuffs() -> spellIDs: number[]
```

#### C_UnitAuras.GetPlayerAuraBySpellID
```lua
C_UnitAuras.GetPlayerAuraBySpellID(spellID: SpellIdentifier) -> aura: AuraData?
```
Flags: secret args ok, secret when aura restricted

#### C_UnitAuras.GetRefreshCarryOverDuration
> Returns the client-predicted amount of time that a new spellcast of the same spell would carry over to the new application of that aura. Takes an optional spellID to use as the new duration if that cannot be derived from the aura, if that value isn't supplied the aura's spellID will be used
```lua
C_UnitAuras.GetRefreshCarryOverDuration(auraInstanceUnit: UnitToken, auraInstanceID: number, spellID: SpellIdentifier?) -> newDuration: number?
```
Flags: secret args ok, secret when aura restricted

#### C_UnitAuras.GetRefreshExtendedDuration
> Returns the client-predicted new duration of this aura if it were cast again right now. Takes an optional spellID to use as the new duration if that cannot be derived from the aura, if that value isn't supplied the aura's spellID will be used
```lua
C_UnitAuras.GetRefreshExtendedDuration(auraInstanceUnit: UnitToken, auraInstanceID: number, spellID: SpellIdentifier?) -> newDuration: number?
```
Flags: secret args ok, secret when aura restricted

#### C_UnitAuras.GetUnitAuraBySpellID
> Returns the first instance of an aura on a unit matching a given spell ID. Returns nil if no such aura is found. Additionally can return nil if querying a unit that is not visible (eg. party members on other maps).
```lua
C_UnitAuras.GetUnitAuraBySpellID(unit: UnitTokenRestrictedForAddOns, spellID: SpellIdentifier) -> aura: AuraData?
```
Flags: secret args ok, secret when aura restricted

#### C_UnitAuras.GetUnitAuraInstanceIDs
```lua
C_UnitAuras.GetUnitAuraInstanceIDs(unit: UnitTokenRestrictedForAddOns, filter: AuraFilters, maxCount: number?, sortRule: UnitAuraSortRule, sortDirection: UnitAuraSortDirection) -> auraInstanceIDs: number[]
```
Flags: secret args only when untainted

#### C_UnitAuras.GetUnitAuras
```lua
C_UnitAuras.GetUnitAuras(unit: UnitTokenRestrictedForAddOns, filter: AuraFilters, maxCount: number?, sortRule: UnitAuraSortRule, sortDirection: UnitAuraSortDirection) -> auras: AuraData[]
```
Flags: secret args only when untainted

#### C_UnitAuras.IsAuraFilteredOutByInstanceID
```lua
C_UnitAuras.IsAuraFilteredOutByInstanceID(unit: UnitTokenRestrictedForAddOns, auraInstanceID: number, filter: AuraFilters) -> isFiltered: bool
```
Flags: secret args only when untainted

#### C_UnitAuras.RemoveAuraSound
```lua
C_UnitAuras.RemoveAuraSound(auraSoundID: number)
```
Flags: secret args only when untainted

#### C_UnitAuras.RemovePrivateAuraAnchor
```lua
C_UnitAuras.RemovePrivateAuraAnchor(anchorID: number)
```
Flags: secret args only when untainted

#### C_UnitAuras.ResetAuraDataProvider
```lua
C_UnitAuras.ResetAuraDataProvider()
```

#### C_UnitAuras.SetGroupBuffVisualAlerts
```lua
C_UnitAuras.SetGroupBuffVisualAlerts(visualAlerts: GroupBuffVisualAlertInfo[])
```
Flags: restricted, secret args only when untainted

#### C_UnitAuras.SetHiddenGroupBuffs
```lua
C_UnitAuras.SetHiddenGroupBuffs(spellIDs: number[])
```
Flags: restricted, secret args only when untainted

#### C_UnitAuras.SetPrivateWarningTextAnchor
```lua
C_UnitAuras.SetPrivateWarningTextAnchor(parent: SimpleFrame, anchor: AnchorBinding?)
```
Flags: secret args only when untainted

#### C_UnitAuras.SwitchAuraDataProvider
```lua
C_UnitAuras.SwitchAuraDataProvider()
```

#### C_UnitAuras.WantsAlteredForm
```lua
C_UnitAuras.WantsAlteredForm(unit: UnitToken) -> wantsAlteredForm: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AURA_DATA_PROVIDER_SWITCH` | useRealDataProvider | ✅ | ✅ |  |
| `GROUP_BUFF_VISUAL_ALERTS_CHANGED` | visualAlerts | ✅ | ✅ |  |
| `HIDDEN_GROUP_BUFFS_CHANGED` | spellIDs | ✅ | ✅ |  |
| `UNIT_AURA` | unitTarget, updateInfo | ✅ | ✅ |  |
| `UNIT_AURA_BLOCKED` | unitTarget, auraInstanceID | ✅ | ✅ |  |
| `UNIT_AURA_BLOCK_LIST_CLEARED` | unitTarget | ✅ | ✅ |  |

