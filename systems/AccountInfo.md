# AccountInfo (`C_AccountInfo`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_AccountInfo.GetIDFromBattleNetAccountGUID(battleNetAccountGUID)` | battleNetAccountID |  |
| `C_AccountInfo.IsGUIDBattleNetAccountType(guid)` | isBNet |  |
| `C_AccountInfo.IsGUIDRelatedToLocalAccount(guid)` | isLocalUser |  |

### Signatures

#### C_AccountInfo.GetIDFromBattleNetAccountGUID
```lua
C_AccountInfo.GetIDFromBattleNetAccountGUID(battleNetAccountGUID: WOWGUID) -> battleNetAccountID: number
```
Flags: secret args only when untainted

#### C_AccountInfo.IsGUIDBattleNetAccountType
```lua
C_AccountInfo.IsGUIDBattleNetAccountType(guid: WOWGUID) -> isBNet: bool
```
Flags: secret args only when untainted

#### C_AccountInfo.IsGUIDRelatedToLocalAccount
```lua
C_AccountInfo.IsGUIDRelatedToLocalAccount(guid: WOWGUID) -> isLocalUser: bool
```
Flags: secret args only when untainted

