# Localization (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AbbreviateLargeNumbers(number, [options])` | result | ✅ | ✅ | secret args ok |
| `AbbreviateNumbers(number, [options])` | result | ✅ | ✅ | secret args ok |
| `BreakUpLargeNumbers(largeNumber, natural)` | result | ✅ | ✅ | secret args ok |
| `CaseAccentInsensitiveParse(name)` | result | ✅ | ✅ |  |
| `CreateAbbreviateConfig(data)` | config | ✅ | ✅ | no secret args |
| `DeclineName(name, [gender], declensionSet, [namePartType])` | declinedNames | ✅ | ✅ |  |
| `GetDefaultAbbreviationBreakpoints([locale])` | breakpoints | ✅ | ✅ |  |
| `GetNumDeclensionSets(name, [gender], [namePartType])` | numDeclensionSets | ✅ | ✅ |  |
| `IsEuropeanNumbers()` | enabled | ✅ | ✅ |  |
| `LocalizedClassList(isFemale)` | result | ✅ | ✅ |  |
| `SetEuropeanNumbers(enabled)` |  | ✅ | ✅ |  |

### Signatures

#### AbbreviateLargeNumbers
```lua
AbbreviateLargeNumbers(number: number, options: NumberAbbrevOptions?) -> result: string
```
Flags: secret args ok

#### AbbreviateNumbers
```lua
AbbreviateNumbers(number: number, options: NumberAbbrevOptions?) -> result: string
```
Flags: secret args ok

#### BreakUpLargeNumbers
```lua
BreakUpLargeNumbers(largeNumber: number, natural: bool) -> result: string
```
Flags: secret args ok

#### CaseAccentInsensitiveParse
```lua
CaseAccentInsensitiveParse(name: cstring) -> result: string
```
Flags: secret args only when untainted

#### CreateAbbreviateConfig
```lua
CreateAbbreviateConfig(data: NumberAbbreviationBreakpoint[]) -> config: AbbreviateConfig
```
Flags: no secret args

#### DeclineName
```lua
DeclineName(name: cstring, gender: UnitSex?, declensionSet: luaIndex, namePartType: NamePartType?) -> declinedNames: string
```
Flags: secret args only when untainted

#### GetDefaultAbbreviationBreakpoints
```lua
GetDefaultAbbreviationBreakpoints(locale: WowLocale?) -> breakpoints: NumberAbbreviationBreakpoint[]
```
Flags: secret args only when untainted

#### GetNumDeclensionSets
```lua
GetNumDeclensionSets(name: cstring, gender: UnitSex?, namePartType: NamePartType?) -> numDeclensionSets: number
```
Flags: secret args only when untainted

#### IsEuropeanNumbers
```lua
IsEuropeanNumbers() -> enabled: bool
```

#### LocalizedClassList
```lua
LocalizedClassList(isFemale: bool) -> result: LuaValueVariant
```
Flags: secret args only when untainted

#### SetEuropeanNumbers
```lua
SetEuropeanNumbers(enabled: bool)
```
Flags: secret args only when untainted

## Tables (enums and structures)

### NumberAbbrevOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `breakpointData` | NumberAbbreviationBreakpoint[]? | Order these from largest to smallest. |
| `locale` | cstring? | Locale controls whether standard asian abbreviation data will be used along with a small change in behavior for large number abbreviation when fractionDivisor is greater than zero. |
| `config` | AbbreviateConfig? | Provides a cached config object for optimal performance when calling abbreviation functions multiple times with the same options. |

