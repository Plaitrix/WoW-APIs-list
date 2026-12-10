# DeathRecap (`C_DeathRecap`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_DeathRecap.GetRecapEvents([recapID])` | events | ✅ | ✅ |  |
| `C_DeathRecap.GetRecapLink([recapID])` | link | ✅ | ✅ |  |
| `C_DeathRecap.GetRecapMaxHealth([recapID])` | maxHealth | ✅ | ✅ |  |
| `C_DeathRecap.HasRecapEvents([recapID])` | hasEvents | ✅ | ✅ |  |

### Signatures

#### C_DeathRecap.GetRecapEvents
```lua
C_DeathRecap.GetRecapEvents(recapID: number?) -> events: DeathRecapEventInfo[]
```
Flags: secret args only when untainted

#### C_DeathRecap.GetRecapLink
```lua
C_DeathRecap.GetRecapLink(recapID: number?) -> link: string
```
Flags: secret args only when untainted

#### C_DeathRecap.GetRecapMaxHealth
> Returns the max health for the unit that died in the provided death recap.
```lua
C_DeathRecap.GetRecapMaxHealth(recapID: number?) -> maxHealth: number
```
Flags: secret args only when untainted

#### C_DeathRecap.HasRecapEvents
```lua
C_DeathRecap.HasRecapEvents(recapID: number?) -> hasEvents: bool
```
Flags: secret args only when untainted

## Tables (enums and structures)

### DeathRecapEventInfo (Structure)

