# PlayerScript (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AcceptAreaSpiritHeal()` |  | ✅ | ✅ |  |
| `AcceptGuild()` |  | ✅ | ✅ |  |
| `AcceptResurrect()` |  | ✅ | ✅ |  |
| `Ambiguate(fullName, context)` | result | ✅ | ✅ | secret args ok |
| `AutoEquipCursorItem()` |  | ✅ | ✅ |  |
| `BeginTrade()` |  | ✅ | ✅ |  |
| `CanDualWield()` | result | ✅ | ✅ |  |
| `CanInspect(targetGUID)` | result | ✅ | ✅ |  |
| `CanLootUnit(targetUnit)` | hasLoot, canLoot | ✅ | ✅ |  |
| `CanPortGraveyard()` | canPortGraveyard | ✅ | ✅ |  |
| `CancelAreaSpiritHeal()` |  | ✅ | ✅ |  |
| `CancelPendingEquip(index)` |  | ✅ | ✅ |  |
| `CancelTrade()` |  | ✅ | ✅ |  |
| `CheckInteractDistance(unitGUID, distIndex)` | result | ✅ | ✅ |  |
| `CheckTalentMasterDist()` | result | ✅ | ✅ |  |
| `ClearPendingBindConversionItem()` |  | ✅ | ✅ |  |
| `ConfirmTalentWipe()` |  | ✅ | ✅ |  |
| `ConvertItemToBindToAccount()` |  | ✅ | ✅ |  |
| `DeclineGuild()` |  | ✅ | ✅ |  |
| `DeclineResurrect()` |  | ✅ | ✅ |  |
| `Dismount()` |  | ✅ | ✅ |  |
| `EquipPendingItem(index)` |  | ✅ | ✅ |  |
| `FollowUnit(name, exactMatch)` |  | ✅ | ✅ |  |
| `GetAllowLowLevelRaid()` | result | ✅ | ✅ |  |
| `GetAllowRecentAlliesSeeLocation()` | allowRecentAlliesSeeLocation | ✅ | ✅ |  |
| `GetAreaSpiritHealerTime()` | result | ✅ | ✅ |  |
| `GetArmorPenetration()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetAttackPowerForStat(stat, value)` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetAutoDeclineGuildInvites()` | result | ✅ | ✅ |  |
| `GetAutoDeclineNeighborhoodInvites()` | result | ✅ | ✅ |  |
| `GetAvoidance()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetBindLocation()` | result | ✅ | ✅ |  |
| `GetBlockChance()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetCemeteryPreference()` | result | ✅ | ✅ |  |
| `GetCollapsingStarCost()` | cost | ✅ | ✅ |  |
| `GetCombatRating(ratingIndex)` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetCombatRatingBonus(ratingIndex)` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetCombatRatingBonusForCombatRatingValue(ratingIndex, value)` | result | ✅ | ✅ |  |
| `GetCorpseRecoveryDelay()` | result | ✅ | ✅ |  |
| `GetCorruption()` | result | ✅ | ✅ |  |
| `GetCorruptionResistance()` | result | ✅ | ✅ |  |
| `GetCritChance()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetCritChanceFromStat(stat, value)` | critChance | ✅ | ✅ | secret when unit stats restricted |
| `GetCritChanceProvidesParryEffect()` | result | ✅ | ✅ |  |
| `GetDodgeChance()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetDodgeChanceFromAttribute()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetEvictionTimeRemaining()` | result | ✅ | ⚠️ differs |  |
| `GetExpertise()` | mainhandExpertise, offhandExpertise, rangedExpertise | ✅ | ✅ | secret when unit stats restricted |
| `GetExpertisePercent()` | mainhandExpertisePercent, offhandExpertisePercent, rangedExpertisePercent | ✅ | ✅ | secret when unit stats restricted |
| `GetGlancingBlowChance([playerWeaponSkill], targetDefenseSkill)` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetGlancingBlowPenalty([playerWeaponSkill], targetDefenseSkill)` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetHaste()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetHealthRegen()` | healthRegen, combatHealthRegen | ✅ | ✅ |  |
| `GetHealthRegenFromSpirit()` | healthRegen, combatHealthRegen | ✅ | ✅ |  |
| `GetHitModifier()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetJailersTowerLevel()` | result | ✅ | ✅ |  |
| `GetLifesteal()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetLootSpecialization()` | specializationID | ✅ | ✅ |  |
| `GetManaRegen()` | baseManaRegen, castingManaRegen | ✅ | ✅ | secret when unit stats restricted |
| `GetManaRegenFromSpirit()` | powerRegen, combatPowerRegen | ✅ | ✅ |  |
| `GetMastery()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetMasteryEffect()` | masteryEffect, bonusCoefficient | ✅ | ✅ | secret when unit stats restricted |
| `GetMaxPlayerLevel()` | maxPlayerLevel | ✅ | ✅ |  |
| `GetMeleeHaste()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetMeleeHitChanceTakenModifier()` | result | ✅ | ❌ | secret when unit stats restricted |
| `GetModResilienceDamageReduction()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetMoney()` | result | ✅ | ✅ |  |
| `GetNormalizedRealmName()` | result | ✅ | ✅ |  |
| `GetOffhandHitModifier()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetOverrideAPBySpellPower()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetOverrideSpellPowerByAP()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetPVPDesired()` | result | ✅ | ✅ |  |
| `GetPVPGearStatRules()` | result | ✅ | ✅ |  |
| `GetPVPLifetimeStats()` | lifetimeHonorableKills, lifetimeMaxPVPRank | ✅ | ✅ |  |
| `GetPVPSessionStats()` | honorableKills, dishonorableKills | ✅ | ✅ |  |
| `GetPVPTimer()` | result | ✅ | ✅ |  |
| `GetPVPYesterdayStats()` | honorableKills, dishonorableKills | ✅ | ✅ |  |
| `GetParryChance()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetParryChanceFromAttribute()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetPetCritChance()` | meleeCrit, spellCrit | ✅ | ✅ | secret when unit stats restricted |
| `GetPetDodgeChance()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetPetHitChanceModifier()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetPetMeleeHaste()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetPetSpellBonusDamage()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetPetSpellHitChanceModifier()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetPlayerFacing()` | result | ✅ | ✅ |  |
| `GetPlayerInfoByGUID(guid)` | localizedClass, englishClass, localizedRace, englishRace, sex, name, realmName, level | ✅ | ✅ | secret args ok |
| `GetPowerRegen()` | basePowerRegen, castingPowerRegen | ✅ | ✅ | secret when unit stats restricted |
| `GetPowerRegenForPowerType(powerType)` | basePowerRegen, castingPowerRegen | ✅ | ✅ | secret when unit stats restricted |
| `GetPvpPowerDamage()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetPvpPowerHealing()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetRangedAttackPowerForStat(stat, value)` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetRangedCritChance()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetRangedHaste()` | result, quiverHaste | ✅ | ✅ | secret when unit stats restricted |
| `GetRangedHitModifier()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetReleaseTimeRemaining()` | result | ✅ | ✅ |  |
| `GetResSicknessDuration()` | result | ✅ | ✅ |  |
| `GetRestState()` | exhaustionID, name, factor | ✅ | ✅ |  |
| `GetRestrictedAccountData()` | maxLevel, maxMoney, professionCap | ✅ | ✅ |  |
| `GetRuneCooldown(runeIndex)` | startTime, duration, isRuneReady | ✅ | ✅ |  |
| `GetRuneCount(runeIndex)` | result | ✅ | ✅ |  |
| `GetSheathState()` | result | ✅ | ✅ |  |
| `GetShieldBlock()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetSpeed()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetSpellBonusDamage(school)` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetSpellBonusHealing()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetSpellCritChance()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetSpellCritChanceFromStat(stat, value)` | spellCritChance | ✅ | ✅ | secret when unit stats restricted |
| `GetSpellHitModifier()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetSpellPenetration()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetSturdiness()` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetTaxiBenchmarkMode()` | result | ✅ | ✅ |  |
| `GetVersatilityBonus(combatRating)` | result | ✅ | ✅ | secret when unit stats restricted |
| `GetXPExhaustion()` | result | ✅ | ✅ |  |
| `HasAPEffectsSpellPower()` | result | ✅ | ✅ |  |
| `HasDualWieldPenalty()` | result | ✅ | ✅ |  |
| `HasFullControl()` | result | ✅ | ✅ |  |
| `HasIgnoreDualWieldWeapon()` | result | ✅ | ✅ |  |
| `HasKey()` | hasKey | ✅ | ✅ |  |
| `HasNoReleaseAura()` | hasCannotReleaseEffect, longestDuration, hasUntilCancelledDuration | ✅ | ✅ |  |
| `HasSPEffectsAttackPower()` | result | ✅ | ✅ |  |
| `InitiateTrade(guid)` |  | ✅ | ✅ |  |
| `IsAccountSecured()` | result | ✅ | ✅ |  |
| `IsAdvancedFlyableArea()` | result | ✅ | ✅ |  |
| `IsCemeterySelectionAvailable()` | result | ✅ | ✅ |  |
| `IsCharacterNewlyBoosted()` | newlyBoosted | ✅ | ✅ |  |
| `IsDrivableArea()` | result | ✅ | ✅ |  |
| `IsDualWielding()` | result | ✅ | ✅ |  |
| `IsFlyableArea()` | result | ✅ | ✅ |  |
| `IsGuildLeader()` | result | ✅ | ✅ |  |
| `IsInGuild()` | result | ✅ | ✅ |  |
| `IsInJailersTower()` | result | ✅ | ✅ |  |
| `IsIndoors()` | result | ✅ | ✅ |  |
| `IsInsane()` | result | ✅ | ✅ |  |
| `IsItemPreferredArmorType(itemLocation)` | isItemPreferredArmorType | ✅ | ✅ |  |
| `IsJailersTowerLayerTimeLocked(layerLevel)` | result | ✅ | ✅ |  |
| `IsLoggedIn()` | result | ✅ | ✅ |  |
| `IsMounted()` | result | ✅ | ✅ |  |
| `IsOnGroundFloorInJailersTower()` | result | ✅ | ✅ |  |
| `IsOutOfBounds()` | result | ✅ | ✅ |  |
| `IsOutdoors()` | result | ✅ | ✅ |  |
| `IsPVPTimerRunning()` | result | ✅ | ✅ |  |
| `IsPlayerInWorld()` | result | ✅ | ✅ |  |
| `IsPlayerMoving()` | result | ✅ | ✅ |  |
| `IsRangedWeapon()` | result | ✅ | ✅ |  |
| `IsResting()` | result | ✅ | ✅ |  |
| `IsRestrictedAccount()` | result | ✅ | ✅ |  |
| `IsStealthed()` | result | ✅ | ✅ |  |
| `IsXPUserDisabled()` | result | ✅ | ✅ |  |
| `NoPlayTime()` | result | ✅ | ✅ |  |
| `NotifyInspect(targetGUID)` |  | ✅ | ✅ |  |
| `PartialPlayTime()` | result | ✅ | ✅ |  |
| `PlayerCanTeleport()` | result | ✅ | ✅ |  |
| `PlayerEffectiveAttackPower()` | mainHandAttackPower, offHandAttackPower, rangedAttackPower, baseAttackPower, baseRangedAttackPower | ✅ | ✅ | secret when unit stats restricted |
| `PlayerGetTimerunningSeasonID()` | timerunningSeasonID | ✅ | ✅ |  |
| `PlayerIsInCombat()` | playerIsInCombat | ✅ | ✅ |  |
| `PlayerIsTimerunning()` | playerIsTimerunning | ✅ | ✅ |  |
| `PortGraveyard()` |  | ✅ | ✅ |  |
| `RandomRoll(min, max)` |  | ✅ | ✅ |  |
| `ReagentsFromBankAllowed()` | allowed | ✅ | ✅ |  |
| `RepopMe()` |  | ✅ | ✅ |  |
| `RequestTimePlayed()` |  | ✅ | ✅ |  |
| `RespondInstanceLock(acceptLock)` |  | ✅ | ✅ |  |
| `ResurrectGetOfferer()` | name | ✅ | ✅ |  |
| `ResurrectHasSickness()` | result | ✅ | ✅ |  |
| `ResurrectHasTimer()` | result | ✅ | ✅ |  |
| `RetrieveCorpse()` |  | ✅ | ✅ |  |
| `SetAllowLowLevelRaid(allow)` |  | ✅ | ✅ |  |
| `SetAllowRecentAlliesSeeLocation(allowRecentAlliesSeeLocation)` |  | ✅ | ✅ |  |
| `SetAutoDeclineGuildInvites(allow)` |  | ✅ | ✅ |  |
| `SetAutoDeclineNeighborhoodInvites(allow)` |  | ✅ | ✅ |  |
| `SetCemeteryPreference(cemetaryID)` |  | ✅ | ✅ |  |
| `SetLootSpecialization(specializationID)` |  | ✅ | ✅ |  |
| `SetTaxiBenchmarkMode(enable)` |  | ✅ | ✅ |  |
| `ShouldDisplayRaidRolesInSocialFrame()` | result | ✅ | ✅ |  |
| `ShouldDisplayStoryModeTooltipInSocialFrame()` | result | ✅ | ✅ |  |
| `ShouldShowIslandsWeeklyPOI()` | result | ✅ | ✅ |  |
| `ShouldShowSpecialSplashScreen()` | result | ✅ | ✅ |  |
| `ShowCloak(show)` |  | ✅ | ✅ |  |
| `ShowHelm(show)` |  | ✅ | ✅ |  |
| `ShowingCloak()` | result | ✅ | ✅ |  |
| `ShowingHelm()` | result | ✅ | ✅ |  |
| `SitStandOrDescendStart()` |  | ✅ | ✅ | restricted |
| `SplashFrameCanBeShown()` | result | ✅ | ✅ |  |
| `StartAttack(name, exactMatch)` |  | ✅ | ✅ |  |
| `StopAttack()` |  | ✅ | ✅ |  |
| `Stuck()` |  | ✅ | ✅ |  |
| `TimeoutResurrect()` |  | ✅ | ✅ |  |
| `ToggleSelfHighlight()` | enabled | ✅ | ✅ |  |
| `ToggleSheath()` |  | ✅ | ✅ |  |
| `ToggleSit()` |  | ✅ | ✅ | restricted |

### Signatures

#### AcceptAreaSpiritHeal
```lua
AcceptAreaSpiritHeal()
```

#### AcceptGuild
```lua
AcceptGuild()
```

#### AcceptResurrect
```lua
AcceptResurrect()
```

#### Ambiguate
```lua
Ambiguate(fullName: cstring, context: cstring) -> result: string
```
Flags: secret args ok

#### AutoEquipCursorItem
```lua
AutoEquipCursorItem()
```

#### BeginTrade
```lua
BeginTrade()
```

#### CanDualWield
```lua
CanDualWield() -> result: bool
```

#### CanInspect
```lua
CanInspect(targetGUID: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### CanLootUnit
```lua
CanLootUnit(targetUnit: WOWGUID) -> hasLoot: bool, canLoot: bool
```
Flags: secret args only when untainted

#### CanPortGraveyard
```lua
CanPortGraveyard() -> canPortGraveyard: bool
```

#### CancelAreaSpiritHeal
```lua
CancelAreaSpiritHeal()
```

#### CancelPendingEquip
```lua
CancelPendingEquip(index: number)
```
Flags: secret args only when untainted

#### CancelTrade
```lua
CancelTrade()
```

#### CheckInteractDistance
```lua
CheckInteractDistance(unitGUID: UnitToken, distIndex: luaIndex) -> result: bool
```
Flags: secret args only when untainted

#### CheckTalentMasterDist
```lua
CheckTalentMasterDist() -> result: bool
```

#### ClearPendingBindConversionItem
```lua
ClearPendingBindConversionItem()
```

#### ConfirmTalentWipe
```lua
ConfirmTalentWipe()
```

#### ConvertItemToBindToAccount
```lua
ConvertItemToBindToAccount()
```

#### DeclineGuild
```lua
DeclineGuild()
```

#### DeclineResurrect
```lua
DeclineResurrect()
```

#### Dismount
```lua
Dismount()
```

#### EquipPendingItem
```lua
EquipPendingItem(index: number)
```
Flags: secret args only when untainted

#### FollowUnit
```lua
FollowUnit(name: cstring, exactMatch: bool)
```
Flags: secret args only when untainted

#### GetAllowLowLevelRaid
```lua
GetAllowLowLevelRaid() -> result: bool
```

#### GetAllowRecentAlliesSeeLocation
```lua
GetAllowRecentAlliesSeeLocation() -> allowRecentAlliesSeeLocation: bool
```

#### GetAreaSpiritHealerTime
```lua
GetAreaSpiritHealerTime() -> result: number
```

#### GetArmorPenetration
```lua
GetArmorPenetration() -> result: number
```
Flags: secret when unit stats restricted

#### GetAttackPowerForStat
```lua
GetAttackPowerForStat(stat: luaIndex, value: number) -> result: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetAutoDeclineGuildInvites
```lua
GetAutoDeclineGuildInvites() -> result: bool
```

#### GetAutoDeclineNeighborhoodInvites
```lua
GetAutoDeclineNeighborhoodInvites() -> result: bool
```

#### GetAvoidance
```lua
GetAvoidance() -> result: number
```
Flags: secret when unit stats restricted

#### GetBindLocation
```lua
GetBindLocation() -> result: cstring
```

#### GetBlockChance
```lua
GetBlockChance() -> result: number
```
Flags: secret when unit stats restricted

#### GetCemeteryPreference
```lua
GetCemeteryPreference() -> result: number
```

#### GetCollapsingStarCost
```lua
GetCollapsingStarCost() -> cost: number
```

#### GetCombatRating
```lua
GetCombatRating(ratingIndex: luaIndex) -> result: number?
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetCombatRatingBonus
```lua
GetCombatRatingBonus(ratingIndex: luaIndex) -> result: number?
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetCombatRatingBonusForCombatRatingValue
```lua
GetCombatRatingBonusForCombatRatingValue(ratingIndex: luaIndex, value: number) -> result: number?
```
Flags: secret args only when untainted

#### GetCorpseRecoveryDelay
```lua
GetCorpseRecoveryDelay() -> result: number
```

#### GetCorruption
```lua
GetCorruption() -> result: number
```

#### GetCorruptionResistance
```lua
GetCorruptionResistance() -> result: number
```

#### GetCritChance
```lua
GetCritChance() -> result: number
```
Flags: secret when unit stats restricted

#### GetCritChanceFromStat
```lua
GetCritChanceFromStat(stat: luaIndex, value: number) -> critChance: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetCritChanceProvidesParryEffect
```lua
GetCritChanceProvidesParryEffect() -> result: bool
```

#### GetDodgeChance
```lua
GetDodgeChance() -> result: number
```
Flags: secret when unit stats restricted

#### GetDodgeChanceFromAttribute
```lua
GetDodgeChanceFromAttribute() -> result: number
```
Flags: secret when unit stats restricted

#### GetEvictionTimeRemaining
```lua
GetEvictionTimeRemaining() -> result: number?
```
Forever signature differs:
```lua
GetEvictionTimeRemaining() -> result: number
```

#### GetExpertise
```lua
GetExpertise() -> mainhandExpertise: number, offhandExpertise: number, rangedExpertise: number
```
Flags: secret when unit stats restricted

#### GetExpertisePercent
```lua
GetExpertisePercent() -> mainhandExpertisePercent: number, offhandExpertisePercent: number, rangedExpertisePercent: number
```
Flags: secret when unit stats restricted

#### GetGlancingBlowChance
> If no playerWeaponSkill value is provided, uses the skill value for the player's main hand weapon/shapeshift form.
```lua
GetGlancingBlowChance(playerWeaponSkill: number?, targetDefenseSkill: number) -> result: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetGlancingBlowPenalty
> If no playerWeaponSkill value is provided, uses the skill value for the player's main hand weapon/shapeshift form.
```lua
GetGlancingBlowPenalty(playerWeaponSkill: number?, targetDefenseSkill: number) -> result: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetHaste
```lua
GetHaste() -> result: number
```
Flags: secret when unit stats restricted

#### GetHealthRegen
```lua
GetHealthRegen() -> healthRegen: number, combatHealthRegen: number
```

#### GetHealthRegenFromSpirit
```lua
GetHealthRegenFromSpirit() -> healthRegen: number, combatHealthRegen: number
```

#### GetHitModifier
```lua
GetHitModifier() -> result: number
```
Flags: secret when unit stats restricted

#### GetJailersTowerLevel
```lua
GetJailersTowerLevel() -> result: number
```

#### GetLifesteal
```lua
GetLifesteal() -> result: number
```
Flags: secret when unit stats restricted

#### GetLootSpecialization
```lua
GetLootSpecialization() -> specializationID: number
```

#### GetManaRegen
```lua
GetManaRegen() -> baseManaRegen: number, castingManaRegen: number
```
Flags: secret when unit stats restricted

#### GetManaRegenFromSpirit
```lua
GetManaRegenFromSpirit() -> powerRegen: number, combatPowerRegen: number
```

#### GetMastery
```lua
GetMastery() -> result: number
```
Flags: secret when unit stats restricted

#### GetMasteryEffect
```lua
GetMasteryEffect() -> masteryEffect: number, bonusCoefficient: number
```
Flags: secret when unit stats restricted

#### GetMaxPlayerLevel
```lua
GetMaxPlayerLevel() -> maxPlayerLevel: number
```

#### GetMeleeHaste
```lua
GetMeleeHaste() -> result: number
```
Flags: secret when unit stats restricted

#### GetMeleeHitChanceTakenModifier
```lua
GetMeleeHitChanceTakenModifier() -> result: number
```
Not in Forever.
Flags: secret when unit stats restricted

#### GetModResilienceDamageReduction
```lua
GetModResilienceDamageReduction() -> result: number
```
Flags: secret when unit stats restricted

#### GetMoney
```lua
GetMoney() -> result: number
```

#### GetNormalizedRealmName
```lua
GetNormalizedRealmName() -> result: cstring
```

#### GetOffhandHitModifier
```lua
GetOffhandHitModifier() -> result: number
```
Flags: secret when unit stats restricted

#### GetOverrideAPBySpellPower
```lua
GetOverrideAPBySpellPower() -> result: number
```
Flags: secret when unit stats restricted

#### GetOverrideSpellPowerByAP
```lua
GetOverrideSpellPowerByAP() -> result: number
```
Flags: secret when unit stats restricted

#### GetPVPDesired
```lua
GetPVPDesired() -> result: bool
```

#### GetPVPGearStatRules
```lua
GetPVPGearStatRules() -> result: bool
```

#### GetPVPLifetimeStats
```lua
GetPVPLifetimeStats() -> lifetimeHonorableKills: number, lifetimeMaxPVPRank: PvPRanks
```

#### GetPVPSessionStats
```lua
GetPVPSessionStats() -> honorableKills: number, dishonorableKills: number
```

#### GetPVPTimer
```lua
GetPVPTimer() -> result: number
```

#### GetPVPYesterdayStats
```lua
GetPVPYesterdayStats() -> honorableKills: number, dishonorableKills: number
```

#### GetParryChance
```lua
GetParryChance() -> result: number
```
Flags: secret when unit stats restricted

#### GetParryChanceFromAttribute
```lua
GetParryChanceFromAttribute() -> result: number
```
Flags: secret when unit stats restricted

#### GetPetCritChance
```lua
GetPetCritChance() -> meleeCrit: number, spellCrit: number
```
Flags: secret when unit stats restricted

#### GetPetDodgeChance
```lua
GetPetDodgeChance() -> result: number
```
Flags: secret when unit stats restricted

#### GetPetHitChanceModifier
```lua
GetPetHitChanceModifier() -> result: number
```
Flags: secret when unit stats restricted

#### GetPetMeleeHaste
```lua
GetPetMeleeHaste() -> result: number
```
Flags: secret when unit stats restricted

#### GetPetSpellBonusDamage
```lua
GetPetSpellBonusDamage() -> result: number
```
Flags: secret when unit stats restricted

#### GetPetSpellHitChanceModifier
```lua
GetPetSpellHitChanceModifier() -> result: number
```
Flags: secret when unit stats restricted

#### GetPlayerFacing
```lua
GetPlayerFacing() -> result: number?
```

#### GetPlayerInfoByGUID
```lua
GetPlayerInfoByGUID(guid: WOWGUID) -> localizedClass: cstring, englishClass: cstring, localizedRace: cstring, englishRace: cstring, sex: number, name: string, realmName: cstring, level: number?
```
Flags: secret args ok

#### GetPowerRegen
```lua
GetPowerRegen() -> basePowerRegen: number, castingPowerRegen: number
```
Flags: secret when unit stats restricted

#### GetPowerRegenForPowerType
```lua
GetPowerRegenForPowerType(powerType: number) -> basePowerRegen: number, castingPowerRegen: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetPvpPowerDamage
```lua
GetPvpPowerDamage() -> result: number
```
Flags: secret when unit stats restricted

#### GetPvpPowerHealing
```lua
GetPvpPowerHealing() -> result: number
```
Flags: secret when unit stats restricted

#### GetRangedAttackPowerForStat
```lua
GetRangedAttackPowerForStat(stat: luaIndex, value: number) -> result: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetRangedCritChance
```lua
GetRangedCritChance() -> result: number
```
Flags: secret when unit stats restricted

#### GetRangedHaste
```lua
GetRangedHaste() -> result: number, quiverHaste: number
```
Flags: secret when unit stats restricted

#### GetRangedHitModifier
```lua
GetRangedHitModifier() -> result: number
```
Flags: secret when unit stats restricted

#### GetReleaseTimeRemaining
```lua
GetReleaseTimeRemaining() -> result: number
```

#### GetResSicknessDuration
```lua
GetResSicknessDuration() -> result: string?
```

#### GetRestState
```lua
GetRestState() -> exhaustionID: number, name: cstring, factor: number
```

#### GetRestrictedAccountData
```lua
GetRestrictedAccountData() -> maxLevel: number, maxMoney: WOWMONEY, professionCap: number
```

#### GetRuneCooldown
```lua
GetRuneCooldown(runeIndex: luaIndex) -> startTime: number, duration: number, isRuneReady: bool
```
Flags: secret args only when untainted

#### GetRuneCount
```lua
GetRuneCount(runeIndex: luaIndex) -> result: number
```
Flags: secret args only when untainted

#### GetSheathState
```lua
GetSheathState() -> result: number?
```

#### GetShieldBlock
```lua
GetShieldBlock() -> result: number
```
Flags: secret when unit stats restricted

#### GetSpeed
```lua
GetSpeed() -> result: number
```
Flags: secret when unit stats restricted

#### GetSpellBonusDamage
```lua
GetSpellBonusDamage(school: luaIndex) -> result: number?
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetSpellBonusHealing
```lua
GetSpellBonusHealing() -> result: number
```
Flags: secret when unit stats restricted

#### GetSpellCritChance
```lua
GetSpellCritChance() -> result: number
```
Flags: secret when unit stats restricted

#### GetSpellCritChanceFromStat
```lua
GetSpellCritChanceFromStat(stat: luaIndex, value: number) -> spellCritChance: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetSpellHitModifier
```lua
GetSpellHitModifier() -> result: number
```
Flags: secret when unit stats restricted

#### GetSpellPenetration
```lua
GetSpellPenetration() -> result: number
```
Flags: secret when unit stats restricted

#### GetSturdiness
```lua
GetSturdiness() -> result: number
```
Flags: secret when unit stats restricted

#### GetTaxiBenchmarkMode
```lua
GetTaxiBenchmarkMode() -> result: bool
```

#### GetVersatilityBonus
```lua
GetVersatilityBonus(combatRating: luaIndex) -> result: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetXPExhaustion
```lua
GetXPExhaustion() -> result: number?
```

#### HasAPEffectsSpellPower
```lua
HasAPEffectsSpellPower() -> result: bool
```

#### HasDualWieldPenalty
```lua
HasDualWieldPenalty() -> result: bool
```

#### HasFullControl
```lua
HasFullControl() -> result: bool
```

#### HasIgnoreDualWieldWeapon
```lua
HasIgnoreDualWieldWeapon() -> result: bool
```

#### HasKey
```lua
HasKey() -> hasKey: bool
```

#### HasNoReleaseAura
```lua
HasNoReleaseAura() -> hasCannotReleaseEffect: bool, longestDuration: number, hasUntilCancelledDuration: bool
```

#### HasSPEffectsAttackPower
```lua
HasSPEffectsAttackPower() -> result: bool
```

#### InitiateTrade
```lua
InitiateTrade(guid: UnitToken)
```
Flags: secret args only when untainted

#### IsAccountSecured
```lua
IsAccountSecured() -> result: bool
```

#### IsAdvancedFlyableArea
```lua
IsAdvancedFlyableArea() -> result: bool
```

#### IsCemeterySelectionAvailable
```lua
IsCemeterySelectionAvailable() -> result: bool
```

#### IsCharacterNewlyBoosted
```lua
IsCharacterNewlyBoosted() -> newlyBoosted: bool
```

#### IsDrivableArea
```lua
IsDrivableArea() -> result: bool
```

#### IsDualWielding
```lua
IsDualWielding() -> result: bool
```

#### IsFlyableArea
```lua
IsFlyableArea() -> result: bool
```

#### IsGuildLeader
```lua
IsGuildLeader() -> result: bool
```

#### IsInGuild
```lua
IsInGuild() -> result: bool
```

#### IsInJailersTower
```lua
IsInJailersTower() -> result: bool
```

#### IsIndoors
```lua
IsIndoors() -> result: bool
```

#### IsInsane
```lua
IsInsane() -> result: bool
```

#### IsItemPreferredArmorType
```lua
IsItemPreferredArmorType(itemLocation: ItemLocationMixin) -> isItemPreferredArmorType: bool
```
Flags: secret args only when untainted

#### IsJailersTowerLayerTimeLocked
```lua
IsJailersTowerLayerTimeLocked(layerLevel: number) -> result: cstring
```
Flags: secret args only when untainted

#### IsLoggedIn
```lua
IsLoggedIn() -> result: bool
```

#### IsMounted
```lua
IsMounted() -> result: bool
```

#### IsOnGroundFloorInJailersTower
```lua
IsOnGroundFloorInJailersTower() -> result: bool
```

#### IsOutOfBounds
```lua
IsOutOfBounds() -> result: bool
```

#### IsOutdoors
```lua
IsOutdoors() -> result: bool
```

#### IsPVPTimerRunning
```lua
IsPVPTimerRunning() -> result: bool
```

#### IsPlayerInWorld
```lua
IsPlayerInWorld() -> result: bool
```

#### IsPlayerMoving
```lua
IsPlayerMoving() -> result: bool
```

#### IsRangedWeapon
```lua
IsRangedWeapon() -> result: bool
```

#### IsResting
```lua
IsResting() -> result: bool
```

#### IsRestrictedAccount
```lua
IsRestrictedAccount() -> result: bool
```

#### IsStealthed
```lua
IsStealthed() -> result: bool
```

#### IsXPUserDisabled
```lua
IsXPUserDisabled() -> result: bool
```

#### NoPlayTime
```lua
NoPlayTime() -> result: bool?
```

#### NotifyInspect
```lua
NotifyInspect(targetGUID: UnitToken)
```
Flags: secret args only when untainted

#### PartialPlayTime
```lua
PartialPlayTime() -> result: bool?
```

#### PlayerCanTeleport
```lua
PlayerCanTeleport() -> result: bool
```

#### PlayerEffectiveAttackPower
```lua
PlayerEffectiveAttackPower() -> mainHandAttackPower: number, offHandAttackPower: number, rangedAttackPower: number, baseAttackPower: number, baseRangedAttackPower: number
```
Flags: secret when unit stats restricted

#### PlayerGetTimerunningSeasonID
```lua
PlayerGetTimerunningSeasonID() -> timerunningSeasonID: number?
```

#### PlayerIsInCombat
```lua
PlayerIsInCombat() -> playerIsInCombat: bool
```

#### PlayerIsTimerunning
```lua
PlayerIsTimerunning() -> playerIsTimerunning: bool
```

#### PortGraveyard
```lua
PortGraveyard()
```

#### RandomRoll
```lua
RandomRoll(min: number, max: number)
```
Flags: secret args only when untainted

#### ReagentsFromBankAllowed
```lua
ReagentsFromBankAllowed() -> allowed: bool
```

#### RepopMe
```lua
RepopMe()
```

#### RequestTimePlayed
```lua
RequestTimePlayed()
```

#### RespondInstanceLock
```lua
RespondInstanceLock(acceptLock: bool)
```
Flags: secret args only when untainted

#### ResurrectGetOfferer
```lua
ResurrectGetOfferer() -> name: cstring
```

#### ResurrectHasSickness
```lua
ResurrectHasSickness() -> result: bool
```

#### ResurrectHasTimer
```lua
ResurrectHasTimer() -> result: bool
```

#### RetrieveCorpse
```lua
RetrieveCorpse()
```

#### SetAllowLowLevelRaid
```lua
SetAllowLowLevelRaid(allow: bool)
```
Flags: secret args only when untainted

#### SetAllowRecentAlliesSeeLocation
```lua
SetAllowRecentAlliesSeeLocation(allowRecentAlliesSeeLocation: bool)
```
Flags: secret args only when untainted

#### SetAutoDeclineGuildInvites
```lua
SetAutoDeclineGuildInvites(allow: bool)
```
Flags: secret args only when untainted

#### SetAutoDeclineNeighborhoodInvites
```lua
SetAutoDeclineNeighborhoodInvites(allow: bool)
```
Flags: secret args only when untainted

#### SetCemeteryPreference
```lua
SetCemeteryPreference(cemetaryID: number)
```
Flags: secret args only when untainted

#### SetLootSpecialization
```lua
SetLootSpecialization(specializationID: number)
```
Flags: secret args only when untainted

#### SetTaxiBenchmarkMode
```lua
SetTaxiBenchmarkMode(enable: bool)
```
Flags: secret args only when untainted

#### ShouldDisplayRaidRolesInSocialFrame
```lua
ShouldDisplayRaidRolesInSocialFrame() -> result: bool
```

#### ShouldDisplayStoryModeTooltipInSocialFrame
```lua
ShouldDisplayStoryModeTooltipInSocialFrame() -> result: bool
```

#### ShouldShowIslandsWeeklyPOI
```lua
ShouldShowIslandsWeeklyPOI() -> result: bool
```

#### ShouldShowSpecialSplashScreen
```lua
ShouldShowSpecialSplashScreen() -> result: bool
```

#### ShowCloak
```lua
ShowCloak(show: bool)
```
Flags: secret args only when untainted

#### ShowHelm
```lua
ShowHelm(show: bool)
```
Flags: secret args only when untainted

#### ShowingCloak
```lua
ShowingCloak() -> result: bool
```

#### ShowingHelm
```lua
ShowingHelm() -> result: bool
```

#### SitStandOrDescendStart
```lua
SitStandOrDescendStart()
```
Flags: restricted

#### SplashFrameCanBeShown
```lua
SplashFrameCanBeShown() -> result: bool
```

#### StartAttack
```lua
StartAttack(name: cstring, exactMatch: bool)
```
Flags: secret args only when untainted

#### StopAttack
```lua
StopAttack()
```

#### Stuck
```lua
Stuck()
```

#### TimeoutResurrect
```lua
TimeoutResurrect()
```

#### ToggleSelfHighlight
```lua
ToggleSelfHighlight() -> enabled: bool
```

#### ToggleSheath
```lua
ToggleSheath()
```

#### ToggleSit
```lua
ToggleSit()
```
Flags: restricted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PLAYER_IN_COMBAT_CHANGED` | inCombat | ✅ | ✅ |  |
| `PLAYER_TARGET_DIED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### PlayerAttackPowerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `mainHandAttackPower` | number |  |
| `offHandAttackPower` | number |  |
| `rangedAttackPower` | number |  |
| `baseAttackPower` | number |  |
| `baseRangedAttackPower` | number |  |

