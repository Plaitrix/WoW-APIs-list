# NumericRuleFormatterAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `AddBreakpoint(breakpoint)` |  |  |
| `ClearBreakpoints()` |  |  |
| `Copy()` | copy | never secret |
| `GetBreakpoints()` | breakpoints |  |
| `SetBreakpoints(breakpoints)` |  |  |

### Signatures

#### AddBreakpoint
> Adds a new breakpoint to the formatter.
```lua
AddBreakpoint(breakpoint: NumericRuleFormatBreakpoint)
```
Flags: secret args only when untainted

#### ClearBreakpoints
> Removes all configured breakpoints from the formatter.
```lua
ClearBreakpoints()
```

#### Copy
> Returns a new copy of this formatter.
```lua
Copy() -> copy: NumericRuleFormatter
```
Flags: never secret

#### GetBreakpoints
> Returns a list of all configured breakpoints on this formatter.
```lua
GetBreakpoints() -> breakpoints: NumericRuleFormatBreakpoint[]
```

#### SetBreakpoints
> Replaces all breakpoints on the formatter.
```lua
SetBreakpoints(breakpoints: NumericRuleFormatBreakpoint[])
```
Flags: secret args only when untainted

