# DamageMeter (`C_DamageMeter`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_DamageMeter.GetAvailableCombatSessions()` | availableSessions | ✅ | ✅ |  |
| `C_DamageMeter.GetCombatSessionFromID(sessionID, type)` | session | ✅ | ✅ |  |
| `C_DamageMeter.GetCombatSessionFromType(sessionType, type)` | session | ✅ | ✅ |  |
| `C_DamageMeter.GetCombatSessionSourceFromID(sessionID, type, [sourceGUID], [sourceCreatureID])` | sessionSource | ✅ | ✅ |  |
| `C_DamageMeter.GetCombatSessionSourceFromType(sessionType, type, [sourceGUID], [sourceCreatureID])` | sessionSource | ✅ | ✅ |  |
| `C_DamageMeter.GetSessionDurationSeconds(sessionType)` | durationSeconds | ✅ | ✅ |  |
| `C_DamageMeter.IsDamageMeterAvailable()` | isAvailable, failureReason | ✅ | ✅ |  |
| `C_DamageMeter.ResetAllCombatSessions()` |  | ✅ | ✅ |  |

### Signatures

#### C_DamageMeter.GetAvailableCombatSessions
> Returns a list of combat sessions currently being tracked.
```lua
C_DamageMeter.GetAvailableCombatSessions() -> availableSessions: DamageMeterAvailableCombatSession[]
```

#### C_DamageMeter.GetCombatSessionFromID
> Returns the data for the player's combat session with the specified ID.
```lua
C_DamageMeter.GetCombatSessionFromID(sessionID: number, type: DamageMeterType) -> session: DamageMeterCombatSession
```
Flags: secret args only when untainted

#### C_DamageMeter.GetCombatSessionFromType
> Returns the data for the player's current combat session.
```lua
C_DamageMeter.GetCombatSessionFromType(sessionType: DamageMeterSessionType, type: DamageMeterType) -> session: DamageMeterCombatSession
```
Flags: secret args only when untainted

#### C_DamageMeter.GetCombatSessionSourceFromID
> Returns the data for a single source (unit) in the player's current combat session with the specified ID.
```lua
C_DamageMeter.GetCombatSessionSourceFromID(sessionID: number, type: DamageMeterType, sourceGUID: WOWGUID?, sourceCreatureID: number?) -> sessionSource: DamageMeterCombatSessionSource
```
Flags: secret args only when untainted

#### C_DamageMeter.GetCombatSessionSourceFromType
> Returns the data for a single source (unit) in the player's current combat session.
```lua
C_DamageMeter.GetCombatSessionSourceFromType(sessionType: DamageMeterSessionType, type: DamageMeterType, sourceGUID: WOWGUID?, sourceCreatureID: number?) -> sessionSource: DamageMeterCombatSessionSource
```
Flags: secret args only when untainted

#### C_DamageMeter.GetSessionDurationSeconds
> Returns the amount of time a combat session has lasted
```lua
C_DamageMeter.GetSessionDurationSeconds(sessionType: DamageMeterSessionType) -> durationSeconds: number?
```
Flags: secret args only when untainted

#### C_DamageMeter.IsDamageMeterAvailable
> Returns whether the player can enable and use the Damage Meter.
```lua
C_DamageMeter.IsDamageMeterAvailable() -> isAvailable: bool, failureReason: string
```

#### C_DamageMeter.ResetAllCombatSessions
> Clears the data for all the player's combat sessions.
```lua
C_DamageMeter.ResetAllCombatSessions()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `DAMAGE_METER_COMBAT_SESSION_UPDATED` | type, sessionID | ✅ | ✅ | unique |
| `DAMAGE_METER_CURRENT_SESSION_UPDATED` |  | ✅ | ✅ | unique |
| `DAMAGE_METER_RESET` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### DamageMeterAvailableCombatSession (Structure)
| Field | Type | Notes |
|---|---|---|
| `sessionID` | number |  |
| `name` | cstring |  |
| `durationSeconds` | number? |  |

### DamageMeterCombatSession (Structure)
| Field | Type | Notes |
|---|---|---|
| `combatSources` | DamageMeterCombatSource[] |  |
| `maxAmount` | number | default 0 |
| `totalAmount` | number | default 0 |
| `durationSeconds` | number? |  |

### DamageMeterCombatSessionSource (Structure)
| Field | Type | Notes |
|---|---|---|
| `combatSpells` | DamageMeterCombatSpell[] |  |
| `maxAmount` | number | default 0 |
| `totalAmount` | number | default 0 |

### DamageMeterCombatSource (Structure)
| Field | Type | Notes |
|---|---|---|
| `sourceGUID` | WOWGUID? |  |
| `sourceCreatureID` | number? |  |
| `name` | cstring |  |
| `classFilename` | cstring |  |
| `specIconID` | fileID |  |
| `totalAmount` | number |  |
| `amountPerSecond` | number |  |
| `isLocalPlayer` | bool |  |
| `deathRecapID` | number |  |
| `deathTimeSeconds` | number |  |
| `classification` | cstring |  |
| `sourceDisplayType` | DamageMeterSourceDisplayType |  |
| `factionGroup` | cstring? |  |

### DamageMeterCombatSpell (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `totalAmount` | number |  |
| `amountPerSecond` | number |  |
| `creatureName` | cstring |  |
| `overkillAmount` | number |  |
| `isAvoidable` | bool |  |
| `isDeadly` | bool |  |
| `combatSpellDetails` | DamageMeterCombatSpellUnitDetails |  |

### DamageMeterCombatSpellUnitDetails (Structure)
| Field | Type | Notes |
|---|---|---|
| `unitName` | cstring |  |
| `unitClassFilename` | cstring |  |
| `classification` | cstring |  |
| `isPet` | bool |  |
| `isMob` | bool |  |
| `amount` | number |  |
| `specIconID` | fileID |  |

