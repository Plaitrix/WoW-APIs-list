# NameUtil (`C_NameUtil`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_NameUtil.ReplaceSurnameSeparatorWithLinkSeparator(fullName)` | result | ✅ | ✅ |  |

### Signatures

#### C_NameUtil.ReplaceSurnameSeparatorWithLinkSeparator
> Replaces the character surname separator with a link separator in a full name string.
```lua
C_NameUtil.ReplaceSurnameSeparatorWithLinkSeparator(fullName: cstring) -> result: string
```
Flags: secret args only when untainted

