# ConfigurationWarnings (`C_ConfigurationWarnings`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ConfigurationWarnings.GetConfigurationWarningSeen(configurationWarning)` | hasSeenConfigurationWarning | ✅ | ✅ |  |
| `C_ConfigurationWarnings.GetConfigurationWarningString(configurationWarning)` | configurationWarningString | ✅ | ✅ |  |
| `C_ConfigurationWarnings.GetConfigurationWarnings(includeSeenWarnings)` | configurationWarnings | ✅ | ✅ |  |
| `C_ConfigurationWarnings.SetConfigurationWarningSeen(configurationWarning)` |  | ✅ | ✅ |  |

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

