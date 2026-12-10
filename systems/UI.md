# UI (`C_UI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_UI.DoesAnyDisplayHaveNotch()` | notchPresent | ✅ | ✅ |  |
| `C_UI.GetTopLeftNotchSafeRegion()` | left, right, top, bottom | ✅ | ✅ |  |
| `C_UI.GetTopRightNotchSafeRegion()` | left, right, top, bottom | ✅ | ✅ |  |
| `C_UI.GetUIParent()` | uiParent | ✅ | ✅ |  |
| `C_UI.GetWorldFrame()` | worldFrame | ✅ | ✅ |  |
| `C_UI.Reload()` |  | ✅ | ✅ |  |
| `C_UI.ShouldUIParentAvoidNotch()` | willAvoidNotch | ✅ | ✅ |  |

### Signatures

#### C_UI.DoesAnyDisplayHaveNotch
> True if any display attached has a notch. This does not mean the current view intersects the notch.
```lua
C_UI.DoesAnyDisplayHaveNotch() -> notchPresent: bool
```

#### C_UI.GetTopLeftNotchSafeRegion
> Region of screen left of screen notch. Zeros if no notch.
```lua
C_UI.GetTopLeftNotchSafeRegion() -> left: number, right: number, top: number, bottom: number
```

#### C_UI.GetTopRightNotchSafeRegion
> Region of screen right of screen notch. Zeros if no notch.
```lua
C_UI.GetTopRightNotchSafeRegion() -> left: number, right: number, top: number, bottom: number
```

#### C_UI.GetUIParent
```lua
C_UI.GetUIParent() -> uiParent: SimpleFrame
```

#### C_UI.GetWorldFrame
```lua
C_UI.GetWorldFrame() -> worldFrame: SimpleFrame
```

#### C_UI.Reload
```lua
C_UI.Reload()
```

#### C_UI.ShouldUIParentAvoidNotch
> UIParent will shift down to avoid notch if true. This does not mean there is a notch.
```lua
C_UI.ShouldUIParentAvoidNotch() -> willAvoidNotch: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `NOTCHED_DISPLAY_MODE_CHANGED` |  | ✅ | ✅ |  |
| `UI_SCALE_CHANGED` |  | ✅ | ✅ |  |

