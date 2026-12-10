# SpellBook (`C_SpellBook`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SpellBook.AbortSpellIntro(spellID)` |  | ✅ | ✅ |  |
| `C_SpellBook.CastSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank, targetSelf)` |  | ✅ | ✅ |  |
| `C_SpellBook.ContainsAnyDisenchantSpell()` | contains | ✅ | ✅ |  |
| `C_SpellBook.FindBaseSpellByID(spellID)` | baseSpellID | ✅ | ✅ |  |
| `C_SpellBook.FindFlyoutSlotBySpellID(spellID)` | flyoutSlot | ✅ | ✅ |  |
| `C_SpellBook.FindSpellBookSlotForSpell(spellIdentifier, includeHidden, includeFlyouts, includeFutureSpells, includeOffSpec)` | spellBookItemSlotIndex, spellBookItemSpellBank | ✅ | ✅ |  |
| `C_SpellBook.FindSpellOverrideByID(spellID)` | overrideSpellID | ✅ | ✅ |  |
| `C_SpellBook.GetClassSkillLineInfo()` | skillLineInfo | ✅ | ✅ |  |
| `C_SpellBook.GetCurrentLevelSpells(level)` | spellIDs | ✅ | ✅ |  |
| `C_SpellBook.GetNumSpellBookSkillLines()` | numSpellBookSkillLines | ✅ | ✅ |  |
| `C_SpellBook.GetSkillLineIndexByID(skillLineID)` | skillIndex | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemAutoCast(spellBookItemSlotIndex, spellBookItemSpellBank)` | autoCastAllowed, autoCastEnabled | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemCastCount(spellBookItemSlotIndex, spellBookItemSpellBank)` | castCount | ✅ | ✅ | secret when cooldowns restricted |
| `C_SpellBook.GetSpellBookItemChargeDuration(spellBookItemSlotIndex, spellBookItemSpellBank)` | duration | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemCharges(spellBookItemSlotIndex, spellBookItemSpellBank)` | chargeInfo | ✅ | ✅ | secret when cooldowns restricted |
| `C_SpellBook.GetSpellBookItemCooldown(spellBookItemSlotIndex, spellBookItemSpellBank)` | spellCooldownInfo | ✅ | ✅ | secret when cooldowns restricted |
| `C_SpellBook.GetSpellBookItemCooldownDuration(spellBookItemSlotIndex, spellBookItemSpellBank, ignoreGCD)` | duration | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemDescription(spellBookItemSlotIndex, spellBookItemSpellBank)` | description | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemInfo(spellBookItemSlotIndex, spellBookItemSpellBank)` | spellBookItemInfo | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemLevelLearned(spellBookItemSlotIndex, spellBookItemSpellBank)` | levelLearned | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemLink(spellBookItemSlotIndex, spellBookItemSpellBank, [glyphID])` | spellLink | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemLossOfControlCooldownDuration(spellBookItemSlotIndex, spellBookItemSpellBank)` | duration | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemLossOfControlCooldownInfo(spellBookItemSlotIndex, spellBookItemSpellBank)` | lossOfControlInfo | ✅ | ✅ | secret when cooldowns restricted |
| `C_SpellBook.GetSpellBookItemName(spellBookItemSlotIndex, spellBookItemSpellBank)` | name, subName | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemPowerCost(spellBookItemSlotIndex, spellBookItemSpellBank)` | powerCosts | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemSkillLineIndex(spellBookItemSlotIndex, spellBookItemSpellBank)` | skillLineIndex | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemTexture(spellBookItemSlotIndex, spellBookItemSpellBank)` | iconID | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemTradeSkillLink(spellBookItemSlotIndex, spellBookItemSpellBank)` | spellLink | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookItemType(spellBookItemSlotIndex, spellBookItemSpellBank)` | itemType, actionID, spellID | ✅ | ✅ |  |
| `C_SpellBook.GetSpellBookSkillLineInfo(skillLineIndex)` | skillLineInfo | ✅ | ✅ |  |
| `C_SpellBook.HasPetSpells()` | numPetSpells, petNameToken | ✅ | ✅ |  |
| `C_SpellBook.IsAutoAttackSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)` | isAutoAttack | ✅ | ✅ |  |
| `C_SpellBook.IsClassTalentSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)` | isClassTalent | ✅ | ✅ |  |
| `C_SpellBook.IsPvPTalentSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)` | isPvPTalent | ✅ | ✅ |  |
| `C_SpellBook.IsRangedAutoAttackSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)` | isRangedAutoAttack | ✅ | ✅ |  |
| `C_SpellBook.IsSpellBookItemHarmful(spellBookItemSlotIndex, spellBookItemSpellBank)` | isHarmful | ✅ | ✅ |  |
| `C_SpellBook.IsSpellBookItemHelpful(spellBookItemSlotIndex, spellBookItemSpellBank)` | isHelpful | ✅ | ✅ |  |
| `C_SpellBook.IsSpellBookItemInRange(spellBookItemSlotIndex, spellBookItemSpellBank, [targetUnit])` | inRange | ✅ | ✅ |  |
| `C_SpellBook.IsSpellBookItemLooseFlyoutMember(spellBookItemSlotIndex, spellBookItemSpellBank)` | isFlyoutMember | ✅ | ✅ |  |
| `C_SpellBook.IsSpellBookItemLowRank(spellBookItemSlotIndex, spellBookItemSpellBank)` | isLowRank | ✅ | ✅ |  |
| `C_SpellBook.IsSpellBookItemOffSpec(spellBookItemSlotIndex, spellBookItemSpellBank)` | isOffSpec | ✅ | ✅ |  |
| `C_SpellBook.IsSpellBookItemPassive(spellBookItemSlotIndex, spellBookItemSpellBank)` | isPassive | ✅ | ✅ |  |
| `C_SpellBook.IsSpellBookItemUsable(spellBookItemSlotIndex, spellBookItemSpellBank)` | isUsable, insufficientPower | ✅ | ✅ |  |
| `C_SpellBook.IsSpellInSpellBook(spellID, spellBank, includeOverrides)` | isInSpellBook | ✅ | ✅ |  |
| `C_SpellBook.IsSpellKnown(spellID, spellBank)` | isKnown | ✅ | ✅ |  |
| `C_SpellBook.IsSpellKnownOrInSpellBook(spellID, spellBank, includeOverrides)` | isKnownOrInSpellBook | ✅ | ✅ |  |
| `C_SpellBook.PickupSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)` |  | ✅ | ✅ |  |
| `C_SpellBook.SetBarSlotFromIntro(spellID, slotIndex)` |  | ✅ | ✅ |  |
| `C_SpellBook.SetSpellBookItemAutoCastEnabled(spellBookItemSlotIndex, spellBookItemSpellBank, enabled)` |  | ✅ | ✅ |  |
| `C_SpellBook.SpellBookItemHasRange(spellBookItemSlotIndex, spellBookItemSpellBank)` | hasRange | ✅ | ✅ |  |
| `C_SpellBook.ToggleSpellBookItemAutoCast(spellBookItemSlotIndex, spellBookItemSpellBank)` |  | ✅ | ✅ |  |

### Signatures

#### C_SpellBook.AbortSpellIntro
```lua
C_SpellBook.AbortSpellIntro(spellID: number)
```
Flags: secret args only when untainted

#### C_SpellBook.CastSpellBookItem
```lua
C_SpellBook.CastSpellBookItem(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank, targetSelf: bool)
```
Flags: secret args only when untainted

#### C_SpellBook.ContainsAnyDisenchantSpell
> Returns true if player knows any Disenchant spells
```lua
C_SpellBook.ContainsAnyDisenchantSpell() -> contains: bool
```

#### C_SpellBook.FindBaseSpellByID
```lua
C_SpellBook.FindBaseSpellByID(spellID: number) -> baseSpellID: number?
```
Flags: secret args only when untainted

#### C_SpellBook.FindFlyoutSlotBySpellID
```lua
C_SpellBook.FindFlyoutSlotBySpellID(spellID: number) -> flyoutSlot: luaIndex
```
Flags: secret args only when untainted

#### C_SpellBook.FindSpellBookSlotForSpell
> If found, returns the first slot position of a SpellBookItem matching the specified spell and criteria
```lua
C_SpellBook.FindSpellBookSlotForSpell(spellIdentifier: SpellIdentifier, includeHidden: bool, includeFlyouts: bool, includeFutureSpells: bool, includeOffSpec: bool) -> spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank
```
Flags: secret args only when untainted

#### C_SpellBook.FindSpellOverrideByID
```lua
C_SpellBook.FindSpellOverrideByID(spellID: number) -> overrideSpellID: number?
```
Flags: secret args only when untainted

#### C_SpellBook.GetClassSkillLineInfo
```lua
C_SpellBook.GetClassSkillLineInfo() -> skillLineInfo: SpellBookSkillLineInfo
```

#### C_SpellBook.GetCurrentLevelSpells
> Returns general, class, and active spec spells that are learned at the specified level
```lua
C_SpellBook.GetCurrentLevelSpells(level: number) -> spellIDs: number[]
```
Flags: secret args only when untainted

#### C_SpellBook.GetNumSpellBookSkillLines
```lua
C_SpellBook.GetNumSpellBookSkillLines() -> numSpellBookSkillLines: number
```

#### C_SpellBook.GetSkillLineIndexByID
```lua
C_SpellBook.GetSkillLineIndexByID(skillLineID: number) -> skillIndex: luaIndex?
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemAutoCast
> Returns nothing if item doesn't exist or isn't a spell
```lua
C_SpellBook.GetSpellBookItemAutoCast(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> autoCastAllowed: bool, autoCastEnabled: bool
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemCastCount
> Returns number of times a SpellBookItem can be cast, typically based on availability of things like required reagent items; Always returns 0 if item is not found or is not a spell
```lua
C_SpellBook.GetSpellBookItemCastCount(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> castCount: number
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_SpellBook.GetSpellBookItemChargeDuration
> Returns a duration object describing the active recharge time for a spellbook item.
```lua
C_SpellBook.GetSpellBookItemChargeDuration(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemCharges
> Returns a table of info about the charges of a charge-accumulating SpellBookItem; May return nil if item is not found or is not charge-based
```lua
C_SpellBook.GetSpellBookItemCharges(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> chargeInfo: SpellChargeInfo
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_SpellBook.GetSpellBookItemCooldown
> Returns nil if item doesn't exist or if this kind of item doesn't display cooldowns (ex: future or offspec spells)
```lua
C_SpellBook.GetSpellBookItemCooldown(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> spellCooldownInfo: SpellCooldownInfo
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_SpellBook.GetSpellBookItemCooldownDuration
> Returns a duration object describing the active cooldown duration for a spellbook item.
```lua
C_SpellBook.GetSpellBookItemCooldownDuration(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank, ignoreGCD: bool) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemDescription
```lua
C_SpellBook.GetSpellBookItemDescription(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> description: string
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemInfo
```lua
C_SpellBook.GetSpellBookItemInfo(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> spellBookItemInfo: SpellBookItemInfo
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemLevelLearned
> Returns the level the spell is learned at; May return a different value if the player is currently Level Linked with another player; Returns 0 if item is not a Spell
```lua
C_SpellBook.GetSpellBookItemLevelLearned(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> levelLearned: number
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemLink
```lua
C_SpellBook.GetSpellBookItemLink(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank, glyphID: number?) -> spellLink: string
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemLossOfControlCooldownDuration
> Returns a duration object describing the active loss of control cooldown duration for a spellbook item.
```lua
C_SpellBook.GetSpellBookItemLossOfControlCooldownDuration(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemLossOfControlCooldownInfo
> Returns nil if item doesn't exist or if this kind of item doesn't display cooldowns (ex: future or offspec spells)
```lua
C_SpellBook.GetSpellBookItemLossOfControlCooldownInfo(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> lossOfControlInfo: SpellLossOfControlInfo
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_SpellBook.GetSpellBookItemName
```lua
C_SpellBook.GetSpellBookItemName(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> name: string, subName: string
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemPowerCost
> Returns a table containing one or more SpellPowerCostInfos, one for each power type a SpellBookItem costs; May return nil if item is not found or has no resource costs
```lua
C_SpellBook.GetSpellBookItemPowerCost(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> powerCosts: SpellPowerCostInfo[]
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemSkillLineIndex
> Get the index of the SkillLine this SpellBookItem is part of
```lua
C_SpellBook.GetSpellBookItemSkillLineIndex(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> skillLineIndex: luaIndex?
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemTexture
```lua
C_SpellBook.GetSpellBookItemTexture(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> iconID: fileID
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemTradeSkillLink
> Returns nil if SpellBookItem is not associated with a trade skill
```lua
C_SpellBook.GetSpellBookItemTradeSkillLink(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> spellLink: string
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookItemType
```lua
C_SpellBook.GetSpellBookItemType(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> itemType: SpellBookItemType, actionID: number, spellID: number?
```
Flags: secret args only when untainted

#### C_SpellBook.GetSpellBookSkillLineInfo
```lua
C_SpellBook.GetSpellBookSkillLineInfo(skillLineIndex: luaIndex) -> skillLineInfo: SpellBookSkillLineInfo
```
Flags: secret args only when untainted

#### C_SpellBook.HasPetSpells
> Returns nothing if player has no pet spells
```lua
C_SpellBook.HasPetSpells() -> numPetSpells: number, petNameToken: string
```

#### C_SpellBook.IsAutoAttackSpellBookItem
> Returns true if the SpellBookItem is the player's melee Auto Attack spell
```lua
C_SpellBook.IsAutoAttackSpellBookItem(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isAutoAttack: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsClassTalentSpellBookItem
> Returns true if the SpellBookItem comes from a Class Talent
```lua
C_SpellBook.IsClassTalentSpellBookItem(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isClassTalent: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsPvPTalentSpellBookItem
> Returns true if the SpellBookItem comes from a PvP Talent
```lua
C_SpellBook.IsPvPTalentSpellBookItem(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isPvPTalent: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsRangedAutoAttackSpellBookItem
> Returns true if the SpellBookItem is the player's ranged Auto Attack spell (ex: Shoot, Auto Shot, etc)
```lua
C_SpellBook.IsRangedAutoAttackSpellBookItem(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isRangedAutoAttack: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellBookItemHarmful
> Returns true if the SpellBookIem can be cast on hostile targets
```lua
C_SpellBook.IsSpellBookItemHarmful(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isHarmful: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellBookItemHelpful
> Returns true if the SpellBookIem can be cast on the player or other friendly targets
```lua
C_SpellBook.IsSpellBookItemHelpful(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isHelpful: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellBookItemInRange
> Returns true if the current target is within range of the SpellBookIem; False if out of range; Nil if range check was invalid
```lua
C_SpellBook.IsSpellBookItemInRange(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank, targetUnit: UnitToken?) -> inRange: bool?
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellBookItemLooseFlyoutMember
> Returns true if the SpellBookItem is represented in a Flyout.
```lua
C_SpellBook.IsSpellBookItemLooseFlyoutMember(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isFlyoutMember: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellBookItemLowRank
> Returns true if the SpellBookItem is a lower rank of a known higher rank spell.  Returns false if there is only a single rank or it is the highest rank known.
```lua
C_SpellBook.IsSpellBookItemLowRank(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isLowRank: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellBookItemOffSpec
> Returns true if the SpellBookItem belongs to a non-active class specialization
```lua
C_SpellBook.IsSpellBookItemOffSpec(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isOffSpec: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellBookItemPassive
> Returns true if the SpellBookItem is a passive spell; Will always return false if it is not a spell
```lua
C_SpellBook.IsSpellBookItemPassive(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isPassive: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellBookItemUsable
> Returns whether the SpellBookIem is currently castable; Typically based on things like learned status, required resources, etc
```lua
C_SpellBook.IsSpellBookItemUsable(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isUsable: bool, insufficientPower: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellInSpellBook
> Returns true if a spell should be found in the spellbook. This function can also return true for spells that aren't known, such as override spells granted by an aura linked to class talents
```lua
C_SpellBook.IsSpellInSpellBook(spellID: number, spellBank: SpellBookSpellBank, includeOverrides: bool) -> isInSpellBook: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellKnown
> Returns true if a player knows a spell. This function can also return true for spells that aren't in the spellbook, such as temporarily-granted abilities
```lua
C_SpellBook.IsSpellKnown(spellID: number, spellBank: SpellBookSpellBank) -> isKnown: bool
```
Flags: secret args only when untainted

#### C_SpellBook.IsSpellKnownOrInSpellBook
> Returns true if a spell is considered to be known or present in the spellbook
```lua
C_SpellBook.IsSpellKnownOrInSpellBook(spellID: number, spellBank: SpellBookSpellBank, includeOverrides: bool) -> isKnownOrInSpellBook: bool
```
Flags: secret args only when untainted

#### C_SpellBook.PickupSpellBookItem
```lua
C_SpellBook.PickupSpellBookItem(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank)
```
Flags: secret args only when untainted

#### C_SpellBook.SetBarSlotFromIntro
```lua
C_SpellBook.SetBarSlotFromIntro(spellID: number, slotIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_SpellBook.SetSpellBookItemAutoCastEnabled
```lua
C_SpellBook.SetSpellBookItemAutoCastEnabled(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank, enabled: bool)
```
Flags: secret args only when untainted

#### C_SpellBook.SpellBookItemHasRange
> Returns true if the SpellBookIem has a min and/or max range greater than 0; Will always return false if it is not a spell
```lua
C_SpellBook.SpellBookItemHasRange(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> hasRange: bool
```
Flags: secret args only when untainted

#### C_SpellBook.ToggleSpellBookItemAutoCast
```lua
C_SpellBook.ToggleSpellBookItemAutoCast(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CURRENT_SPELL_CAST_CHANGED` | cancelledCast | ✅ | ✅ |  |
| `LEARNED_SPELL_IN_SKILL_LINE` | spellID, skillLineIndex, isGuildPerkSpell | ✅ | ✅ |  |
| `MAX_SPELL_START_RECOVERY_OFFSET_CHANGED` | clampedNewQueueWindowMs | ✅ | ✅ |  |
| `PLAYER_TOTEM_UPDATE` | totemSlot | ✅ | ✅ |  |
| `SPELLS_CHANGED` |  | ✅ | ✅ | unique |
| `SPELL_FLYOUT_UPDATE` | flyoutID, spellID, isLearned | ✅ | ✅ | unique |
| `SPELL_PUSHED_TO_ACTIONBAR` | spellID, slot, page | ✅ | ✅ |  |
| `SPELL_PUSHED_TO_FLYOUT_ON_ACTIONBAR` | spellID, flyoutSlot, flyoutPage | ✅ | ✅ |  |
| `SPELL_UPDATE_CHARGES` |  | ✅ | ✅ | unique |
| `SPELL_UPDATE_COOLDOWN` | spellID, baseSpellID, category, startRecoveryCategory, itemID | ✅ | ✅ | unique |
| `SPELL_UPDATE_ICON` | spellID | ✅ | ✅ | unique |
| `SPELL_UPDATE_USABLE` |  | ✅ | ✅ | unique |
| `SPELL_UPDATE_USES` | spellID, baseSpellID | ✅ | ✅ | unique |
| `START_AUTOREPEAT_SPELL` |  | ✅ | ✅ |  |
| `STOP_AUTOREPEAT_SPELL` |  | ✅ | ✅ |  |
| `UPDATE_SHAPESHIFT_COOLDOWN` |  | ✅ | ✅ | unique |
| `UPDATE_SHAPESHIFT_FORM` |  | ✅ | ✅ |  |
| `UPDATE_SHAPESHIFT_FORMS` |  | ✅ | ✅ | unique |
| `UPDATE_SHAPESHIFT_USABLE` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### SpellBookItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `actionID` | number | Represents a base spellID for spells, flyoutID for flyouts, or petActionID for pet actions |
| `spellID` | number? | May be nil if item is not a spell; Will be the overriding spellID if spell is overriden, otherwise will match actionID |
| `itemType` | SpellBookItemType |  |
| `name` | string |  |
| `subName` | string | May be empty if flyout, or if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |
| `iconID` | fileID |  |
| `isPassive` | bool | True if the item is a passive spell; Will always be false if it is not a spell |
| `isOffSpec` | bool | True if the item belongs to a non-active specialization |
| `skillLineIndex` | luaIndex? | Index of the SkillLine this SpellBookItem is part of; Nil this SpellBookItem isn't part of a SkillLine |

### SpellBookSkillLineInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `iconID` | fileID |  |
| `itemIndexOffset` | number | This value + 1 is the first Spell Book Item slotIndex within this skill line |
| `numSpellBookItems` | number |  |
| `isGuild` | bool |  |
| `shouldHide` | bool |  |
| `specID` | number? | Will be nil if this skill line is not associated with a specialization |
| `offSpecID` | number? | Will be nil if this skill line is not associated with a non-active specialization |

