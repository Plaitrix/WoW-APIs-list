# Locale (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetAvailableLocaleInfo(ignoreLocaleRestrictions)` | localeInfos | ✅ | ✅ |  |
| `GetAvailableLocales(ignoreLocaleRestrictions)` | localeName | ✅ | ✅ |  |
| `GetCurrentRegion()` | region | ✅ | ✅ |  |
| `GetLocale()` | localeName | ✅ | ✅ |  |
| `GetOSLocale()` | localeName | ✅ | ✅ |  |

### Signatures

#### GetAvailableLocaleInfo
```lua
GetAvailableLocaleInfo(ignoreLocaleRestrictions: bool) -> localeInfos: LocaleInfo[]
```
Flags: secret args only when untainted

#### GetAvailableLocales
```lua
GetAvailableLocales(ignoreLocaleRestrictions: bool) -> localeName: cstring
```
Flags: secret args only when untainted

#### GetCurrentRegion
```lua
GetCurrentRegion() -> region: number
```

#### GetLocale
```lua
GetLocale() -> localeName: cstring
```

#### GetOSLocale
```lua
GetOSLocale() -> localeName: cstring
```

## Tables (enums and structures)

### LocaleInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `localeId` | number |  |
| `localeName` | cstring |  |

