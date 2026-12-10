# ConnectionScript (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `CancelLogout()` |  |  |
| `ForceLogout()` |  |  |
| `ForceQuit()` |  |  |
| `GetNativeRealmID()` | nativeRealmID |  |
| `GetNetIpTypes()` | ipTypes |  |
| `GetNetStats()` | in, out, latencyList |  |
| `GetProtocolTypes()` | protocolTypes |  |
| `GetRealmID()` | realmID |  |
| `GetRealmName()` | realmName |  |
| `IsOnTournamentRealm()` | result |  |
| `Logout()` |  |  |
| `Quit()` |  |  |
| `SelectedRealmName()` | selectedRealmName |  |

### Signatures

#### CancelLogout
```lua
CancelLogout()
```

#### ForceLogout
```lua
ForceLogout()
```

#### ForceQuit
```lua
ForceQuit()
```

#### GetNativeRealmID
```lua
GetNativeRealmID() -> nativeRealmID: number
```

#### GetNetIpTypes
```lua
GetNetIpTypes() -> ipTypes: ConnectionIptype
```

#### GetNetStats
```lua
GetNetStats() -> in: number, out: number, latencyList: number
```

#### GetProtocolTypes
```lua
GetProtocolTypes() -> protocolTypes: ConnectionProtocol
```

#### GetRealmID
```lua
GetRealmID() -> realmID: number
```

#### GetRealmName
```lua
GetRealmName() -> realmName: cstring
```

#### IsOnTournamentRealm
```lua
IsOnTournamentRealm() -> result: bool
```

#### Logout
```lua
Logout()
```

#### Quit
```lua
Quit()
```

#### SelectedRealmName
```lua
SelectedRealmName() -> selectedRealmName: cstring
```

