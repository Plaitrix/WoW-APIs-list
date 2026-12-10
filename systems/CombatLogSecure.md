# CombatLogSecure (`C_CombatLogSecure`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified
- **Environment:** SecureOnly

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_CombatLogSecure.AddEventFilter()` |  | restricted |
| `C_CombatLogSecure.ClearEventFilters()` |  | restricted |
| `C_CombatLogSecure.CreateCombatLogMessage(message, colorR, colorG, colorB, order)` |  | restricted |
| `C_CombatLogSecure.GetCurrentEntryInfo()` |  | restricted |
| `C_CombatLogSecure.GetCurrentEventInfo()` |  | restricted |
| `C_CombatLogSecure.GetEntryCount(ignoreFilter)` | count | restricted |
| `C_CombatLogSecure.SeekToNewestEntry(ignoreFilter)` | isValidEntry | restricted |
| `C_CombatLogSecure.SeekToPreviousEntry(ignoreFilter)` | isValidEntry | restricted |
| `C_CombatLogSecure.ShouldShowCurrentEntry()` | shouldShow | restricted |

### Signatures

#### C_CombatLogSecure.AddEventFilter
```lua
C_CombatLogSecure.AddEventFilter()
```
Flags: restricted

#### C_CombatLogSecure.ClearEventFilters
```lua
C_CombatLogSecure.ClearEventFilters()
```
Flags: restricted

#### C_CombatLogSecure.CreateCombatLogMessage
```lua
C_CombatLogSecure.CreateCombatLogMessage(message: string, colorR: number, colorG: number, colorB: number, order: CombatLogMessageOrder)
```
Flags: restricted, secret args only when untainted

#### C_CombatLogSecure.GetCurrentEntryInfo
```lua
C_CombatLogSecure.GetCurrentEntryInfo()
```
Flags: restricted

#### C_CombatLogSecure.GetCurrentEventInfo
```lua
C_CombatLogSecure.GetCurrentEventInfo()
```
Flags: restricted

#### C_CombatLogSecure.GetEntryCount
```lua
C_CombatLogSecure.GetEntryCount(ignoreFilter: bool) -> count: number
```
Flags: restricted, secret args only when untainted

#### C_CombatLogSecure.SeekToNewestEntry
```lua
C_CombatLogSecure.SeekToNewestEntry(ignoreFilter: bool) -> isValidEntry: bool
```
Flags: restricted, secret args only when untainted

#### C_CombatLogSecure.SeekToPreviousEntry
```lua
C_CombatLogSecure.SeekToPreviousEntry(ignoreFilter: bool) -> isValidEntry: bool
```
Flags: restricted, secret args only when untainted

#### C_CombatLogSecure.ShouldShowCurrentEntry
```lua
C_CombatLogSecure.ShouldShowCurrentEntry() -> shouldShow: bool
```
Flags: restricted

## Events

| Event | Payload | Notes |
|---|---|---|
| `COMBAT_LOG_APPLY_FILTER_SETTINGS` | filterSettings | restricted, callback |
| `COMBAT_LOG_MESSAGE` | message, colorR, colorG, colorB, order |  |
| `COMBAT_LOG_REFILTER_ENTRIES` |  | restricted, callback |

