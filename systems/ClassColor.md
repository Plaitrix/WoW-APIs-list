# ClassColor (`C_ClassColor`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ClassColor.GetClassColor(className, [tintColor])` | classColor | ✅ | ✅ | secret args ok |

### Signatures

#### C_ClassColor.GetClassColor
```lua
C_ClassColor.GetClassColor(className: string, tintColor: ColorMixin?) -> classColor: ColorMixin
```
Flags: secret args ok

