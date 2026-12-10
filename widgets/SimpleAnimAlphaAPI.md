# SimpleAnimAlphaAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetFromAlpha()` | normalizedAlpha | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Alpha |
| `GetToAlpha()` | normalizedAlpha | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Alpha |
| `SetFromAlpha(normalizedAlpha)` |  | ✅ | ✅ |  |
| `SetToAlpha(normalizedAlpha)` |  | ✅ | ✅ |  |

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

