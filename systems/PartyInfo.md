# PartyInfo (`C_PartyInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PartyInfo.AllowedToDoPartyConversion(toRaid)` | allowed | ✅ | ✅ |  |
| `C_PartyInfo.CanFormCrossFactionParties()` | canFormCrossFactionParties | ✅ | ✅ |  |
| `C_PartyInfo.CanInvite()` | allowedToInvite | ✅ | ✅ |  |
| `C_PartyInfo.CanPromoteToLeader()` | success | ✅ | ❌ |  |
| `C_PartyInfo.CanStartInstanceAbandonVote()` | canStart | ✅ | ✅ |  |
| `C_PartyInfo.ChallengeModeRestrictionsActive()` | restrictionsActive | ✅ | ✅ |  |
| `C_PartyInfo.ConfirmConvertToRaid()` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.ConfirmInviteTravelPass(targetName, targetGUID)` |  | ✅ | ✅ |  |
| `C_PartyInfo.ConfirmInviteUnit(targetName)` |  | ✅ | ✅ |  |
| `C_PartyInfo.ConfirmLeaveParty([category])` |  | ✅ | ✅ |  |
| `C_PartyInfo.ConfirmReadyCheck(isReady)` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.ConfirmRequestInviteFromUnit(targetName, [tank], [healer], [dps])` |  | ✅ | ✅ |  |
| `C_PartyInfo.ConvertToParty()` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.ConvertToRaid()` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.DelveTeleportOut()` |  | ✅ | ✅ |  |
| `C_PartyInfo.DemoteAssistant(name, [exactNameMatch])` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.DoCountdown(seconds)` | success | ✅ | ✅ | restricted |
| `C_PartyInfo.DoReadyCheck()` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.GetActiveCategories()` | categories | ✅ | ✅ |  |
| `C_PartyInfo.GetAvailableLootMethods()` | methods | ✅ | ✅ |  |
| `C_PartyInfo.GetInstanceAbandonShutdownTime()` | durationSeconds, timeLeftSeconds | ✅ | ✅ |  |
| `C_PartyInfo.GetInstanceAbandonVoteCooldownTime()` | durationSeconds, timeLeftSeconds | ✅ | ✅ |  |
| `C_PartyInfo.GetInstanceAbandonVoteRequirements()` | votesRequired, keystoneOwnerVoteWeight | ✅ | ✅ |  |
| `C_PartyInfo.GetInstanceAbandonVoteResponse()` | response | ✅ | ✅ |  |
| `C_PartyInfo.GetInstanceAbandonVoteTime()` | durationSeconds, timeLeftSeconds | ✅ | ✅ |  |
| `C_PartyInfo.GetInviteConfirmationInvalidQueues(inviteGUID)` | invalidQueues | ✅ | ✅ |  |
| `C_PartyInfo.GetInviteReferralInfo(inviteGUID)` | outReferredByGuid, outReferredByName, outRelationType, outIsQuickJoin, outClubId | ✅ | ✅ |  |
| `C_PartyInfo.GetLootMethod()` | method, masterLootPartyID, masterLooterRaidID | ✅ | ✅ |  |
| `C_PartyInfo.GetLootMethodStyle()` | methodStyle | ✅ | ✅ |  |
| `C_PartyInfo.GetMinItemLevel(avgItemLevelCategory)` | minItemLevel, playerNameWithLowestItemLevel | ✅ | ✅ |  |
| `C_PartyInfo.GetMinLevel([category])` | minLevel | ✅ | ✅ |  |
| `C_PartyInfo.GetNumInstanceAbandonGroupVoteResponses()` | count | ✅ | ✅ |  |
| `C_PartyInfo.GetRestrictPings()` | restrictTo | ✅ | ✅ |  |
| `C_PartyInfo.InviteUnit(targetName)` |  | ✅ | ✅ |  |
| `C_PartyInfo.IsChallengeModeActive()` | active | ✅ | ✅ |  |
| `C_PartyInfo.IsChallengeModeKeystoneOwner()` | isKeystoneOwner | ✅ | ✅ |  |
| `C_PartyInfo.IsCrossFactionParty([category])` | isCrossFactionParty | ✅ | ✅ |  |
| `C_PartyInfo.IsDelveComplete()` | isDelveComplete | ✅ | ✅ |  |
| `C_PartyInfo.IsDelveInProgress()` | isDelveComplete | ✅ | ✅ |  |
| `C_PartyInfo.IsGUIDInGroup(guid, [category])` | isInGroup | ✅ | ✅ |  |
| `C_PartyInfo.IsLootMethodAvailable(method)` | available | ✅ | ✅ |  |
| `C_PartyInfo.IsPartyFull([category])` | isFull | ✅ | ✅ |  |
| `C_PartyInfo.IsPartyInJailersTower()` | isPartyInJailersTower | ✅ | ✅ |  |
| `C_PartyInfo.IsPartyWalkIn()` | isPartyWalkIn | ✅ | ✅ |  |
| `C_PartyInfo.LeaveParty([category])` |  | ✅ | ✅ |  |
| `C_PartyInfo.PromoteToAssistant(name, [exactNameMatch])` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.PromoteToLeader(name, [exactNameMatch])` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.RequestInviteFromUnit(targetName, [tank], [healer], [dps])` |  | ✅ | ✅ |  |
| `C_PartyInfo.SetEveryoneIsAssistant(isAssistant)` | updated | ✅ | ✅ | restricted |
| `C_PartyInfo.SetInstanceAbandonVoteResponse(response)` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.SetLootMethod(method, [lootMaster])` | success | ✅ | ✅ | restricted |
| `C_PartyInfo.SetRestrictPings(restrictTo)` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.StartInstanceAbandonVote()` |  | ✅ | ✅ | restricted |
| `C_PartyInfo.UninviteUnit(name, [reason], [exactNameMatch])` |  | ✅ | ✅ | restricted |

### Signatures

#### C_PartyInfo.AllowedToDoPartyConversion
```lua
C_PartyInfo.AllowedToDoPartyConversion(toRaid: bool) -> allowed: bool
```
Flags: secret args only when untainted

#### C_PartyInfo.CanFormCrossFactionParties
```lua
C_PartyInfo.CanFormCrossFactionParties() -> canFormCrossFactionParties: bool
```

#### C_PartyInfo.CanInvite
```lua
C_PartyInfo.CanInvite() -> allowedToInvite: bool
```

#### C_PartyInfo.CanPromoteToLeader
```lua
C_PartyInfo.CanPromoteToLeader() -> success: bool
```
Not in Forever.

#### C_PartyInfo.CanStartInstanceAbandonVote
> Returns whether it's possible to start a vote at this time
```lua
C_PartyInfo.CanStartInstanceAbandonVote() -> canStart: bool
```

#### C_PartyInfo.ChallengeModeRestrictionsActive
```lua
C_PartyInfo.ChallengeModeRestrictionsActive() -> restrictionsActive: bool
```

#### C_PartyInfo.ConfirmConvertToRaid
> Immediately convert to raid with no regard for potentially destructive actions.
```lua
C_PartyInfo.ConfirmConvertToRaid()
```
Flags: restricted

#### C_PartyInfo.ConfirmInviteTravelPass
```lua
C_PartyInfo.ConfirmInviteTravelPass(targetName: cstring, targetGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_PartyInfo.ConfirmInviteUnit
> Immediately invites the named unit to a party, with no regard for potentially destructive actions.
```lua
C_PartyInfo.ConfirmInviteUnit(targetName: cstring)
```
Flags: secret args only when untainted

#### C_PartyInfo.ConfirmLeaveParty
> Immediately leave the party with no regard for potentially destructive actions
```lua
C_PartyInfo.ConfirmLeaveParty(category: luaIndex?)
```
Flags: secret args only when untainted

#### C_PartyInfo.ConfirmReadyCheck
```lua
C_PartyInfo.ConfirmReadyCheck(isReady: bool)
```
Flags: restricted, secret args only when untainted

#### C_PartyInfo.ConfirmRequestInviteFromUnit
> Immediately request an invite into the target party, this is the confirmation function to call after RequestInviteFromUnit, or if you would like to skip the confirmation process.
```lua
C_PartyInfo.ConfirmRequestInviteFromUnit(targetName: cstring, tank: bool?, healer: bool?, dps: bool?)
```
Flags: secret args only when untainted

#### C_PartyInfo.ConvertToParty
```lua
C_PartyInfo.ConvertToParty()
```
Flags: restricted

#### C_PartyInfo.ConvertToRaid
> Usually this will convert to raid immediately. In some cases (e.g. PartySync) the user will be prompted to confirm converting to raid, because it's potentially destructive.
```lua
C_PartyInfo.ConvertToRaid()
```
Flags: restricted

#### C_PartyInfo.DelveTeleportOut
```lua
C_PartyInfo.DelveTeleportOut()
```

#### C_PartyInfo.DemoteAssistant
```lua
C_PartyInfo.DemoteAssistant(name: cstring, exactNameMatch: bool?)
```
Flags: restricted, secret args only when untainted

#### C_PartyInfo.DoCountdown
```lua
C_PartyInfo.DoCountdown(seconds: number) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_PartyInfo.DoReadyCheck
```lua
C_PartyInfo.DoReadyCheck()
```
Flags: restricted

#### C_PartyInfo.GetActiveCategories
```lua
C_PartyInfo.GetActiveCategories() -> categories: number[]
```

#### C_PartyInfo.GetAvailableLootMethods
```lua
C_PartyInfo.GetAvailableLootMethods() -> methods: LootMethod[]
```

#### C_PartyInfo.GetInstanceAbandonShutdownTime
> Returns the total duration of the shutdown time after a vote passes and how much time is left before it ends
```lua
C_PartyInfo.GetInstanceAbandonShutdownTime() -> durationSeconds: number, timeLeftSeconds: number
```

#### C_PartyInfo.GetInstanceAbandonVoteCooldownTime
> Returns the total duration of the abandon vote cooldown and how much time is left before it ends
```lua
C_PartyInfo.GetInstanceAbandonVoteCooldownTime() -> durationSeconds: number, timeLeftSeconds: number
```

#### C_PartyInfo.GetInstanceAbandonVoteRequirements
> Returns values controlling the vote
```lua
C_PartyInfo.GetInstanceAbandonVoteRequirements() -> votesRequired: number, keystoneOwnerVoteWeight: number
```

#### C_PartyInfo.GetInstanceAbandonVoteResponse
> Returns how the player voted, nil for not yet
```lua
C_PartyInfo.GetInstanceAbandonVoteResponse() -> response: bool?
```

#### C_PartyInfo.GetInstanceAbandonVoteTime
> Returns the total duration of the vote and how much time is left before it ends
```lua
C_PartyInfo.GetInstanceAbandonVoteTime() -> durationSeconds: number, timeLeftSeconds: number
```

#### C_PartyInfo.GetInviteConfirmationInvalidQueues
```lua
C_PartyInfo.GetInviteConfirmationInvalidQueues(inviteGUID: WOWGUID) -> invalidQueues: QueueSpecificInfo[]
```
Flags: secret args only when untainted

#### C_PartyInfo.GetInviteReferralInfo
```lua
C_PartyInfo.GetInviteReferralInfo(inviteGUID: WOWGUID) -> outReferredByGuid: WOWGUID, outReferredByName: cstring, outRelationType: PartyRequestJoinRelation, outIsQuickJoin: bool, outClubId: ClubId
```
Flags: secret args only when untainted

#### C_PartyInfo.GetLootMethod
```lua
C_PartyInfo.GetLootMethod() -> method: LootMethod, masterLootPartyID: number?, masterLooterRaidID: number?
```

#### C_PartyInfo.GetLootMethodStyle
```lua
C_PartyInfo.GetLootMethodStyle() -> methodStyle: LootMethodStyles
```

#### C_PartyInfo.GetMinItemLevel
```lua
C_PartyInfo.GetMinItemLevel(avgItemLevelCategory: AvgItemLevelCategories) -> minItemLevel: number, playerNameWithLowestItemLevel: cstring
```
Flags: secret args only when untainted

#### C_PartyInfo.GetMinLevel
```lua
C_PartyInfo.GetMinLevel(category: luaIndex?) -> minLevel: number
```
Flags: secret args only when untainted

#### C_PartyInfo.GetNumInstanceAbandonGroupVoteResponses
> Returns how many players have voted either way
```lua
C_PartyInfo.GetNumInstanceAbandonGroupVoteResponses() -> count: number
```

#### C_PartyInfo.GetRestrictPings
```lua
C_PartyInfo.GetRestrictPings() -> restrictTo: RestrictPingsTo
```

#### C_PartyInfo.InviteUnit
> Attempt to invite the named unit to a party, requires confirmation in some cases (e.g. the party will convert to a raid, or if there is a party sync in progress).
```lua
C_PartyInfo.InviteUnit(targetName: cstring)
```
Flags: secret args only when untainted

#### C_PartyInfo.IsChallengeModeActive
```lua
C_PartyInfo.IsChallengeModeActive() -> active: bool
```

#### C_PartyInfo.IsChallengeModeKeystoneOwner
```lua
C_PartyInfo.IsChallengeModeKeystoneOwner() -> isKeystoneOwner: bool
```

#### C_PartyInfo.IsCrossFactionParty
```lua
C_PartyInfo.IsCrossFactionParty(category: luaIndex?) -> isCrossFactionParty: bool
```
Flags: secret args only when untainted

#### C_PartyInfo.IsDelveComplete
```lua
C_PartyInfo.IsDelveComplete() -> isDelveComplete: bool
```

#### C_PartyInfo.IsDelveInProgress
```lua
C_PartyInfo.IsDelveInProgress() -> isDelveComplete: bool
```

#### C_PartyInfo.IsGUIDInGroup
```lua
C_PartyInfo.IsGUIDInGroup(guid: WOWGUID, category: luaIndex?) -> isInGroup: bool
```
Flags: secret args only when untainted

#### C_PartyInfo.IsLootMethodAvailable
```lua
C_PartyInfo.IsLootMethodAvailable(method: LootMethod) -> available: bool
```
Flags: secret args only when untainted

#### C_PartyInfo.IsPartyFull
```lua
C_PartyInfo.IsPartyFull(category: luaIndex?) -> isFull: bool
```
Flags: secret args only when untainted

#### C_PartyInfo.IsPartyInJailersTower
```lua
C_PartyInfo.IsPartyInJailersTower() -> isPartyInJailersTower: bool
```

#### C_PartyInfo.IsPartyWalkIn
```lua
C_PartyInfo.IsPartyWalkIn() -> isPartyWalkIn: bool
```

#### C_PartyInfo.LeaveParty
> Usually this will leave the party immediately. In some cases (e.g. PartySync) the user will be prompted to confirm leaving the party, because it's potentially destructive
```lua
C_PartyInfo.LeaveParty(category: luaIndex?)
```
Flags: secret args only when untainted

#### C_PartyInfo.PromoteToAssistant
```lua
C_PartyInfo.PromoteToAssistant(name: cstring, exactNameMatch: bool?)
```
Flags: restricted, secret args only when untainted

#### C_PartyInfo.PromoteToLeader
```lua
C_PartyInfo.PromoteToLeader(name: cstring, exactNameMatch: bool?)
```
Flags: restricted, secret args only when untainted

#### C_PartyInfo.RequestInviteFromUnit
> Attempt to request an invite into the target party, requires confirmation in some cases (e.g. there is a party sync in progress).
```lua
C_PartyInfo.RequestInviteFromUnit(targetName: cstring, tank: bool?, healer: bool?, dps: bool?)
```
Flags: secret args only when untainted

#### C_PartyInfo.SetEveryoneIsAssistant
```lua
C_PartyInfo.SetEveryoneIsAssistant(isAssistant: bool) -> updated: bool
```
Flags: restricted, secret args only when untainted

#### C_PartyInfo.SetInstanceAbandonVoteResponse
> Vote on whether to abandon instance, true for yes, false for no
```lua
C_PartyInfo.SetInstanceAbandonVoteResponse(response: bool)
```
Flags: restricted, secret args only when untainted

#### C_PartyInfo.SetLootMethod
```lua
C_PartyInfo.SetLootMethod(method: LootMethod, lootMaster: string?) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_PartyInfo.SetRestrictPings
```lua
C_PartyInfo.SetRestrictPings(restrictTo: RestrictPingsTo)
```
Flags: restricted, secret args only when untainted

#### C_PartyInfo.StartInstanceAbandonVote
> Start the vote
```lua
C_PartyInfo.StartInstanceAbandonVote()
```
Flags: restricted

#### C_PartyInfo.UninviteUnit
```lua
C_PartyInfo.UninviteUnit(name: cstring, reason: cstring?, exactNameMatch: bool?)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BNET_REQUEST_INVITE_CONFIRMATION` | gameAccountID, questSessionActive, tank, healer, dps | ✅ | ✅ |  |
| `CONVERT_TO_RAID_CONFIRMATION` |  | ✅ | ✅ |  |
| `ENTERED_DIFFERENT_INSTANCE_FROM_PARTY` |  | ✅ | ✅ |  |
| `GROUP_FORMED` | category, partyGUID | ✅ | ✅ |  |
| `GROUP_INVITE_CONFIRMATION` |  | ✅ | ✅ |  |
| `GROUP_JOINED` | category, partyGUID | ✅ | ✅ |  |
| `GROUP_LEFT` | category, partyGUID | ✅ | ✅ |  |
| `GROUP_ROSTER_UPDATE` |  | ✅ | ✅ | unique |
| `INSTANCE_ABANDON_VOTE_FINISHED` | votePassed | ✅ | ✅ |  |
| `INSTANCE_ABANDON_VOTE_STARTED` |  | ✅ | ✅ |  |
| `INSTANCE_ABANDON_VOTE_UPDATED` |  | ✅ | ✅ |  |
| `INSTANCE_BOOT_START` |  | ✅ | ✅ |  |
| `INSTANCE_BOOT_STOP` |  | ✅ | ✅ |  |
| `INSTANCE_GROUP_SIZE_CHANGED` |  | ✅ | ✅ |  |
| `INVITE_TO_PARTY_CONFIRMATION` | targetName, willConvertToRaid, questSessionActive | ✅ | ✅ |  |
| `INVITE_TRAVEL_PASS_CONFIRMATION` | targetName, targetGUID, willConvertToRaid, questSessionActive | ✅ | ✅ |  |
| `LEAVE_PARTY_CONFIRMATION` | reason | ✅ | ✅ |  |
| `PARTY_INVITE_CANCEL` |  | ✅ | ✅ |  |
| `PARTY_INVITE_REQUEST` | name, isTank, isHealer, isDamage, isNativeRealm, isCrossShard, allowMultipleRoles, inviterGUID, questSessionActive | ✅ | ✅ |  |
| `PARTY_LEADER_CHANGED` |  | ✅ | ✅ | unique |
| `PARTY_LFG_RESTRICTED` |  | ✅ | ✅ |  |
| `PARTY_LOOT_METHOD_CHANGED` |  | ✅ | ✅ | unique |
| `PARTY_MEMBER_DISABLE` | unitTarget | ✅ | ✅ |  |
| `PARTY_MEMBER_ENABLE` | unitTarget | ✅ | ✅ |  |
| `PLAYER_DIFFICULTY_CHANGED` |  | ✅ | ✅ |  |
| `PLAYER_ROLES_ASSIGNED` |  | ✅ | ✅ | unique |
| `RAID_ROSTER_UPDATE` |  | ✅ | ✅ |  |
| `READY_CHECK` | initiatorName, readyCheckTimeLeft | ✅ | ✅ | secret in chat lockdown |
| `READY_CHECK_CONFIRM` | unitTarget, isReady | ✅ | ✅ |  |
| `READY_CHECK_FINISHED` | preempted | ✅ | ✅ |  |
| `REQUEST_INVITE_CONFIRMATION` | targetName, partyLevelLink, questSessionActive, tank, healer, dps | ✅ | ✅ |  |
| `VOTE_KICK_REASON_NEEDED` | name, resultGUID | ✅ | ✅ |  |

## Tables (enums and structures)

### LeavePartyConfirmReason (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `QuestSync` | LeavePartyConfirmReason | = 0 |
| `RestrictedChallengeMode` | LeavePartyConfirmReason | = 1 |

