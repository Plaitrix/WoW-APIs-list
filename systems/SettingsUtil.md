# SettingsUtil (`C_SettingsUtil`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_SettingsUtil.NotifySettingsLoaded()` |  |  |
| `C_SettingsUtil.OpenSettingsPanel([openToCategoryID], [scrollToElementName])` |  | restricted |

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

| Event | Payload | Notes |
|---|---|---|
| `SETTINGS_LOADED` |  |  |
| `SETTINGS_PANEL_OPEN` | openToCategoryID, scrollToElementName |  |

