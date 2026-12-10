# EncounterEvents (`C_EncounterEvents`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_EncounterEvents.GetEventColor(encounterEventID, trigger)` | color |  |
| `C_EncounterEvents.GetEventInfo(encounterEventID)` | encounterEventInfo |  |
| `C_EncounterEvents.GetEventList()` | encounterEventIDs |  |
| `C_EncounterEvents.GetEventSound(encounterEventID, trigger)` | sound |  |
| `C_EncounterEvents.HasEventInfo(encounterEventID)` | exists |  |
| `C_EncounterEvents.PlayEventSound(encounterEventID, trigger)` | handle |  |
| `C_EncounterEvents.SetEventColor(encounterEventID, trigger, [color])` |  | no secret args |
| `C_EncounterEvents.SetEventSound(encounterEventID, trigger, [sound])` |  | no secret args |

### Signatures

#### C_EncounterEvents.GetEventColor
> Returns any custom color override applied for an encounter event.
```lua
C_EncounterEvents.GetEventColor(encounterEventID: number, trigger: EncounterEventColorTrigger) -> color: ColorMixin?
```
Flags: secret args only when untainted

#### C_EncounterEvents.GetEventInfo
> Returns information about an encounter event.
```lua
C_EncounterEvents.GetEventInfo(encounterEventID: number) -> encounterEventInfo: EncounterEventInfo
```
Flags: secret args only when untainted

#### C_EncounterEvents.GetEventList
> Returns a list of all encounter event IDs.
```lua
C_EncounterEvents.GetEventList() -> encounterEventIDs: number[]
```

#### C_EncounterEvents.GetEventSound
> Returns information on a custom sound file to be played when an encounter event trigger occurs.
```lua
C_EncounterEvents.GetEventSound(encounterEventID: number, trigger: EncounterEventSoundTrigger) -> sound: EncounterEventSoundInfo
```
Flags: secret args only when untainted

#### C_EncounterEvents.HasEventInfo
> Returns true if an encounter event record with a specified ID exists.
```lua
C_EncounterEvents.HasEventInfo(encounterEventID: number) -> exists: bool
```
Flags: secret args only when untainted

#### C_EncounterEvents.PlayEventSound
> Plays any registered custom sound file for a given encounter event trigger.
```lua
C_EncounterEvents.PlayEventSound(encounterEventID: number, trigger: EncounterEventSoundTrigger) -> handle: SoundHandle
```
Flags: secret args only when untainted

#### C_EncounterEvents.SetEventColor
> Sets a custom color override for an encounter event. This can be used to colorize text or timer bars individually.
```lua
C_EncounterEvents.SetEventColor(encounterEventID: number, trigger: EncounterEventColorTrigger, color: ColorMixin?)
```
Flags: no secret args

#### C_EncounterEvents.SetEventSound
> Sets a custom sound file to be played when an encounter event trigger occurs.
```lua
C_EncounterEvents.SetEventSound(encounterEventID: number, trigger: EncounterEventSoundTrigger, sound: EncounterEventSoundInfo?)
```
Flags: no secret args

