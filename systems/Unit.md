# Unit (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CanEjectPassengerFromSeat(virtualSeatIndex)` | result | ✅ | ✅ |  |
| `CanSwitchVehicleSeat()` | result | ✅ | ✅ |  |
| `ClosestGameObjectPosition(gameObjectID)` | xPos, yPos, distance | ✅ | ✅ | secret returns |
| `ClosestUnitPosition(creatureID)` | xPos, yPos, distance | ✅ | ✅ | secret returns |
| `CreateUnitHealPredictionCalculator()` | healPredictionCalculator | ✅ | ✅ |  |
| `EjectPassengerFromSeat(virtualSeatIndex)` |  | ✅ | ✅ |  |
| `GetComboPoints(unit, target)` | result | ✅ | ✅ |  |
| `GetNegativeCorruptionEffectInfo()` | corruptionEffects | ✅ | ✅ |  |
| `GetUnitChargedPowerPoints(unit)` | pointIndices | ✅ | ✅ |  |
| `GetUnitEmpowerHoldAtMaxTime(unit)` | holdAtMaxTime | ✅ | ✅ | secret when spellcast restricted |
| `GetUnitEmpowerMinHoldTime(unit)` | minHoldTime | ✅ | ✅ | secret when spellcast restricted |
| `GetUnitEmpowerStageDuration(unit, index)` | duration | ✅ | ✅ | secret when spellcast restricted |
| `GetUnitHealthModifier(unit)` | result | ✅ | ✅ |  |
| `GetUnitMaxHealthModifier(unit)` | result | ✅ | ✅ |  |
| `GetUnitPowerBarInfo(unitToken)` | info | ✅ | ✅ |  |
| `GetUnitPowerBarInfoByID(barID)` | info | ✅ | ✅ |  |
| `GetUnitPowerBarStrings(unitToken)` | name, tooltip, cost | ✅ | ✅ |  |
| `GetUnitPowerBarStringsByID(barID)` | name, tooltip, cost | ✅ | ✅ |  |
| `GetUnitPowerBarTextureInfo(unitToken, textureIndex, [timerIndex])` | texture, colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetUnitPowerBarTextureInfoByID(barID, textureIndex)` | texture, colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetUnitPowerModifier(unit)` | result | ✅ | ✅ |  |
| `GetUnitSpeed(unit)` | currentSpeed, runSpeed, flightSpeed, swimSpeed | ✅ | ✅ | secret when unit stats restricted |
| `GetUnitTotalModifiedMaxHealthPercent(unit)` | result | ✅ | ✅ |  |
| `GetVehicleUIIndicator(vehicleIndicatorID)` | backgroundTextureID, numSeatIndicators | ✅ | ✅ |  |
| `GetVehicleUIIndicatorSeat(vehicleIndicatorID, indicatorSeatIndex)` | virtualSeatIndex, xPos, yPos | ✅ | ✅ |  |
| `IsFalling([unit])` | result | ✅ | ✅ |  |
| `IsFlying([unit])` | result | ✅ | ✅ |  |
| `IsPlayerInGuildFromGUID(playerGUID)` | IsInGuild | ✅ | ✅ |  |
| `IsSubmerged([unit])` | result | ✅ | ✅ |  |
| `IsSwimming([unit])` | result | ✅ | ✅ |  |
| `IsUnitModelReadyForUI(unitToken)` | isReady | ✅ | ✅ |  |
| `PlayerIsPVPInactive(unit)` | result | ✅ | ✅ |  |
| `PlayerIsSpellTarget(unit)` | result | ✅ | ✅ | secret returns |
| `PlayerVehicleHasComboPoints()` | vehicleHasComboPoints | ✅ | ✅ |  |
| `RegionalUniqueNamesEnabled()` | result | ✅ | ✅ |  |
| `ReportPlayerIsPVPAFK(unit)` |  | ✅ | ✅ | restricted |
| `ResistancePercent(resistance, casterLevel)` | result | ✅ | ✅ |  |
| `SetPortraitTexture(textureObject, unitToken, disableMasking)` |  | ✅ | ✅ |  |
| `SetPortraitTextureFromCreatureDisplayID(textureObject, creatureDisplayID)` |  | ✅ | ✅ |  |
| `SetUnitCursorTexture(textureObject, unit, [style], [includeLowPriority], [preferGamepadIcon])` | hasCursor | ✅ | ✅ |  |
| `UnitAffectingCombat(unit)` | result | ✅ | ✅ |  |
| `UnitAlliedRaceInfo(unit)` | isAlliedRace, hasHeritageArmorUnlocked | ✅ | ✅ |  |
| `UnitArmor(unit)` | base, effective, real, bonus | ✅ | ✅ | secret when unit stats restricted |
| `UnitAttackPower(unit)` | attackPower, posBuff, negBuff | ✅ | ✅ | secret when unit stats restricted |
| `UnitAttackSpeed(unit)` | attackSpeed, offhandAttackSpeed, rangedAttackSpeed | ✅ | ✅ | secret when unit stats restricted |
| `UnitBattlePetLevel(unit)` | result | ✅ | ✅ |  |
| `UnitBattlePetSpeciesID(unit)` | result | ✅ | ✅ |  |
| `UnitBattlePetType(unit)` | result | ✅ | ✅ |  |
| `UnitCanAssist(unit, target, canAssistImmunePC, canAssistUninteractable)` | result | ✅ | ✅ |  |
| `UnitCanAttack(unit, target)` | result | ✅ | ✅ |  |
| `UnitCanCooperate(unit, target)` | result | ✅ | ✅ |  |
| `UnitCanPetBattle(unit, target)` | result | ✅ | ✅ |  |
| `UnitCastingDuration(unit)` | duration | ✅ | ✅ | secret returns |
| `UnitCastingInfo(unit)` | name, displayName, textureID, startTimeMs, endTimeMs, isTradeskill, castID, notInterruptible, castingSpellID, castBarID, delayTimeMs | ✅ | ✅ | secret when spellcast restricted |
| `UnitChannelDuration(unit)` | duration | ✅ | ✅ |  |
| `UnitChannelInfo(unit)` | name, displayName, textureID, startTimeMs, endTimeMs, isTradeskill, notInterruptible, spellID, isEmpowered, numEmpowerStages, castBarID | ✅ | ✅ | secret when spellcast restricted |
| `UnitChromieTimeID(unit)` | ID | ✅ | ✅ |  |
| `UnitClass(unit)` | className, classFilename, classID | ✅ | ✅ | secret when unit identity restricted |
| `UnitClassBase(unit)` | classFilename, classID | ✅ | ✅ | secret when unit identity restricted |
| `UnitClassFromGUID(unitGUID)` | className, classFilename, classID | ✅ | ✅ | secret args ok |
| `UnitClassification(unit)` | result | ✅ | ✅ |  |
| `UnitControllingVehicle(unit)` | result | ✅ | ✅ |  |
| `UnitCreatureFamily(unit)` | name, id | ✅ | ✅ | secret when unit identity restricted |
| `UnitCreatureID(unit)` | creatureID | ✅ | ✅ | secret when unit identity restricted |
| `UnitCreatureType(unit)` | name, id | ✅ | ✅ | secret when unit identity restricted |
| `UnitDamage(unit)` | minDamage, maxDamage, offhandMinDamage, offhandMaxDamage, posBuff, negBuff, percent | ✅ | ✅ | secret when unit stats restricted |
| `UnitDefenseSkill(unit)` | base, modifier | ✅ | ✅ | secret when unit stats restricted |
| `UnitDetailedThreatSituation(unit, mobGUID)` | isTanking, status, scaledPercentage, rawPercentage, rawThreat | ✅ | ✅ |  |
| `UnitDistanceSquared(unit)` | distance, checkedDistance | ✅ | ✅ |  |
| `UnitEffectiveLevel(name)` | result | ✅ | ✅ |  |
| `UnitEmpoweredChannelDuration(unit, includeHoldAtMaxTime)` | duration | ✅ | ✅ |  |
| `UnitEmpoweredStageDurations(unit)` | duration | ✅ | ✅ |  |
| `UnitEmpoweredStagePercentages(unit, includeHoldAtMaxTime)` | percentages | ✅ | ✅ |  |
| `UnitExists([unit])` | result | ✅ | ✅ |  |
| `UnitFactionGroup(unitName, checkDisplayRace)` | factionGroupTag, localized | ✅ | ✅ |  |
| `UnitFullName(unit)` | unitName, unitServer | ✅ | ✅ | secret when unit identity restricted |
| `UnitGUID(unit)` | result | ✅ | ✅ | secret when unit identity restricted |
| `UnitGetDetailedHealPrediction(unit, [healerUnit], healPredictionCalculator)` |  | ✅ | ✅ |  |
| `UnitGetIncomingHeals(unit, [healerGUID])` | result | ✅ | ✅ | secret returns |
| `UnitGetTotalAbsorbs(unit)` | result | ✅ | ✅ | secret returns |
| `UnitGetTotalHealAbsorbs(unit)` | result | ✅ | ✅ | secret returns |
| `UnitGroupRolesAssigned([unit])` | result | ✅ | ✅ | secret when unit identity restricted |
| `UnitGroupRolesAssignedEnum([unit])` | result | ✅ | ✅ | secret when unit identity restricted |
| `UnitHPPerStamina(unit)` | result | ✅ | ✅ |  |
| `UnitHasEffectivelyTankAura([unit])` | result | ✅ | ✅ | secret when unit identity restricted |
| `UnitHasLootInteraction(unit)` | result | ✅ | ✅ |  |
| `UnitHasMouseoverHighlight(unit)` | result | ✅ | ✅ |  |
| `UnitHasPowerType(unitToken, powerType)` | hasPower | ✅ | ✅ |  |
| `UnitHasRelicSlot(unit)` | result | ✅ | ✅ |  |
| `UnitHasVehiclePlayerFrameUI([unit])` | result | ✅ | ✅ |  |
| `UnitHasVehicleUI([unit])` | result | ✅ | ✅ |  |
| `UnitHealth(unit, usePredicted)` | result | ✅ | ✅ | secret returns |
| `UnitHealthMax(unit)` | result | ✅ | ✅ |  |
| `UnitHealthMissing(unit, usePredicted)` | result | ✅ | ✅ | secret returns |
| `UnitHealthPercent(unit, usePredicted, [curve])` | result | ✅ | ✅ | secret returns |
| `UnitHonor(unit)` | result | ✅ | ✅ |  |
| `UnitHonorLevel(unit)` | result | ✅ | ✅ | secret when unit identity restricted |
| `UnitHonorMax(unit)` | result | ✅ | ✅ |  |
| `UnitInAnyGroup([unit], [partyIndex])` | result | ✅ | ✅ |  |
| `UnitInBattleground([unit], [partyIndex])` | result | ✅ | ✅ |  |
| `UnitInOtherParty(unit)` | inOtherParty | ✅ | ✅ |  |
| `UnitInParty([unit], [partyIndex])` | result | ✅ | ✅ |  |
| `UnitInPartyIsAI([unit])` | result | ✅ | ✅ |  |
| `UnitInPartyShard(unit)` | inPartyShard | ✅ | ✅ |  |
| `UnitInRaid([unit], [partyIndex])` | result | ✅ | ✅ | secret when unit identity restricted |
| `UnitInRange(unit)` | inRange, checkedRange | ✅ | ✅ | secret returns |
| `UnitInSubgroup([unit], [partyIndex])` | result | ✅ | ✅ |  |
| `UnitInVehicle(unit)` | result | ✅ | ✅ |  |
| `UnitInVehicleControlSeat([unit])` | result | ✅ | ✅ |  |
| `UnitInVehicleHidesPetFrame([unit])` | result | ✅ | ✅ |  |
| `UnitIsAFK(unit)` | result | ✅ | ✅ | secret in chat lockdown |
| `UnitIsBattlePet(unit)` | result | ✅ | ✅ |  |
| `UnitIsBattlePetCompanion(unit)` | result | ✅ | ✅ |  |
| `UnitIsBossMob(unit)` | result | ✅ | ✅ |  |
| `UnitIsCharmed([unit])` | result | ✅ | ✅ |  |
| `UnitIsConnected(unit)` | isConnected | ✅ | ✅ |  |
| `UnitIsControlling(unit)` | result | ✅ | ✅ |  |
| `UnitIsCorpse([unit])` | result | ✅ | ✅ |  |
| `UnitIsDND(unit)` | result | ✅ | ✅ | secret in chat lockdown |
| `UnitIsDead(unit)` | result | ✅ | ✅ |  |
| `UnitIsDeadOrGhost(unit)` | result | ✅ | ✅ |  |
| `UnitIsEnemy(unit, target)` | result | ✅ | ✅ |  |
| `UnitIsFeignDeath(unit)` | result | ✅ | ✅ |  |
| `UnitIsFriend(unit, target)` | result | ✅ | ✅ |  |
| `UnitIsGameObject([unit])` | result | ✅ | ✅ |  |
| `UnitIsGhost(unit)` | result | ✅ | ✅ |  |
| `UnitIsGroupAssistant(unit)` | isAssistant | ✅ | ✅ | secret when unit identity restricted |
| `UnitIsGroupLeader(unit, [partyCategory])` | isLeader | ✅ | ✅ | secret when unit identity restricted |
| `UnitIsHumanPlayer([unit], [partyIndex])` | result | ✅ | ✅ |  |
| `UnitIsInInteractRange(unit)` | result | ✅ | ✅ |  |
| `UnitIsInMyGuild(unit)` | result | ✅ | ✅ |  |
| `UnitIsInteractable([unit])` | result | ✅ | ✅ |  |
| `UnitIsLieutenant(unit)` | result | ✅ | ✅ |  |
| `UnitIsMercenary(name)` | result | ✅ | ✅ |  |
| `UnitIsMinion(unit)` | result | ✅ | ✅ |  |
| `UnitIsNPCAsPlayer([unit])` | result | ✅ | ✅ |  |
| `UnitIsOtherPlayersBattlePet([unit])` | result | ✅ | ✅ |  |
| `UnitIsOtherPlayersPet([unit])` | result | ✅ | ✅ |  |
| `UnitIsOwnerOrControllerOfUnit(controllingUnit, controlledUnit)` | unitIsOwnerOrControllerOfUnit | ✅ | ✅ | secret when unit identity restricted |
| `UnitIsPVP(unit)` | result | ✅ | ✅ | secret when unit identity restricted |
| `UnitIsPVPFreeForAll(unit)` | result | ✅ | ✅ |  |
| `UnitIsPVPSanctuary([unit])` | result | ✅ | ✅ |  |
| `UnitIsPlayer([unit], [partyIndex])` | result | ✅ | ✅ |  |
| `UnitIsPlayerControlledOrGroupMember(unit)` | result | ✅ | ✅ |  |
| `UnitIsPossessed([unit])` | result | ✅ | ✅ |  |
| `UnitIsQuestBoss(unit)` | result | ✅ | ✅ |  |
| `UnitIsRaidOfficer([unit])` | result | ✅ | ✅ | secret when unit identity restricted |
| `UnitIsSameServer(unitName)` | result | ✅ | ✅ |  |
| `UnitIsTapDenied(unit)` | result | ✅ | ✅ |  |
| `UnitIsTrivial(unit)` | result | ✅ | ✅ |  |
| `UnitIsUnconscious(unit)` | result | ✅ | ✅ |  |
| `UnitIsUnit(unit1, unit2)` | result | ✅ | ✅ |  |
| `UnitIsVisible([unit])` | result | ✅ | ✅ |  |
| `UnitIsWildBattlePet(unit)` | result | ✅ | ✅ |  |
| `UnitLeadsAnyGroup(unit)` | isLeader | ✅ | ✅ | secret when unit identity restricted |
| `UnitLevel(name)` | result | ✅ | ✅ |  |
| `UnitName(unit)` | unitName, unitServer | ✅ | ✅ | secret args ok |
| `UnitNameFromGUID(unitGUID)` | unitName, unitServer | ✅ | ✅ | secret args ok, secret when unit identity restricted |
| `UnitNameUnmodified(unit)` | unitName, unitServer | ✅ | ✅ | secret when unit identity restricted |
| `UnitNameplateShowsWidgetsOnly(unit)` | nameplateShowsWidgetsOnly | ✅ | ✅ |  |
| `UnitNumPowerBarTimers(unit)` | result | ✅ | ✅ |  |
| `UnitOnTaxi(unit)` | result | ✅ | ✅ |  |
| `UnitOwnerGUID(unit)` | ownerGUID | ✅ | ✅ | secret when unit identity restricted |
| `UnitPVPName(unit)` | result | ✅ | ✅ | secret when unit identity restricted |
| `UnitPartialPower(unitToken, [powerType], unmodified)` | partialPower | ✅ | ✅ |  |
| `UnitPercentHealthFromGUID(unitGUID)` | percentHealth | ✅ | ✅ | secret args ok, secret returns |
| `UnitPhaseReason(unit)` | reason | ✅ | ✅ | secret when unit identity restricted |
| `UnitPlayerControlled([unit])` | result | ✅ | ✅ |  |
| `UnitPlayerOrPetInParty([unit], [partyIndex])` | result | ✅ | ✅ |  |
| `UnitPlayerOrPetInRaid([unit], [partyIndex])` | result | ✅ | ✅ |  |
| `UnitPosition(unit)` | positionX, positionY, positionZ, mapID | ✅ | ✅ |  |
| `UnitPower(unitToken, [powerType], unmodified)` | power | ✅ | ✅ |  |
| `UnitPowerBarID(unitToken)` | barID | ✅ | ✅ |  |
| `UnitPowerBarTimerInfo(unit, index)` | duration, expiration, barID, auraID | ✅ | ✅ | secret returns |
| `UnitPowerDisplayMod(powerType)` | displayMod | ✅ | ✅ |  |
| `UnitPowerMax(unitToken, [powerType], unmodified)` | maxPower | ✅ | ✅ |  |
| `UnitPowerMissing(unitToken, [powerType], unmodified)` | result | ✅ | ✅ |  |
| `UnitPowerPercent(unitToken, [powerType], unmodified, [curve])` | result | ✅ | ✅ |  |
| `UnitPowerType(unit, index)` | powerType, powerTypeToken, rgbX, rgbY, rgbZ | ✅ | ✅ |  |
| `UnitPvpClassification(unit)` | classification | ✅ | ✅ |  |
| `UnitQuestTrivialLevelRange(unit)` | levelRange | ✅ | ✅ |  |
| `UnitQuestTrivialLevelRangeScaling(unit)` | levelRange | ✅ | ✅ |  |
| `UnitRace(unit)` | localizedRaceName, englishRaceName, raceID | ✅ | ✅ | secret when unit identity restricted |
| `UnitRangedAttackPower(unit)` | attackPower, posBuff, negBuff | ✅ | ✅ | secret when unit stats restricted |
| `UnitRangedDamage(unit)` | speed, minDamage, maxDamage, posBuff, negBuff, percent | ✅ | ✅ | secret when unit stats restricted |
| `UnitReaction(unit, target)` | result | ✅ | ✅ |  |
| `UnitRealmRelationship(unit)` | realmRelationship | ✅ | ✅ |  |
| `UnitResistance(unit, damageClass)` | baseResistance, realResistance, effectiveResistance, bonusResistance | ✅ | ✅ | secret when unit identity restricted |
| `UnitSelectionColor(unit, useExtendedColors)` | resultR, resultG, resultB, resultA | ✅ | ✅ |  |
| `UnitSelectionType(unit, useExtendedColors)` | result | ✅ | ✅ |  |
| `UnitSex(unit)` | sex | ✅ | ✅ | secret when unit identity restricted |
| `UnitSexBase(unit)` | sex | ✅ | ✅ | secret when unit identity restricted |
| `UnitShouldDisplayName(unit)` | result | ✅ | ✅ |  |
| `UnitShouldDisplaySpellTargetName(unit)` | result | ✅ | ✅ |  |
| `UnitSpellHaste(unit)` | result | ✅ | ✅ | secret when unit stats restricted |
| `UnitSpellTargetClass(unit)` | classFilename | ✅ | ✅ | secret returns |
| `UnitSpellTargetName(unit)` | targetName | ✅ | ✅ | secret returns |
| `UnitStagger(unit)` | result | ✅ | ✅ |  |
| `UnitStat(unit, index)` | currentStat, effectiveStat, statPositiveBuff, statNegativeBuff | ✅ | ✅ | secret when unit stats restricted |
| `UnitSwitchToVehicleSeat(unit, virtualSeatIndex)` |  | ✅ | ✅ |  |
| `UnitTargetsVehicleInRaidUI([unit])` | result | ✅ | ✅ |  |
| `UnitThreatLeadSituation(unit, mobGUID)` | result | ✅ | ✅ |  |
| `UnitThreatPercentageOfLead(unit, mobGUID)` | result | ✅ | ✅ |  |
| `UnitThreatSituation(unit, [mobGUID])` | result | ✅ | ✅ |  |
| `UnitTokenFromGUID(unitGUID)` | unitToken | ✅ | ✅ | secret args ok, secret when unit identity restricted |
| `UnitTreatAsPlayerForDisplay(unit)` | treatAsPlayer | ✅ | ✅ |  |
| `UnitTrialBankedLevels(unit)` | bankedLevels, xpIntoCurrentLevel, xpForNextLevel | ✅ | ✅ |  |
| `UnitTrialXP(unit)` | result | ✅ | ✅ |  |
| `UnitUsesAmmo(unit)` | result | ✅ | ✅ |  |
| `UnitUsingVehicle(unit)` | result | ✅ | ✅ |  |
| `UnitVehicleSeatCount(unit)` | result | ✅ | ✅ |  |
| `UnitVehicleSeatInfo(unit, virtualSeatIndex)` | controlType, occupantName, serverName, ejectable, canSwitchSeats | ✅ | ✅ |  |
| `UnitVehicleSkin([unit])` | result | ✅ | ✅ |  |
| `UnitWeaponAttackPower(unit)` | mainHandWeaponAttackPower, offHandWeaponAttackPower, rangedWeaponAttackPower | ✅ | ✅ | secret when unit stats restricted |
| `UnitWidgetSet(unit)` | uiWidgetSet | ✅ | ✅ |  |
| `UnitXP(unit)` | result | ✅ | ✅ |  |
| `UnitXPMax(unit)` | result | ✅ | ✅ |  |
| `WorldLootObjectExists([unit])` | result | ✅ | ✅ |  |

### Signatures

#### CanEjectPassengerFromSeat
```lua
CanEjectPassengerFromSeat(virtualSeatIndex: luaIndex) -> result: bool
```
Flags: secret args only when untainted

#### CanSwitchVehicleSeat
```lua
CanSwitchVehicleSeat() -> result: bool
```

#### ClosestGameObjectPosition
```lua
ClosestGameObjectPosition(gameObjectID: number) -> xPos: number, yPos: number, distance: number
```
Flags: secret returns, secret args only when untainted

#### ClosestUnitPosition
```lua
ClosestUnitPosition(creatureID: number) -> xPos: number, yPos: number, distance: number
```
Flags: secret returns, secret args only when untainted

#### CreateUnitHealPredictionCalculator
```lua
CreateUnitHealPredictionCalculator() -> healPredictionCalculator: UnitHealPredictionCalculator
```

#### EjectPassengerFromSeat
```lua
EjectPassengerFromSeat(virtualSeatIndex: luaIndex)
```
Flags: secret args only when untainted

#### GetComboPoints
```lua
GetComboPoints(unit: UnitTokenPvPRestrictedForAddOns, target: UnitTokenPvPRestrictedForAddOns) -> result: number
```
Flags: secret args only when untainted

#### GetNegativeCorruptionEffectInfo
```lua
GetNegativeCorruptionEffectInfo() -> corruptionEffects: CorruptionEffectInfo[]
```

#### GetUnitChargedPowerPoints
```lua
GetUnitChargedPowerPoints(unit: UnitToken) -> pointIndices: number[]
```
Flags: secret args only when untainted

#### GetUnitEmpowerHoldAtMaxTime
```lua
GetUnitEmpowerHoldAtMaxTime(unit: UnitToken) -> holdAtMaxTime: number
```
Flags: secret when spellcast restricted, secret args only when untainted

#### GetUnitEmpowerMinHoldTime
```lua
GetUnitEmpowerMinHoldTime(unit: UnitToken) -> minHoldTime: number
```
Flags: secret when spellcast restricted, secret args only when untainted

#### GetUnitEmpowerStageDuration
```lua
GetUnitEmpowerStageDuration(unit: UnitToken, index: number) -> duration: number
```
Flags: secret when spellcast restricted, secret args only when untainted

#### GetUnitHealthModifier
```lua
GetUnitHealthModifier(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### GetUnitMaxHealthModifier
```lua
GetUnitMaxHealthModifier(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### GetUnitPowerBarInfo
```lua
GetUnitPowerBarInfo(unitToken: UnitToken) -> info: UnitPowerBarInfo
```
Flags: secret args only when untainted

#### GetUnitPowerBarInfoByID
```lua
GetUnitPowerBarInfoByID(barID: number) -> info: UnitPowerBarInfo
```
Flags: secret args only when untainted

#### GetUnitPowerBarStrings
```lua
GetUnitPowerBarStrings(unitToken: UnitToken) -> name: cstring?, tooltip: cstring?, cost: cstring?
```
Flags: secret args only when untainted

#### GetUnitPowerBarStringsByID
```lua
GetUnitPowerBarStringsByID(barID: number) -> name: cstring?, tooltip: cstring?, cost: cstring?
```
Flags: secret args only when untainted

#### GetUnitPowerBarTextureInfo
```lua
GetUnitPowerBarTextureInfo(unitToken: UnitToken, textureIndex: luaIndex, timerIndex: luaIndex?) -> texture: fileID, colorR: number, colorG: number, colorB: number, colorA: number
```
Flags: secret args only when untainted

#### GetUnitPowerBarTextureInfoByID
```lua
GetUnitPowerBarTextureInfoByID(barID: number, textureIndex: luaIndex) -> texture: fileID, colorR: number, colorG: number, colorB: number, colorA: number
```
Flags: secret args only when untainted

#### GetUnitPowerModifier
```lua
GetUnitPowerModifier(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### GetUnitSpeed
```lua
GetUnitSpeed(unit: UnitToken) -> currentSpeed: number, runSpeed: number, flightSpeed: number, swimSpeed: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### GetUnitTotalModifiedMaxHealthPercent
```lua
GetUnitTotalModifiedMaxHealthPercent(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### GetVehicleUIIndicator
```lua
GetVehicleUIIndicator(vehicleIndicatorID: number) -> backgroundTextureID: fileID, numSeatIndicators: number
```
Flags: secret args only when untainted

#### GetVehicleUIIndicatorSeat
```lua
GetVehicleUIIndicatorSeat(vehicleIndicatorID: number, indicatorSeatIndex: luaIndex) -> virtualSeatIndex: number, xPos: number, yPos: number
```
Flags: secret args only when untainted

#### IsFalling
```lua
IsFalling(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### IsFlying
```lua
IsFlying(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### IsPlayerInGuildFromGUID
```lua
IsPlayerInGuildFromGUID(playerGUID: WOWGUID) -> IsInGuild: bool
```
Flags: secret args only when untainted

#### IsSubmerged
```lua
IsSubmerged(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### IsSwimming
```lua
IsSwimming(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### IsUnitModelReadyForUI
```lua
IsUnitModelReadyForUI(unitToken: UnitToken) -> isReady: bool
```
Flags: secret args only when untainted

#### PlayerIsPVPInactive
```lua
PlayerIsPVPInactive(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### PlayerIsSpellTarget
> If the unit is currently casting a spell, returns whether spell's target unit is the player. Returns false if the unit is not casting a spell or the spell has no target.
```lua
PlayerIsSpellTarget(unit: UnitToken) -> result: bool
```
Flags: secret returns, secret args only when untainted

#### PlayerVehicleHasComboPoints
```lua
PlayerVehicleHasComboPoints() -> vehicleHasComboPoints: bool
```

#### RegionalUniqueNamesEnabled
```lua
RegionalUniqueNamesEnabled() -> result: bool
```

#### ReportPlayerIsPVPAFK
```lua
ReportPlayerIsPVPAFK(unit: UnitToken)
```
Flags: restricted, secret args only when untainted

#### ResistancePercent
```lua
ResistancePercent(resistance: number, casterLevel: number) -> result: number
```
Flags: secret args only when untainted

#### SetPortraitTexture
```lua
SetPortraitTexture(textureObject: SimpleTexture, unitToken: UnitToken, disableMasking: bool)
```
Flags: secret args only when untainted

#### SetPortraitTextureFromCreatureDisplayID
```lua
SetPortraitTextureFromCreatureDisplayID(textureObject: SimpleTexture, creatureDisplayID: number)
```
Flags: secret args only when untainted

#### SetUnitCursorTexture
```lua
SetUnitCursorTexture(textureObject: SimpleTexture, unit: UnitToken, style: CursorStyle?, includeLowPriority: bool?, preferGamepadIcon: bool?) -> hasCursor: bool
```
Flags: secret args only when untainted

#### UnitAffectingCombat
```lua
UnitAffectingCombat(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitAlliedRaceInfo
```lua
UnitAlliedRaceInfo(unit: UnitToken) -> isAlliedRace: bool, hasHeritageArmorUnlocked: bool
```
Flags: secret args only when untainted

#### UnitArmor
```lua
UnitArmor(unit: UnitToken) -> base: number, effective: number, real: number, bonus: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitAttackPower
```lua
UnitAttackPower(unit: UnitToken) -> attackPower: number, posBuff: number, negBuff: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitAttackSpeed
```lua
UnitAttackSpeed(unit: UnitToken) -> attackSpeed: number, offhandAttackSpeed: number?, rangedAttackSpeed: number?
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitBattlePetLevel
```lua
UnitBattlePetLevel(unit: UnitToken) -> result: number?
```
Flags: secret args only when untainted

#### UnitBattlePetSpeciesID
```lua
UnitBattlePetSpeciesID(unit: UnitToken) -> result: number?
```
Flags: secret args only when untainted

#### UnitBattlePetType
```lua
UnitBattlePetType(unit: UnitToken) -> result: number?
```
Flags: secret args only when untainted

#### UnitCanAssist
```lua
UnitCanAssist(unit: UnitToken, target: UnitToken, canAssistImmunePC: bool, canAssistUninteractable: bool) -> result: bool
```
Flags: secret args only when untainted

#### UnitCanAttack
```lua
UnitCanAttack(unit: UnitToken, target: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitCanCooperate
```lua
UnitCanCooperate(unit: UnitToken, target: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitCanPetBattle
```lua
UnitCanPetBattle(unit: UnitToken, target: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitCastingDuration
```lua
UnitCastingDuration(unit: UnitTokenPvPRestrictedForAddOns) -> duration: LuaDurationObject
```
Flags: secret returns, secret args only when untainted

#### UnitCastingInfo
```lua
UnitCastingInfo(unit: UnitTokenPvPRestrictedForAddOns) -> name: cstring, displayName: string, textureID: fileID, startTimeMs: number, endTimeMs: number, isTradeskill: bool, castID: WOWGUID, notInterruptible: bool?, castingSpellID: number, castBarID: UnitCastBarID?, delayTimeMs: number
```
Flags: secret when spellcast restricted, secret args only when untainted

#### UnitChannelDuration
```lua
UnitChannelDuration(unit: UnitTokenPvPRestrictedForAddOns) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### UnitChannelInfo
```lua
UnitChannelInfo(unit: UnitTokenPvPRestrictedForAddOns) -> name: cstring, displayName: cstring, textureID: fileID, startTimeMs: number, endTimeMs: number, isTradeskill: bool, notInterruptible: bool?, spellID: number, isEmpowered: bool, numEmpowerStages: number, castBarID: UnitCastBarID?
```
Flags: secret when spellcast restricted, secret args only when untainted

#### UnitChromieTimeID
```lua
UnitChromieTimeID(unit: UnitToken) -> ID: number
```
Flags: secret args only when untainted

#### UnitClass
```lua
UnitClass(unit: UnitToken) -> className: cstring, classFilename: cstring, classID: number
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitClassBase
```lua
UnitClassBase(unit: UnitToken) -> classFilename: cstring, classID: number
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitClassFromGUID
```lua
UnitClassFromGUID(unitGUID: WOWGUID) -> className: cstring, classFilename: cstring, classID: number
```
Flags: secret args ok

#### UnitClassification
```lua
UnitClassification(unit: UnitToken) -> result: cstring
```
Flags: secret args only when untainted

#### UnitControllingVehicle
```lua
UnitControllingVehicle(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitCreatureFamily
```lua
UnitCreatureFamily(unit: UnitToken) -> name: cstring, id: number
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitCreatureID
```lua
UnitCreatureID(unit: UnitToken) -> creatureID: number?
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitCreatureType
```lua
UnitCreatureType(unit: UnitToken) -> name: cstring, id: number
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitDamage
```lua
UnitDamage(unit: UnitToken) -> minDamage: number, maxDamage: number, offhandMinDamage: number, offhandMaxDamage: number, posBuff: number, negBuff: number, percent: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitDefenseSkill
```lua
UnitDefenseSkill(unit: UnitToken) -> base: number, modifier: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitDetailedThreatSituation
```lua
UnitDetailedThreatSituation(unit: UnitToken, mobGUID: UnitToken) -> isTanking: bool, status: number, scaledPercentage: number, rawPercentage: number, rawThreat: number
```
Flags: secret args only when untainted

#### UnitDistanceSquared
```lua
UnitDistanceSquared(unit: UnitToken) -> distance: number, checkedDistance: bool
```
Flags: secret args only when untainted

#### UnitEffectiveLevel
```lua
UnitEffectiveLevel(name: cstring) -> result: number
```
Flags: secret args only when untainted

#### UnitEmpoweredChannelDuration
> Returns a duration object that includes the duration of an empowered cast channel.
```lua
UnitEmpoweredChannelDuration(unit: UnitToken, includeHoldAtMaxTime: bool) -> duration: LuaDurationObject
```
Flags: secret args only when untainted

#### UnitEmpoweredStageDurations
> Returns a vector of duration objects that measure the time spans for each individual stage in an empowered channel, with hold-at-max time included as the last element.
```lua
UnitEmpoweredStageDurations(unit: UnitToken) -> duration: LuaDurationObject[]
```
Flags: secret args only when untainted

#### UnitEmpoweredStagePercentages
> Returns a vector of percentages that describe how much of the total duration of an empowered channel is occupied by a stage.
```lua
UnitEmpoweredStagePercentages(unit: UnitToken, includeHoldAtMaxTime: bool) -> percentages: number[]
```
Flags: secret args only when untainted

#### UnitExists
```lua
UnitExists(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitFactionGroup
```lua
UnitFactionGroup(unitName: cstring, checkDisplayRace: bool) -> factionGroupTag: cstring, localized: cstring
```
Flags: secret args only when untainted

#### UnitFullName
```lua
UnitFullName(unit: UnitToken) -> unitName: cstring, unitServer: cstring
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitGUID
```lua
UnitGUID(unit: UnitTokenPvPRestrictedForAddOns) -> result: WOWGUID?
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitGetDetailedHealPrediction
```lua
UnitGetDetailedHealPrediction(unit: UnitTokenPvPRestrictedForAddOns, healerUnit: UnitTokenPvPRestrictedForAddOns?, healPredictionCalculator: UnitHealPredictionCalculator)
```
Flags: secret args only when untainted

#### UnitGetIncomingHeals
```lua
UnitGetIncomingHeals(unit: UnitTokenPvPRestrictedForAddOns, healerGUID: UnitTokenPvPRestrictedForAddOns?) -> result: number?
```
Flags: secret returns, secret args only when untainted

#### UnitGetTotalAbsorbs
```lua
UnitGetTotalAbsorbs(unit: UnitTokenPvPRestrictedForAddOns) -> result: number
```
Flags: secret returns, secret args only when untainted

#### UnitGetTotalHealAbsorbs
```lua
UnitGetTotalHealAbsorbs(unit: UnitTokenPvPRestrictedForAddOns) -> result: number
```
Flags: secret returns, secret args only when untainted

#### UnitGroupRolesAssigned
```lua
UnitGroupRolesAssigned(unit: UnitToken?) -> result: cstring
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitGroupRolesAssignedEnum
```lua
UnitGroupRolesAssignedEnum(unit: UnitToken?) -> result: number
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitHPPerStamina
```lua
UnitHPPerStamina(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### UnitHasEffectivelyTankAura
```lua
UnitHasEffectivelyTankAura(unit: UnitToken?) -> result: bool
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitHasLootInteraction
```lua
UnitHasLootInteraction(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitHasMouseoverHighlight
```lua
UnitHasMouseoverHighlight(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitHasPowerType
```lua
UnitHasPowerType(unitToken: UnitTokenPvPRestrictedForAddOns, powerType: PowerType) -> hasPower: bool
```
Flags: secret args only when untainted

#### UnitHasRelicSlot
```lua
UnitHasRelicSlot(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitHasVehiclePlayerFrameUI
```lua
UnitHasVehiclePlayerFrameUI(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitHasVehicleUI
```lua
UnitHasVehicleUI(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitHealth
```lua
UnitHealth(unit: UnitTokenPvPRestrictedForAddOns, usePredicted: bool) -> result: number
```
Flags: secret returns, secret args only when untainted

#### UnitHealthMax
```lua
UnitHealthMax(unit: UnitTokenPvPRestrictedForAddOns) -> result: number
```
Flags: secret args only when untainted

#### UnitHealthMissing
> Result of UnitHealthMax() - UnitHealth()
```lua
UnitHealthMissing(unit: UnitTokenPvPRestrictedForAddOns, usePredicted: bool) -> result: number
```
Flags: secret returns, secret args only when untainted

#### UnitHealthPercent
> Returns percent of health remaining - can be scaled via a curve for display purposes
```lua
UnitHealthPercent(unit: UnitTokenPvPRestrictedForAddOns, usePredicted: bool, curve: LuaCurveObjectBase?) -> result: LuaCurveEvaluatedResult
```
Flags: secret returns, secret args only when untainted

#### UnitHonor
```lua
UnitHonor(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### UnitHonorLevel
```lua
UnitHonorLevel(unit: UnitToken) -> result: number
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitHonorMax
```lua
UnitHonorMax(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### UnitInAnyGroup
```lua
UnitInAnyGroup(unit: UnitToken?, partyIndex: luaIndex?) -> result: bool
```
Flags: secret args only when untainted

#### UnitInBattleground
```lua
UnitInBattleground(unit: UnitToken?, partyIndex: luaIndex?) -> result: luaIndex?
```
Flags: secret args only when untainted

#### UnitInOtherParty
> Checks whether this unit cannot see your party chat because it is in an instance group
```lua
UnitInOtherParty(unit: UnitToken) -> inOtherParty: bool
```
Flags: secret args only when untainted

#### UnitInParty
```lua
UnitInParty(unit: UnitToken?, partyIndex: luaIndex?) -> result: bool
```
Flags: secret args only when untainted

#### UnitInPartyIsAI
```lua
UnitInPartyIsAI(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitInPartyShard
```lua
UnitInPartyShard(unit: UnitToken) -> inPartyShard: bool
```
Flags: secret args only when untainted

#### UnitInRaid
```lua
UnitInRaid(unit: UnitToken?, partyIndex: luaIndex?) -> result: luaIndex?
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitInRange
```lua
UnitInRange(unit: UnitToken) -> inRange: bool, checkedRange: bool
```
Flags: secret returns, secret args only when untainted

#### UnitInSubgroup
```lua
UnitInSubgroup(unit: UnitToken?, partyIndex: luaIndex?) -> result: bool
```
Flags: secret args only when untainted

#### UnitInVehicle
```lua
UnitInVehicle(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitInVehicleControlSeat
```lua
UnitInVehicleControlSeat(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitInVehicleHidesPetFrame
```lua
UnitInVehicleHidesPetFrame(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsAFK
```lua
UnitIsAFK(unit: UnitToken) -> result: bool
```
Flags: secret in chat lockdown, secret args only when untainted

#### UnitIsBattlePet
```lua
UnitIsBattlePet(unit: UnitToken) -> result: bool?
```
Flags: secret args only when untainted

#### UnitIsBattlePetCompanion
```lua
UnitIsBattlePetCompanion(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsBossMob
```lua
UnitIsBossMob(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsCharmed
```lua
UnitIsCharmed(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsConnected
```lua
UnitIsConnected(unit: UnitToken) -> isConnected: bool
```
Flags: secret args only when untainted

#### UnitIsControlling
```lua
UnitIsControlling(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsCorpse
```lua
UnitIsCorpse(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsDND
```lua
UnitIsDND(unit: UnitToken) -> result: bool
```
Flags: secret in chat lockdown, secret args only when untainted

#### UnitIsDead
```lua
UnitIsDead(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsDeadOrGhost
```lua
UnitIsDeadOrGhost(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsEnemy
```lua
UnitIsEnemy(unit: UnitToken, target: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsFeignDeath
```lua
UnitIsFeignDeath(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsFriend
```lua
UnitIsFriend(unit: UnitToken, target: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsGameObject
```lua
UnitIsGameObject(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsGhost
```lua
UnitIsGhost(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsGroupAssistant
```lua
UnitIsGroupAssistant(unit: UnitToken) -> isAssistant: bool
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitIsGroupLeader
```lua
UnitIsGroupLeader(unit: UnitToken, partyCategory: luaIndex?) -> isLeader: bool
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitIsHumanPlayer
```lua
UnitIsHumanPlayer(unit: UnitToken?, partyIndex: luaIndex?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsInInteractRange
```lua
UnitIsInInteractRange(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsInMyGuild
```lua
UnitIsInMyGuild(unit: cstring) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsInteractable
```lua
UnitIsInteractable(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsLieutenant
```lua
UnitIsLieutenant(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsMercenary
```lua
UnitIsMercenary(name: cstring) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsMinion
> Returns whether the unit is considered a minion of a player, such as a pet, totem, or guardian.
```lua
UnitIsMinion(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsNPCAsPlayer
```lua
UnitIsNPCAsPlayer(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsOtherPlayersBattlePet
```lua
UnitIsOtherPlayersBattlePet(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsOtherPlayersPet
```lua
UnitIsOtherPlayersPet(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsOwnerOrControllerOfUnit
```lua
UnitIsOwnerOrControllerOfUnit(controllingUnit: UnitToken, controlledUnit: UnitToken) -> unitIsOwnerOrControllerOfUnit: bool
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitIsPVP
```lua
UnitIsPVP(unit: UnitToken) -> result: bool
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitIsPVPFreeForAll
```lua
UnitIsPVPFreeForAll(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsPVPSanctuary
```lua
UnitIsPVPSanctuary(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsPlayer
```lua
UnitIsPlayer(unit: UnitToken?, partyIndex: luaIndex?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsPlayerControlledOrGroupMember
> Returns true for 'player', 'pet', 'vehicle', or any of 'partyn', 'partypetn', 'raidn', 'raidpetn'
```lua
UnitIsPlayerControlledOrGroupMember(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsPossessed
```lua
UnitIsPossessed(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsQuestBoss
```lua
UnitIsQuestBoss(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsRaidOfficer
```lua
UnitIsRaidOfficer(unit: UnitToken?) -> result: bool
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitIsSameServer
```lua
UnitIsSameServer(unitName: cstring) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsTapDenied
```lua
UnitIsTapDenied(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsTrivial
```lua
UnitIsTrivial(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsUnconscious
```lua
UnitIsUnconscious(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsUnit
```lua
UnitIsUnit(unit1: UnitToken, unit2: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsVisible
```lua
UnitIsVisible(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitIsWildBattlePet
```lua
UnitIsWildBattlePet(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitLeadsAnyGroup
```lua
UnitLeadsAnyGroup(unit: UnitToken) -> isLeader: bool
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitLevel
```lua
UnitLevel(name: cstring) -> result: number
```
Flags: secret args only when untainted

#### UnitName
```lua
UnitName(unit: UnitToken) -> unitName: cstring, unitServer: cstring
```
Flags: secret args ok

#### UnitNameFromGUID
```lua
UnitNameFromGUID(unitGUID: WOWGUID) -> unitName: cstring, unitServer: cstring
```
Flags: secret args ok, secret when unit identity restricted

#### UnitNameUnmodified
```lua
UnitNameUnmodified(unit: UnitToken) -> unitName: cstring, unitServer: cstring
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitNameplateShowsWidgetsOnly
```lua
UnitNameplateShowsWidgetsOnly(unit: UnitToken) -> nameplateShowsWidgetsOnly: bool
```
Flags: secret args only when untainted

#### UnitNumPowerBarTimers
```lua
UnitNumPowerBarTimers(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### UnitOnTaxi
```lua
UnitOnTaxi(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitOwnerGUID
```lua
UnitOwnerGUID(unit: UnitTokenPvPRestrictedForAddOns) -> ownerGUID: WOWGUID
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitPVPName
```lua
UnitPVPName(unit: UnitToken) -> result: string
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitPartialPower
```lua
UnitPartialPower(unitToken: UnitTokenPvPRestrictedForAddOns, powerType: PowerType?, unmodified: bool) -> partialPower: number
```
Flags: secret args only when untainted

#### UnitPercentHealthFromGUID
```lua
UnitPercentHealthFromGUID(unitGUID: WOWGUID) -> percentHealth: number?
```
Flags: secret args ok, secret returns

#### UnitPhaseReason
```lua
UnitPhaseReason(unit: UnitToken) -> reason: PhaseReason?
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitPlayerControlled
```lua
UnitPlayerControlled(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitPlayerOrPetInParty
```lua
UnitPlayerOrPetInParty(unit: UnitToken?, partyIndex: luaIndex?) -> result: bool
```
Flags: secret args only when untainted

#### UnitPlayerOrPetInRaid
```lua
UnitPlayerOrPetInRaid(unit: UnitToken?, partyIndex: luaIndex?) -> result: bool
```
Flags: secret args only when untainted

#### UnitPosition
```lua
UnitPosition(unit: UnitToken) -> positionX: number, positionY: number, positionZ: number, mapID: number
```
Flags: secret args only when untainted

#### UnitPower
```lua
UnitPower(unitToken: UnitTokenPvPRestrictedForAddOns, powerType: PowerType?, unmodified: bool) -> power: number
```
Flags: secret args only when untainted

#### UnitPowerBarID
```lua
UnitPowerBarID(unitToken: UnitToken) -> barID: number
```
Flags: secret args only when untainted

#### UnitPowerBarTimerInfo
```lua
UnitPowerBarTimerInfo(unit: UnitToken, index: luaIndex) -> duration: number, expiration: number, barID: number, auraID: number
```
Flags: secret returns, secret args only when untainted

#### UnitPowerDisplayMod
```lua
UnitPowerDisplayMod(powerType: PowerType) -> displayMod: number
```
Flags: secret args only when untainted

#### UnitPowerMax
```lua
UnitPowerMax(unitToken: UnitTokenPvPRestrictedForAddOns, powerType: PowerType?, unmodified: bool) -> maxPower: number
```
Flags: secret args only when untainted

#### UnitPowerMissing
> Result of UnitPowerMax() - UnitPower()
```lua
UnitPowerMissing(unitToken: UnitTokenPvPRestrictedForAddOns, powerType: PowerType?, unmodified: bool) -> result: number
```
Flags: secret args only when untainted

#### UnitPowerPercent
> Queries the percent of power remaining, optionally evaluating it against a supplied curve.
```lua
UnitPowerPercent(unitToken: UnitTokenPvPRestrictedForAddOns, powerType: PowerType?, unmodified: bool, curve: LuaCurveObjectBase?) -> result: LuaCurveEvaluatedResult
```
Flags: secret args only when untainted

#### UnitPowerType
```lua
UnitPowerType(unit: UnitTokenPvPRestrictedForAddOns, index: number) -> powerType: PowerType, powerTypeToken: string, rgbX: number, rgbY: number, rgbZ: number
```
Flags: secret args only when untainted

#### UnitPvpClassification
```lua
UnitPvpClassification(unit: UnitTokenPvPRestrictedForAddOns) -> classification: PvPUnitClassification?
```
Flags: secret args only when untainted

#### UnitQuestTrivialLevelRange
```lua
UnitQuestTrivialLevelRange(unit: UnitToken) -> levelRange: number
```
Flags: secret args only when untainted

#### UnitQuestTrivialLevelRangeScaling
```lua
UnitQuestTrivialLevelRangeScaling(unit: UnitToken) -> levelRange: number
```
Flags: secret args only when untainted

#### UnitRace
```lua
UnitRace(unit: UnitToken) -> localizedRaceName: cstring, englishRaceName: cstring, raceID: number
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitRangedAttackPower
```lua
UnitRangedAttackPower(unit: UnitToken) -> attackPower: number, posBuff: number, negBuff: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitRangedDamage
```lua
UnitRangedDamage(unit: UnitToken) -> speed: number, minDamage: number, maxDamage: number, posBuff: number, negBuff: number, percent: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitReaction
```lua
UnitReaction(unit: UnitToken, target: UnitToken) -> result: luaIndex?
```
Flags: secret args only when untainted

#### UnitRealmRelationship
```lua
UnitRealmRelationship(unit: UnitToken) -> realmRelationship: luaIndex?
```
Flags: secret args only when untainted

#### UnitResistance
```lua
UnitResistance(unit: UnitToken, damageClass: Damageclass) -> baseResistance: number, realResistance: number, effectiveResistance: number, bonusResistance: number
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitSelectionColor
```lua
UnitSelectionColor(unit: UnitToken, useExtendedColors: bool) -> resultR: number, resultG: number, resultB: number, resultA: number
```
Flags: secret args only when untainted

#### UnitSelectionType
```lua
UnitSelectionType(unit: UnitToken, useExtendedColors: bool) -> result: number
```
Flags: secret args only when untainted

#### UnitSex
```lua
UnitSex(unit: UnitToken) -> sex: number?
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitSexBase
```lua
UnitSexBase(unit: UnitToken) -> sex: UnitSex?
```
Flags: secret when unit identity restricted, secret args only when untainted

#### UnitShouldDisplayName
```lua
UnitShouldDisplayName(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitShouldDisplaySpellTargetName
> If the unit is currently casting a spell, returns whether the target's name should be displayed. Returns false if the unit is not casting a spell or the spell has no target.
```lua
UnitShouldDisplaySpellTargetName(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitSpellHaste
```lua
UnitSpellHaste(unit: UnitToken) -> result: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitSpellTargetClass
> If the unit is currently casting a spell, returns the class of the spell's target unit. Returns nil if the unit is not casting a spell or the spell has no target.
```lua
UnitSpellTargetClass(unit: UnitToken) -> classFilename: cstring
```
Flags: secret returns, secret args only when untainted

#### UnitSpellTargetName
> If the unit is currently casting a spell, returns the name of the spell's target unit. Returns nil if the unit is not casting a spell or the spell has no target.
```lua
UnitSpellTargetName(unit: UnitToken) -> targetName: string
```
Flags: secret returns, secret args only when untainted

#### UnitStagger
```lua
UnitStagger(unit: UnitTokenPvPRestrictedForAddOns) -> result: number
```
Flags: secret args only when untainted

#### UnitStat
```lua
UnitStat(unit: UnitToken, index: luaIndex) -> currentStat: number, effectiveStat: number, statPositiveBuff: number, statNegativeBuff: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitSwitchToVehicleSeat
```lua
UnitSwitchToVehicleSeat(unit: UnitToken, virtualSeatIndex: luaIndex)
```
Flags: secret args only when untainted

#### UnitTargetsVehicleInRaidUI
```lua
UnitTargetsVehicleInRaidUI(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

#### UnitThreatLeadSituation
> Returns a threat state (0-3; representing none, yellow, orange, red) that indicates how far the provided unit is above the secondmost threat on the provided mob. If the unit is not first on threat, will always return red. Can return nil if the provided mob does not exist.
```lua
UnitThreatLeadSituation(unit: UnitToken, mobGUID: UnitToken) -> result: number?
```
Flags: secret args only when untainted

#### UnitThreatPercentageOfLead
```lua
UnitThreatPercentageOfLead(unit: UnitToken, mobGUID: UnitToken) -> result: number?
```
Flags: secret args only when untainted

#### UnitThreatSituation
```lua
UnitThreatSituation(unit: UnitToken, mobGUID: UnitToken?) -> result: number?
```
Flags: secret args only when untainted

#### UnitTokenFromGUID
```lua
UnitTokenFromGUID(unitGUID: WOWGUID) -> unitToken: string?
```
Flags: secret args ok, secret when unit identity restricted

#### UnitTreatAsPlayerForDisplay
```lua
UnitTreatAsPlayerForDisplay(unit: UnitToken) -> treatAsPlayer: bool
```
Flags: secret args only when untainted

#### UnitTrialBankedLevels
```lua
UnitTrialBankedLevels(unit: UnitToken) -> bankedLevels: number, xpIntoCurrentLevel: number, xpForNextLevel: number
```
Flags: secret args only when untainted

#### UnitTrialXP
```lua
UnitTrialXP(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### UnitUsesAmmo
```lua
UnitUsesAmmo(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitUsingVehicle
```lua
UnitUsingVehicle(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### UnitVehicleSeatCount
```lua
UnitVehicleSeatCount(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### UnitVehicleSeatInfo
```lua
UnitVehicleSeatInfo(unit: UnitToken, virtualSeatIndex: luaIndex) -> controlType: cstring, occupantName: cstring, serverName: cstring, ejectable: bool, canSwitchSeats: bool
```
Flags: secret args only when untainted

#### UnitVehicleSkin
```lua
UnitVehicleSkin(unit: UnitToken?) -> result: fileID
```
Flags: secret args only when untainted

#### UnitWeaponAttackPower
```lua
UnitWeaponAttackPower(unit: UnitToken) -> mainHandWeaponAttackPower: number, offHandWeaponAttackPower: number, rangedWeaponAttackPower: number
```
Flags: secret when unit stats restricted, secret args only when untainted

#### UnitWidgetSet
```lua
UnitWidgetSet(unit: UnitToken) -> uiWidgetSet: number
```
Flags: secret args only when untainted

#### UnitXP
```lua
UnitXP(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### UnitXPMax
```lua
UnitXPMax(unit: UnitToken) -> result: number
```
Flags: secret args only when untainted

#### WorldLootObjectExists
```lua
WorldLootObjectExists(unit: UnitToken?) -> result: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACTIVE_PLAYER_SPECIALIZATION_CHANGED` |  | ✅ | ✅ |  |
| `ARENA_COOLDOWNS_UPDATE` |  | ✅ | ✅ |  |
| `ARENA_CROWD_CONTROL_SPELL_UPDATE` | unitTarget, spellID | ✅ | ✅ |  |
| `AUTOFOLLOW_BEGIN` | name | ✅ | ✅ |  |
| `AUTOFOLLOW_END` |  | ✅ | ✅ |  |
| `CANCEL_SUMMON` |  | ✅ | ✅ |  |
| `COMBO_TARGET_CHANGED` |  | ✅ | ✅ |  |
| `CONFIRM_BINDER` | areaName | ✅ | ✅ |  |
| `CONFIRM_SUMMON` | summonReason, skippingStartExperience | ✅ | ✅ |  |
| `ECLIPSE_DIRECTION_CHANGE` | direction | ✅ | ✅ |  |
| `HEARTHSTONE_BOUND` |  | ✅ | ✅ |  |
| `HONOR_XP_UPDATE` | unitTarget | ✅ | ✅ |  |
| `INCOMING_RESURRECT_CHANGED` | unitTarget | ✅ | ✅ |  |
| `INCOMING_SUMMON_CHANGED` | unitTarget | ✅ | ✅ |  |
| `KNOWN_TITLES_UPDATE` | unitTarget | ✅ | ✅ |  |
| `LOCALPLAYER_PET_RENAMED` |  | ✅ | ✅ |  |
| `MIRROR_TIMER_PAUSE` | timerName, paused | ✅ | ✅ |  |
| `MIRROR_TIMER_START` | timerName, value, maxValue, scale, paused, timerLabel | ✅ | ✅ |  |
| `MIRROR_TIMER_STOP` | timerName | ✅ | ✅ |  |
| `NEUTRAL_FACTION_SELECT_RESULT` | success | ✅ | ✅ |  |
| `OBJECT_ENTERED_AOI` | guid | ✅ | ✅ |  |
| `OBJECT_LEFT_AOI` | guid | ✅ | ✅ |  |
| `PARTY_KILL` | attackerGUID, targetGUID | ✅ | ✅ |  |
| `PET_BAR_UPDATE_USABLE` |  | ✅ | ✅ |  |
| `PET_UI_UPDATE` |  | ✅ | ✅ |  |
| `PLAYER_CAN_GLIDE_CHANGED` | canGlide | ✅ | ✅ |  |
| `PLAYER_DAMAGE_DONE_MODS` | unitTarget | ✅ | ✅ |  |
| `PLAYER_ENTER_COMBAT` |  | ✅ | ✅ |  |
| `PLAYER_FARSIGHT_FOCUS_CHANGED` |  | ✅ | ✅ |  |
| `PLAYER_FLAGS_CHANGED` | unitTarget | ✅ | ✅ |  |
| `PLAYER_FOCUS_CHANGED` |  | ✅ | ✅ |  |
| `PLAYER_IMPULSE_APPLIED` |  | ✅ | ✅ |  |
| `PLAYER_IS_GLIDING_CHANGED` | isGliding | ✅ | ✅ |  |
| `PLAYER_LEAVE_COMBAT` |  | ✅ | ✅ |  |
| `PLAYER_LEVEL_CHANGED` | oldLevel, newLevel, real | ✅ | ✅ |  |
| `PLAYER_LEVEL_UP` | level, healthDelta, powerDelta, numNewTalents, numNewPvpTalentSlots, strengthDelta, agilityDelta, staminaDelta, intellectDelta, spiritDelta | ✅ | ✅ |  |
| `PLAYER_MAX_LEVEL_UPDATE` | unitTarget | ✅ | ✅ |  |
| `PLAYER_MOUNT_DISPLAY_CHANGED` |  | ✅ | ✅ |  |
| `PLAYER_PVP_KILLS_CHANGED` | unitTarget | ✅ | ✅ |  |
| `PLAYER_PVP_RANK_CHANGED` | unitTarget | ✅ | ✅ |  |
| `PLAYER_REGEN_DISABLED` |  | ✅ | ✅ |  |
| `PLAYER_REGEN_ENABLED` |  | ✅ | ✅ |  |
| `PLAYER_SOFT_ENEMY_CHANGED` |  | ✅ | ✅ |  |
| `PLAYER_SOFT_FRIEND_CHANGED` |  | ✅ | ✅ |  |
| `PLAYER_SOFT_INTERACT_CHANGED` | oldTarget, newTarget | ✅ | ✅ |  |
| `PLAYER_SOFT_TARGET_INTERACTION` |  | ✅ | ✅ |  |
| `PLAYER_SPECIALIZATION_CHANGED` | unitTarget | ✅ | ✅ | unique |
| `PLAYER_STARTED_LOOKING` |  | ✅ | ✅ |  |
| `PLAYER_STARTED_MOVING` |  | ✅ | ✅ |  |
| `PLAYER_STARTED_TURNING` |  | ✅ | ✅ |  |
| `PLAYER_STOPPED_LOOKING` |  | ✅ | ✅ |  |
| `PLAYER_STOPPED_MOVING` |  | ✅ | ✅ |  |
| `PLAYER_STOPPED_TURNING` |  | ✅ | ✅ |  |
| `PLAYER_TARGET_CHANGED` |  | ✅ | ✅ |  |
| `PLAYER_TRIAL_XP_UPDATE` | unitTarget | ✅ | ✅ |  |
| `PLAYER_UPDATE_RESTING` |  | ✅ | ✅ |  |
| `PLAYER_XP_UPDATE` | unitTarget | ✅ | ✅ |  |
| `PORTRAITS_UPDATED` |  | ✅ | ✅ | unique |
| `PROVING_GROUNDS_SCORE_UPDATE` | points | ✅ | ✅ |  |
| `PVP_TIMER_UPDATE` | unitTarget | ✅ | ✅ |  |
| `RUNE_POWER_UPDATE` | runeIndex, added | ✅ | ✅ |  |
| `RUNE_TYPE_UPDATE` | runeIndex | ✅ | ✅ |  |
| `SHOW_FACTION_SELECT_UI` |  | ✅ | ✅ |  |
| `SPELL_CONFIRMATION_PROMPT` | spellID, effectValue, message, duration, currencyTypesID, currencyCost, currentDifficulty, displayItemID, itemContext, treasureContextLevel | ✅ | ✅ |  |
| `SPELL_CONFIRMATION_TIMEOUT` | spellID, effectValue | ✅ | ✅ |  |
| `UNIT_ABSORB_AMOUNT_CHANGED` | unitTarget | ✅ | ✅ |  |
| `UNIT_AREA_CHANGED` | unitTarget | ✅ | ✅ |  |
| `UNIT_ARENA_COOLDOWNS_UPDATE` | unitTarget | ✅ | ✅ | unique |
| `UNIT_ATTACK` | unitTarget | ✅ | ✅ |  |
| `UNIT_ATTACK_POWER` | unitTarget | ✅ | ✅ |  |
| `UNIT_ATTACK_SPEED` | unitTarget | ✅ | ✅ |  |
| `UNIT_CHEAT_TOGGLE_EVENT` |  | ✅ | ✅ |  |
| `UNIT_CLASSIFICATION_CHANGED` | unitTarget | ✅ | ✅ |  |
| `UNIT_COMBAT` | unitTarget, event, flagText, amount, schoolMask | ✅ | ✅ |  |
| `UNIT_CONNECTION` | unitTarget, isConnected | ✅ | ✅ |  |
| `UNIT_CTR_OPTIONS` | unitTarget | ✅ | ✅ |  |
| `UNIT_DAMAGE` | unitTarget | ✅ | ✅ |  |
| `UNIT_DEFENSE` | unitTarget | ✅ | ✅ |  |
| `UNIT_DIED` | unitGUID | ✅ | ✅ |  |
| `UNIT_DISPLAYPOWER` | unitTarget | ✅ | ✅ |  |
| `UNIT_DISTANCE_CHECK_UPDATE` | unitTarget, isInDistance | ✅ | ✅ |  |
| `UNIT_FACTION` | unitTarget | ✅ | ✅ |  |
| `UNIT_FLAGS` | unitTarget | ✅ | ✅ |  |
| `UNIT_FORM_CHANGED` | unitTarget | ✅ | ✅ | unique |
| `UNIT_HAPPINESS` | unitTarget | ✅ | ✅ |  |
| `UNIT_HEALTH` | unitTarget | ✅ | ✅ | unique |
| `UNIT_HEAL_ABSORB_AMOUNT_CHANGED` | unitTarget | ✅ | ✅ |  |
| `UNIT_HEAL_PREDICTION` | unitTarget | ✅ | ✅ |  |
| `UNIT_INVENTORY_CHANGED` | unitTarget | ✅ | ✅ |  |
| `UNIT_IN_RANGE_UPDATE` | unitTarget, isInRange | ✅ | ✅ |  |
| `UNIT_LEVEL` | unitTarget | ✅ | ✅ | unique |
| `UNIT_LOOT` | unitGUID, hasLoot | ✅ | ✅ |  |
| `UNIT_MANA` | unitTarget | ✅ | ✅ |  |
| `UNIT_MAXHEALTH` | unitTarget | ✅ | ✅ | unique |
| `UNIT_MAXPOWER` | unitTarget, powerType | ✅ | ✅ |  |
| `UNIT_MAX_HEALTH_MODIFIERS_CHANGED` | unitTarget, percentMaxHealthAdjusted | ✅ | ✅ | unique |
| `UNIT_MODEL_CHANGED` | unitTarget | ✅ | ✅ | unique |
| `UNIT_NAME_UPDATE` | unitTarget | ✅ | ✅ |  |
| `UNIT_OTHER_PARTY_CHANGED` | unitTarget | ✅ | ✅ |  |
| `UNIT_PET` | unitTarget | ✅ | ✅ |  |
| `UNIT_PET_EXPERIENCE` | unitTarget | ✅ | ✅ |  |
| `UNIT_PET_TRAINING_POINTS` | unitTarget | ✅ | ✅ |  |
| `UNIT_PHASE` | unitTarget | ✅ | ✅ |  |
| `UNIT_PORTRAIT_UPDATE` | unitTarget | ✅ | ✅ | unique |
| `UNIT_POWER_BAR_HIDE` | unitTarget | ✅ | ✅ |  |
| `UNIT_POWER_BAR_SHOW` | unitTarget | ✅ | ✅ |  |
| `UNIT_POWER_BAR_TIMER_UPDATE` | unitTarget | ✅ | ✅ | unique |
| `UNIT_POWER_FREQUENT` | unitTarget, powerType | ✅ | ✅ |  |
| `UNIT_POWER_POINT_CHARGE` | unitTarget | ✅ | ✅ | unique |
| `UNIT_POWER_UPDATE` | unitTarget, powerType | ✅ | ✅ |  |
| `UNIT_QUEST_LOG_CHANGED` | unitTarget | ✅ | ✅ |  |
| `UNIT_RANGEDDAMAGE` | unitTarget | ✅ | ✅ |  |
| `UNIT_RANGED_ATTACK_POWER` | unitTarget | ✅ | ✅ |  |
| `UNIT_RESISTANCES` | unitTarget | ✅ | ✅ |  |
| `UNIT_SPELLCAST_CHANNEL_START` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_CHANNEL_STOP` | unitTarget, castGUID, spellID, interruptedBy, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_CHANNEL_UPDATE` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_DELAYED` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_EMPOWER_START` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_EMPOWER_STOP` | unitTarget, castGUID, spellID, complete, interruptedBy, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_EMPOWER_UPDATE` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_FAILED` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_FAILED_QUIET` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_INTERRUPTED` | unitTarget, castGUID, spellID, interruptedBy, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_INTERRUPTIBLE` | unitTarget | ✅ | ✅ |  |
| `UNIT_SPELLCAST_NOT_INTERRUPTIBLE` | unitTarget | ✅ | ✅ |  |
| `UNIT_SPELLCAST_RETICLE_CLEAR` | unitTarget, castGUID, spellID | ✅ | ✅ |  |
| `UNIT_SPELLCAST_RETICLE_TARGET` | unitTarget, castGUID, spellID | ✅ | ✅ |  |
| `UNIT_SPELLCAST_SENT` | unitTarget, target, castGUID, spellID | ✅ | ✅ |  |
| `UNIT_SPELLCAST_START` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_STOP` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELLCAST_SUCCEEDED` | unitTarget, castGUID, spellID, castBarID (never secret) | ✅ | ✅ |  |
| `UNIT_SPELL_HASTE` | unitTarget | ✅ | ✅ |  |
| `UNIT_STATS` | unitTarget | ✅ | ✅ |  |
| `UNIT_TARGET` | unitTarget | ✅ | ✅ |  |
| `UNIT_TARGETABLE_CHANGED` | unitTarget | ✅ | ✅ | unique |
| `UNIT_THREAT_LIST_UPDATE` | unitTarget | ✅ | ✅ | unique |
| `UNIT_THREAT_SITUATION_UPDATE` | unitTarget | ✅ | ✅ | unique |
| `UPDATE_EXHAUSTION` |  | ✅ | ✅ |  |
| `UPDATE_MOUSEOVER_UNIT` |  | ✅ | ✅ |  |
| `UPDATE_STEALTH` |  | ✅ | ✅ |  |
| `VEHICLE_ANGLE_UPDATE` | normalizedPitch, radians | ✅ | ✅ |  |

## Tables (enums and structures)

### CorruptionEffectInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `description` | string |  |
| `minCorruption` | number |  |

### PhaseReason (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Phasing` | PhaseReason | = 0 |
| `Sharding` | PhaseReason | = 1 |
| `WarMode` | PhaseReason | = 2 |
| `ChromieTime` | PhaseReason | = 3 |
| `TimerunningHwt` | PhaseReason | = 4 |
| `RuleSet` | PhaseReason | = 5 |

### PvPUnitClassification (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `FlagCarrierHorde` | PvPUnitClassification | = 0 |
| `FlagCarrierAlliance` | PvPUnitClassification | = 1 |
| `FlagCarrierNeutral` | PvPUnitClassification | = 2 |
| `CartRunnerHorde` | PvPUnitClassification | = 3 |
| `CartRunnerAlliance` | PvPUnitClassification | = 4 |
| `AssassinHorde` | PvPUnitClassification | = 5 |
| `AssassinAlliance` | PvPUnitClassification | = 6 |
| `OrbCarrierBlue` | PvPUnitClassification | = 7 |
| `OrbCarrierGreen` | PvPUnitClassification | = 8 |
| `OrbCarrierOrange` | PvPUnitClassification | = 9 |
| `OrbCarrierPurple` | PvPUnitClassification | = 10 |

### UnitCastingInfoResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `displayName` | string |  |
| `textureID` | fileID |  |
| `startTimeMs` | number |  |
| `endTimeMs` | number |  |
| `isTradeskill` | bool |  |
| `castID` | WOWGUID |  |
| `notInterruptible` | bool? |  |
| `castingSpellID` | number |  |
| `castBarID` | UnitCastBarID? |  |
| `delayTimeMs` | number |  |

### UnitChannelInfoResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `displayName` | cstring |  |
| `textureID` | fileID |  |
| `startTimeMs` | number |  |
| `endTimeMs` | number |  |
| `isTradeskill` | bool |  |
| `notInterruptible` | bool? |  |
| `spellID` | number |  |
| `isEmpowered` | bool |  |
| `numEmpowerStages` | number |  |
| `castBarID` | UnitCastBarID? |  |

### UnitCreatureFamilyResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `id` | number |  |

### UnitCreatureTypeResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `id` | number |  |

### UnitPowerBarInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `barType` | number |  |
| `minPower` | number |  |
| `startInset` | number |  |
| `endInset` | number |  |
| `smooth` | bool |  |
| `hideFromOthers` | bool |  |
| `showOnRaid` | bool |  |
| `opaqueSpark` | bool |  |
| `opaqueFlash` | bool |  |
| `anchorTop` | bool |  |
| `forcePercentage` | bool |  |
| `sparkUnderFrame` | bool |  |
| `flashAtMinPower` | bool |  |
| `fractionalCounter` | bool |  |
| `animateNumbers` | bool |  |
| `attachTooltipToBar` | bool |  |

