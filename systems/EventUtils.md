# EventUtils (`C_EventUtils`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EventUtils.IsCallbackEvent(eventName)` | isCallbackEvent | ✅ | ✅ |  |
| `C_EventUtils.IsEventValid(eventName)` | valid | ✅ | ✅ |  |

### Signatures

#### C_EventUtils.IsCallbackEvent
```lua
C_EventUtils.IsCallbackEvent(eventName: stringView) -> isCallbackEvent: bool
```
Flags: secret args only when untainted

#### C_EventUtils.IsEventValid
```lua
C_EventUtils.IsEventValid(eventName: stringView) -> valid: bool
```
Flags: secret args only when untainted

