# Spell (`C_Spell`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Spell.CancelAutoRepeatSpell()` | wasCancelled | ✅ | ✅ | restricted |
| `C_Spell.CancelItemTempEnchantment(weaponSlot, enchantmentType)` |  | ✅ | ✅ | restricted |
| `C_Spell.CancelSpellByID(spellID)` |  | ✅ | ✅ | restricted |
| `C_Spell.DoesSpellExist(spellIdentifier)` | spellExists | ✅ | ✅ |  |
| `C_Spell.EnableSpellRangeCheck(spellIdentifier, enable)` |  | ✅ | ✅ |  |
| `C_Spell.GetAuraStatChanges(spellID)` | healthChange, powerTypeChanges, statAuraChanges | ✅ | ⚠️ differs |  |
| `C_Spell.GetBaseSpell(spellIdentifier, spec)` | baseSpellID | ✅ | ✅ | secret args ok |
| `C_Spell.GetConfirmationPromptHideOnEscape(spellID)` | hideOnEscape | ✅ | ❌ |  |
| `C_Spell.GetDeadlyDebuffInfo(spellIdentifier)` | deadlyDebuffInfo | ✅ | ✅ | secret args ok |
| `C_Spell.GetItemCooldown(itemID)` | spellCooldownInfo | ✅ | ✅ | secret args ok |
| `C_Spell.GetItemModifiedAppearancesApplied(spellID)` | itemModifiedAppearanceIDs | ✅ | ✅ |  |
| `C_Spell.GetLastCategoryCooldownSource(spellCategory)` | spellID, itemID | ✅ | ✅ | secret args ok, secret when cooldowns restricted |
| `C_Spell.GetMawPowerLinkBySpellID(spellID)` | link | ✅ | ✅ | secret args ok |
| `C_Spell.GetMawPowerRarityInfoBySpellID(spellID)` | rarityID, rarityBorderAtlas | ✅ | ✅ | secret args ok |
| `C_Spell.GetOverrideSpell(spellIdentifier, spec, onlyKnown, ignoreOverrideSpellID)` | overrideSpellID | ✅ | ✅ |  |
| `C_Spell.GetSchoolString(schoolMask)` | result | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellAutoCast(spellIdentifier)` | autoCastAllowed, autoCastEnabled | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellCastCount(spellIdentifier)` | castCount | ✅ | ✅ | secret args ok, secret when cooldowns restricted |
| `C_Spell.GetSpellChargeDuration(spellIdentifier)` | duration | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellCharges(spellIdentifier)` | chargeInfo | ✅ | ✅ | secret args ok, secret when cooldowns restricted |
| `C_Spell.GetSpellCooldown(spellIdentifier)` | spellCooldownInfo | ✅ | ✅ | secret args ok, secret when cooldowns restricted |
| `C_Spell.GetSpellCooldownDuration(spellIdentifier, ignoreGCD)` | duration | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellDescription(spellIdentifier)` | description | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellDescriptionForItemLocation(spellIdentifier, itemLocation)` | description | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellDisplayCount(spellIdentifier, maxDisplayCount, replacementString)` | displayCount | ✅ | ✅ | secret when cooldowns restricted |
| `C_Spell.GetSpellIDForSpellIdentifier(spellIdentifier)` | spellID | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellInfo(spellIdentifier)` | spellInfo | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellLevelLearned(spellIdentifier)` | levelLearned | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellLink(spellIdentifier, [glyphID])` | spellLink | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellLossOfControlCooldownDuration(spellIdentifier)` | duration | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellLossOfControlCooldownInfo(spellIdentifier)` | lossOfControlInfo | ✅ | ✅ | secret args ok, secret when cooldowns restricted |
| `C_Spell.GetSpellMaxCumulativeAuraApplications(spellID)` | cumulativeAura | ✅ | ✅ | secret args ok, secret when aura restricted |
| `C_Spell.GetSpellName(spellIdentifier)` | name | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellPowerCost(spellIdentifier)` | powerCosts | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellQueueWindow()` | result | ✅ | ✅ |  |
| `C_Spell.GetSpellSkillLineAbilityRank(spellIdentifier)` | rank | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellSubtext(spellIdentifier)` | subtext | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellTexture(spellIdentifier)` | iconID, originalIconID, conditionalIconID | ✅ | ✅ | secret args ok |
| `C_Spell.GetSpellTradeSkillLink(spellIdentifier)` | spellLink | ✅ | ✅ | secret args ok |
| `C_Spell.GetTargetSpellID()` | spellID | ✅ | ✅ |  |
| `C_Spell.GetVisibilityInfo(spellID, visibilityType)` | hasCustom, alwaysShowMine, showForMySpec | ✅ | ✅ |  |
| `C_Spell.IsActiveSpell(spellIdentifier, [targetUnit])` | isActiveSpell | ✅ | ✅ | secret args ok, secret when unit identity restricted, secret when aura restricted |
| `C_Spell.IsAutoAttackSpell(spellIdentifier)` | isAutoAttack | ✅ | ✅ | secret args ok |
| `C_Spell.IsAutoRepeatSpell(spellIdentifier)` | isAutoRepeat | ✅ | ✅ | secret args ok |
| `C_Spell.IsClassTalentSpell(spellIdentifier)` | isAutoRepeat | ✅ | ✅ | secret args ok |
| `C_Spell.IsConsumableSpell(spellIdentifier)` | consumable | ✅ | ✅ | secret args ok |
| `C_Spell.IsCurrentSpell(spellIdentifier)` | isCurrentSpell | ✅ | ✅ | secret args ok |
| `C_Spell.IsExternalDefensive(spellID)` | isExternalDefensive | ✅ | ✅ |  |
| `C_Spell.IsPressHoldReleaseSpell(spellIdentifier)` | isPressHoldRelease | ✅ | ✅ | secret args ok |
| `C_Spell.IsPriorityAura(spellID)` | isHighPriority | ✅ | ✅ |  |
| `C_Spell.IsPvPTalentSpell(spellIdentifier)` | isAutoRepeat | ✅ | ✅ | secret args ok |
| `C_Spell.IsRangedAutoAttackSpell(spellIdentifier)` | isRangedAutoAttack | ✅ | ✅ | secret args ok |
| `C_Spell.IsSelfBuff(spellID)` | hasSelfEffectsOnly | ✅ | ✅ |  |
| `C_Spell.IsSpellCrowdControl(spellIdentifier)` | isCrowdControl | ✅ | ✅ |  |
| `C_Spell.IsSpellDataCached(spellIdentifier)` | isCached | ✅ | ✅ |  |
| `C_Spell.IsSpellDisabled(spellIdentifier)` | disabled | ✅ | ✅ | secret args ok |
| `C_Spell.IsSpellHarmful(spellIdentifier)` | isHarmful | ✅ | ✅ | secret args ok |
| `C_Spell.IsSpellHelpful(spellIdentifier)` | isHelpful | ✅ | ✅ | secret args ok |
| `C_Spell.IsSpellImportant(spellIdentifier)` | isImportant | ✅ | ✅ | secret args ok |
| `C_Spell.IsSpellInRange(spellIdentifier, [targetUnit])` | inRange | ✅ | ✅ | secret args ok |
| `C_Spell.IsSpellPassive(spellIdentifier)` | isPassive | ✅ | ✅ | secret args ok |
| `C_Spell.IsSpellUsable(spellIdentifier)` | isUsable, insufficientPower | ✅ | ✅ | secret args ok |
| `C_Spell.PickupSpell(spellIdentifier)` |  | ✅ | ✅ |  |
| `C_Spell.PlaceTargetingSpellAtCursor()` |  | ✅ | ✅ | restricted |
| `C_Spell.RequestLoadSpellData(spellIdentifier)` |  | ✅ | ✅ |  |
| `C_Spell.SetSpellAutoCastEnabled(spellIdentifier, enabled)` |  | ✅ | ✅ |  |
| `C_Spell.SpellHasRange(spellIdentifier)` | hasRange | ✅ | ✅ | secret args ok |
| `C_Spell.TargetSpellChecksItemCondition()` | result | ✅ | ✅ |  |
| `C_Spell.TargetSpellIsEnchanting()` | isEnchanting | ✅ | ✅ |  |
| `C_Spell.TargetSpellJumpsUpgradeTrack()` | jumpsUpgradeTrack | ✅ | ✅ |  |
| `C_Spell.TargetSpellReplacesBonusTree()` | result | ✅ | ✅ |  |
| `C_Spell.ToggleSpellAutoCast(spellIdentifier)` |  | ✅ | ✅ |  |

### Signatures

#### C_Spell.CancelAutoRepeatSpell
> Cancels the player's active auto repeat spell, if any
```lua
C_Spell.CancelAutoRepeatSpell() -> wasCancelled: bool
```
Flags: restricted

#### C_Spell.CancelItemTempEnchantment
> Cancel a temporary enchantment on an item
```lua
C_Spell.CancelItemTempEnchantment(weaponSlot: WeaponSlot, enchantmentType: ItemEnchantType)
```
Flags: restricted, secret args only when untainted

#### C_Spell.CancelSpellByID
```lua
C_Spell.CancelSpellByID(spellID: number)
```
Flags: restricted, secret args only when untainted

#### C_Spell.DoesSpellExist
> Returns true if the spell exists, regardless of whether the player has learned it
```lua
C_Spell.DoesSpellExist(spellIdentifier: SpellIdentifier) -> spellExists: bool
```
Flags: secret args only when untainted

#### C_Spell.EnableSpellRangeCheck
> Used in conjunction with SpellRangeCheckUpdate to inform the UI when a spell goes in or out of range with the current target.
```lua
C_Spell.EnableSpellRangeCheck(spellIdentifier: SpellIdentifier, enable: bool)
```
Flags: secret args only when untainted

#### C_Spell.GetAuraStatChanges
```lua
C_Spell.GetAuraStatChanges(spellID: number) -> healthChange: number, powerTypeChanges: PowerTypeChange[], statAuraChanges: StatAuraChangeInfo?
```
Forever signature differs:
```lua
C_Spell.GetAuraStatChanges(spellID: number) -> healthChange: number, powerTypeChanges: PowerTypeChange[]
```
Flags: secret args only when untainted

#### C_Spell.GetBaseSpell
```lua
C_Spell.GetBaseSpell(spellIdentifier: SpellIdentifier, spec: number) -> baseSpellID: number
```
Flags: secret args ok

#### C_Spell.GetConfirmationPromptHideOnEscape
> Returns true if a confirmation prompt aura should be hidden when players press the escape key.
```lua
C_Spell.GetConfirmationPromptHideOnEscape(spellID: number) -> hideOnEscape: bool
```
Not in Forever.
Flags: secret args only when untainted

#### C_Spell.GetDeadlyDebuffInfo
```lua
C_Spell.GetDeadlyDebuffInfo(spellIdentifier: SpellIdentifier) -> deadlyDebuffInfo: DeadlyDebuffInfo
```
Flags: secret args ok

#### C_Spell.GetItemCooldown
> Returns nil if the item is not found or on cooldown
```lua
C_Spell.GetItemCooldown(itemID: number) -> spellCooldownInfo: SpellCooldownInfo
```
Flags: secret args ok

#### C_Spell.GetItemModifiedAppearancesApplied
```lua
C_Spell.GetItemModifiedAppearancesApplied(spellID: number) -> itemModifiedAppearanceIDs: number[]
```
Flags: secret args only when untainted

#### C_Spell.GetLastCategoryCooldownSource
> Searches for the most recent spellID and itemID that started a cooldown in this category
```lua
C_Spell.GetLastCategoryCooldownSource(spellCategory: number) -> spellID: number?, itemID: number?
```
Flags: secret args ok, secret when cooldowns restricted

#### C_Spell.GetMawPowerLinkBySpellID
```lua
C_Spell.GetMawPowerLinkBySpellID(spellID: SpellIdentifier) -> link: cstring
```
Flags: secret args ok

#### C_Spell.GetMawPowerRarityInfoBySpellID
```lua
C_Spell.GetMawPowerRarityInfoBySpellID(spellID: SpellIdentifier) -> rarityID: number, rarityBorderAtlas: textureAtlas
```
Flags: secret args ok

#### C_Spell.GetOverrideSpell
```lua
C_Spell.GetOverrideSpell(spellIdentifier: SpellIdentifier, spec: number, onlyKnown: bool, ignoreOverrideSpellID: number) -> overrideSpellID: number
```
Flags: secret args only when untainted

#### C_Spell.GetSchoolString
```lua
C_Spell.GetSchoolString(schoolMask: number) -> result: cstring
```
Flags: secret args ok

#### C_Spell.GetSpellAutoCast
> Returns nil if spell is not found
```lua
C_Spell.GetSpellAutoCast(spellIdentifier: SpellIdentifier) -> autoCastAllowed: bool, autoCastEnabled: bool
```
Flags: secret args ok

#### C_Spell.GetSpellCastCount
> Returns number of times a spell can be cast, typically based on availability of things like required reagent items; Returns 0 if spell is not found
```lua
C_Spell.GetSpellCastCount(spellIdentifier: SpellIdentifier) -> castCount: number
```
Flags: secret args ok, secret when cooldowns restricted

#### C_Spell.GetSpellChargeDuration
> Returns a duration object describing the active recharge time for a spell.
```lua
C_Spell.GetSpellChargeDuration(spellIdentifier: SpellIdentifier) -> duration: LuaDurationObject
```
Flags: secret args ok

#### C_Spell.GetSpellCharges
> Returns a table of info about the charges of a charge-accumulating spell; May return nil if spell is not found or is not charge-based
```lua
C_Spell.GetSpellCharges(spellIdentifier: SpellIdentifier) -> chargeInfo: SpellChargeInfo
```
Flags: secret args ok, secret when cooldowns restricted

#### C_Spell.GetSpellCooldown
> Returns nil if spell is not found
```lua
C_Spell.GetSpellCooldown(spellIdentifier: SpellIdentifier) -> spellCooldownInfo: SpellCooldownInfo
```
Flags: secret args ok, secret when cooldowns restricted

#### C_Spell.GetSpellCooldownDuration
> Returns a duration object describing the active cooldown duration for a spell.
```lua
C_Spell.GetSpellCooldownDuration(spellIdentifier: SpellIdentifier, ignoreGCD: bool) -> duration: LuaDurationObject
```
Flags: secret args ok

#### C_Spell.GetSpellDescription
> Returns nil if spell is not found
```lua
C_Spell.GetSpellDescription(spellIdentifier: SpellIdentifier) -> description: string
```
Flags: secret args ok

#### C_Spell.GetSpellDescriptionForItemLocation
> Returns nil if spell is not found
```lua
C_Spell.GetSpellDescriptionForItemLocation(spellIdentifier: SpellIdentifier, itemLocation: ItemLocationMixin) -> description: string
```
Flags: secret args ok

#### C_Spell.GetSpellDisplayCount
> Depending on the spell, return a string that is either the use count or number of charges. If value is beyond the display count parameter, returns the replacementString (defaults to '*').
```lua
C_Spell.GetSpellDisplayCount(spellIdentifier: SpellIdentifier, maxDisplayCount: number, replacementString: cstring) -> displayCount: string
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_Spell.GetSpellIDForSpellIdentifier
> Meant primarily for getting a spell id from a spell name or link; Returns nothing if spell does not exist
```lua
C_Spell.GetSpellIDForSpellIdentifier(spellIdentifier: SpellIdentifier) -> spellID: number
```
Flags: secret args ok

#### C_Spell.GetSpellInfo
> Returns nil if spell is not found
```lua
C_Spell.GetSpellInfo(spellIdentifier: SpellIdentifier) -> spellInfo: SpellInfo
```
Flags: secret args ok

#### C_Spell.GetSpellLevelLearned
> Returns the level the spell is learned at; May return a different value if the player is currently Level Linked with another player
```lua
C_Spell.GetSpellLevelLearned(spellIdentifier: SpellIdentifier) -> levelLearned: number
```
Flags: secret args ok

#### C_Spell.GetSpellLink
> Returns nil if spell is not found
```lua
C_Spell.GetSpellLink(spellIdentifier: SpellIdentifier, glyphID: number?) -> spellLink: string
```
Flags: secret args ok

#### C_Spell.GetSpellLossOfControlCooldownDuration
> Returns a duration object describing the active loss of control cooldown duration for a spell.
```lua
C_Spell.GetSpellLossOfControlCooldownDuration(spellIdentifier: SpellIdentifier) -> duration: LuaDurationObject
```
Flags: secret args ok

#### C_Spell.GetSpellLossOfControlCooldownInfo
> Returns nil if spell is not found
```lua
C_Spell.GetSpellLossOfControlCooldownInfo(spellIdentifier: SpellIdentifier) -> lossOfControlInfo: SpellLossOfControlInfo
```
Flags: secret args ok, secret when cooldowns restricted

#### C_Spell.GetSpellMaxCumulativeAuraApplications
```lua
C_Spell.GetSpellMaxCumulativeAuraApplications(spellID: SpellIdentifier) -> cumulativeAura: number
```
Flags: secret args ok, secret when aura restricted

#### C_Spell.GetSpellName
> Returns nil if spell is not found
```lua
C_Spell.GetSpellName(spellIdentifier: SpellIdentifier) -> name: cstring
```
Flags: secret args ok

#### C_Spell.GetSpellPowerCost
> Returns a table containing one or more SpellPowerCostInfos, one for each power type this spell costs; May return nil if spell is not found or has no resource costs
```lua
C_Spell.GetSpellPowerCost(spellIdentifier: SpellIdentifier) -> powerCosts: SpellPowerCostInfo[]
```
Flags: secret args ok

#### C_Spell.GetSpellQueueWindow
```lua
C_Spell.GetSpellQueueWindow() -> result: number
```

#### C_Spell.GetSpellSkillLineAbilityRank
> Returns the rank of a spell that corresponds to an ability within a ranked SkillLine (ex: a crafting Recipe); Returns nil if spell is not found, or isn't part of a ranked SkillLine
```lua
C_Spell.GetSpellSkillLineAbilityRank(spellIdentifier: SpellIdentifier) -> rank: number
```
Flags: secret args ok

#### C_Spell.GetSpellSubtext
> Returns nil if spell is not found
```lua
C_Spell.GetSpellSubtext(spellIdentifier: SpellIdentifier) -> subtext: string
```
Flags: secret args ok

#### C_Spell.GetSpellTexture
> Returns nothing if spell is not found
```lua
C_Spell.GetSpellTexture(spellIdentifier: SpellIdentifier) -> iconID: fileID, originalIconID: fileID, conditionalIconID: fileID?
```
Flags: secret args ok

#### C_Spell.GetSpellTradeSkillLink
> Returns nil if spell is not associated with a trade skill
```lua
C_Spell.GetSpellTradeSkillLink(spellIdentifier: SpellIdentifier) -> spellLink: string
```
Flags: secret args ok

#### C_Spell.GetTargetSpellID
```lua
C_Spell.GetTargetSpellID() -> spellID: number
```

#### C_Spell.GetVisibilityInfo
```lua
C_Spell.GetVisibilityInfo(spellID: number, visibilityType: SpellAuraVisibilityType) -> hasCustom: bool, alwaysShowMine: bool, showForMySpec: bool
```
Flags: secret args only when untainted

#### C_Spell.IsActiveSpell
> Returns true if the spell is a currently active toggled spell
```lua
C_Spell.IsActiveSpell(spellIdentifier: SpellIdentifier, targetUnit: UnitToken?) -> isActiveSpell: bool
```
Flags: secret args ok, secret when unit identity restricted, secret when aura restricted

#### C_Spell.IsAutoAttackSpell
> Returns true if the spell is the player's melee Auto Attack spell
```lua
C_Spell.IsAutoAttackSpell(spellIdentifier: SpellIdentifier) -> isAutoAttack: bool
```
Flags: secret args ok

#### C_Spell.IsAutoRepeatSpell
> Returns true if the spell is an auto repeat player spell
```lua
C_Spell.IsAutoRepeatSpell(spellIdentifier: SpellIdentifier) -> isAutoRepeat: bool
```
Flags: secret args ok

#### C_Spell.IsClassTalentSpell
> Returns true if the spell comes from a Class Talent
```lua
C_Spell.IsClassTalentSpell(spellIdentifier: SpellIdentifier) -> isAutoRepeat: bool
```
Flags: secret args ok

#### C_Spell.IsConsumableSpell
```lua
C_Spell.IsConsumableSpell(spellIdentifier: SpellIdentifier) -> consumable: bool
```
Flags: secret args ok

#### C_Spell.IsCurrentSpell
> Returns true if the spell is currently being cast or is queued to be cast
```lua
C_Spell.IsCurrentSpell(spellIdentifier: SpellIdentifier) -> isCurrentSpell: bool
```
Flags: secret args ok

#### C_Spell.IsExternalDefensive
> Returns true if an aura is considered an external defensive.
```lua
C_Spell.IsExternalDefensive(spellID: number) -> isExternalDefensive: bool
```
Flags: secret args only when untainted

#### C_Spell.IsPressHoldReleaseSpell
> Returns true if the spell is an 'empower' type spell that is cast by pressing and holding, with the on-release cast typically being affected by time held
```lua
C_Spell.IsPressHoldReleaseSpell(spellIdentifier: SpellIdentifier) -> isPressHoldRelease: bool
```
Flags: secret args ok

#### C_Spell.IsPriorityAura
> Returns true if an aura is considered high priority and should be ordered ahead of other auras in the UI.
```lua
C_Spell.IsPriorityAura(spellID: number) -> isHighPriority: bool
```
Flags: secret args only when untainted

#### C_Spell.IsPvPTalentSpell
> Returns true if the spell comes from a PvP Talent
```lua
C_Spell.IsPvPTalentSpell(spellIdentifier: SpellIdentifier) -> isAutoRepeat: bool
```
Flags: secret args ok

#### C_Spell.IsRangedAutoAttackSpell
> Returns true if the spell is the player's ranged Auto Attack spell (ex: Shoot, Auto Shot, etc)
```lua
C_Spell.IsRangedAutoAttackSpell(spellIdentifier: SpellIdentifier) -> isRangedAutoAttack: bool
```
Flags: secret args ok

#### C_Spell.IsSelfBuff
> Returns true if an aura only applies effects to the player, and no other units.
```lua
C_Spell.IsSelfBuff(spellID: number) -> hasSelfEffectsOnly: bool
```
Flags: secret args only when untainted

#### C_Spell.IsSpellCrowdControl
> Returns true if the spell causes a crowd control effect when cast on a valid target.
```lua
C_Spell.IsSpellCrowdControl(spellIdentifier: SpellIdentifier) -> isCrowdControl: bool
```
Flags: secret args only when untainted

#### C_Spell.IsSpellDataCached
> Returns true if data for the spell has already been loaded and cached this session
```lua
C_Spell.IsSpellDataCached(spellIdentifier: SpellIdentifier) -> isCached: bool
```
Flags: secret args only when untainted

#### C_Spell.IsSpellDisabled
```lua
C_Spell.IsSpellDisabled(spellIdentifier: SpellIdentifier) -> disabled: bool
```
Flags: secret args ok

#### C_Spell.IsSpellHarmful
> Returns true if the spell can be cast on hostile targets
```lua
C_Spell.IsSpellHarmful(spellIdentifier: SpellIdentifier) -> isHarmful: bool
```
Flags: secret args ok

#### C_Spell.IsSpellHelpful
> Returns true if the spell can be cast on the player or other friendly targets
```lua
C_Spell.IsSpellHelpful(spellIdentifier: SpellIdentifier) -> isHelpful: bool
```
Flags: secret args ok

#### C_Spell.IsSpellImportant
> Returns true if the spell is considered important. For example a spell that's lethal if not interrupted would be considered important.
```lua
C_Spell.IsSpellImportant(spellIdentifier: SpellIdentifier) -> isImportant: bool
```
Flags: secret args ok

#### C_Spell.IsSpellInRange
> Returns true if the current target is within range of the spell; False if out of range; Nil if range check was invalid
```lua
C_Spell.IsSpellInRange(spellIdentifier: SpellIdentifier, targetUnit: UnitToken?) -> inRange: bool?
```
Flags: secret args ok

#### C_Spell.IsSpellPassive
```lua
C_Spell.IsSpellPassive(spellIdentifier: SpellIdentifier) -> isPassive: bool
```
Flags: secret args ok

#### C_Spell.IsSpellUsable
> Returns whether the spell is currently castable; Typically based on things like learned status, required resources, etc
```lua
C_Spell.IsSpellUsable(spellIdentifier: SpellIdentifier) -> isUsable: bool, insufficientPower: bool
```
Flags: secret args ok

#### C_Spell.PickupSpell
```lua
C_Spell.PickupSpell(spellIdentifier: SpellIdentifier)
```
Flags: secret args only when untainted

#### C_Spell.PlaceTargetingSpellAtCursor
```lua
C_Spell.PlaceTargetingSpellAtCursor()
```
Flags: restricted

#### C_Spell.RequestLoadSpellData
> Requests data for the spell be loaded; Listen for SPELL_DATA_LOAD_RESULT to be notified when load is finished
```lua
C_Spell.RequestLoadSpellData(spellIdentifier: SpellIdentifier)
```
Flags: secret args only when untainted

#### C_Spell.SetSpellAutoCastEnabled
```lua
C_Spell.SetSpellAutoCastEnabled(spellIdentifier: SpellIdentifier, enabled: bool)
```
Flags: secret args only when untainted

#### C_Spell.SpellHasRange
> Returns true if the spell has a min and/or max range greater than 0
```lua
C_Spell.SpellHasRange(spellIdentifier: SpellIdentifier) -> hasRange: bool
```
Flags: secret args ok

#### C_Spell.TargetSpellChecksItemCondition
```lua
C_Spell.TargetSpellChecksItemCondition() -> result: bool
```

#### C_Spell.TargetSpellIsEnchanting
```lua
C_Spell.TargetSpellIsEnchanting() -> isEnchanting: bool
```

#### C_Spell.TargetSpellJumpsUpgradeTrack
```lua
C_Spell.TargetSpellJumpsUpgradeTrack() -> jumpsUpgradeTrack: bool
```

#### C_Spell.TargetSpellReplacesBonusTree
```lua
C_Spell.TargetSpellReplacesBonusTree() -> result: bool
```

#### C_Spell.ToggleSpellAutoCast
> Toggles whether spell's autoCast is enabled
```lua
C_Spell.ToggleSpellAutoCast(spellIdentifier: SpellIdentifier)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ENCHANT_SPELL_COMPLETED` | successful, enchantedItem | ✅ | ✅ |  |
| `ENCHANT_SPELL_SELECTED` |  | ✅ | ✅ |  |
| `SPELL_DATA_LOAD_RESULT` | spellID, success | ✅ | ✅ |  |
| `SPELL_RANGE_CHECK_UPDATE` | spellIdentifier, isInRange, checksRange | ✅ | ✅ |  |
| `SPELL_TEXT_UPDATE` | spellID | ✅ | ✅ |  |
| `UPDATE_SPELL_TARGET_ITEM_CONTEXT` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### DeadlyDebuffInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `criticalTimeRemainingMs` | number? |  |
| `criticalStacks` | number? |  |
| `priority` | number |  |
| `warningText` | string |  |
| `soundKitID` | number? |  |

### PowerTypeChange (Structure)
| Field | Type | Notes |
|---|---|---|
| `powerType` | PowerType |  |
| `amount` | number |  |

### SpellInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `iconID` | fileID | Icon for this spell; If spell has been overriden, this may be the icon for the overriding spell; See originalIconID for spell's non-overriden icon |
| `originalIconID` | fileID |  |
| `castTime` | number |  |
| `minRange` | number |  |
| `maxRange` | number |  |
| `spellID` | number |  |

### StatAuraChangeInfo (Structure)
Retail ✅ · Forever ❌
| Field | Type | Notes |
|---|---|---|
| `maxStatChange` | number |  |
| `critPercentChange` | number |  |
| `meleeHitChanceTakenChange` | number |  |

