# LuaMathExtensions (`math`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `math.clamp(value, minimum, maximum)` | clampedValue | ✅ | ✅ |  |
| `math.isfinite(value)` | finite | ✅ | ✅ |  |
| `math.isinf(value)` | infinite | ✅ | ✅ |  |
| `math.isnan(value)` | nan | ✅ | ✅ |  |
| `math.lerp(startValue, endValue, amount)` | interpolatedValue | ✅ | ✅ |  |
| `math.normalize(value, minimum, maximum)` | normalizedValue | ✅ | ✅ |  |
| `math.remap(value, sourceMinimum, sourceMaximum, destinationMinimum, destinationMaximum)` | remappedValue | ✅ | ✅ |  |
| `math.round(value, decimalPlaces)` | roundedValue | ✅ | ✅ |  |
| `math.saturate(value)` | saturatedValue | ✅ | ✅ |  |
| `math.sign(value)` | sign | ✅ | ✅ |  |
| `math.wrap(value, minimum, maximum)` | wrapped | ✅ | ✅ |  |

### Signatures

#### math.clamp
> Clamps a value to the inclusive range defined by the minimum and maximum values.
```lua
math.clamp(value: number, minimum: number, maximum: number) -> clampedValue: number
```
Flags: secret args only when untainted

#### math.isfinite
> Returns whether a value is finite.
```lua
math.isfinite(value: number) -> finite: bool
```
Flags: secret args only when untainted

#### math.isinf
> Returns whether a value is positive or negative infinity.
```lua
math.isinf(value: number) -> infinite: bool
```
Flags: secret args only when untainted

#### math.isnan
> Returns whether a value is NaN.
```lua
math.isnan(value: number) -> nan: bool
```
Flags: secret args only when untainted

#### math.lerp
> Linearly interpolates between two values.
```lua
math.lerp(startValue: number, endValue: number, amount: number) -> interpolatedValue: number
```
Flags: secret args only when untainted

#### math.normalize
> Returns the relative position of a value within a range, where the minimum maps to 0 and the maximum maps to 1.
```lua
math.normalize(value: number, minimum: number, maximum: number) -> normalizedValue: number
```
Flags: secret args only when untainted

#### math.remap
> Maps a value from one range to the corresponding position in another range.
```lua
math.remap(value: number, sourceMinimum: number, sourceMaximum: number, destinationMinimum: number, destinationMaximum: number) -> remappedValue: number
```
Flags: secret args only when untainted

#### math.round
> Rounds a value to the specified number of decimal places, with halfway values rounded away from zero.
```lua
math.round(value: number, decimalPlaces: number) -> roundedValue: number
```
Flags: secret args only when untainted

#### math.saturate
> Clamps a value to the inclusive range [0, 1].
```lua
math.saturate(value: number) -> saturatedValue: number
```
Flags: secret args only when untainted

#### math.sign
> Returns -1 for negative values, 0 for zero, and 1 for positive values.
```lua
math.sign(value: number) -> sign: number
```
Flags: secret args only when untainted

#### math.wrap
> Wraps a value into the half-open range [minimum, maximum).
```lua
math.wrap(value: number, minimum: number, maximum: number) -> wrapped: number
```
Flags: secret args only when untainted

