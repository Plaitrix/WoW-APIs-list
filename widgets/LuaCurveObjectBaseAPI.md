# LuaCurveObjectBaseAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetType()` | curveType | ✅ | ✅ |  |
| `HasSecretValues()` | hasSecretValues | ✅ | ✅ | never secret |
| `SetType(type)` |  | ✅ | ✅ |  |

### Signatures

#### GetType
> Returns the configured type of the curve.
```lua
GetType() -> curveType: LuaCurveType
```

#### HasSecretValues
> Returns true if the curve has been configured with any secret values. Curves with secret values always produce secret results when evaluated.
```lua
HasSecretValues() -> hasSecretValues: bool
```
Flags: never secret

#### SetType
> Changes the evaluation type of the curve.
```lua
SetType(type: LuaCurveType)
```
Flags: secret args only when untainted

