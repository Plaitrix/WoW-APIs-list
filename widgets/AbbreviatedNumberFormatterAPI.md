# AbbreviatedNumberFormatterAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `AddBreakpoint(breakpoint)` |  |  |
| `ClearBreakpoints()` |  |  |
| `Copy()` | copy | never secret |
| `GetBreakpoints()` | breakpoints |  |
| `ResetBreakpoints()` |  |  |
| `SetBreakpoints(breakpoints)` |  |  |

### Signatures

#### AddBreakpoint
> Adds a new breakpoint to the formatter.
```lua
AddBreakpoint(breakpoint: NumberAbbreviationBreakpoint)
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
Copy() -> copy: AbbreviatedNumberFormatter
```
Flags: never secret

#### GetBreakpoints
> Returns a list of all configured breakpoints on this formatter.
```lua
GetBreakpoints() -> breakpoints: NumberAbbreviationBreakpoint[]
```

#### ResetBreakpoints
> Removes all configured breakpoints from the formatter and replaces them with appropriate defaults for the client locale.
```lua
ResetBreakpoints()
```

#### SetBreakpoints
> Replaces all breakpoints on the formatter.
```lua
SetBreakpoints(breakpoints: NumberAbbreviationBreakpoint[])
```
Flags: secret args only when untainted

