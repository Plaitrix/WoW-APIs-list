# ConfigurationWarnings (`C_ConfigurationWarnings`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_ConfigurationWarnings.GetConfigurationWarningSeen(configurationWarning)` | hasSeenConfigurationWarning |  |
| `C_ConfigurationWarnings.GetConfigurationWarningString(configurationWarning)` | configurationWarningString |  |
| `C_ConfigurationWarnings.GetConfigurationWarnings(includeSeenWarnings)` | configurationWarnings |  |
| `C_ConfigurationWarnings.SetConfigurationWarningSeen(configurationWarning)` |  |  |

### Signatures

#### C_ConfigurationWarnings.GetConfigurationWarningSeen
```lua
C_ConfigurationWarnings.GetConfigurationWarningSeen(configurationWarning: ConfigurationWarning) -> hasSeenConfigurationWarning: bool
```
Flags: secret args only when untainted

#### C_ConfigurationWarnings.GetConfigurationWarningString
```lua
C_ConfigurationWarnings.GetConfigurationWarningString(configurationWarning: ConfigurationWarning) -> configurationWarningString: string
```
Flags: secret args only when untainted

#### C_ConfigurationWarnings.GetConfigurationWarnings
```lua
C_ConfigurationWarnings.GetConfigurationWarnings(includeSeenWarnings: bool) -> configurationWarnings: ConfigurationWarning[]
```
Flags: secret args only when untainted

#### C_ConfigurationWarnings.SetConfigurationWarningSeen
```lua
C_ConfigurationWarnings.SetConfigurationWarningSeen(configurationWarning: ConfigurationWarning)
```
Flags: secret args only when untainted

