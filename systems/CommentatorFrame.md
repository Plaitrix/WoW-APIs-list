# CommentatorFrame (`C_Commentator`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Commentator.AddPlayerOverrideName(playerName, overrideName)` |  | ✅ | ✅ |  |
| `C_Commentator.AddTrackedDefensiveAuras(spellIDs)` |  | ✅ | ✅ |  |
| `C_Commentator.AddTrackedOffensiveAuras(spellIDs)` |  | ✅ | ✅ |  |
| `C_Commentator.AreTeamsSwapped()` | teamsAreSwapped | ✅ | ✅ |  |
| `C_Commentator.AssignPlayerToTeam(playerName, teamName)` |  | ✅ | ✅ |  |
| `C_Commentator.AssignPlayersToTeam(playerName, teamName)` |  | ✅ | ✅ |  |
| `C_Commentator.AssignPlayersToTeamInCurrentInstance(teamIndex, teamName)` |  | ✅ | ✅ |  |
| `C_Commentator.CanUseCommentatorCheats()` | canUseCommentatorCheats | ✅ | ✅ |  |
| `C_Commentator.ClearCameraTarget()` |  | ✅ | ✅ |  |
| `C_Commentator.ClearFollowTarget()` |  | ✅ | ✅ |  |
| `C_Commentator.ClearLookAtTarget([lookAtIndex])` |  | ✅ | ✅ |  |
| `C_Commentator.EnterInstance()` |  | ✅ | ✅ |  |
| `C_Commentator.ExitInstance()` |  | ✅ | ✅ |  |
| `C_Commentator.FindSpectatedUnit(unitToken)` | playerIndex, teamIndex, isPet | ✅ | ✅ |  |
| `C_Commentator.FindTeamNameInCurrentInstance(teamIndex)` | teamName | ✅ | ✅ |  |
| `C_Commentator.FindTeamNameInDirectory(playerNames)` | teamName | ✅ | ✅ |  |
| `C_Commentator.FlushCommentatorHistory()` |  | ✅ | ✅ |  |
| `C_Commentator.FollowPlayer(factionIndex, playerIndex, [forceInstantTransition])` |  | ✅ | ✅ |  |
| `C_Commentator.FollowUnit(token)` |  | ✅ | ✅ |  |
| `C_Commentator.ForceFollowTransition()` |  | ✅ | ✅ |  |
| `C_Commentator.GetAdditionalCameraWeight()` | teamIndex, playerIndex | ✅ | ✅ |  |
| `C_Commentator.GetAdditionalCameraWeightByToken(unitToken)` | weight | ✅ | ✅ |  |
| `C_Commentator.GetAllPlayerOverrideNames()` | nameEntries | ✅ | ✅ |  |
| `C_Commentator.GetCamera()` | xPos, yPos, zPos, yaw, pitch, roll, fov | ✅ | ✅ |  |
| `C_Commentator.GetCameraCollision()` | isColliding | ✅ | ✅ |  |
| `C_Commentator.GetCameraPosition()` | xPos, yPos, zPos | ✅ | ✅ |  |
| `C_Commentator.GetCombatEventInfo()` |  | ✅ | ✅ |  |
| `C_Commentator.GetCommentatorHistory()` | history | ✅ | ✅ |  |
| `C_Commentator.GetCommentatorMatchDataState()` | state | ✅ | ✅ |  |
| `C_Commentator.GetCurrentMapID()` | mapID | ✅ | ✅ |  |
| `C_Commentator.GetDampeningPercent()` | percentage | ✅ | ✅ |  |
| `C_Commentator.GetDistanceBeforeForcedHorizontalConvergence()` | distance | ✅ | ✅ |  |
| `C_Commentator.GetDurationToForceHorizontalConvergence()` | ms | ✅ | ✅ |  |
| `C_Commentator.GetExcludeDistance()` | excludeDistance | ✅ | ✅ |  |
| `C_Commentator.GetHardlockWeight()` | weight | ✅ | ✅ |  |
| `C_Commentator.GetHorizontalAngleThresholdToSmooth()` | angle | ✅ | ✅ |  |
| `C_Commentator.GetIndirectSpellID(trackedSpellID)` | indirectSpellID | ✅ | ✅ |  |
| `C_Commentator.GetInstanceInfo(mapIndex, instanceIndex)` | mapID, mapName, status, instanceIDLow, instanceIDHigh | ✅ | ✅ |  |
| `C_Commentator.GetLookAtLerpAmount()` | amount | ✅ | ✅ |  |
| `C_Commentator.GetMapInfo(mapIndex)` | teamSize, minLevel, maxLevel, numInstances | ✅ | ✅ |  |
| `C_Commentator.GetMatchDuration()` | seconds | ✅ | ✅ |  |
| `C_Commentator.GetMaxNumPlayersPerTeam()` | maxNumPlayersPerTeam | ✅ | ✅ |  |
| `C_Commentator.GetMaxNumTeams()` | maxNumTeams | ✅ | ✅ |  |
| `C_Commentator.GetMode()` | commentatorMode | ✅ | ✅ |  |
| `C_Commentator.GetMsToHoldForHorizontalMovement()` | ms | ✅ | ✅ |  |
| `C_Commentator.GetMsToHoldForVerticalMovement()` | ms | ✅ | ✅ |  |
| `C_Commentator.GetMsToSmoothHorizontalChange()` | ms | ✅ | ✅ |  |
| `C_Commentator.GetMsToSmoothVerticalChange()` | ms | ✅ | ✅ |  |
| `C_Commentator.GetNumMaps()` | numMaps | ✅ | ✅ |  |
| `C_Commentator.GetNumPlayers(factionIndex)` | numPlayers | ✅ | ✅ |  |
| `C_Commentator.GetOrCreateSeries(teamName1, teamName2)` | data | ✅ | ✅ |  |
| `C_Commentator.GetPlayerAuraInfo(teamIndex, playerIndex, spellID)` | startTime, duration, enable | ✅ | ✅ |  |
| `C_Commentator.GetPlayerAuraInfoByUnit(token, spellID)` | startTime, duration, enable | ✅ | ✅ |  |
| `C_Commentator.GetPlayerCooldownInfo(teamIndex, playerIndex, spellID)` | startTime, duration, enable | ✅ | ✅ |  |
| `C_Commentator.GetPlayerCooldownInfoByUnit(unitToken, spellID)` | startTime, duration, enable | ✅ | ✅ |  |
| `C_Commentator.GetPlayerCrowdControlInfo(teamIndex, playerIndex)` | spellID, expiration, duration | ✅ | ✅ |  |
| `C_Commentator.GetPlayerCrowdControlInfoByUnit(token)` | spellID, expiration, duration | ✅ | ✅ |  |
| `C_Commentator.GetPlayerData(teamIndex, playerIndex)` | info | ✅ | ✅ |  |
| `C_Commentator.GetPlayerFlagInfo(teamIndex, playerIndex)` | hasFlag | ✅ | ✅ |  |
| `C_Commentator.GetPlayerFlagInfoByUnit(unitToken)` | hasFlag | ✅ | ✅ |  |
| `C_Commentator.GetPlayerItemCooldownInfo(teamIndex, playerIndex, itemID)` | startTime, duration, enable | ✅ | ✅ |  |
| `C_Commentator.GetPlayerItemCooldownInfoByUnit(unitToken, itemID)` | startTime, duration, enable | ✅ | ✅ |  |
| `C_Commentator.GetPlayerOverrideName(originalName)` | overrideName | ✅ | ✅ |  |
| `C_Commentator.GetPlayerSpellCharges(teamIndex, playerIndex, spellID)` | charges, maxCharges, startTime, duration | ✅ | ✅ |  |
| `C_Commentator.GetPlayerSpellChargesByUnit(unitToken, spellID)` | charges, maxCharges, startTime, duration | ✅ | ✅ |  |
| `C_Commentator.GetPositionLerpAmount()` | amount | ✅ | ✅ |  |
| `C_Commentator.GetSmoothFollowTransitioning()` | enabled | ✅ | ✅ |  |
| `C_Commentator.GetSoftlockWeight()` | weight | ✅ | ✅ |  |
| `C_Commentator.GetSpeedFactor()` | factor | ✅ | ✅ |  |
| `C_Commentator.GetStartLocation(mapID)` | pos | ✅ | ✅ |  |
| `C_Commentator.GetTeamColor(teamIndex)` | color | ✅ | ✅ |  |
| `C_Commentator.GetTeamColorByUnit(unitToken)` | color | ✅ | ✅ |  |
| `C_Commentator.GetTimeLeftInMatch()` | timeLeft | ✅ | ✅ |  |
| `C_Commentator.GetTrackedSpellID(indirectSpellID)` | trackedSpellID | ✅ | ✅ |  |
| `C_Commentator.GetTrackedSpells(teamIndex, playerIndex, category)` | spells, result | ✅ | ✅ |  |
| `C_Commentator.GetTrackedSpellsByUnit(unitToken, category)` | spells, result | ✅ | ✅ |  |
| `C_Commentator.GetUnitData(unitToken)` | data | ✅ | ✅ |  |
| `C_Commentator.GetWargameInfo(listID)` | name, minPlayers, maxPlayers, isArena | ✅ | ✅ |  |
| `C_Commentator.HasTrackedAuras(token)` | hasOffensiveAura, hasDefensiveAura | ✅ | ✅ |  |
| `C_Commentator.IsSmartCameraLocked()` | isSmartCameraLocked | ✅ | ✅ |  |
| `C_Commentator.IsSpectating()` | isSpectating | ✅ | ✅ |  |
| `C_Commentator.IsTrackedDefensiveAura(spellID)` | isDefensiveTrigger | ✅ | ✅ |  |
| `C_Commentator.IsTrackedOffensiveAura(spellID)` | isOffensiveTrigger | ✅ | ✅ |  |
| `C_Commentator.IsTrackedSpell(teamIndex, playerIndex, spellID, category)` | isTracked | ✅ | ✅ |  |
| `C_Commentator.IsTrackedSpellByUnit(unitToken, spellID, category)` | isTracked | ✅ | ✅ |  |
| `C_Commentator.IsUsingSmartCamera()` | isUsingSmartCamera | ✅ | ✅ |  |
| `C_Commentator.LookAtPlayer(factionIndex, playerIndex, [lookAtIndex])` |  | ✅ | ✅ |  |
| `C_Commentator.RemoveAllOverrideNames()` |  | ✅ | ✅ |  |
| `C_Commentator.RemovePlayerOverrideName(originalPlayerName)` |  | ✅ | ✅ |  |
| `C_Commentator.RequestPlayerCooldownInfo(teamIndex, playerIndex)` |  | ✅ | ✅ |  |
| `C_Commentator.ResetFoVTarget()` |  | ✅ | ✅ |  |
| `C_Commentator.ResetSeriesScores(teamName1, teamName2)` |  | ✅ | ✅ |  |
| `C_Commentator.ResetSettings()` |  | ✅ | ✅ |  |
| `C_Commentator.ResetTrackedAuras()` |  | ✅ | ✅ |  |
| `C_Commentator.SendAddonMessage(prefix, message, [chatType], [target])` | result | ✅ | ✅ |  |
| `C_Commentator.SendAddonMessageLogged(prefix, message, [chatType], [target])` | result | ✅ | ✅ |  |
| `C_Commentator.SetAdditionalCameraWeight(teamIndex, playerIndex, weight)` |  | ✅ | ✅ |  |
| `C_Commentator.SetAdditionalCameraWeightByToken(unitToken, weight)` |  | ✅ | ✅ |  |
| `C_Commentator.SetBlocklistedAuras(spellIDs)` |  | ✅ | ✅ |  |
| `C_Commentator.SetBlocklistedCooldowns(specID, spellIDs)` |  | ✅ | ✅ |  |
| `C_Commentator.SetBlocklistedItemCooldowns(itemIDs)` |  | ✅ | ✅ |  |
| `C_Commentator.SetCamera(xPos, yPos, zPos, yaw, pitch, roll, fov)` |  | ✅ | ✅ |  |
| `C_Commentator.SetCameraCollision(collide)` |  | ✅ | ✅ |  |
| `C_Commentator.SetCameraPosition(xPos, yPos, zPos, snapToLocation)` |  | ✅ | ✅ |  |
| `C_Commentator.SetCheatsEnabled(enableCheats)` |  | ✅ | ✅ |  |
| `C_Commentator.SetCommentatorHistory(history)` |  | ✅ | ✅ |  |
| `C_Commentator.SetDistanceBeforeForcedHorizontalConvergence(distance)` |  | ✅ | ✅ |  |
| `C_Commentator.SetDurationToForceHorizontalConvergence(ms)` |  | ✅ | ✅ |  |
| `C_Commentator.SetExcludeDistance(excludeDistance)` |  | ✅ | ✅ |  |
| `C_Commentator.SetFollowCameraSpeeds(elasticSpeed, minSpeed)` |  | ✅ | ✅ |  |
| `C_Commentator.SetHardlockWeight(weight)` |  | ✅ | ✅ |  |
| `C_Commentator.SetHorizontalAngleThresholdToSmooth(angle)` |  | ✅ | ✅ |  |
| `C_Commentator.SetLookAtLerpAmount(amount)` |  | ✅ | ✅ |  |
| `C_Commentator.SetMapAndInstanceIndex(mapIndex, instanceIndex)` |  | ✅ | ✅ |  |
| `C_Commentator.SetMouseDisabled(disabled)` |  | ✅ | ✅ |  |
| `C_Commentator.SetMoveSpeed(newSpeed)` |  | ✅ | ✅ |  |
| `C_Commentator.SetMsToHoldForHorizontalMovement(ms)` |  | ✅ | ✅ |  |
| `C_Commentator.SetMsToHoldForVerticalMovement(ms)` |  | ✅ | ✅ |  |
| `C_Commentator.SetMsToSmoothHorizontalChange(ms)` |  | ✅ | ✅ |  |
| `C_Commentator.SetMsToSmoothVerticalChange(ms)` |  | ✅ | ✅ |  |
| `C_Commentator.SetPositionLerpAmount(amount)` |  | ✅ | ✅ |  |
| `C_Commentator.SetRequestedDebuffCooldowns(specID, spellIDs)` |  | ✅ | ✅ |  |
| `C_Commentator.SetRequestedDefensiveCooldowns(specID, spellIDs)` |  | ✅ | ✅ |  |
| `C_Commentator.SetRequestedItemCooldowns(itemIDs)` |  | ✅ | ✅ |  |
| `C_Commentator.SetRequestedOffensiveCooldowns(specID, spellIDs)` |  | ✅ | ✅ |  |
| `C_Commentator.SetSeriesScore(teamName1, teamName2, scoringTeamName, score)` |  | ✅ | ✅ |  |
| `C_Commentator.SetSeriesScores(teamName1, teamName2, score1, score2)` |  | ✅ | ✅ |  |
| `C_Commentator.SetSmartCameraLocked(locked)` |  | ✅ | ✅ |  |
| `C_Commentator.SetSmoothFollowTransitioning(enabled)` |  | ✅ | ✅ |  |
| `C_Commentator.SetSoftlockWeight(weight)` |  | ✅ | ✅ |  |
| `C_Commentator.SetSpeedFactor(factor)` |  | ✅ | ✅ |  |
| `C_Commentator.SetTargetHeightOffset(offset)` |  | ✅ | ✅ |  |
| `C_Commentator.SetUseSmartCamera(useSmartCamera)` |  | ✅ | ✅ |  |
| `C_Commentator.SnapCameraLookAtPoint()` |  | ✅ | ✅ |  |
| `C_Commentator.SpellUsesItemCharges(spellID)` | spellUsesItemCharges | ✅ | ✅ |  |
| `C_Commentator.StartWargame(listID, teamSize, tournamentRules, teamOneCaptain, teamTwoCaptain)` |  | ✅ | ✅ |  |
| `C_Commentator.SwapTeamSides()` |  | ✅ | ✅ |  |
| `C_Commentator.ToggleCheats()` |  | ✅ | ✅ |  |
| `C_Commentator.UpdateMapInfo([targetPlayer])` |  | ✅ | ✅ |  |
| `C_Commentator.UpdatePlayerInfo()` |  | ✅ | ✅ |  |
| `C_Commentator.ZoomIn()` |  | ✅ | ✅ |  |
| `C_Commentator.ZoomIn_Position([zoomAmount])` |  | ✅ | ✅ |  |
| `C_Commentator.ZoomOut()` |  | ✅ | ✅ |  |
| `C_Commentator.ZoomOut_Position([zoomAmount])` |  | ✅ | ✅ |  |

### Signatures

#### C_Commentator.AddPlayerOverrideName
```lua
C_Commentator.AddPlayerOverrideName(playerName: string, overrideName: string)
```
Flags: secret args only when untainted

#### C_Commentator.AddTrackedDefensiveAuras
```lua
C_Commentator.AddTrackedDefensiveAuras(spellIDs: number[])
```
Flags: secret args only when untainted

#### C_Commentator.AddTrackedOffensiveAuras
```lua
C_Commentator.AddTrackedOffensiveAuras(spellIDs: number[])
```
Flags: secret args only when untainted

#### C_Commentator.AreTeamsSwapped
```lua
C_Commentator.AreTeamsSwapped() -> teamsAreSwapped: bool
```

#### C_Commentator.AssignPlayerToTeam
```lua
C_Commentator.AssignPlayerToTeam(playerName: string, teamName: string)
```
Flags: secret args only when untainted

#### C_Commentator.AssignPlayersToTeam
```lua
C_Commentator.AssignPlayersToTeam(playerName: string[], teamName: string)
```
Flags: secret args only when untainted

#### C_Commentator.AssignPlayersToTeamInCurrentInstance
```lua
C_Commentator.AssignPlayersToTeamInCurrentInstance(teamIndex: luaIndex, teamName: string)
```
Flags: secret args only when untainted

#### C_Commentator.CanUseCommentatorCheats
```lua
C_Commentator.CanUseCommentatorCheats() -> canUseCommentatorCheats: bool
```

#### C_Commentator.ClearCameraTarget
```lua
C_Commentator.ClearCameraTarget()
```

#### C_Commentator.ClearFollowTarget
```lua
C_Commentator.ClearFollowTarget()
```

#### C_Commentator.ClearLookAtTarget
```lua
C_Commentator.ClearLookAtTarget(lookAtIndex: luaIndex?)
```
Flags: secret args only when untainted

#### C_Commentator.EnterInstance
```lua
C_Commentator.EnterInstance()
```

#### C_Commentator.ExitInstance
```lua
C_Commentator.ExitInstance()
```

#### C_Commentator.FindSpectatedUnit
```lua
C_Commentator.FindSpectatedUnit(unitToken: UnitToken) -> playerIndex: luaIndex, teamIndex: luaIndex, isPet: bool
```
Flags: secret args only when untainted

#### C_Commentator.FindTeamNameInCurrentInstance
```lua
C_Commentator.FindTeamNameInCurrentInstance(teamIndex: luaIndex) -> teamName: string?
```
Flags: secret args only when untainted

#### C_Commentator.FindTeamNameInDirectory
```lua
C_Commentator.FindTeamNameInDirectory(playerNames: string[]) -> teamName: string?
```
Flags: secret args only when untainted

#### C_Commentator.FlushCommentatorHistory
```lua
C_Commentator.FlushCommentatorHistory()
```

#### C_Commentator.FollowPlayer
```lua
C_Commentator.FollowPlayer(factionIndex: luaIndex, playerIndex: luaIndex, forceInstantTransition: bool?)
```
Flags: secret args only when untainted

#### C_Commentator.FollowUnit
```lua
C_Commentator.FollowUnit(token: string)
```
Flags: secret args only when untainted

#### C_Commentator.ForceFollowTransition
```lua
C_Commentator.ForceFollowTransition()
```

#### C_Commentator.GetAdditionalCameraWeight
```lua
C_Commentator.GetAdditionalCameraWeight() -> teamIndex: luaIndex, playerIndex: luaIndex
```

#### C_Commentator.GetAdditionalCameraWeightByToken
```lua
C_Commentator.GetAdditionalCameraWeightByToken(unitToken: UnitToken) -> weight: number
```
Flags: secret args only when untainted

#### C_Commentator.GetAllPlayerOverrideNames
```lua
C_Commentator.GetAllPlayerOverrideNames() -> nameEntries: NameOverrideEntry[]
```

#### C_Commentator.GetCamera
```lua
C_Commentator.GetCamera() -> xPos: number, yPos: number, zPos: number, yaw: number, pitch: number, roll: number, fov: number
```

#### C_Commentator.GetCameraCollision
```lua
C_Commentator.GetCameraCollision() -> isColliding: bool
```

#### C_Commentator.GetCameraPosition
```lua
C_Commentator.GetCameraPosition() -> xPos: number, yPos: number, zPos: number
```

#### C_Commentator.GetCombatEventInfo
```lua
C_Commentator.GetCombatEventInfo()
```

#### C_Commentator.GetCommentatorHistory
```lua
C_Commentator.GetCommentatorHistory() -> history: CommentatorHistory
```

#### C_Commentator.GetCommentatorMatchDataState
```lua
C_Commentator.GetCommentatorMatchDataState() -> state: CommentatorMatchDataState
```

#### C_Commentator.GetCurrentMapID
```lua
C_Commentator.GetCurrentMapID() -> mapID: number?
```

#### C_Commentator.GetDampeningPercent
```lua
C_Commentator.GetDampeningPercent() -> percentage: number
```

#### C_Commentator.GetDistanceBeforeForcedHorizontalConvergence
```lua
C_Commentator.GetDistanceBeforeForcedHorizontalConvergence() -> distance: number
```

#### C_Commentator.GetDurationToForceHorizontalConvergence
```lua
C_Commentator.GetDurationToForceHorizontalConvergence() -> ms: number
```

#### C_Commentator.GetExcludeDistance
```lua
C_Commentator.GetExcludeDistance() -> excludeDistance: number
```

#### C_Commentator.GetHardlockWeight
```lua
C_Commentator.GetHardlockWeight() -> weight: number
```

#### C_Commentator.GetHorizontalAngleThresholdToSmooth
```lua
C_Commentator.GetHorizontalAngleThresholdToSmooth() -> angle: number
```

#### C_Commentator.GetIndirectSpellID
```lua
C_Commentator.GetIndirectSpellID(trackedSpellID: number) -> indirectSpellID: number
```
Flags: secret args only when untainted

#### C_Commentator.GetInstanceInfo
```lua
C_Commentator.GetInstanceInfo(mapIndex: luaIndex, instanceIndex: luaIndex) -> mapID: number, mapName: string?, status: number, instanceIDLow: number, instanceIDHigh: number
```
Flags: secret args only when untainted

#### C_Commentator.GetLookAtLerpAmount
```lua
C_Commentator.GetLookAtLerpAmount() -> amount: number
```

#### C_Commentator.GetMapInfo
```lua
C_Commentator.GetMapInfo(mapIndex: luaIndex) -> teamSize: number, minLevel: number, maxLevel: number, numInstances: number
```
Flags: secret args only when untainted

#### C_Commentator.GetMatchDuration
```lua
C_Commentator.GetMatchDuration() -> seconds: time_t
```

#### C_Commentator.GetMaxNumPlayersPerTeam
```lua
C_Commentator.GetMaxNumPlayersPerTeam() -> maxNumPlayersPerTeam: number
```

#### C_Commentator.GetMaxNumTeams
```lua
C_Commentator.GetMaxNumTeams() -> maxNumTeams: number
```

#### C_Commentator.GetMode
```lua
C_Commentator.GetMode() -> commentatorMode: number
```

#### C_Commentator.GetMsToHoldForHorizontalMovement
```lua
C_Commentator.GetMsToHoldForHorizontalMovement() -> ms: number
```

#### C_Commentator.GetMsToHoldForVerticalMovement
```lua
C_Commentator.GetMsToHoldForVerticalMovement() -> ms: number
```

#### C_Commentator.GetMsToSmoothHorizontalChange
```lua
C_Commentator.GetMsToSmoothHorizontalChange() -> ms: number
```

#### C_Commentator.GetMsToSmoothVerticalChange
```lua
C_Commentator.GetMsToSmoothVerticalChange() -> ms: number
```

#### C_Commentator.GetNumMaps
```lua
C_Commentator.GetNumMaps() -> numMaps: number
```

#### C_Commentator.GetNumPlayers
```lua
C_Commentator.GetNumPlayers(factionIndex: luaIndex) -> numPlayers: number
```
Flags: secret args only when untainted

#### C_Commentator.GetOrCreateSeries
```lua
C_Commentator.GetOrCreateSeries(teamName1: string, teamName2: string) -> data: CommentatorSeries
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerAuraInfo
```lua
C_Commentator.GetPlayerAuraInfo(teamIndex: luaIndex, playerIndex: luaIndex, spellID: number) -> startTime: number, duration: number, enable: bool
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerAuraInfoByUnit
```lua
C_Commentator.GetPlayerAuraInfoByUnit(token: UnitToken, spellID: number) -> startTime: number, duration: number, enable: bool
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerCooldownInfo
```lua
C_Commentator.GetPlayerCooldownInfo(teamIndex: luaIndex, playerIndex: luaIndex, spellID: number) -> startTime: number, duration: number, enable: bool
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerCooldownInfoByUnit
```lua
C_Commentator.GetPlayerCooldownInfoByUnit(unitToken: UnitToken, spellID: number) -> startTime: number, duration: number, enable: bool
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerCrowdControlInfo
```lua
C_Commentator.GetPlayerCrowdControlInfo(teamIndex: luaIndex, playerIndex: luaIndex) -> spellID: number, expiration: number, duration: number
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerCrowdControlInfoByUnit
```lua
C_Commentator.GetPlayerCrowdControlInfoByUnit(token: UnitToken) -> spellID: number, expiration: number, duration: number
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerData
```lua
C_Commentator.GetPlayerData(teamIndex: luaIndex, playerIndex: luaIndex) -> info: CommentatorPlayerData?
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerFlagInfo
```lua
C_Commentator.GetPlayerFlagInfo(teamIndex: luaIndex, playerIndex: luaIndex) -> hasFlag: bool
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerFlagInfoByUnit
```lua
C_Commentator.GetPlayerFlagInfoByUnit(unitToken: UnitToken) -> hasFlag: bool
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerItemCooldownInfo
```lua
C_Commentator.GetPlayerItemCooldownInfo(teamIndex: luaIndex, playerIndex: luaIndex, itemID: number) -> startTime: number, duration: number, enable: bool
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerItemCooldownInfoByUnit
```lua
C_Commentator.GetPlayerItemCooldownInfoByUnit(unitToken: UnitToken, itemID: number) -> startTime: number, duration: number, enable: bool
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerOverrideName
```lua
C_Commentator.GetPlayerOverrideName(originalName: string) -> overrideName: string
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerSpellCharges
```lua
C_Commentator.GetPlayerSpellCharges(teamIndex: luaIndex, playerIndex: luaIndex, spellID: number) -> charges: number, maxCharges: number, startTime: number, duration: number
```
Flags: secret args only when untainted

#### C_Commentator.GetPlayerSpellChargesByUnit
```lua
C_Commentator.GetPlayerSpellChargesByUnit(unitToken: UnitToken, spellID: number) -> charges: number, maxCharges: number, startTime: number, duration: number
```
Flags: secret args only when untainted

#### C_Commentator.GetPositionLerpAmount
```lua
C_Commentator.GetPositionLerpAmount() -> amount: number
```

#### C_Commentator.GetSmoothFollowTransitioning
```lua
C_Commentator.GetSmoothFollowTransitioning() -> enabled: bool
```

#### C_Commentator.GetSoftlockWeight
```lua
C_Commentator.GetSoftlockWeight() -> weight: number
```

#### C_Commentator.GetSpeedFactor
```lua
C_Commentator.GetSpeedFactor() -> factor: number
```

#### C_Commentator.GetStartLocation
```lua
C_Commentator.GetStartLocation(mapID: number) -> pos: Vector3DMixin
```
Flags: secret args only when untainted

#### C_Commentator.GetTeamColor
```lua
C_Commentator.GetTeamColor(teamIndex: luaIndex) -> color: ColorMixin
```
Flags: secret args only when untainted

#### C_Commentator.GetTeamColorByUnit
```lua
C_Commentator.GetTeamColorByUnit(unitToken: UnitToken) -> color: ColorMixin
```
Flags: secret args only when untainted

#### C_Commentator.GetTimeLeftInMatch
```lua
C_Commentator.GetTimeLeftInMatch() -> timeLeft: number?
```

#### C_Commentator.GetTrackedSpellID
```lua
C_Commentator.GetTrackedSpellID(indirectSpellID: number) -> trackedSpellID: number
```
Flags: secret args only when untainted

#### C_Commentator.GetTrackedSpells
```lua
C_Commentator.GetTrackedSpells(teamIndex: luaIndex, playerIndex: luaIndex, category: TrackedSpellCategory) -> spells: number[]?, result: TrackedSpellsResult
```
Flags: secret args only when untainted

#### C_Commentator.GetTrackedSpellsByUnit
```lua
C_Commentator.GetTrackedSpellsByUnit(unitToken: UnitToken, category: TrackedSpellCategory) -> spells: number[]?, result: TrackedSpellsResult
```
Flags: secret args only when untainted

#### C_Commentator.GetUnitData
```lua
C_Commentator.GetUnitData(unitToken: UnitToken) -> data: CommentatorUnitData
```
Flags: secret args only when untainted

#### C_Commentator.GetWargameInfo
```lua
C_Commentator.GetWargameInfo(listID: number) -> name: string, minPlayers: number, maxPlayers: number, isArena: bool
```
Flags: secret args only when untainted

#### C_Commentator.HasTrackedAuras
```lua
C_Commentator.HasTrackedAuras(token: UnitToken) -> hasOffensiveAura: bool, hasDefensiveAura: bool
```
Flags: secret args only when untainted

#### C_Commentator.IsSmartCameraLocked
```lua
C_Commentator.IsSmartCameraLocked() -> isSmartCameraLocked: bool
```

#### C_Commentator.IsSpectating
```lua
C_Commentator.IsSpectating() -> isSpectating: bool
```

#### C_Commentator.IsTrackedDefensiveAura
```lua
C_Commentator.IsTrackedDefensiveAura(spellID: number) -> isDefensiveTrigger: bool
```
Flags: secret args only when untainted

#### C_Commentator.IsTrackedOffensiveAura
```lua
C_Commentator.IsTrackedOffensiveAura(spellID: number) -> isOffensiveTrigger: bool
```
Flags: secret args only when untainted

#### C_Commentator.IsTrackedSpell
```lua
C_Commentator.IsTrackedSpell(teamIndex: luaIndex, playerIndex: luaIndex, spellID: number, category: TrackedSpellCategory) -> isTracked: bool
```
Flags: secret args only when untainted

#### C_Commentator.IsTrackedSpellByUnit
```lua
C_Commentator.IsTrackedSpellByUnit(unitToken: UnitToken, spellID: number, category: TrackedSpellCategory) -> isTracked: bool
```
Flags: secret args only when untainted

#### C_Commentator.IsUsingSmartCamera
```lua
C_Commentator.IsUsingSmartCamera() -> isUsingSmartCamera: bool
```

#### C_Commentator.LookAtPlayer
```lua
C_Commentator.LookAtPlayer(factionIndex: luaIndex, playerIndex: luaIndex, lookAtIndex: luaIndex?)
```
Flags: secret args only when untainted

#### C_Commentator.RemoveAllOverrideNames
```lua
C_Commentator.RemoveAllOverrideNames()
```

#### C_Commentator.RemovePlayerOverrideName
```lua
C_Commentator.RemovePlayerOverrideName(originalPlayerName: string)
```
Flags: secret args only when untainted

#### C_Commentator.RequestPlayerCooldownInfo
```lua
C_Commentator.RequestPlayerCooldownInfo(teamIndex: luaIndex, playerIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Commentator.ResetFoVTarget
```lua
C_Commentator.ResetFoVTarget()
```

#### C_Commentator.ResetSeriesScores
```lua
C_Commentator.ResetSeriesScores(teamName1: string, teamName2: string)
```
Flags: secret args only when untainted

#### C_Commentator.ResetSettings
```lua
C_Commentator.ResetSettings()
```

#### C_Commentator.ResetTrackedAuras
```lua
C_Commentator.ResetTrackedAuras()
```

#### C_Commentator.SendAddonMessage
> Works the same as C_ChatInfo.SendAddonMessage but accepts secrets and is only allowed when outgoing addon comms are allowed (i.e. on tournament realms)
```lua
C_Commentator.SendAddonMessage(prefix: cstring, message: cstring, chatType: cstring?, target: cstring?) -> result: SendAddonMessageResult
```
Flags: secret args only when untainted

#### C_Commentator.SendAddonMessageLogged
> Works the same as C_ChatInfo.SendAddonMessageLogged but accepts secrets and is only allowed when outgoing addon comms are allowed (i.e. on tournament realms)
```lua
C_Commentator.SendAddonMessageLogged(prefix: cstring, message: cstring, chatType: cstring?, target: cstring?) -> result: SendAddonMessageResult?
```
Flags: secret args only when untainted

#### C_Commentator.SetAdditionalCameraWeight
```lua
C_Commentator.SetAdditionalCameraWeight(teamIndex: luaIndex, playerIndex: luaIndex, weight: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetAdditionalCameraWeightByToken
```lua
C_Commentator.SetAdditionalCameraWeightByToken(unitToken: UnitToken, weight: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetBlocklistedAuras
```lua
C_Commentator.SetBlocklistedAuras(spellIDs: number[])
```
Flags: secret args only when untainted

#### C_Commentator.SetBlocklistedCooldowns
```lua
C_Commentator.SetBlocklistedCooldowns(specID: number, spellIDs: number[])
```
Flags: secret args only when untainted

#### C_Commentator.SetBlocklistedItemCooldowns
```lua
C_Commentator.SetBlocklistedItemCooldowns(itemIDs: number[])
```
Flags: secret args only when untainted

#### C_Commentator.SetCamera
```lua
C_Commentator.SetCamera(xPos: number, yPos: number, zPos: number, yaw: number, pitch: number, roll: number, fov: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetCameraCollision
```lua
C_Commentator.SetCameraCollision(collide: bool)
```
Flags: secret args only when untainted

#### C_Commentator.SetCameraPosition
```lua
C_Commentator.SetCameraPosition(xPos: number, yPos: number, zPos: number, snapToLocation: bool)
```
Flags: secret args only when untainted

#### C_Commentator.SetCheatsEnabled
```lua
C_Commentator.SetCheatsEnabled(enableCheats: bool)
```
Flags: secret args only when untainted

#### C_Commentator.SetCommentatorHistory
```lua
C_Commentator.SetCommentatorHistory(history: CommentatorHistory)
```
Flags: secret args only when untainted

#### C_Commentator.SetDistanceBeforeForcedHorizontalConvergence
```lua
C_Commentator.SetDistanceBeforeForcedHorizontalConvergence(distance: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetDurationToForceHorizontalConvergence
```lua
C_Commentator.SetDurationToForceHorizontalConvergence(ms: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetExcludeDistance
```lua
C_Commentator.SetExcludeDistance(excludeDistance: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetFollowCameraSpeeds
```lua
C_Commentator.SetFollowCameraSpeeds(elasticSpeed: number, minSpeed: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetHardlockWeight
```lua
C_Commentator.SetHardlockWeight(weight: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetHorizontalAngleThresholdToSmooth
```lua
C_Commentator.SetHorizontalAngleThresholdToSmooth(angle: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetLookAtLerpAmount
```lua
C_Commentator.SetLookAtLerpAmount(amount: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetMapAndInstanceIndex
```lua
C_Commentator.SetMapAndInstanceIndex(mapIndex: luaIndex, instanceIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Commentator.SetMouseDisabled
```lua
C_Commentator.SetMouseDisabled(disabled: bool)
```
Flags: secret args only when untainted

#### C_Commentator.SetMoveSpeed
```lua
C_Commentator.SetMoveSpeed(newSpeed: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetMsToHoldForHorizontalMovement
```lua
C_Commentator.SetMsToHoldForHorizontalMovement(ms: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetMsToHoldForVerticalMovement
```lua
C_Commentator.SetMsToHoldForVerticalMovement(ms: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetMsToSmoothHorizontalChange
```lua
C_Commentator.SetMsToSmoothHorizontalChange(ms: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetMsToSmoothVerticalChange
```lua
C_Commentator.SetMsToSmoothVerticalChange(ms: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetPositionLerpAmount
```lua
C_Commentator.SetPositionLerpAmount(amount: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetRequestedDebuffCooldowns
```lua
C_Commentator.SetRequestedDebuffCooldowns(specID: number, spellIDs: number[])
```
Flags: secret args only when untainted

#### C_Commentator.SetRequestedDefensiveCooldowns
```lua
C_Commentator.SetRequestedDefensiveCooldowns(specID: number, spellIDs: number[])
```
Flags: secret args only when untainted

#### C_Commentator.SetRequestedItemCooldowns
```lua
C_Commentator.SetRequestedItemCooldowns(itemIDs: number[])
```
Flags: secret args only when untainted

#### C_Commentator.SetRequestedOffensiveCooldowns
```lua
C_Commentator.SetRequestedOffensiveCooldowns(specID: number, spellIDs: number[])
```
Flags: secret args only when untainted

#### C_Commentator.SetSeriesScore
```lua
C_Commentator.SetSeriesScore(teamName1: string, teamName2: string, scoringTeamName: string, score: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetSeriesScores
```lua
C_Commentator.SetSeriesScores(teamName1: string, teamName2: string, score1: number, score2: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetSmartCameraLocked
```lua
C_Commentator.SetSmartCameraLocked(locked: bool)
```
Flags: secret args only when untainted

#### C_Commentator.SetSmoothFollowTransitioning
```lua
C_Commentator.SetSmoothFollowTransitioning(enabled: bool)
```
Flags: secret args only when untainted

#### C_Commentator.SetSoftlockWeight
```lua
C_Commentator.SetSoftlockWeight(weight: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetSpeedFactor
```lua
C_Commentator.SetSpeedFactor(factor: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetTargetHeightOffset
```lua
C_Commentator.SetTargetHeightOffset(offset: number)
```
Flags: secret args only when untainted

#### C_Commentator.SetUseSmartCamera
```lua
C_Commentator.SetUseSmartCamera(useSmartCamera: bool)
```
Flags: secret args only when untainted

#### C_Commentator.SnapCameraLookAtPoint
```lua
C_Commentator.SnapCameraLookAtPoint()
```

#### C_Commentator.SpellUsesItemCharges
```lua
C_Commentator.SpellUsesItemCharges(spellID: number) -> spellUsesItemCharges: bool
```
Flags: secret args only when untainted

#### C_Commentator.StartWargame
```lua
C_Commentator.StartWargame(listID: number, teamSize: number, tournamentRules: bool, teamOneCaptain: string, teamTwoCaptain: string)
```
Flags: secret args only when untainted

#### C_Commentator.SwapTeamSides
```lua
C_Commentator.SwapTeamSides()
```

#### C_Commentator.ToggleCheats
```lua
C_Commentator.ToggleCheats()
```

#### C_Commentator.UpdateMapInfo
```lua
C_Commentator.UpdateMapInfo(targetPlayer: string?)
```
Flags: secret args only when untainted

#### C_Commentator.UpdatePlayerInfo
```lua
C_Commentator.UpdatePlayerInfo()
```

#### C_Commentator.ZoomIn
```lua
C_Commentator.ZoomIn()
```

#### C_Commentator.ZoomIn_Position
```lua
C_Commentator.ZoomIn_Position(zoomAmount: number?)
```
Flags: secret args only when untainted

#### C_Commentator.ZoomOut
```lua
C_Commentator.ZoomOut()
```

#### C_Commentator.ZoomOut_Position
```lua
C_Commentator.ZoomOut_Position(zoomAmount: number?)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `COMMENTATOR_COMBAT_EVENT` |  | ✅ | ✅ |  |
| `COMMENTATOR_ENTER_WORLD` |  | ✅ | ✅ |  |
| `COMMENTATOR_HISTORY_FLUSHED` |  | ✅ | ✅ |  |
| `COMMENTATOR_IMMEDIATE_FOV_UPDATE` | fov | ✅ | ✅ |  |
| `COMMENTATOR_MAP_UPDATE` |  | ✅ | ✅ |  |
| `COMMENTATOR_PLAYER_NAME_OVERRIDE_UPDATE` | nameToOverride, overrideName | ✅ | ✅ |  |
| `COMMENTATOR_PLAYER_UPDATE` |  | ✅ | ✅ | unique |
| `COMMENTATOR_RESET_SETTINGS` |  | ✅ | ✅ |  |
| `COMMENTATOR_TEAMS_SWAPPED` | swapped | ✅ | ✅ |  |
| `COMMENTATOR_TEAM_NAME_UPDATE` | teamName | ✅ | ✅ |  |

## Tables (enums and structures)

### CommentatorHistory (Structure)
| Field | Type | Notes |
|---|---|---|
| `series` | CommentatorSeries[] |  |
| `teamDirectory` | CommentatorTeamDirectoryEntry[] |  |
| `overrideNameDirectory` | CommentatorOverrideNameEntry[] |  |

### CommentatorMatchDataState (Structure)
| Field | Type | Notes |
|---|---|---|
| `receivedPlayerInfo` | bool |  |
| `setInstancePlayers` | bool |  |
| `requestedCooldownInfo` | bool |  |
| `requestedPlayerCooldowns` | TeamPlayerRequestedCooldownInfo[] |  |

### CommentatorOverrideNameEntry (Structure)
| Field | Type | Notes |
|---|---|---|
| `originalName` | string |  |
| `newName` | string |  |

### CommentatorPlayerData (Structure)
| Field | Type | Notes |
|---|---|---|
| `unitToken` | string |  |
| `name` | string |  |
| `faction` | number |  |
| `specialization` | number |  |
| `damageDone` | number |  |
| `damageTaken` | number |  |
| `healingDone` | number |  |
| `healingTaken` | number |  |
| `kills` | number |  |
| `deaths` | number |  |
| `soloShuffleRoundWins` | number |  |
| `soloShuffleRoundLosses` | number |  |

### CommentatorSeries (Structure)
| Field | Type | Notes |
|---|---|---|
| `teams` | CommentatorSeriesTeam[] |  |

### CommentatorSeriesTeam (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `score` | number |  |

### CommentatorTeamDirectoryEntry (Structure)
| Field | Type | Notes |
|---|---|---|
| `playerName` | string |  |
| `teamName` | string |  |

### CommentatorTrackedItemCooldown (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `category` | TrackedSpellCategory |  |

### CommentatorUnitData (Structure)
| Field | Type | Notes |
|---|---|---|
| `healthMax` | number |  |
| `health` | number |  |
| `absorbTotal` | number |  |
| `isDeadOrGhost` | bool |  |
| `isFeignDeath` | bool |  |
| `powerTypeToken` | string |  |
| `power` | number |  |
| `powerMax` | number |  |

### NameOverrideEntry (Structure)
| Field | Type | Notes |
|---|---|---|
| `originalName` | string |  |
| `overrideName` | string |  |

### TeamPlayerRequestedCooldownInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `teamIndex` | number |  |
| `playerIndex` | number |  |
| `cooldownsRequested` | number |  |

### TrackedSpellsResult (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Success` | TrackedSpellsResult | = 0 |
| `PlayerNotFound` | TrackedSpellsResult | = 1 |
| `NoCooldownInfo` | TrackedSpellsResult | = 2 |
| `MismatchedCooldownInfo` | TrackedSpellsResult | = 3 |

