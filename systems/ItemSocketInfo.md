# ItemSocketInfo (`C_ItemSocketInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ItemSocketInfo.AcceptSockets()` |  | ✅ | ✅ |  |
| `C_ItemSocketInfo.ClickSocketButton(index)` |  | ✅ | ✅ |  |
| `C_ItemSocketInfo.CloseSocketInfo()` |  | ✅ | ✅ |  |
| `C_ItemSocketInfo.CompleteSocketing()` |  | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetCurrUIType()` | uiType | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetExistingSocketInfo(index)` | name, icon, gemMatchesSocket | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetExistingSocketLink(index)` | existingSocketLink | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetNewSocketInfo(index)` | name, icon, gemMatchesSocket | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetNewSocketLink(index)` | newSocketLink | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetNumSockets()` | numSockets | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetSocketItemBoundTradeable()` | socketItemTradeable | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetSocketItemInfo()` | name, icon, quality | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetSocketItemRefundable()` | socketItemRefundable | ✅ | ✅ |  |
| `C_ItemSocketInfo.GetSocketTypes(index)` | socketType | ✅ | ✅ |  |
| `C_ItemSocketInfo.HasBoundGemProposed()` | hasBoundGemProposed | ✅ | ✅ |  |
| `C_ItemSocketInfo.IsArtifactRelicItem(info)` | isArtifactRelicItem | ✅ | ✅ |  |

### Signatures

#### C_ItemSocketInfo.AcceptSockets
```lua
C_ItemSocketInfo.AcceptSockets()
```

#### C_ItemSocketInfo.ClickSocketButton
```lua
C_ItemSocketInfo.ClickSocketButton(index: luaIndex)
```
Flags: secret args only when untainted

#### C_ItemSocketInfo.CloseSocketInfo
```lua
C_ItemSocketInfo.CloseSocketInfo()
```

#### C_ItemSocketInfo.CompleteSocketing
```lua
C_ItemSocketInfo.CompleteSocketing()
```

#### C_ItemSocketInfo.GetCurrUIType
```lua
C_ItemSocketInfo.GetCurrUIType() -> uiType: ItemSocketInfoUIType
```

#### C_ItemSocketInfo.GetExistingSocketInfo
```lua
C_ItemSocketInfo.GetExistingSocketInfo(index: luaIndex) -> name: string?, icon: fileID?, gemMatchesSocket: bool
```
Flags: secret args only when untainted

#### C_ItemSocketInfo.GetExistingSocketLink
```lua
C_ItemSocketInfo.GetExistingSocketLink(index: luaIndex) -> existingSocketLink: string?
```
Flags: secret args only when untainted

#### C_ItemSocketInfo.GetNewSocketInfo
```lua
C_ItemSocketInfo.GetNewSocketInfo(index: luaIndex) -> name: string?, icon: fileID?, gemMatchesSocket: bool
```
Flags: secret args only when untainted

#### C_ItemSocketInfo.GetNewSocketLink
```lua
C_ItemSocketInfo.GetNewSocketLink(index: luaIndex) -> newSocketLink: string?
```
Flags: secret args only when untainted

#### C_ItemSocketInfo.GetNumSockets
```lua
C_ItemSocketInfo.GetNumSockets() -> numSockets: number
```

#### C_ItemSocketInfo.GetSocketItemBoundTradeable
```lua
C_ItemSocketInfo.GetSocketItemBoundTradeable() -> socketItemTradeable: bool
```

#### C_ItemSocketInfo.GetSocketItemInfo
```lua
C_ItemSocketInfo.GetSocketItemInfo() -> name: string?, icon: fileID?, quality: ItemQuality
```

#### C_ItemSocketInfo.GetSocketItemRefundable
```lua
C_ItemSocketInfo.GetSocketItemRefundable() -> socketItemRefundable: bool
```

#### C_ItemSocketInfo.GetSocketTypes
```lua
C_ItemSocketInfo.GetSocketTypes(index: luaIndex) -> socketType: string?
```
Flags: secret args only when untainted

#### C_ItemSocketInfo.HasBoundGemProposed
```lua
C_ItemSocketInfo.HasBoundGemProposed() -> hasBoundGemProposed: bool
```

#### C_ItemSocketInfo.IsArtifactRelicItem
```lua
C_ItemSocketInfo.IsArtifactRelicItem(info: ItemInfo) -> isArtifactRelicItem: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SOCKET_INFO_ACCEPT` |  | ✅ | ✅ |  |
| `SOCKET_INFO_BIND_CONFIRM` |  | ✅ | ✅ |  |
| `SOCKET_INFO_CLOSE` |  | ✅ | ✅ |  |
| `SOCKET_INFO_FAILURE` |  | ✅ | ✅ |  |
| `SOCKET_INFO_REFUNDABLE_CONFIRM` |  | ✅ | ✅ |  |
| `SOCKET_INFO_SUCCESS` |  | ✅ | ✅ |  |
| `SOCKET_INFO_UI_EVENT_REGISTRATION_UPDATE` | uiType | ✅ | ✅ |  |
| `SOCKET_INFO_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### ItemSocketInfoUIType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Default` | ItemSocketInfoUIType | = 0 |

### SocketInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string? |  |
| `icon` | fileID? |  |
| `gemMatchesSocket` | bool |  |

### SocketItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string? |  |
| `icon` | fileID? |  |
| `quality` | ItemQuality |  |

