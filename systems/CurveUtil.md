# CurveUtil (`C_CurveUtil`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CurveUtil.CreateColorCurve()` | curve | ✅ | ✅ |  |
| `C_CurveUtil.CreateCurve()` | curve | ✅ | ✅ |  |
| `C_CurveUtil.EvaluateColorFromBoolean(boolean, valueIfTrue, valueIfFalse)` | value | ✅ | ✅ | secret args ok |
| `C_CurveUtil.EvaluateColorValueFromBoolean(boolean, valueIfTrue, valueIfFalse)` | value | ✅ | ✅ | secret args ok |
| `C_CurveUtil.EvaluateGameCurve(curveID, x)` | y | ✅ | ✅ |  |

### Signatures

#### C_CurveUtil.CreateColorCurve
> Returns a new color curve object with no assigned points.
```lua
C_CurveUtil.CreateColorCurve() -> curve: LuaColorCurveObject
```

#### C_CurveUtil.CreateCurve
> Returns a new curve object with no assigned points.
```lua
C_CurveUtil.CreateCurve() -> curve: LuaCurveObject
```

#### C_CurveUtil.EvaluateColorFromBoolean
> Evaluates a potentially-secret boolean value and returns a color.
```lua
C_CurveUtil.EvaluateColorFromBoolean(boolean: bool, valueIfTrue: ColorMixin, valueIfFalse: ColorMixin) -> value: ColorMixin
```
Flags: secret args ok

#### C_CurveUtil.EvaluateColorValueFromBoolean
> Evaluates a potentially-secret boolean value and returns a single color component (eg. alpha).
```lua
C_CurveUtil.EvaluateColorValueFromBoolean(boolean: bool, valueIfTrue: SingleColorValue, valueIfFalse: SingleColorValue) -> value: SingleColorValue
```
Flags: secret args ok

#### C_CurveUtil.EvaluateGameCurve
```lua
C_CurveUtil.EvaluateGameCurve(curveID: number, x: number) -> y: number
```
Flags: secret args only when untainted

