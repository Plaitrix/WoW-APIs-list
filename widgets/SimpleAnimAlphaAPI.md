# SimpleAnimAlphaAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetFromAlpha()` | normalizedAlpha | secret for aspect: Enum.SecretAspect.Alpha |
| `GetToAlpha()` | normalizedAlpha | secret for aspect: Enum.SecretAspect.Alpha |
| `SetFromAlpha(normalizedAlpha)` |  |  |
| `SetToAlpha(normalizedAlpha)` |  |  |

### Signatures

#### GetFromAlpha
```lua
GetFromAlpha() -> normalizedAlpha: number
```
Flags: secret for aspect: Enum.SecretAspect.Alpha

#### GetToAlpha
```lua
GetToAlpha() -> normalizedAlpha: number
```
Flags: secret for aspect: Enum.SecretAspect.Alpha

#### SetFromAlpha
```lua
SetFromAlpha(normalizedAlpha: number)
```
Flags: secret args only when untainted

#### SetToAlpha
```lua
SetToAlpha(normalizedAlpha: number)
```
Flags: secret args only when untainted

