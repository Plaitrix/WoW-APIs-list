# AddOns (`C_AddOns`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AddOns.DisableAddOn(name, character)` |  | ✅ | ✅ |  |
| `C_AddOns.DisableAllAddOns([character])` |  | ✅ | ✅ |  |
| `C_AddOns.DoesAddOnExist(name)` | exists | ✅ | ✅ |  |
| `C_AddOns.DoesAddOnHaveLoadError(name)` | hadError | ✅ | ✅ |  |
| `C_AddOns.EnableAddOn(name, character)` |  | ✅ | ✅ |  |
| `C_AddOns.EnableAllAddOns([character])` |  | ✅ | ✅ |  |
| `C_AddOns.GetAddOnDependencies(name)` | deps | ✅ | ✅ |  |
| `C_AddOns.GetAddOnEnableState(name, character)` | state | ✅ | ✅ |  |
| `C_AddOns.GetAddOnInfo(name)` | name, title, notes, loadable, reason, security | ✅ | ✅ |  |
| `C_AddOns.GetAddOnInterfaceVersion(name)` | interfaceVersion | ✅ | ✅ |  |
| `C_AddOns.GetAddOnLocalTable(name)` | table | ✅ | ✅ |  |
| `C_AddOns.GetAddOnMetadata(name, variable)` | value | ✅ | ✅ |  |
| `C_AddOns.GetAddOnName(index)` | name | ✅ | ✅ |  |
| `C_AddOns.GetAddOnNotes(name)` | notes | ✅ | ✅ |  |
| `C_AddOns.GetAddOnOptionalDependencies(name)` | deps | ✅ | ✅ |  |
| `C_AddOns.GetAddOnSecurity(name)` | security | ✅ | ✅ |  |
| `C_AddOns.GetAddOnTitle(name)` | title | ✅ | ✅ |  |
| `C_AddOns.GetNumAddOns()` | numAddOns | ✅ | ✅ |  |
| `C_AddOns.GetScriptsDisallowedForBeta()` | disallowed | ✅ | ✅ |  |
| `C_AddOns.IsAddOnDefaultEnabled(name)` | defaultEnabled | ✅ | ✅ |  |
| `C_AddOns.IsAddOnLoadOnDemand(name)` | loadOnDemand | ✅ | ✅ |  |
| `C_AddOns.IsAddOnLoadable(name, character, demandLoaded)` | loadable, reason | ✅ | ✅ |  |
| `C_AddOns.IsAddOnLoaded(name)` | loadedOrLoading, loaded | ✅ | ✅ |  |
| `C_AddOns.IsAddonVersionCheckEnabled()` | isEnabled | ✅ | ✅ |  |
| `C_AddOns.LoadAddOn(name)` | loaded, value | ✅ | ✅ |  |
| `C_AddOns.ResetAddOns()` |  | ✅ | ✅ |  |
| `C_AddOns.ResetDisabledAddOns()` |  | ✅ | ✅ |  |
| `C_AddOns.SaveAddOns()` |  | ✅ | ✅ |  |
| `C_AddOns.SetAddonVersionCheck(enabled)` |  | ✅ | ✅ |  |

### Signatures

#### C_AddOns.DisableAddOn
```lua
C_AddOns.DisableAddOn(name: uiAddon, character: cstring)
```
Flags: secret args only when untainted

#### C_AddOns.DisableAllAddOns
```lua
C_AddOns.DisableAllAddOns(character: cstring?)
```
Flags: secret args only when untainted

#### C_AddOns.DoesAddOnExist
```lua
C_AddOns.DoesAddOnExist(name: uiAddon) -> exists: bool
```
Flags: secret args only when untainted

#### C_AddOns.DoesAddOnHaveLoadError
```lua
C_AddOns.DoesAddOnHaveLoadError(name: uiAddon) -> hadError: bool
```
Flags: secret args only when untainted

#### C_AddOns.EnableAddOn
```lua
C_AddOns.EnableAddOn(name: uiAddon, character: cstring)
```
Flags: secret args only when untainted

#### C_AddOns.EnableAllAddOns
```lua
C_AddOns.EnableAllAddOns(character: cstring?)
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnDependencies
```lua
C_AddOns.GetAddOnDependencies(name: uiAddon) -> deps: cstring
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnEnableState
```lua
C_AddOns.GetAddOnEnableState(name: uiAddon, character: cstring) -> state: AddOnEnableState
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnInfo
```lua
C_AddOns.GetAddOnInfo(name: uiAddon) -> name: cstring, title: cstring, notes: cstring, loadable: bool, reason: cstring, security: cstring
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnInterfaceVersion
```lua
C_AddOns.GetAddOnInterfaceVersion(name: uiAddon) -> interfaceVersion: number
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnLocalTable
> Returns the addon table (passed as the second argument of ... to files) for any addon that opts in through setting AllowAddOnTableAccess: 1 in the toc file. Insecure code cannot query addon tables from Blizzard addons.
```lua
C_AddOns.GetAddOnLocalTable(name: uiAddon) -> table: LuaValueVariant
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnMetadata
```lua
C_AddOns.GetAddOnMetadata(name: uiAddon, variable: cstring) -> value: cstring
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnName
```lua
C_AddOns.GetAddOnName(index: uiAddon) -> name: cstring
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnNotes
```lua
C_AddOns.GetAddOnNotes(name: uiAddon) -> notes: cstring
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnOptionalDependencies
```lua
C_AddOns.GetAddOnOptionalDependencies(name: uiAddon) -> deps: cstring
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnSecurity
```lua
C_AddOns.GetAddOnSecurity(name: uiAddon) -> security: AddOnSecurityStatus
```
Flags: secret args only when untainted

#### C_AddOns.GetAddOnTitle
```lua
C_AddOns.GetAddOnTitle(name: uiAddon) -> title: cstring
```
Flags: secret args only when untainted

#### C_AddOns.GetNumAddOns
```lua
C_AddOns.GetNumAddOns() -> numAddOns: number
```

#### C_AddOns.GetScriptsDisallowedForBeta
```lua
C_AddOns.GetScriptsDisallowedForBeta() -> disallowed: bool
```

#### C_AddOns.IsAddOnDefaultEnabled
```lua
C_AddOns.IsAddOnDefaultEnabled(name: uiAddon) -> defaultEnabled: bool
```
Flags: secret args only when untainted

#### C_AddOns.IsAddOnLoadOnDemand
```lua
C_AddOns.IsAddOnLoadOnDemand(name: uiAddon) -> loadOnDemand: bool
```
Flags: secret args only when untainted

#### C_AddOns.IsAddOnLoadable
```lua
C_AddOns.IsAddOnLoadable(name: uiAddon, character: cstring, demandLoaded: bool) -> loadable: bool, reason: cstring
```
Flags: secret args only when untainted

#### C_AddOns.IsAddOnLoaded
```lua
C_AddOns.IsAddOnLoaded(name: uiAddon) -> loadedOrLoading: bool, loaded: bool
```
Flags: secret args only when untainted

#### C_AddOns.IsAddonVersionCheckEnabled
```lua
C_AddOns.IsAddonVersionCheckEnabled() -> isEnabled: bool
```

#### C_AddOns.LoadAddOn
```lua
C_AddOns.LoadAddOn(name: uiAddon) -> loaded: bool?, value: string?
```
Flags: secret args only when untainted

#### C_AddOns.ResetAddOns
```lua
C_AddOns.ResetAddOns()
```

#### C_AddOns.ResetDisabledAddOns
```lua
C_AddOns.ResetDisabledAddOns()
```

#### C_AddOns.SaveAddOns
```lua
C_AddOns.SaveAddOns()
```

#### C_AddOns.SetAddonVersionCheck
```lua
C_AddOns.SetAddonVersionCheck(enabled: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ADDONS_UNLOADING` | closingClient | ✅ | ✅ |  |
| `ADDON_LOADED` | addOnName, containsBindings | ✅ | ✅ |  |
| `SAVED_VARIABLES_TOO_LARGE` | addOnName | ✅ | ✅ |  |

## Tables (enums and structures)

### AddOnInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `title` | cstring |  |
| `notes` | cstring |  |
| `loadable` | bool |  |
| `reason` | cstring |  |
| `security` | cstring |  |

### AddOnLoadableInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `loadable` | bool |  |
| `reason` | cstring |  |

