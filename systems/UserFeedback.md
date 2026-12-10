# UserFeedback (`C_UserFeedback`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_UserFeedback.SubmitBug(bugInfo, suppressNotification)` | success | ✅ | ✅ |  |
| `C_UserFeedback.SubmitSuggestion(suggestion)` | success | ✅ | ✅ |  |

### Signatures

#### C_UserFeedback.SubmitBug
```lua
C_UserFeedback.SubmitBug(bugInfo: cstring, suppressNotification: bool) -> success: bool
```
Flags: secret args only when untainted

#### C_UserFeedback.SubmitSuggestion
```lua
C_UserFeedback.SubmitSuggestion(suggestion: cstring) -> success: bool
```
Flags: secret args only when untainted

