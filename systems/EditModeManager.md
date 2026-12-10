# EditModeManager (`C_EditMode`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EditMode.ConvertLayoutInfoToString(layoutInfo)` | layoutInfoAsString | ✅ | ✅ |  |
| `C_EditMode.ConvertStringToLayoutInfo(layoutInfoAsString)` | layoutInfo | ✅ | ✅ |  |
| `C_EditMode.GetAccountSettings()` | accountSettings | ✅ | ✅ |  |
| `C_EditMode.GetEditModeDefaultLayout()` | defaultLayout | ✅ | ✅ |  |
| `C_EditMode.GetLayouts()` | layoutInfo | ✅ | ✅ |  |
| `C_EditMode.IsValidLayoutName(name)` | isApproved | ✅ | ✅ |  |
| `C_EditMode.OnEditModeExit()` |  | ✅ | ✅ |  |
| `C_EditMode.OnLayoutAdded(addedLayoutIndex, activateNewLayout, isLayoutImported)` |  | ✅ | ✅ |  |
| `C_EditMode.OnLayoutDeleted(deletedLayoutIndex)` |  | ✅ | ✅ |  |
| `C_EditMode.SaveLayouts(saveInfo)` |  | ✅ | ✅ |  |
| `C_EditMode.SetAccountSetting(setting, value)` |  | ✅ | ✅ |  |
| `C_EditMode.SetActiveLayout(activeLayout)` |  | ✅ | ✅ |  |

### Signatures

#### C_EditMode.ConvertLayoutInfoToString
```lua
C_EditMode.ConvertLayoutInfoToString(layoutInfo: EditModeLayoutInfo) -> layoutInfoAsString: string
```
Flags: secret args only when untainted

#### C_EditMode.ConvertStringToLayoutInfo
```lua
C_EditMode.ConvertStringToLayoutInfo(layoutInfoAsString: string) -> layoutInfo: EditModeLayoutInfo
```
Flags: secret args only when untainted

#### C_EditMode.GetAccountSettings
```lua
C_EditMode.GetAccountSettings() -> accountSettings: EditModeSettingInfo[]
```

#### C_EditMode.GetEditModeDefaultLayout
```lua
C_EditMode.GetEditModeDefaultLayout() -> defaultLayout: number
```

#### C_EditMode.GetLayouts
```lua
C_EditMode.GetLayouts() -> layoutInfo: EditModeLayouts
```

#### C_EditMode.IsValidLayoutName
```lua
C_EditMode.IsValidLayoutName(name: cstring) -> isApproved: bool
```
Flags: secret args only when untainted

#### C_EditMode.OnEditModeExit
```lua
C_EditMode.OnEditModeExit()
```

#### C_EditMode.OnLayoutAdded
```lua
C_EditMode.OnLayoutAdded(addedLayoutIndex: luaIndex, activateNewLayout: bool, isLayoutImported: bool)
```
Flags: secret args only when untainted

#### C_EditMode.OnLayoutDeleted
```lua
C_EditMode.OnLayoutDeleted(deletedLayoutIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_EditMode.SaveLayouts
```lua
C_EditMode.SaveLayouts(saveInfo: EditModeLayouts)
```
Flags: secret args only when untainted

#### C_EditMode.SetAccountSetting
```lua
C_EditMode.SetAccountSetting(setting: EditModeAccountSetting, value: number)
```
Flags: secret args only when untainted

#### C_EditMode.SetActiveLayout
```lua
C_EditMode.SetActiveLayout(activeLayout: luaIndex)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `EDIT_MODE_LAYOUTS_UPDATED` | layoutInfo, reconcileLayouts | ✅ | ✅ |  |

## Tables (enums and structures)

### EditModeAnchorInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `point` | FramePoint |  |
| `relativeTo` | string |  |
| `relativePoint` | FramePoint |  |
| `offsetX` | number |  |
| `offsetY` | number |  |

### EditModeLayoutInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `layoutName` | string |  |
| `layoutType` | EditModeLayoutType |  |
| `interfaceStyle` | InputDeviceInterfaceType? |  |
| `systems` | EditModeSystemInfo[] |  |

### EditModeLayouts (Structure)
| Field | Type | Notes |
|---|---|---|
| `layouts` | EditModeLayoutInfo[] |  |
| `activeLayout` | luaIndex |  |

### EditModeSettingInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `setting` | number |  |
| `value` | number |  |

### EditModeSystemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `system` | EditModeSystem |  |
| `systemIndex` | luaIndex? |  |
| `anchorInfo` | EditModeAnchorInfo |  |
| `anchorInfo2` | EditModeAnchorInfo? |  |
| `settings` | EditModeSettingInfo[] |  |
| `isInDefaultPosition` | bool |  |

