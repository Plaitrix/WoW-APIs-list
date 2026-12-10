# ChatBubbles (`C_ChatBubbles`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ChatBubbles.GetAllChatBubbles(includeForbidden)` | chatBubbles | ✅ | ✅ |  |

### Signatures

#### C_ChatBubbles.GetAllChatBubbles
```lua
C_ChatBubbles.GetAllChatBubbles(includeForbidden: bool) -> chatBubbles: ChatBubbleFrame[]
```
Flags: secret args only when untainted

