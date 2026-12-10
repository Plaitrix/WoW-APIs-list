# LuaStringExtensions (`string`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `string.contains(str, substring)` | contains |  |
| `string.endswith(str, suffix)` | endsWith |  |
| `string.ltrim(str, characters)` | trimmed |  |
| `string.rtrim(str, characters)` | trimmed |  |
| `string.startswith(str, prefix)` | startsWith |  |
| `string.trim(str, characters)` | trimmed |  |

### Signatures

#### string.contains
> Returns true if a string contains the specified literal substring.
```lua
string.contains(str: stringView, substring: stringView) -> contains: bool
```
Flags: secret args only when untainted

#### string.endswith
> Returns true if a string ends with the specified suffix.
```lua
string.endswith(str: stringView, suffix: stringView) -> endsWith: bool
```
Flags: secret args only when untainted

#### string.ltrim
> Returns a string with all bytes in the specified character set removed from the start.
```lua
string.ltrim(str: stringView, characters: stringView) -> trimmed: stringView
```
Flags: secret args only when untainted

#### string.rtrim
> Returns a string with all bytes in the specified character set removed from the end.
```lua
string.rtrim(str: stringView, characters: stringView) -> trimmed: stringView
```
Flags: secret args only when untainted

#### string.startswith
> Returns true if a string starts with the specified prefix.
```lua
string.startswith(str: stringView, prefix: stringView) -> startsWith: bool
```
Flags: secret args only when untainted

#### string.trim
> Returns a string with all bytes in the specified character set removed from both ends.
```lua
string.trim(str: stringView, characters: stringView) -> trimmed: stringView
```
Flags: secret args only when untainted

