# LuaLocaleContextAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CompareStrings(left, right, strength)` | result | ✅ | ✅ |  |
| `FindBreaks(text, breakType)` | byteOffsets | ✅ | ✅ |  |
| `FindStringMatches(text, pattern, strength)` | byteOffsets | ✅ | ✅ |  |
| `FoldCase(text)` | result | ✅ | ✅ | secret args ok |
| `FormatCurrency(number, currencyCode)` | result | ✅ | ✅ |  |
| `FormatDate(unixTimeSeconds, style, timeZone)` | result | ✅ | ✅ |  |
| `FormatDateTime(unixTimeSeconds, dateStyle, timeStyle, timeZone)` | result | ✅ | ✅ |  |
| `FormatNumber(number, style)` | result | ✅ | ✅ | secret args ok |
| `FormatTime(unixTimeSeconds, style, timeZone)` | result | ✅ | ✅ |  |
| `GetCurrencyName(currencyCode, style)` | result | ✅ | ✅ |  |
| `GetDisplayName(displayLocale)` | result | ✅ | ✅ |  |
| `GetLocale()` | result | ✅ | ✅ |  |
| `GetSortKey(text, strength)` | result | ✅ | ✅ |  |
| `Length(text)` | result | ✅ | ✅ |  |
| `ParseCurrency(text)` | result | ✅ | ✅ |  |
| `ParseNumber(text, style)` | result | ✅ | ✅ |  |
| `SelectPlural(number, pluralType)` | result | ✅ | ✅ |  |
| `SetLocale(locale)` | success | ✅ | ✅ |  |
| `ToLower(text)` | result | ✅ | ✅ | secret args ok |
| `ToTitle(text)` | result | ✅ | ✅ | secret args ok |
| `ToUpper(text)` | result | ✅ | ✅ | secret args ok |
| `TransformLocale(transform)` | result | ✅ | ✅ |  |

### Signatures

#### CompareStrings
> Compares two UTF-8 strings using the options specified on a collator.
```lua
CompareStrings(left: cstring, right: cstring, strength: CollationStrength) -> result: number
```
Flags: secret args only when untainted

#### FindBreaks
> Opens a break iterator for locating text boundaries in the context locale.
```lua
FindBreaks(text: cstring, breakType: BreakType) -> byteOffsets: luaIndex[]
```
Flags: secret args only when untainted

#### FindStringMatches
> Creates a string search iterator using a collator and returns every match position.
```lua
FindStringMatches(text: cstring, pattern: cstring, strength: CollationStrength) -> byteOffsets: luaIndex[]
```
Flags: secret args only when untainted

#### FoldCase
> Case-folds the characters in a string; case-folding is locale-independent and not context-sensitive.
```lua
FoldCase(text: cstring) -> result: string
```
Flags: secret args ok

#### FormatCurrency
> Formats a double as a localized currency value using the provided ISO 4217 currency code.
```lua
FormatCurrency(number: number, currencyCode: cstring) -> result: string
```
Flags: secret args only when untainted

#### FormatDate
> Formats Unix time as localized date text using locale date patterns, symbols, style, and optional time zone.
```lua
FormatDate(unixTimeSeconds: number, style: DateTimeStyle, timeZone: cstring) -> result: string
```
Flags: secret args only when untainted

#### FormatDateTime
> Formats Unix time as localized date and time text using locale patterns, symbols, styles, and optional time zone.
```lua
FormatDateTime(unixTimeSeconds: number, dateStyle: DateTimeStyle, timeStyle: DateTimeStyle, timeZone: cstring) -> result: string
```
Flags: secret args only when untainted

#### FormatNumber
> Formats a double with locale number formatting using locale symbols, grouping, and the selected non-currency style.
```lua
FormatNumber(number: number, style: NumberStyle) -> result: string
```
Flags: secret args ok

#### FormatTime
> Formats Unix time as localized time text using locale time patterns, symbols, style, and optional time zone.
```lua
FormatTime(unixTimeSeconds: number, style: DateTimeStyle, timeZone: cstring) -> result: string
```
Flags: secret args only when untainted

#### GetCurrencyName
> Returns the display name for a currency in the context locale.
```lua
GetCurrencyName(currencyCode: cstring, style: CurrencyNameStyle) -> result: string
```
Flags: secret args only when untainted

#### GetDisplayName
> Gets a display name suitable for the specified locale.
```lua
GetDisplayName(displayLocale: cstring) -> result: string
```
Flags: secret args only when untainted

#### GetLocale
> Gets the locale used by this locale context.
```lua
GetLocale() -> result: string
```

#### GetSortKey
> Transforms a string into a collation sort key.
```lua
GetSortKey(text: cstring, strength: CollationStrength) -> result: string
```
Flags: secret args only when untainted

#### Length
> Counts character break boundaries in UTF-8 text.
```lua
Length(text: cstring) -> result: number
```
Flags: secret args only when untainted

#### ParseCurrency
> Parses an entire localized currency string into a double amount and ISO 4217 currency code.
```lua
ParseCurrency(text: cstring) -> result: CurrencyParseResult
```
Flags: secret args only when untainted

#### ParseNumber
> Parses an entire localized number string into a double using the selected non-currency number formatter.
```lua
ParseNumber(text: cstring, style: NumberStyle) -> result: number
```
Flags: secret args only when untainted

#### SelectPlural
> Returns the keyword of the first plural rule that applies to a number.
```lua
SelectPlural(number: number, pluralType: PluralType) -> result: string
```
Flags: secret args only when untainted

#### SetLocale
> Sets the locale used by this locale context.
```lua
SetLocale(locale: cstring) -> success: bool
```
Flags: secret args only when untainted

#### ToLower
> Lowercases the characters in a string; casing is locale-dependent and context-sensitive.
```lua
ToLower(text: cstring) -> result: string
```
Flags: secret args ok

#### ToTitle
> Titlecases a string using titlecase positions determined by the default Unicode algorithm.
```lua
ToTitle(text: cstring) -> result: string
```
Flags: secret args ok

#### ToUpper
> Uppercases the characters in a string; casing is locale-dependent and context-sensitive.
```lua
ToUpper(text: cstring) -> result: string
```
Flags: secret args ok

#### TransformLocale
> Applies a locale transform to the context locale and returns the transformed locale string.
```lua
TransformLocale(transform: LocaleTransform) -> result: string
```
Flags: secret args only when untainted

