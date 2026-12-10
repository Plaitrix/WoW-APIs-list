# SimpleScriptRegionAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CanChangeProtectedState()` | canChange | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ObjectSecurity |
| `CanPropagateMouseClicks()` | canPropagate | ✅ | ✅ |  |
| `CanPropagateMouseMotion()` | canPropagate | ✅ | ✅ |  |
| `ClearScripts()` |  | ✅ | ✅ |  |
| `CollapsesLayout()` | collapsesLayout | ✅ | ✅ |  |
| `EnableMouse(enable)` |  | ✅ | ✅ | no secret args, protected |
| `EnableMouseMotion(enable)` |  | ✅ | ✅ | no secret args, protected |
| `EnableMouseWheel(enable)` |  | ✅ | ✅ | no secret args, protected |
| `FocusEnter(fromMouseMotion)` |  | ✅ | ✅ | no secret args, protected |
| `FocusExit(fromMouseMotion)` |  | ✅ | ✅ | no secret args, protected |
| `GetBottom()` | bottom | ✅ | ✅ |  |
| `GetCenter()` | x, y | ✅ | ✅ |  |
| `GetHeight(ignoreRect)` | height | ✅ | ✅ |  |
| `GetLeft()` | left | ✅ | ✅ |  |
| `GetRect()` | left, bottom, width, height | ✅ | ✅ |  |
| `GetRight()` | right | ✅ | ✅ |  |
| `GetRoundLayoutToNearestPixel()` | enabled | ✅ | ✅ |  |
| `GetScaledRect()` | left, bottom, width, height | ✅ | ✅ |  |
| `GetScript(scriptTypeName, bindingType)` | script | ✅ | ✅ |  |
| `GetSize(ignoreRect)` | width, height | ✅ | ✅ |  |
| `GetSourceLocation()` | location | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ObjectDebug |
| `GetTop()` | top | ✅ | ✅ |  |
| `GetWidth(ignoreRect)` | width | ✅ | ✅ |  |
| `HasScript(scriptName)` | hasScript | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ObjectType |
| `Hide()` |  | ✅ | ✅ |  |
| `HookScript(scriptTypeName, script, bindingType)` | success | ✅ | ✅ |  |
| `Intersects(region)` | intersects | ✅ | ✅ |  |
| `IsAnchoringRestricted()` | isRestricted | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ObjectSecurity |
| `IsAnchoringSecret()` | isSecret | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ObjectSecrets |
| `IsCollapsed()` | isCollapsed | ✅ | ✅ |  |
| `IsDragging()` | isDragging | ✅ | ✅ |  |
| `IsMouseClickEnabled()` | enabled | ✅ | ✅ |  |
| `IsMouseEnabled()` | enabled | ✅ | ✅ |  |
| `IsMouseMotionEnabled()` | enabled | ✅ | ✅ |  |
| `IsMouseMotionFocus()` | isMouseMotionFocus | ✅ | ✅ |  |
| `IsMouseOver(offsetTop, offsetBottom, offsetLeft, offsetRight)` | isMouseOver | ✅ | ✅ |  |
| `IsMouseWheelEnabled()` | enabled | ✅ | ✅ |  |
| `IsProtected()` | isProtected, isProtectedExplicitly | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ObjectSecurity |
| `IsRectValid()` | isValid | ✅ | ✅ |  |
| `IsShown()` | isShown | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Shown |
| `IsVisible()` | isVisible | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Shown |
| `MouseDown(button)` |  | ✅ | ✅ | no secret args, protected |
| `MouseUp(button)` |  | ✅ | ✅ | no secret args, protected |
| `SetCollapsesLayout(collapsesLayout)` |  | ✅ | ✅ | no secret args, protected |
| `SetMouseClickEnabled(enabled)` |  | ✅ | ✅ | no secret args, protected |
| `SetMouseMotionEnabled(enabled)` |  | ✅ | ✅ | no secret args, protected |
| `SetParent([parent])` |  | ✅ | ✅ | no secret args, protected |
| `SetPassThroughButtons(buttons)` |  | ✅ | ✅ | no secret args, protected, restricted |
| `SetPropagateMouseClicks(propagate)` |  | ✅ | ✅ | no secret args, protected, restricted |
| `SetPropagateMouseMotion(propagate)` |  | ✅ | ✅ | no secret args, protected, restricted |
| `SetRoundLayoutToNearestPixel(enabled)` |  | ✅ | ✅ | no secret args, protected |
| `SetScript(scriptTypeName, [script])` |  | ✅ | ✅ |  |
| `SetShown(show)` |  | ✅ | ✅ |  |
| `ShouldButtonPassThrough(button)` | shouldPassThrough | ✅ | ✅ |  |
| `Show()` |  | ✅ | ✅ |  |

### Signatures

#### CanChangeProtectedState
```lua
CanChangeProtectedState() -> canChange: bool
```
Flags: secret for aspect: Enum.SecretAspect.ObjectSecurity

#### CanPropagateMouseClicks
```lua
CanPropagateMouseClicks() -> canPropagate: bool
```

#### CanPropagateMouseMotion
```lua
CanPropagateMouseMotion() -> canPropagate: bool
```

#### ClearScripts
> Remove all script handlers set through Scripts in XML or SetScript in Lua
```lua
ClearScripts()
```

#### CollapsesLayout
```lua
CollapsesLayout() -> collapsesLayout: bool
```

#### EnableMouse
```lua
EnableMouse(enable: bool)
```
Flags: no secret args, protected

#### EnableMouseMotion
```lua
EnableMouseMotion(enable: bool)
```
Flags: no secret args, protected

#### EnableMouseWheel
```lua
EnableMouseWheel(enable: bool)
```
Flags: no secret args, protected

#### FocusEnter
```lua
FocusEnter(fromMouseMotion: bool)
```
Flags: no secret args, protected

#### FocusExit
```lua
FocusExit(fromMouseMotion: bool)
```
Flags: no secret args, protected

#### GetBottom
```lua
GetBottom() -> bottom: uiUnit
```

#### GetCenter
```lua
GetCenter() -> x: uiUnit, y: uiUnit
```

#### GetHeight
```lua
GetHeight(ignoreRect: bool) -> height: uiUnit
```
Flags: secret args only when untainted

#### GetLeft
```lua
GetLeft() -> left: uiUnit
```

#### GetRect
```lua
GetRect() -> left: uiUnit, bottom: uiUnit, width: uiUnit, height: uiUnit
```

#### GetRight
```lua
GetRight() -> right: uiUnit
```

#### GetRoundLayoutToNearestPixel
```lua
GetRoundLayoutToNearestPixel() -> enabled: bool
```

#### GetScaledRect
```lua
GetScaledRect() -> left: uiUnit, bottom: uiUnit, width: uiUnit, height: uiUnit
```

#### GetScript
```lua
GetScript(scriptTypeName: ScriptTypeName, bindingType: ScriptBindingType) -> script: LuaFunctionReference
```
Flags: secret args only when untainted

#### GetSize
```lua
GetSize(ignoreRect: bool) -> width: uiUnit, height: uiUnit
```
Flags: secret args only when untainted

#### GetSourceLocation
```lua
GetSourceLocation() -> location: string
```
Flags: secret for aspect: Enum.SecretAspect.ObjectDebug

#### GetTop
```lua
GetTop() -> top: uiUnit
```

#### GetWidth
```lua
GetWidth(ignoreRect: bool) -> width: uiUnit
```
Flags: secret args only when untainted

#### HasScript
```lua
HasScript(scriptName: cstring) -> hasScript: bool
```
Flags: secret for aspect: Enum.SecretAspect.ObjectType, secret args only when untainted

#### Hide
```lua
Hide()
```

#### HookScript
```lua
HookScript(scriptTypeName: ScriptTypeName, script: LuaFunctionReference, bindingType: ScriptBindingType) -> success: bool
```
Flags: secret args only when untainted

#### Intersects
```lua
Intersects(region: ScriptRegion) -> intersects: bool
```
Flags: secret args only when untainted

#### IsAnchoringRestricted
```lua
IsAnchoringRestricted() -> isRestricted: bool
```
Flags: secret for aspect: Enum.SecretAspect.ObjectSecurity

#### IsAnchoringSecret
```lua
IsAnchoringSecret() -> isSecret: bool
```
Flags: secret for aspect: Enum.SecretAspect.ObjectSecrets

#### IsCollapsed
```lua
IsCollapsed() -> isCollapsed: bool
```

#### IsDragging
```lua
IsDragging() -> isDragging: bool
```

#### IsMouseClickEnabled
```lua
IsMouseClickEnabled() -> enabled: bool
```

#### IsMouseEnabled
```lua
IsMouseEnabled() -> enabled: bool
```

#### IsMouseMotionEnabled
```lua
IsMouseMotionEnabled() -> enabled: bool
```

#### IsMouseMotionFocus
```lua
IsMouseMotionFocus() -> isMouseMotionFocus: bool
```

#### IsMouseOver
```lua
IsMouseOver(offsetTop: uiUnit, offsetBottom: uiUnit, offsetLeft: uiUnit, offsetRight: uiUnit) -> isMouseOver: bool
```
Flags: secret args only when untainted

#### IsMouseWheelEnabled
```lua
IsMouseWheelEnabled() -> enabled: bool
```

#### IsProtected
```lua
IsProtected() -> isProtected: bool, isProtectedExplicitly: bool
```
Flags: secret for aspect: Enum.SecretAspect.ObjectSecurity

#### IsRectValid
```lua
IsRectValid() -> isValid: bool
```

#### IsShown
```lua
IsShown() -> isShown: bool
```
Flags: secret for aspect: Enum.SecretAspect.Shown

#### IsVisible
```lua
IsVisible() -> isVisible: bool
```
Flags: secret for aspect: Enum.SecretAspect.Shown

#### MouseDown
```lua
MouseDown(button: cstring)
```
Flags: no secret args, protected

#### MouseUp
```lua
MouseUp(button: cstring)
```
Flags: no secret args, protected

#### SetCollapsesLayout
```lua
SetCollapsesLayout(collapsesLayout: bool)
```
Flags: no secret args, protected

#### SetMouseClickEnabled
```lua
SetMouseClickEnabled(enabled: bool)
```
Flags: no secret args, protected

#### SetMouseMotionEnabled
```lua
SetMouseMotionEnabled(enabled: bool)
```
Flags: no secret args, protected

#### SetParent
```lua
SetParent(parent: SimpleFrame?)
```
Flags: no secret args, protected

#### SetPassThroughButtons
```lua
SetPassThroughButtons(buttons: MouseButton)
```
Flags: no secret args, protected, restricted

#### SetPropagateMouseClicks
```lua
SetPropagateMouseClicks(propagate: bool)
```
Flags: no secret args, protected, restricted

#### SetPropagateMouseMotion
```lua
SetPropagateMouseMotion(propagate: bool)
```
Flags: no secret args, protected, restricted

#### SetRoundLayoutToNearestPixel
```lua
SetRoundLayoutToNearestPixel(enabled: bool)
```
Flags: no secret args, protected

#### SetScript
```lua
SetScript(scriptTypeName: ScriptTypeName, script: LuaFunctionReference?)
```
Flags: secret args only when untainted

#### SetShown
```lua
SetShown(show: bool)
```
Flags: secret args only when untainted

#### ShouldButtonPassThrough
```lua
ShouldButtonPassThrough(button: MouseButton) -> shouldPassThrough: bool
```
Flags: secret args only when untainted

#### Show
```lua
Show()
```

