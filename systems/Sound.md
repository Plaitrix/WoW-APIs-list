# Sound (`C_Sound`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_Sound.GetSoundScaledVolume(soundHandle)` | scaledVolume |  |
| `C_Sound.IsPlaying(soundHandle)` | isPlaying |  |
| `C_Sound.PlayItemSound(soundType, itemLocation)` |  |  |
| `C_Sound.PlaySound(soundKitID, uiSoundSubType, forceNoDuplicates, runFinishCallback, [overridePriority], [volumeOverride])` | success, soundHandle |  |
| `C_Sound.PlaySoundWithOptions(params)` | success, soundHandle |  |
| `C_Sound.PlayVocalErrorSound(vocalErrorSoundID)` |  |  |

### Signatures

#### C_Sound.GetSoundScaledVolume
```lua
C_Sound.GetSoundScaledVolume(soundHandle: number) -> scaledVolume: number
```
Flags: secret args only when untainted

#### C_Sound.IsPlaying
```lua
C_Sound.IsPlaying(soundHandle: number) -> isPlaying: bool
```
Flags: secret args only when untainted

#### C_Sound.PlayItemSound
```lua
C_Sound.PlayItemSound(soundType: ItemSoundType, itemLocation: ItemLocationMixin)
```
Flags: secret args only when untainted

#### C_Sound.PlaySound
```lua
C_Sound.PlaySound(soundKitID: number, uiSoundSubType: UISoundSubType, forceNoDuplicates: bool, runFinishCallback: bool, overridePriority: number?, volumeOverride: number?) -> success: bool, soundHandle: SoundHandle
```
Flags: secret args only when untainted

#### C_Sound.PlaySoundWithOptions
```lua
C_Sound.PlaySoundWithOptions(params: PlaySoundParams) -> success: bool, soundHandle: SoundHandle
```
Flags: secret args only when untainted

#### C_Sound.PlayVocalErrorSound
```lua
C_Sound.PlayVocalErrorSound(vocalErrorSoundID: Vocalerrorsounds)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `SOUNDKIT_FINISHED` | soundHandle |  |
| `SOUND_DEVICE_UPDATE` |  |  |

## Tables (enums and structures)

### PlaySoundParams (Structure)
| Field | Type | Notes |
|---|---|---|
| `soundKitID` | number |  |
| `uiSoundSubType` | UISoundSubType | default g_defaultSI3UISoundSubTypeForLua |
| `forceNoDuplicates` | bool | default False |
| `runFinishCallback` | bool | default False |
| `overridePriority` | number? |  |
| `volumeOverride` | number? |  |

### PlaySoundResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `success` | bool |  |
| `soundHandle` | SoundHandle |  |

