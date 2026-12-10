# StringUtil (`C_StringUtil`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_StringUtil.CreateAbbreviatedNumberFormatter()` | formatter | ✅ | ✅ |  |
| `C_StringUtil.CreateNumericRuleFormatter()` | formatter | ✅ | ✅ |  |
| `C_StringUtil.CreateSecondsFormatter()` | formatter | ✅ | ✅ |  |
| `C_StringUtil.EscapeDecimalNonPrintables(text)` | escapedText | ✅ | ✅ | secret args ok |
| `C_StringUtil.EscapeLuaFormatString(text)` | escapedText | ✅ | ✅ | secret args ok |
| `C_StringUtil.EscapeLuaPatterns(text)` | escapedText | ✅ | ✅ | secret args ok |
| `C_StringUtil.EscapeQuotedCodes(text)` | escaped | ✅ | ✅ | secret args ok |
| `C_StringUtil.FloorToNearestString(number)` | text | ✅ | ✅ | secret args ok |
| `C_StringUtil.RemoveContiguousSpaces(text, maxAllowedSpaces)` | trimmedText | ✅ | ✅ | secret args ok |
| `C_StringUtil.RoundToNearestString(number)` | text | ✅ | ✅ | secret args ok |
| `C_StringUtil.StripHyperlinks(text, maintainColor, maintainBrackets, stripNewlines, maintainAtlases, maintainTextures)` | stripped | ✅ | ✅ | secret args ok |
| `C_StringUtil.StripTextureMarkupForLooseFiles(text)` | stripped | ✅ | ✅ | secret args ok |
| `C_StringUtil.TruncateWhenZero(number)` | text | ✅ | ✅ | secret args ok |
| `C_StringUtil.WrapString(infix, [prefix], [suffix])` | text | ✅ | ✅ | secret args ok |

### Signatures

#### C_StringUtil.CreateAbbreviatedNumberFormatter
> Creates a numeric formatter that converts numbers to abbreviated strings, eg. 123456 -> '123k'.
```lua
C_StringUtil.CreateAbbreviatedNumberFormatter() -> formatter: AbbreviatedNumberFormatter
```

#### C_StringUtil.CreateNumericRuleFormatter
> Creates a numeric formatter that converts numbers to strings with flexible rulesets.
```lua
C_StringUtil.CreateNumericRuleFormatter() -> formatter: NumericRuleFormatter
```

#### C_StringUtil.CreateSecondsFormatter
> Creates a numeric formatter that converts numbers measuring durations in seconds to strings, eg. 93 -> '1m 33s'.
```lua
C_StringUtil.CreateSecondsFormatter() -> formatter: SecondsFormatter
```

#### C_StringUtil.EscapeDecimalNonPrintables
> Returns a string with ASCII control characters (except \n, \r, and \t) and invalid UTF-8 bytes replaced by decimal escape sequences (e.g. \127).
```lua
C_StringUtil.EscapeDecimalNonPrintables(text: stringView) -> escapedText: string
```
Flags: secret args ok

#### C_StringUtil.EscapeLuaFormatString
> Returns a string with Lua format string tokens ('%') escaped.
```lua
C_StringUtil.EscapeLuaFormatString(text: string) -> escapedText: stringView
```
Flags: secret args ok

#### C_StringUtil.EscapeLuaPatterns
> Returns a string with all Lua pattern characters escaped.
```lua
C_StringUtil.EscapeLuaPatterns(text: stringView) -> escapedText: string
```
Flags: secret args ok

#### C_StringUtil.EscapeQuotedCodes
> Returns a string with all quoted code sequences ('|' characters) escaped.
```lua
C_StringUtil.EscapeQuotedCodes(text: string) -> escaped: stringView
```
Flags: secret args ok

#### C_StringUtil.FloorToNearestString
```lua
C_StringUtil.FloorToNearestString(number: number) -> text: string
```
Flags: secret args ok

#### C_StringUtil.RemoveContiguousSpaces
> Returns a string with all contiguous occurrences of ASCII space characters truncated.
```lua
C_StringUtil.RemoveContiguousSpaces(text: stringView, maxAllowedSpaces: number) -> trimmedText: string
```
Flags: secret args ok

#### C_StringUtil.RoundToNearestString
```lua
C_StringUtil.RoundToNearestString(number: number) -> text: string
```
Flags: secret args ok

#### C_StringUtil.StripHyperlinks
```lua
C_StringUtil.StripHyperlinks(text: string, maintainColor: bool, maintainBrackets: bool, stripNewlines: bool, maintainAtlases: bool, maintainTextures: bool) -> stripped: stringView
```
Flags: secret args ok

#### C_StringUtil.StripTextureMarkupForLooseFiles
```lua
C_StringUtil.StripTextureMarkupForLooseFiles(text: string) -> stripped: stringView
```
Flags: secret args ok

#### C_StringUtil.TruncateWhenZero
> Formats the given number to a string as an integer (rounding down). If the integer is zero, returns an empty string.
```lua
C_StringUtil.TruncateWhenZero(number: number) -> text: string
```
Flags: secret args ok

#### C_StringUtil.WrapString
> Returns a string with 'prefix' and 'suffix' joined to 'infix' iif 'infix' is not an empty string. Else, an empty string is returned.
```lua
C_StringUtil.WrapString(infix: stringView, prefix: stringView?, suffix: stringView?) -> text: string
```
Flags: secret args ok

## Tables (enums and structures)

### StripHyperlinkOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `maintainColor` | bool | default False; If true, preserve all '\|c' and '\|r' quoted code sequences. |
| `maintainBrackets` | bool | default False; If true, preserve all '[' and ']' characters. |
| `stripNewlines` | bool | default False; If true, remove all '\|n' quoted code sequences. |
| `maintainAtlases` | bool | default False; If true, preserve all balanced '\|A' and '\|a' quoted code sequences. |
| `maintainTextures` | bool | default False; If true, preserve all balanced '\|T' and '\|t' quoted code sequences. |

