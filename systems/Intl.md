# Intl (`C_Intl`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Intl.CompareStrings(left, right, strength)` | result | ✅ | ✅ |  |
| `C_Intl.CreateLocaleContext(locale)` | context | ✅ | ✅ |  |
| `C_Intl.FindBreaks(text, breakType)` | byteOffsets | ✅ | ✅ |  |
| `C_Intl.FindStringMatches(text, pattern, strength)` | byteOffsets | ✅ | ✅ |  |
| `C_Intl.FoldCase(text)` | result | ✅ | ✅ | secret args ok |
| `C_Intl.FormatCurrency(number, currencyCode)` | result | ✅ | ✅ |  |
| `C_Intl.FormatDate(unixTimeSeconds, style, timeZone)` | result | ✅ | ✅ |  |
| `C_Intl.FormatDateTime(unixTimeSeconds, dateStyle, timeStyle, timeZone)` | result | ✅ | ✅ |  |
| `C_Intl.FormatNumber(number, style)` | result | ✅ | ✅ | secret args ok |
| `C_Intl.FormatTime(unixTimeSeconds, style, timeZone)` | result | ✅ | ✅ |  |
| `C_Intl.GetCharacterProperties(text)` | result | ✅ | ✅ |  |
| `C_Intl.GetCurrencyFractionDigits(currencyCode)` | result | ✅ | ✅ |  |
| `C_Intl.GetCurrencyName(currencyCode, nameStyle)` | result | ✅ | ✅ |  |
| `C_Intl.GetCurrentLocale()` | result | ✅ | ✅ |  |
| `C_Intl.GetDisplayName(displayLocale)` | result | ✅ | ✅ |  |
| `C_Intl.GetSortKey(text, strength)` | sortKey | ✅ | ✅ |  |
| `C_Intl.IsNormalized(text, form)` | isNormalized | ✅ | ✅ |  |
| `C_Intl.Length(text)` | result | ✅ | ✅ |  |
| `C_Intl.Normalize(text, form)` | result | ✅ | ✅ | secret args ok |
| `C_Intl.ParseCurrency(text)` | result | ✅ | ✅ |  |
| `C_Intl.ParseNumber(text, style)` | result | ✅ | ✅ |  |
| `C_Intl.SelectPlural(number, pluralType)` | result | ✅ | ✅ |  |
| `C_Intl.ToLower(text)` | result | ✅ | ✅ | secret args ok |
| `C_Intl.ToTitle(text)` | result | ✅ | ✅ | secret args ok |
| `C_Intl.ToUpper(text)` | result | ✅ | ✅ | secret args ok |
| `C_Intl.TransformLocale(transform)` | result | ✅ | ✅ |  |
| `C_Intl.Transliterate(text, transliteratorID)` | result | ✅ | ✅ | secret args ok |

### Signatures

#### C_Intl.CompareStrings
> Compares two UTF-8 strings using the options specified on a collator.
```lua
C_Intl.CompareStrings(left: cstring, right: cstring, strength: CollationStrength) -> result: number
```
Flags: secret args only when untainted

#### C_Intl.CreateLocaleContext
> Creates a locale context object for locale-scoped internationalization operations.
```lua
C_Intl.CreateLocaleContext(locale: cstring) -> context: LuaLocaleContext
```
Flags: secret args only when untainted

#### C_Intl.FindBreaks
> Opens a break iterator for locating text boundaries in a specified locale.
```lua
C_Intl.FindBreaks(text: cstring, breakType: BreakType) -> byteOffsets: luaIndex[]
```
Flags: secret args only when untainted

#### C_Intl.FindStringMatches
> Creates a string search iterator using a collator and returns every match position.
```lua
C_Intl.FindStringMatches(text: cstring, pattern: cstring, strength: CollationStrength) -> byteOffsets: luaIndex[]
```
Flags: secret args only when untainted

#### C_Intl.FoldCase
> Case-folds the characters in a string; case-folding is locale-independent and not context-sensitive.
```lua
C_Intl.FoldCase(text: cstring) -> result: string
```
Flags: secret args ok

#### C_Intl.FormatCurrency
> Formats a double as a localized currency value using the provided ISO 4217 currency code.
```lua
C_Intl.FormatCurrency(number: number, currencyCode: cstring) -> result: string
```
Flags: secret args only when untainted

#### C_Intl.FormatDate
> Formats Unix time as localized date text using locale date patterns, symbols, style, and optional time zone.
```lua
C_Intl.FormatDate(unixTimeSeconds: number, style: DateTimeStyle, timeZone: cstring) -> result: string
```
Flags: secret args only when untainted

#### C_Intl.FormatDateTime
> Formats Unix time as localized date and time text using locale patterns, symbols, styles, and optional time zone.
```lua
C_Intl.FormatDateTime(unixTimeSeconds: number, dateStyle: DateTimeStyle, timeStyle: DateTimeStyle, timeZone: cstring) -> result: string
```
Flags: secret args only when untainted

#### C_Intl.FormatNumber
> Formats a double with locale number formatting using locale symbols, grouping, and the selected non-currency style.
```lua
C_Intl.FormatNumber(number: number, style: NumberStyle) -> result: string
```
Flags: secret args ok

#### C_Intl.FormatTime
> Formats Unix time as localized time text using locale time patterns, symbols, style, and optional time zone.
```lua
C_Intl.FormatTime(unixTimeSeconds: number, style: DateTimeStyle, timeZone: cstring) -> result: string
```
Flags: secret args only when untainted

#### C_Intl.GetCharacterProperties
> Returns Unicode property values for the first code point in a string.
```lua
C_Intl.GetCharacterProperties(text: cstring) -> result: CharacterProperties
```
Flags: secret args only when untainted

#### C_Intl.GetCurrencyFractionDigits
> Returns the number of fraction digits that should be displayed for the given currency.
```lua
C_Intl.GetCurrencyFractionDigits(currencyCode: cstring) -> result: number
```
Flags: secret args only when untainted

#### C_Intl.GetCurrencyName
> Returns the display name for a currency in the given locale.
```lua
C_Intl.GetCurrencyName(currencyCode: cstring, nameStyle: CurrencyNameStyle) -> result: string
```
Flags: secret args only when untainted

#### C_Intl.GetCurrentLocale
> Gets the current locale used by C_Intl.
```lua
C_Intl.GetCurrentLocale() -> result: cstring
```

#### C_Intl.GetDisplayName
> Gets a display name suitable for the specified locale.
```lua
C_Intl.GetDisplayName(displayLocale: cstring) -> result: string
```
Flags: secret args only when untainted

#### C_Intl.GetSortKey
> Transforms a string into a collation sort key.
```lua
C_Intl.GetSortKey(text: cstring, strength: CollationStrength) -> sortKey: string
```
Flags: secret args only when untainted

#### C_Intl.IsNormalized
> Tests if the string is normalized according to the specified normalization form.
```lua
C_Intl.IsNormalized(text: cstring, form: NormalizationForm) -> isNormalized: bool
```
Flags: secret args only when untainted

#### C_Intl.Length
> Counts character break boundaries in UTF-8 text.
```lua
C_Intl.Length(text: cstring) -> result: number
```
Flags: secret args only when untainted

#### C_Intl.Normalize
> Writes the normalized form of the source string to the destination string.
```lua
C_Intl.Normalize(text: cstring, form: NormalizationForm) -> result: string
```
Flags: secret args ok

#### C_Intl.ParseCurrency
> Parses an entire localized currency string into a double amount and ISO 4217 currency code.
```lua
C_Intl.ParseCurrency(text: cstring) -> result: CurrencyParseResult
```
Flags: secret args only when untainted

#### C_Intl.ParseNumber
> Parses an entire localized number string into a double using the selected non-currency number formatter.
```lua
C_Intl.ParseNumber(text: cstring, style: NumberStyle) -> result: number
```
Flags: secret args only when untainted

#### C_Intl.SelectPlural
> Returns the keyword of the first plural rule that applies to a number.
```lua
C_Intl.SelectPlural(number: number, pluralType: PluralType) -> result: string
```
Flags: secret args only when untainted

#### C_Intl.ToLower
> Lowercases the characters in a string; casing is locale-dependent and context-sensitive.
```lua
C_Intl.ToLower(text: cstring) -> result: string
```
Flags: secret args ok

#### C_Intl.ToTitle
> Titlecases a string using titlecase positions determined by the default Unicode algorithm.
```lua
C_Intl.ToTitle(text: cstring) -> result: string
```
Flags: secret args ok

#### C_Intl.ToUpper
> Uppercases the characters in a string; casing is locale-dependent and context-sensitive.
```lua
C_Intl.ToUpper(text: cstring) -> result: string
```
Flags: secret args ok

#### C_Intl.TransformLocale
> Applies a locale transform to the current locale and returns the transformed locale string.
```lua
C_Intl.TransformLocale(transform: LocaleTransform) -> result: string
```
Flags: secret args only when untainted

#### C_Intl.Transliterate
> Opens a system transliterator by ID and transliterates the text in place.
```lua
C_Intl.Transliterate(text: cstring, transliteratorID: cstring) -> result: string
```
Flags: secret args ok

