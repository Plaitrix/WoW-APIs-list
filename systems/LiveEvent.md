# LiveEvent (`C_LiveEvent`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LiveEvent.OnLiveEventBannerClicked(timerunningSeasonID)` |  | ✅ | ✅ | restricted |
| `C_LiveEvent.OnLiveEventPopupClicked(timerunningSeasonID)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_LiveEvent.OnLiveEventBannerClicked
```lua
C_LiveEvent.OnLiveEventBannerClicked(timerunningSeasonID: number)
```
Flags: restricted, secret args only when untainted

#### C_LiveEvent.OnLiveEventPopupClicked
```lua
C_LiveEvent.OnLiveEventPopupClicked(timerunningSeasonID: number)
```
Flags: restricted, secret args only when untainted

