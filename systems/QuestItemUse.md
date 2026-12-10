# QuestItemUse (`C_QuestItemUse`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_QuestItemUse.CanUseQuestItemOnObject(item, unit, [checkRange])` | canUse | ✅ | ✅ |  |

### Signatures

#### C_QuestItemUse.CanUseQuestItemOnObject
```lua
C_QuestItemUse.CanUseQuestItemOnObject(item: ItemLocationMixin, unit: UnitToken, checkRange: bool?) -> canUse: bool
```
Flags: secret args only when untainted

