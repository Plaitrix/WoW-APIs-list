# SettingsUtil (`C_SettingsUtil`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SettingsUtil.NotifySettingsLoaded()` |  | ✅ | ✅ |  |
| `C_SettingsUtil.OpenSettingsPanel([openToCategoryID], [scrollToElementName])` |  | ✅ | ✅ | restricted |

### Signatures

#### C_SettingsUtil.NotifySettingsLoaded
```lua
C_SettingsUtil.NotifySettingsLoaded()
```

#### C_SettingsUtil.OpenSettingsPanel
```lua
C_SettingsUtil.OpenSettingsPanel(openToCategoryID: number?, scrollToElementName: stringView?)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SETTINGS_LOADED` |  | ✅ | ✅ |  |
| `SETTINGS_PANEL_OPEN` | openToCategoryID, scrollToElementName | ✅ | ✅ |  |

