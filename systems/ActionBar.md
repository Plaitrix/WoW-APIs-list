# ActionBar (`C_ActionBar`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ActionBar.EnableActionCombatActionRangeCheck(actionID, enable)` |  | ✅ | ❌ |  |
| `C_ActionBar.EnableActionRangeCheck(actionID, enable)` |  | ✅ | ✅ |  |
| `C_ActionBar.EnterActionButton(actionID)` |  | ✅ | ❌ |  |
| `C_ActionBar.FindAssistedCombatActionButtons(setToSearch)` | slots | ✅ | ✅ |  |
| `C_ActionBar.FindFlyoutActionButtons(flyoutID, setToSearch)` | slots | ✅ | ✅ |  |
| `C_ActionBar.FindPetActionButtons(petActionID, setToSearch)` | slots | ✅ | ✅ |  |
| `C_ActionBar.FindSpellActionButtons(spellID, setToSearch)` | slots | ✅ | ✅ | secret args ok |
| `C_ActionBar.ForceUpdateAction(slotID, suppressEvents)` |  | ✅ | ✅ |  |
| `C_ActionBar.GetActionAutocast(actionID)` | autocastAllowed, autocastEnabled | ✅ | ✅ |  |
| `C_ActionBar.GetActionBarPage()` | currentPage | ✅ | ✅ |  |
| `C_ActionBar.GetActionChargeDuration(actionID)` | duration | ✅ | ✅ |  |
| `C_ActionBar.GetActionCharges(actionID)` | chargeInfo | ✅ | ✅ | secret when cooldowns restricted |
| `C_ActionBar.GetActionCooldown(actionID)` | cooldownInfo | ✅ | ✅ | secret when cooldowns restricted |
| `C_ActionBar.GetActionCooldownDuration(actionID, ignoreGCD)` | duration | ✅ | ✅ |  |
| `C_ActionBar.GetActionDisplayCount(actionID, maxDisplayCount, replacementString)` | displayCount | ✅ | ✅ | secret when cooldowns restricted |
| `C_ActionBar.GetActionLossOfControlCooldownDuration(actionID)` | duration | ✅ | ✅ |  |
| `C_ActionBar.GetActionLossOfControlCooldownInfo(actionID)` | lossOfControlInfo | ✅ | ✅ | secret when cooldowns restricted |
| `C_ActionBar.GetActionText(actionID)` | text | ✅ | ✅ |  |
| `C_ActionBar.GetActionTexture(actionID)` | textureFileID | ✅ | ✅ |  |
| `C_ActionBar.GetActionUseCount(actionID)` | count | ✅ | ✅ | secret when cooldowns restricted |
| `C_ActionBar.GetBonusBarIndex()` | bonusBarIndex | ✅ | ✅ |  |
| `C_ActionBar.GetBonusBarIndexForSlot(slotID)` | bonusBarIndex | ✅ | ✅ |  |
| `C_ActionBar.GetBonusBarOffset()` | bonusBarOffset | ✅ | ✅ |  |
| `C_ActionBar.GetExtraBarIndex()` | extraBarIndex | ✅ | ✅ |  |
| `C_ActionBar.GetItemActionOnEquipSpellID(actionID)` | onEquipSpellID | ✅ | ✅ |  |
| `C_ActionBar.GetMultiCastBarIndex()` | multiCastBarIndex | ✅ | ✅ |  |
| `C_ActionBar.GetOverrideBarIndex()` | overrideBarIndex | ✅ | ✅ |  |
| `C_ActionBar.GetOverrideBarSkin()` | textureFileID | ✅ | ✅ |  |
| `C_ActionBar.GetPetActionPetBarIndices(petActionID, setToSearch)` | slots | ✅ | ✅ |  |
| `C_ActionBar.GetProfessionQuality(actionID)` | quality | ✅ | ✅ |  |
| `C_ActionBar.GetProfessionQualityInfo(actionID)` | info | ✅ | ✅ |  |
| `C_ActionBar.GetSpell(actionID)` | spellID | ✅ | ✅ |  |
| `C_ActionBar.GetSpellTypeRestrictionForAction(actionID)` | restrictionType | ✅ | ❌ |  |
| `C_ActionBar.GetTempShapeshiftBarIndex()` | tempShapeshiftBarIndex | ✅ | ✅ |  |
| `C_ActionBar.GetVehicleBarIndex()` | vehicleBarIndex | ✅ | ✅ |  |
| `C_ActionBar.GetWoWHackUltimateProgressPercent()` | percent | ✅ | ❌ |  |
| `C_ActionBar.HasAction(actionID)` | hasAction | ✅ | ✅ |  |
| `C_ActionBar.HasAssistedCombatActionButtons(setToSearch)` | hasButtons | ✅ | ✅ |  |
| `C_ActionBar.HasBonusActionBar()` | hasBonusActionBar | ✅ | ✅ |  |
| `C_ActionBar.HasExtraActionBar()` | hasExtraActionBar | ✅ | ✅ |  |
| `C_ActionBar.HasFlyoutActionButtons(flyoutID, setToSearch)` | hasFlyoutActionButtons | ✅ | ✅ |  |
| `C_ActionBar.HasOverrideActionBar()` | hasOverrideActionBar | ✅ | ✅ |  |
| `C_ActionBar.HasPetActionButtons(petActionID, setToSearch)` | hasPetActionButtons | ✅ | ✅ |  |
| `C_ActionBar.HasPetActionPetBarIndices(petActionID, setToSearch)` | hasPetActionPetBarIndices | ✅ | ✅ |  |
| `C_ActionBar.HasRangeRequirements(actionID)` | hasRangeRequirements | ✅ | ✅ |  |
| `C_ActionBar.HasSpellActionButtons(spellID, setToSearch)` | hasSpellActionButtons | ✅ | ✅ | secret args ok |
| `C_ActionBar.HasTempShapeshiftActionBar()` | hasTempShapeshiftActionBar | ✅ | ✅ |  |
| `C_ActionBar.HasVehicleActionBar()` | hasVehicleActionBar | ✅ | ✅ |  |
| `C_ActionBar.IsActionInRange(actionID, [target])` | isInRange | ✅ | ✅ |  |
| `C_ActionBar.IsAssistedCombatAction(slotID)` | isAssistedCombatAction | ✅ | ✅ |  |
| `C_ActionBar.IsAttackAction(actionID)` | isAttackAction | ✅ | ✅ |  |
| `C_ActionBar.IsAutoCastPetAction(slotID)` | isAutoCastPetAction | ✅ | ✅ |  |
| `C_ActionBar.IsAutoRepeatAction(actionID)` | isAutoRepeatAction | ✅ | ✅ |  |
| `C_ActionBar.IsConsumableAction(actionID)` | isConsumableAction | ✅ | ✅ |  |
| `C_ActionBar.IsCurrentAction(actionID)` | isCurrentAction | ✅ | ✅ |  |
| `C_ActionBar.IsEnabledAutoCastPetAction(slotID)` | isEnabledAutoCastPetAction | ✅ | ✅ |  |
| `C_ActionBar.IsEquippedAction(actionID)` | isEquippedAction | ✅ | ✅ |  |
| `C_ActionBar.IsEquippedGearOutfitAction(slotID)` | isEquippedGearOutfitAction | ✅ | ✅ |  |
| `C_ActionBar.IsHarmfulAction(actionID, useNeutral)` | isHarmful | ✅ | ✅ |  |
| `C_ActionBar.IsHelpfulAction(actionID, useNeutral)` | isHelpful | ✅ | ✅ |  |
| `C_ActionBar.IsHighestSpellRank(spellID)` | isHighestRank | ✅ | ✅ |  |
| `C_ActionBar.IsInterruptAction(slotID)` | isInterruptAction | ✅ | ✅ |  |
| `C_ActionBar.IsItemAction(actionID)` | isItemAction | ✅ | ✅ |  |
| `C_ActionBar.IsMacroActionWithShowTooltip(actionID)` | isMacroActionWithShowTooltip | ✅ | ✅ |  |
| `C_ActionBar.IsOnBarOrSpecialBar(spellID, setToSearch)` | isOnBarOrSpecialBar | ✅ | ✅ | secret args ok |
| `C_ActionBar.IsPossessBarVisible()` | isPossessBarVisible | ✅ | ✅ |  |
| `C_ActionBar.IsStackableAction(actionID)` | isStackableAction | ✅ | ✅ |  |
| `C_ActionBar.IsUsableAction(actionID)` | isUsable, isLackingResources | ✅ | ✅ |  |
| `C_ActionBar.LeaveActionButton(actionID)` |  | ✅ | ❌ |  |
| `C_ActionBar.PutActionInSlot(slotID)` |  | ✅ | ✅ |  |
| `C_ActionBar.RegisterActionUIButton(checkboxFrame, actionID, cooldownFrame)` |  | ✅ | ✅ |  |
| `C_ActionBar.SetActionBarPage(pageIndex)` |  | ✅ | ✅ |  |
| `C_ActionBar.ShouldOverrideBarShowHealthBar()` | showHealthBar | ✅ | ✅ |  |
| `C_ActionBar.ShouldOverrideBarShowManaBar()` | showManaBar | ✅ | ✅ |  |
| `C_ActionBar.ShouldShowKeyring()` | isKeyringEnabled | ✅ | ✅ |  |
| `C_ActionBar.SpellMatchesActionSpellTypeRestriction(spellID, actionID)` | actionMatchesSpellTypeRestriction | ✅ | ❌ |  |
| `C_ActionBar.ToggleAutoCastPetAction(slotID)` |  | ✅ | ✅ |  |
| `C_ActionBar.UnregisterActionUIButton(checkboxFrame)` |  | ✅ | ✅ |  |
| `C_ActionBar.UsesActionText(actionID)` | usesActionText | ✅ | ✅ |  |

### Signatures

#### C_ActionBar.EnableActionCombatActionRangeCheck
> Used in conjunction with ActionCombatActionRangeCheckUpdate to inform the UI when an action goes in or out of range with its current target.
```lua
C_ActionBar.EnableActionCombatActionRangeCheck(actionID: luaIndex, enable: bool)
```
Not in Forever.
Flags: secret args only when untainted

#### C_ActionBar.EnableActionRangeCheck
> Used in conjunction with ActionRangeCheckUpdate to inform the UI when an action goes in or out of range with its current target.
```lua
C_ActionBar.EnableActionRangeCheck(actionID: luaIndex, enable: bool)
```
Flags: secret args only when untainted

#### C_ActionBar.EnterActionButton
```lua
C_ActionBar.EnterActionButton(actionID: luaIndex)
```
Not in Forever.
Flags: secret args only when untainted

#### C_ActionBar.FindAssistedCombatActionButtons
> Returns the list of action bar slots that contain the Assisted Combat action spell.
```lua
C_ActionBar.FindAssistedCombatActionButtons(setToSearch: ActionBarSet) -> slots: luaIndex[]
```
Flags: secret args only when untainted

#### C_ActionBar.FindFlyoutActionButtons
```lua
C_ActionBar.FindFlyoutActionButtons(flyoutID: number, setToSearch: ActionBarSet) -> slots: luaIndex[]
```
Flags: secret args only when untainted

#### C_ActionBar.FindPetActionButtons
```lua
C_ActionBar.FindPetActionButtons(petActionID: number, setToSearch: ActionBarSet) -> slots: luaIndex[]
```
Flags: secret args only when untainted

#### C_ActionBar.FindSpellActionButtons
> Returns the list of action bar slots that contain a specified spell.
```lua
C_ActionBar.FindSpellActionButtons(spellID: SpellIdentifier, setToSearch: ActionBarSet) -> slots: luaIndex[]
```
Flags: secret args ok

#### C_ActionBar.ForceUpdateAction
> Force updates some internals for an action button slot.
```lua
C_ActionBar.ForceUpdateAction(slotID: luaIndex, suppressEvents: bool)
```
Flags: secret args only when untainted

#### C_ActionBar.GetActionAutocast
```lua
C_ActionBar.GetActionAutocast(actionID: luaIndex) -> autocastAllowed: bool, autocastEnabled: bool
```
Flags: secret args only when untainted

#### C_ActionBar.GetActionBarPage
```lua
C_ActionBar.GetActionBarPage() -> currentPage: luaIndex
```

#### C_ActionBar.GetActionChargeDuration
> Returns a duration object describing the active recharge time for an action.
```lua
C_ActionBar.GetActionChargeDuration(actionID: luaIndex) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### C_ActionBar.GetActionCharges
```lua
C_ActionBar.GetActionCharges(actionID: luaIndex) -> chargeInfo: SpellChargeInfo
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_ActionBar.GetActionCooldown
```lua
C_ActionBar.GetActionCooldown(actionID: luaIndex) -> cooldownInfo: SpellCooldownInfo
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_ActionBar.GetActionCooldownDuration
> Returns a duration object describing the active cooldown duration for an action.
```lua
C_ActionBar.GetActionCooldownDuration(actionID: luaIndex, ignoreGCD: bool) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### C_ActionBar.GetActionDisplayCount
> Depending on the action type, return a string that is either the use count or number of charges. If value is beyond the display count parameter, returns the replacementString (defaults to '*').
```lua
C_ActionBar.GetActionDisplayCount(actionID: luaIndex, maxDisplayCount: number, replacementString: cstring) -> displayCount: string
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_ActionBar.GetActionLossOfControlCooldownDuration
> Returns a duration object describing the active loss of control cooldown duration for an action.
```lua
C_ActionBar.GetActionLossOfControlCooldownDuration(actionID: luaIndex) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### C_ActionBar.GetActionLossOfControlCooldownInfo
```lua
C_ActionBar.GetActionLossOfControlCooldownInfo(actionID: luaIndex) -> lossOfControlInfo: SpellLossOfControlInfo
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_ActionBar.GetActionText
```lua
C_ActionBar.GetActionText(actionID: luaIndex) -> text: string
```
Flags: secret args only when untainted

#### C_ActionBar.GetActionTexture
```lua
C_ActionBar.GetActionTexture(actionID: luaIndex) -> textureFileID: fileID
```
Flags: secret args only when untainted

#### C_ActionBar.GetActionUseCount
```lua
C_ActionBar.GetActionUseCount(actionID: luaIndex) -> count: number
```
Flags: secret when cooldowns restricted, secret args only when untainted

#### C_ActionBar.GetBonusBarIndex
```lua
C_ActionBar.GetBonusBarIndex() -> bonusBarIndex: luaIndex
```

#### C_ActionBar.GetBonusBarIndexForSlot
```lua
C_ActionBar.GetBonusBarIndexForSlot(slotID: luaIndex) -> bonusBarIndex: luaIndex?
```
Flags: secret args only when untainted

#### C_ActionBar.GetBonusBarOffset
```lua
C_ActionBar.GetBonusBarOffset() -> bonusBarOffset: number
```

#### C_ActionBar.GetExtraBarIndex
```lua
C_ActionBar.GetExtraBarIndex() -> extraBarIndex: luaIndex
```

#### C_ActionBar.GetItemActionOnEquipSpellID
```lua
C_ActionBar.GetItemActionOnEquipSpellID(actionID: luaIndex) -> onEquipSpellID: number?
```
Flags: secret args only when untainted

#### C_ActionBar.GetMultiCastBarIndex
```lua
C_ActionBar.GetMultiCastBarIndex() -> multiCastBarIndex: luaIndex
```

#### C_ActionBar.GetOverrideBarIndex
```lua
C_ActionBar.GetOverrideBarIndex() -> overrideBarIndex: luaIndex
```

#### C_ActionBar.GetOverrideBarSkin
```lua
C_ActionBar.GetOverrideBarSkin() -> textureFileID: fileID?
```

#### C_ActionBar.GetPetActionPetBarIndices
```lua
C_ActionBar.GetPetActionPetBarIndices(petActionID: number, setToSearch: ActionBarSet) -> slots: luaIndex[]
```
Flags: secret args only when untainted

#### C_ActionBar.GetProfessionQuality
```lua
C_ActionBar.GetProfessionQuality(actionID: luaIndex) -> quality: number?
```
Flags: secret args only when untainted

#### C_ActionBar.GetProfessionQualityInfo
```lua
C_ActionBar.GetProfessionQualityInfo(actionID: luaIndex) -> info: CraftingQualityInfo?
```
Flags: secret args only when untainted

#### C_ActionBar.GetSpell
```lua
C_ActionBar.GetSpell(actionID: luaIndex) -> spellID: number
```
Flags: secret args only when untainted

#### C_ActionBar.GetSpellTypeRestrictionForAction
```lua
C_ActionBar.GetSpellTypeRestrictionForAction(actionID: luaIndex) -> restrictionType: ActionBarSpellTypeRestriction
```
Not in Forever.
Flags: secret args only when untainted

#### C_ActionBar.GetTempShapeshiftBarIndex
```lua
C_ActionBar.GetTempShapeshiftBarIndex() -> tempShapeshiftBarIndex: luaIndex
```

#### C_ActionBar.GetVehicleBarIndex
```lua
C_ActionBar.GetVehicleBarIndex() -> vehicleBarIndex: luaIndex
```

#### C_ActionBar.GetWoWHackUltimateProgressPercent
> Returns the WoWHack ultimate progress as a percentage from 0 to 100. Returns 0 outside of WoWHack.
```lua
C_ActionBar.GetWoWHackUltimateProgressPercent() -> percent: number
```
Not in Forever.

#### C_ActionBar.HasAction
> Returns true if an actionbar slot is populated with an action.
```lua
C_ActionBar.HasAction(actionID: luaIndex) -> hasAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.HasAssistedCombatActionButtons
```lua
C_ActionBar.HasAssistedCombatActionButtons(setToSearch: ActionBarSet) -> hasButtons: bool
```
Flags: secret args only when untainted

#### C_ActionBar.HasBonusActionBar
```lua
C_ActionBar.HasBonusActionBar() -> hasBonusActionBar: bool
```

#### C_ActionBar.HasExtraActionBar
```lua
C_ActionBar.HasExtraActionBar() -> hasExtraActionBar: bool
```

#### C_ActionBar.HasFlyoutActionButtons
```lua
C_ActionBar.HasFlyoutActionButtons(flyoutID: number, setToSearch: ActionBarSet) -> hasFlyoutActionButtons: bool
```
Flags: secret args only when untainted

#### C_ActionBar.HasOverrideActionBar
```lua
C_ActionBar.HasOverrideActionBar() -> hasOverrideActionBar: bool
```

#### C_ActionBar.HasPetActionButtons
```lua
C_ActionBar.HasPetActionButtons(petActionID: number, setToSearch: ActionBarSet) -> hasPetActionButtons: bool
```
Flags: secret args only when untainted

#### C_ActionBar.HasPetActionPetBarIndices
```lua
C_ActionBar.HasPetActionPetBarIndices(petActionID: number, setToSearch: ActionBarSet) -> hasPetActionPetBarIndices: bool
```
Flags: secret args only when untainted

#### C_ActionBar.HasRangeRequirements
```lua
C_ActionBar.HasRangeRequirements(actionID: luaIndex) -> hasRangeRequirements: bool
```
Flags: secret args only when untainted

#### C_ActionBar.HasSpellActionButtons
```lua
C_ActionBar.HasSpellActionButtons(spellID: SpellIdentifier, setToSearch: ActionBarSet) -> hasSpellActionButtons: bool
```
Flags: secret args ok

#### C_ActionBar.HasTempShapeshiftActionBar
```lua
C_ActionBar.HasTempShapeshiftActionBar() -> hasTempShapeshiftActionBar: bool
```

#### C_ActionBar.HasVehicleActionBar
```lua
C_ActionBar.HasVehicleActionBar() -> hasVehicleActionBar: bool
```

#### C_ActionBar.IsActionInRange
```lua
C_ActionBar.IsActionInRange(actionID: luaIndex, target: UnitToken?) -> isInRange: bool?
```
Flags: secret args only when untainted

#### C_ActionBar.IsAssistedCombatAction
> Returns whether the given action button contains the Assisted Combat action spell.
```lua
C_ActionBar.IsAssistedCombatAction(slotID: luaIndex) -> isAssistedCombatAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsAttackAction
```lua
C_ActionBar.IsAttackAction(actionID: luaIndex) -> isAttackAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsAutoCastPetAction
```lua
C_ActionBar.IsAutoCastPetAction(slotID: luaIndex) -> isAutoCastPetAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsAutoRepeatAction
```lua
C_ActionBar.IsAutoRepeatAction(actionID: luaIndex) -> isAutoRepeatAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsConsumableAction
```lua
C_ActionBar.IsConsumableAction(actionID: luaIndex) -> isConsumableAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsCurrentAction
```lua
C_ActionBar.IsCurrentAction(actionID: luaIndex) -> isCurrentAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsEnabledAutoCastPetAction
```lua
C_ActionBar.IsEnabledAutoCastPetAction(slotID: luaIndex) -> isEnabledAutoCastPetAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsEquippedAction
```lua
C_ActionBar.IsEquippedAction(actionID: luaIndex) -> isEquippedAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsEquippedGearOutfitAction
```lua
C_ActionBar.IsEquippedGearOutfitAction(slotID: luaIndex) -> isEquippedGearOutfitAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsHarmfulAction
```lua
C_ActionBar.IsHarmfulAction(actionID: luaIndex, useNeutral: bool) -> isHarmful: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsHelpfulAction
```lua
C_ActionBar.IsHelpfulAction(actionID: luaIndex, useNeutral: bool) -> isHelpful: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsHighestSpellRank
```lua
C_ActionBar.IsHighestSpellRank(spellID: SpellIdentifier) -> isHighestRank: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsInterruptAction
> Returns whether the given action button contains a spell that can interrupt spellcasting.
```lua
C_ActionBar.IsInterruptAction(slotID: luaIndex) -> isInterruptAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsItemAction
```lua
C_ActionBar.IsItemAction(actionID: luaIndex) -> isItemAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsMacroActionWithShowTooltip
> Returns whether the given action button contains a macro with an explicit #showtooltip directive.
```lua
C_ActionBar.IsMacroActionWithShowTooltip(actionID: luaIndex) -> isMacroActionWithShowTooltip: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsOnBarOrSpecialBar
```lua
C_ActionBar.IsOnBarOrSpecialBar(spellID: SpellIdentifier, setToSearch: ActionBarSet) -> isOnBarOrSpecialBar: bool
```
Flags: secret args ok

#### C_ActionBar.IsPossessBarVisible
```lua
C_ActionBar.IsPossessBarVisible() -> isPossessBarVisible: bool
```

#### C_ActionBar.IsStackableAction
```lua
C_ActionBar.IsStackableAction(actionID: luaIndex) -> isStackableAction: bool
```
Flags: secret args only when untainted

#### C_ActionBar.IsUsableAction
```lua
C_ActionBar.IsUsableAction(actionID: luaIndex) -> isUsable: bool, isLackingResources: bool
```
Flags: secret args only when untainted

#### C_ActionBar.LeaveActionButton
```lua
C_ActionBar.LeaveActionButton(actionID: luaIndex)
```
Not in Forever.
Flags: secret args only when untainted

#### C_ActionBar.PutActionInSlot
```lua
C_ActionBar.PutActionInSlot(slotID: luaIndex)
```
Flags: secret args only when untainted

#### C_ActionBar.RegisterActionUIButton
```lua
C_ActionBar.RegisterActionUIButton(checkboxFrame: SimpleCheckbox, actionID: luaIndex, cooldownFrame: CooldownFrame)
```
Flags: secret args only when untainted

#### C_ActionBar.SetActionBarPage
```lua
C_ActionBar.SetActionBarPage(pageIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_ActionBar.ShouldOverrideBarShowHealthBar
```lua
C_ActionBar.ShouldOverrideBarShowHealthBar() -> showHealthBar: bool
```

#### C_ActionBar.ShouldOverrideBarShowManaBar
```lua
C_ActionBar.ShouldOverrideBarShowManaBar() -> showManaBar: bool
```

#### C_ActionBar.ShouldShowKeyring
```lua
C_ActionBar.ShouldShowKeyring() -> isKeyringEnabled: bool
```

#### C_ActionBar.SpellMatchesActionSpellTypeRestriction
```lua
C_ActionBar.SpellMatchesActionSpellTypeRestriction(spellID: number, actionID: luaIndex) -> actionMatchesSpellTypeRestriction: bool
```
Not in Forever.
Flags: secret args only when untainted

#### C_ActionBar.ToggleAutoCastPetAction
```lua
C_ActionBar.ToggleAutoCastPetAction(slotID: luaIndex)
```
Flags: secret args only when untainted

#### C_ActionBar.UnregisterActionUIButton
```lua
C_ActionBar.UnregisterActionUIButton(checkboxFrame: SimpleCheckbox)
```
Flags: secret args only when untainted

#### C_ActionBar.UsesActionText
```lua
C_ActionBar.UsesActionText(actionID: luaIndex) -> usesActionText: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACTIONBAR_HIDEGRID` |  | ✅ | ✅ |  |
| `ACTIONBAR_PAGE_CHANGED` |  | ✅ | ✅ |  |
| `ACTIONBAR_SHOWGRID` |  | ✅ | ✅ |  |
| `ACTIONBAR_SHOW_BOTTOMLEFT` |  | ✅ | ✅ |  |
| `ACTIONBAR_SLOT_CHANGED` | slot | ✅ | ✅ |  |
| `ACTIONBAR_UPDATE_COOLDOWN` |  | ✅ | ✅ | unique |
| `ACTIONBAR_UPDATE_STATE` |  | ✅ | ✅ | unique |
| `ACTIONBAR_UPDATE_USABLE` |  | ✅ | ✅ | unique |
| `ACTION_COMBAT_ACTION_RANGE_CHECK_UPDATE` | slot, isInRange, checksRange | ✅ | ❌ |  |
| `ACTION_RANGE_CHECK_UPDATE` | slot, isInRange, checksRange | ✅ | ✅ |  |
| `ACTION_USABLE_CHANGED` | changes | ✅ | ✅ |  |
| `PET_BAR_UPDATE` |  | ✅ | ✅ |  |
| `ULTIMATE_PROGRESS_CHANGED` |  | ✅ | ❌ |  |
| `UPDATE_BONUS_ACTIONBAR` |  | ✅ | ✅ | unique |
| `UPDATE_EXTRA_ACTIONBAR` |  | ✅ | ✅ | unique |
| `UPDATE_MULTI_CAST_ACTIONBAR` |  | ✅ | ✅ | unique |
| `UPDATE_OVERRIDE_ACTIONBAR` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### ActionBarSet (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ActionBarSet | = 0 |
| `Mkb` | ActionBarSet | = 1 |
| `Gamepad` | ActionBarSet | = 2 |
| `All` | ActionBarSet | = 3 |

### ActionBarSpellTypeRestriction (Enumeration)
Retail ✅ · Forever ❌
| Field | Type | Notes |
|---|---|---|
| `None` | ActionBarSpellTypeRestriction | = 0 |
| `WoWHackOffensiveActions` | ActionBarSpellTypeRestriction | = 1 |
| `WoWHackDefensiveActions` | ActionBarSpellTypeRestriction | = 2 |
| `WoWHackUltimateActions` | ActionBarSpellTypeRestriction | = 3 |

