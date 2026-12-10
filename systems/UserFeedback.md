# UserFeedback (`C_UserFeedback`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_UserFeedback.SubmitBug(bugInfo, suppressNotification)` | success |  |
| `C_UserFeedback.SubmitSuggestion(suggestion)` | success |  |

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

