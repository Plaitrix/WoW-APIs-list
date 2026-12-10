# PlayerLocationInfo (`C_PlayerInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PlayerInfo.GUIDIsPlayer(guid)` | isPlayer | ✅ | ✅ |  |
| `C_PlayerInfo.GetClass(playerLocation)` | className, classFilename, classID | ✅ | ✅ |  |
| `C_PlayerInfo.GetName(playerLocation)` | name | ✅ | ✅ |  |
| `C_PlayerInfo.GetRace(playerLocation)` | raceID | ✅ | ✅ |  |
| `C_PlayerInfo.GetSex(playerLocation)` | sex | ✅ | ✅ |  |
| `C_PlayerInfo.IsConnected([playerLocation])` | isConnected | ✅ | ✅ |  |
| `C_PlayerInfo.UnitIsSameServer(playerLocation)` | unitIsSameServer | ✅ | ✅ |  |

### Signatures

#### C_PlayerInfo.GUIDIsPlayer
```lua
C_PlayerInfo.GUIDIsPlayer(guid: WOWGUID) -> isPlayer: bool
```
Flags: secret args only when untainted

#### C_PlayerInfo.GetClass
```lua
C_PlayerInfo.GetClass(playerLocation: PlayerLocationMixin) -> className: cstring?, classFilename: cstring?, classID: number?
```
Flags: secret args only when untainted

#### C_PlayerInfo.GetName
```lua
C_PlayerInfo.GetName(playerLocation: PlayerLocationMixin) -> name: string
```
Flags: secret args only when untainted

#### C_PlayerInfo.GetRace
```lua
C_PlayerInfo.GetRace(playerLocation: PlayerLocationMixin) -> raceID: number?
```
Flags: secret args only when untainted

#### C_PlayerInfo.GetSex
```lua
C_PlayerInfo.GetSex(playerLocation: PlayerLocationMixin) -> sex: UnitSex?
```
Flags: secret args only when untainted

#### C_PlayerInfo.IsConnected
```lua
C_PlayerInfo.IsConnected(playerLocation: PlayerLocationMixin?) -> isConnected: bool?
```
Flags: secret args only when untainted

#### C_PlayerInfo.UnitIsSameServer
```lua
C_PlayerInfo.UnitIsSameServer(playerLocation: PlayerLocationMixin) -> unitIsSameServer: bool
```
Flags: secret args only when untainted

