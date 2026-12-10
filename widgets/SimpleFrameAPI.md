# SimpleFrameAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AbortDrag()` |  | ✅ | ✅ |  |
| `AddRoleset(roleset)` |  | ✅ | ✅ | protected |
| `CanChangeAttribute()` | canChangeAttributes | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ObjectSecurity |
| `ClearAlphaGradient()` |  | ✅ | ✅ |  |
| `ClearAttribute(attributeName)` | cleared | ✅ | ✅ | no secret args, secret for aspect: Enum.SecretAspect.Attributes, protected |
| `ClearAttributes()` |  | ✅ | ✅ | protected |
| `CreateFontString([name], [drawLayer], [templateName])` | line | ✅ | ✅ | no secret args |
| `CreateLine([name], [drawLayer], [templateName], [subLevel])` | line | ✅ | ✅ | no secret args |
| `CreateMaskTexture([name], [drawLayer], [templateName], [subLevel])` | maskTexture | ✅ | ✅ | no secret args |
| `CreateTexture([name], [drawLayer], [templateName], [subLevel])` | texture | ✅ | ✅ | no secret args |
| `CreateVectorGraphics([name], [drawLayer], [templateName], [subLevel])` | vectorGraphics | ✅ | ✅ | no secret args |
| `DesaturateHierarchy(desaturation, excludeRoot)` |  | ✅ | ✅ | no secret args |
| `DisableDrawLayer(layer)` |  | ✅ | ✅ |  |
| `DoesClipChildren()` | clipsChildren | ✅ | ✅ |  |
| `DoesHyperlinkPropagateToParent()` | canPropagate | ✅ | ✅ |  |
| `EnableDrawLayer(layer)` |  | ✅ | ✅ |  |
| `EnableGamePadButton(enable)` |  | ✅ | ✅ | no secret args, protected |
| `EnableGamePadStick(enable)` |  | ✅ | ✅ | no secret args, protected |
| `EnableKeyboard(enable)` |  | ✅ | ✅ | no secret args, protected |
| `ExecuteAttribute(attributeName, [arguments])` | success, returns | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Attributes |
| `GetAlpha()` | alpha | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Alpha |
| `GetAttribute(attributeName)` | value | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Attributes |
| `GetBoundsRect()` | left, bottom, width, height | ✅ | ✅ |  |
| `GetChildren()` | children | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Hierarchy |
| `GetClampRectInsets()` | left, right, top, bottom | ✅ | ✅ |  |
| `GetDontSavePosition()` | dontSave | ✅ | ✅ |  |
| `GetEffectiveAlpha()` | effectiveAlpha | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Alpha |
| `GetEffectiveScale()` | effectiveScale | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Scale |
| `GetEffectivelyFlattensRenderLayers()` | flatten | ✅ | ✅ |  |
| `GetFlattensRenderLayers()` | flatten | ✅ | ✅ |  |
| `GetFrameLevel()` | frameLevel | ✅ | ✅ | secret for aspect: Enum.SecretAspect.FrameLevel |
| `GetFrameStrata()` | strata | ✅ | ✅ | secret for aspect: Enum.SecretAspect.FrameStrata |
| `GetHighestFrameLevel(iterateAllChildren)` | frameLevel | ✅ | ✅ |  |
| `GetHitRectInsets()` | left, right, top, bottom | ✅ | ✅ |  |
| `GetHyperlinksEnabled()` | enabled | ✅ | ✅ |  |
| `GetID()` | id | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ID |
| `GetNumChildren()` | numChildren | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Hierarchy |
| `GetNumRegions()` | numRegions | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Hierarchy |
| `GetOnUpdateMode()` | onUpdateMode | ✅ | ✅ |  |
| `GetPropagateKeyboardInput()` | propagate | ✅ | ✅ |  |
| `GetRaisedFrameLevel()` | frameLevel | ✅ | ✅ |  |
| `GetRegions()` | regions | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Hierarchy |
| `GetResizeBounds()` | minWidth, minHeight, maxWidth, maxHeight | ✅ | ✅ |  |
| `GetRolesetNames()` | rolesets | ✅ | ✅ |  |
| `GetScale()` | frameScale | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Scale |
| `GetWindow()` | window | ✅ | ✅ |  |
| `HasAlphaGradient()` | hasAlphaGradient | ✅ | ✅ |  |
| `HasFixedFrameLevel()` | isFixed | ✅ | ✅ |  |
| `HasFixedFrameStrata()` | isFixed | ✅ | ✅ |  |
| `Hide()` |  | ✅ | ✅ | protected |
| `InterceptStartDrag(delegate)` | success | ✅ | ✅ |  |
| `IsClampedToScreen()` | clampedToScreen | ✅ | ✅ |  |
| `IsDrawLayerEnabled(layer)` | isEnabled | ✅ | ✅ |  |
| `IsEventRegistered(eventName)` | isRegistered, units | ✅ | ✅ |  |
| `IsFrameBuffer()` | isFrameBuffer | ✅ | ✅ |  |
| `IsGamePadButtonEnabled()` | enabled | ✅ | ✅ |  |
| `IsGamePadStickEnabled()` | enabled | ✅ | ✅ |  |
| `IsHighlightLocked()` | locked | ✅ | ✅ |  |
| `IsIgnoringChildrenForBounds()` | ignore | ✅ | ✅ |  |
| `IsIgnoringParentAlpha()` | ignore | ✅ | ✅ |  |
| `IsIgnoringParentScale()` | ignore | ✅ | ✅ |  |
| `IsKeyboardEnabled()` | enabled | ✅ | ✅ |  |
| `IsMovable()` | isMovable | ✅ | ✅ |  |
| `IsObjectLoaded()` | isLoaded | ✅ | ✅ |  |
| `IsResizable()` | resizable | ✅ | ✅ |  |
| `IsRolesetFiltered()` | isRolesetFiltered | ✅ | ✅ |  |
| `IsShown()` | isShown | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Shown |
| `IsToplevel()` | isTopLevel | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Toplevel |
| `IsUserPlaced()` | isUserPlaced | ✅ | ✅ |  |
| `IsUsingParentLevel()` | usingParentLevel | ✅ | ✅ |  |
| `IsVisible()` | isVisible | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Shown |
| `LockHighlight()` |  | ✅ | ✅ |  |
| `Lower()` |  | ✅ | ✅ | protected |
| `Raise()` |  | ✅ | ✅ | protected |
| `RegisterAllEvents()` |  | ✅ | ✅ |  |
| `RegisterEvent(eventName)` | registered | ✅ | ✅ |  |
| `RegisterEventCallback(eventName, cb)` | registered | ✅ | ✅ |  |
| `RegisterForDrag(buttons)` |  | ✅ | ✅ |  |
| `RegisterUnitEvent(eventName, units)` | registered | ✅ | ✅ |  |
| `RegisterUnitEventCallback(eventName, cb, units)` | registered | ✅ | ✅ |  |
| `RemoveRoleset(roleset)` |  | ✅ | ✅ | protected |
| `ResizeToBoundsRect()` |  | ✅ | ✅ | protected |
| `RotateTextures(radians, x, y)` |  | ✅ | ✅ |  |
| `SetAlpha(alpha)` |  | ✅ | ✅ | secret args ok |
| `SetAlphaFromBoolean(value, alphaIfTrue, alphaIfFalse)` |  | ✅ | ✅ | secret args ok |
| `SetAlphaGradient(index, gradient)` |  | ✅ | ✅ |  |
| `SetAttribute(attributeName, value)` |  | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Attributes |
| `SetAttributeNoHandler(attributeName, value)` |  | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Attributes |
| `SetClampRectInsets(left, right, top, bottom)` |  | ✅ | ✅ | protected |
| `SetClampedToScreen(clampedToScreen)` |  | ✅ | ✅ | no secret args, protected |
| `SetClipsChildren(clipsChildren)` |  | ✅ | ✅ |  |
| `SetDontSavePosition(dontSave)` |  | ✅ | ✅ |  |
| `SetDrawLayerEnabled(layer, isEnabled)` |  | ✅ | ✅ |  |
| `SetFixedFrameLevel(isFixed)` |  | ✅ | ✅ | protected |
| `SetFixedFrameStrata(isFixed)` |  | ✅ | ✅ | protected |
| `SetFlattensRenderLayers(flatten)` |  | ✅ | ✅ |  |
| `SetFrameLevel(frameLevel)` |  | ✅ | ✅ | protected |
| `SetFrameStrata(strata)` |  | ✅ | ✅ | protected |
| `SetHighlightLocked(locked)` |  | ✅ | ✅ |  |
| `SetHitRectInsets(left, right, top, bottom)` |  | ✅ | ✅ | no secret args, protected |
| `SetHyperlinkPropagateToParent(canPropagate)` |  | ✅ | ✅ |  |
| `SetHyperlinksEnabled(enabled)` |  | ✅ | ✅ | no secret args, protected |
| `SetID(id)` |  | ✅ | ✅ | secret args ok, protected |
| `SetIgnoreParentAlpha(ignore)` |  | ✅ | ✅ |  |
| `SetIgnoreParentScale(ignore)` |  | ✅ | ✅ | no secret args, protected |
| `SetIgnoringChildrenForBounds(ignore)` |  | ✅ | ✅ |  |
| `SetIsFrameBuffer(isFrameBuffer)` |  | ✅ | ✅ | no secret args |
| `SetMovable(movable)` |  | ✅ | ✅ |  |
| `SetOnUpdateMode(onUpdateMode)` |  | ✅ | ✅ |  |
| `SetPropagateKeyboardInput(propagate)` |  | ✅ | ✅ | restricted |
| `SetResizable(resizable)` |  | ✅ | ✅ |  |
| `SetResizeBounds(minWidth, minHeight, [maxWidth], [maxHeight])` |  | ✅ | ✅ |  |
| `SetRolesets([rolesetsString])` |  | ✅ | ✅ | protected |
| `SetScale(scale)` |  | ✅ | ✅ | protected |
| `SetShown(shown)` |  | ✅ | ✅ | protected |
| `SetToplevel(topLevel)` |  | ✅ | ✅ | protected |
| `SetUserPlaced(userPlaced)` |  | ✅ | ✅ |  |
| `SetUsingParentLevel(usingParentLevel)` |  | ✅ | ✅ | protected |
| `SetWindow([window])` |  | ✅ | ✅ |  |
| `Show()` |  | ✅ | ✅ | protected |
| `StartMoving(alwaysStartFromMouse)` |  | ✅ | ✅ | protected |
| `StartSizing([resizePoint], alwaysStartFromMouse)` |  | ✅ | ✅ | protected |
| `StopMovingOrSizing()` |  | ✅ | ✅ | protected |
| `UnlockHighlight()` |  | ✅ | ✅ |  |
| `UnregisterAllEvents()` |  | ✅ | ✅ |  |
| `UnregisterEvent(eventName)` | registered | ✅ | ✅ |  |

### Signatures

#### AbortDrag
```lua
AbortDrag()
```

#### AddRoleset
> Adds a roleset tag to this frame without removing existing ones.
```lua
AddRoleset(roleset: string)
```
Flags: protected, secret args only when untainted

#### CanChangeAttribute
```lua
CanChangeAttribute() -> canChangeAttributes: bool
```
Flags: secret for aspect: Enum.SecretAspect.ObjectSecurity

#### ClearAlphaGradient
```lua
ClearAlphaGradient()
```

#### ClearAttribute
```lua
ClearAttribute(attributeName: cstring) -> cleared: bool
```
Flags: no secret args, secret for aspect: Enum.SecretAspect.Attributes, protected

#### ClearAttributes
```lua
ClearAttributes()
```
Flags: protected

#### CreateFontString
```lua
CreateFontString(name: cstring?, drawLayer: DrawLayer?, templateName: cstring?) -> line: SimpleFontString
```
Flags: no secret args

#### CreateLine
```lua
CreateLine(name: cstring?, drawLayer: DrawLayer?, templateName: cstring?, subLevel: number?) -> line: SimpleLine
```
Flags: no secret args

#### CreateMaskTexture
```lua
CreateMaskTexture(name: cstring?, drawLayer: DrawLayer?, templateName: cstring?, subLevel: number?) -> maskTexture: SimpleMaskTexture
```
Flags: no secret args

#### CreateTexture
```lua
CreateTexture(name: cstring?, drawLayer: DrawLayer?, templateName: cstring?, subLevel: number?) -> texture: SimpleTexture
```
Flags: no secret args

#### CreateVectorGraphics
```lua
CreateVectorGraphics(name: cstring?, drawLayer: DrawLayer?, templateName: cstring?, subLevel: number?) -> vectorGraphics: SimpleVectorGraphics
```
Flags: no secret args

#### DesaturateHierarchy
```lua
DesaturateHierarchy(desaturation: number, excludeRoot: bool)
```
Flags: no secret args

#### DisableDrawLayer
```lua
DisableDrawLayer(layer: DrawLayer)
```
Flags: secret args only when untainted

#### DoesClipChildren
```lua
DoesClipChildren() -> clipsChildren: bool
```

#### DoesHyperlinkPropagateToParent
> Returns whether hyperlink events (ex. OnHyperlinkEnter, OnHyperlinkLeave, OnHyperlinkClick) are propagated to this frame's parent.
```lua
DoesHyperlinkPropagateToParent() -> canPropagate: bool
```

#### EnableDrawLayer
```lua
EnableDrawLayer(layer: DrawLayer)
```
Flags: secret args only when untainted

#### EnableGamePadButton
```lua
EnableGamePadButton(enable: bool)
```
Flags: no secret args, protected

#### EnableGamePadStick
```lua
EnableGamePadStick(enable: bool)
```
Flags: no secret args, protected

#### EnableKeyboard
```lua
EnableKeyboard(enable: bool)
```
Flags: no secret args, protected

#### ExecuteAttribute
```lua
ExecuteAttribute(attributeName: cstring, arguments: cstring?) -> success: bool, returns: cstring?
```
Flags: secret for aspect: Enum.SecretAspect.Attributes, secret args only when untainted

#### GetAlpha
```lua
GetAlpha() -> alpha: SingleColorValue
```
Flags: secret for aspect: Enum.SecretAspect.Alpha

#### GetAttribute
```lua
GetAttribute(attributeName: cstring) -> value: cstring
```
Flags: secret for aspect: Enum.SecretAspect.Attributes, secret args only when untainted

#### GetBoundsRect
```lua
GetBoundsRect() -> left: uiUnit, bottom: uiUnit, width: uiUnit, height: uiUnit
```

#### GetChildren
```lua
GetChildren() -> children: SimpleFrame
```
Flags: secret for aspect: Enum.SecretAspect.Hierarchy

#### GetClampRectInsets
```lua
GetClampRectInsets() -> left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit
```

#### GetDontSavePosition
```lua
GetDontSavePosition() -> dontSave: bool
```

#### GetEffectiveAlpha
```lua
GetEffectiveAlpha() -> effectiveAlpha: SingleColorValue
```
Flags: secret for aspect: Enum.SecretAspect.Alpha

#### GetEffectiveScale
```lua
GetEffectiveScale() -> effectiveScale: number
```
Flags: secret for aspect: Enum.SecretAspect.Scale

#### GetEffectivelyFlattensRenderLayers
```lua
GetEffectivelyFlattensRenderLayers() -> flatten: bool
```

#### GetFlattensRenderLayers
```lua
GetFlattensRenderLayers() -> flatten: bool
```

#### GetFrameLevel
```lua
GetFrameLevel() -> frameLevel: number
```
Flags: secret for aspect: Enum.SecretAspect.FrameLevel

#### GetFrameStrata
```lua
GetFrameStrata() -> strata: FrameStrata
```
Flags: secret for aspect: Enum.SecretAspect.FrameStrata

#### GetHighestFrameLevel
> Returns the highest framelevel of the frame and its first order children, or all children if iterateAllChildren is true.
```lua
GetHighestFrameLevel(iterateAllChildren: bool) -> frameLevel: number
```
Flags: secret args only when untainted

#### GetHitRectInsets
```lua
GetHitRectInsets() -> left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit
```

#### GetHyperlinksEnabled
```lua
GetHyperlinksEnabled() -> enabled: bool
```

#### GetID
```lua
GetID() -> id: number
```
Flags: secret for aspect: Enum.SecretAspect.ID

#### GetNumChildren
```lua
GetNumChildren() -> numChildren: number
```
Flags: secret for aspect: Enum.SecretAspect.Hierarchy

#### GetNumRegions
```lua
GetNumRegions() -> numRegions: number
```
Flags: secret for aspect: Enum.SecretAspect.Hierarchy

#### GetOnUpdateMode
> Returns the currently configured OnUpdate script execution mode.
```lua
GetOnUpdateMode() -> onUpdateMode: OnUpdateMode
```

#### GetPropagateKeyboardInput
```lua
GetPropagateKeyboardInput() -> propagate: bool
```

#### GetRaisedFrameLevel
```lua
GetRaisedFrameLevel() -> frameLevel: number
```

#### GetRegions
```lua
GetRegions() -> regions: SimpleRegion
```
Flags: secret for aspect: Enum.SecretAspect.Hierarchy

#### GetResizeBounds
```lua
GetResizeBounds() -> minWidth: uiUnit, minHeight: uiUnit, maxWidth: uiUnit, maxHeight: uiUnit
```

#### GetRolesetNames
> Returns the roleset tags assigned to this frame. Returns a list containing 'roleless' if none are assigned.
```lua
GetRolesetNames() -> rolesets: string[]
```

#### GetScale
```lua
GetScale() -> frameScale: number
```
Flags: secret for aspect: Enum.SecretAspect.Scale

#### GetWindow
```lua
GetWindow() -> window: SimpleWindow
```

#### HasAlphaGradient
```lua
HasAlphaGradient() -> hasAlphaGradient: bool
```

#### HasFixedFrameLevel
```lua
HasFixedFrameLevel() -> isFixed: bool
```

#### HasFixedFrameStrata
```lua
HasFixedFrameStrata() -> isFixed: bool
```

#### Hide
```lua
Hide()
```
Flags: protected

#### InterceptStartDrag
```lua
InterceptStartDrag(delegate: SimpleFrame) -> success: bool
```
Flags: secret args only when untainted

#### IsClampedToScreen
```lua
IsClampedToScreen() -> clampedToScreen: bool
```

#### IsDrawLayerEnabled
```lua
IsDrawLayerEnabled(layer: DrawLayer) -> isEnabled: bool
```
Flags: secret args only when untainted

#### IsEventRegistered
```lua
IsEventRegistered(eventName: cstring) -> isRegistered: bool, units: UnitTokenType?
```
Flags: secret args only when untainted

#### IsFrameBuffer
```lua
IsFrameBuffer() -> isFrameBuffer: bool
```

#### IsGamePadButtonEnabled
```lua
IsGamePadButtonEnabled() -> enabled: bool
```

#### IsGamePadStickEnabled
```lua
IsGamePadStickEnabled() -> enabled: bool
```

#### IsHighlightLocked
```lua
IsHighlightLocked() -> locked: bool
```

#### IsIgnoringChildrenForBounds
```lua
IsIgnoringChildrenForBounds() -> ignore: bool
```

#### IsIgnoringParentAlpha
```lua
IsIgnoringParentAlpha() -> ignore: bool
```

#### IsIgnoringParentScale
```lua
IsIgnoringParentScale() -> ignore: bool
```

#### IsKeyboardEnabled
```lua
IsKeyboardEnabled() -> enabled: bool
```

#### IsMovable
```lua
IsMovable() -> isMovable: bool
```

#### IsObjectLoaded
```lua
IsObjectLoaded() -> isLoaded: bool
```

#### IsResizable
```lua
IsResizable() -> resizable: bool
```

#### IsRolesetFiltered
> Returns whether this frame is hidden because of its rolesets being filtered.
```lua
IsRolesetFiltered() -> isRolesetFiltered: bool
```

#### IsShown
```lua
IsShown() -> isShown: bool
```
Flags: secret for aspect: Enum.SecretAspect.Shown

#### IsToplevel
```lua
IsToplevel() -> isTopLevel: bool
```
Flags: secret for aspect: Enum.SecretAspect.Toplevel

#### IsUserPlaced
```lua
IsUserPlaced() -> isUserPlaced: bool
```

#### IsUsingParentLevel
```lua
IsUsingParentLevel() -> usingParentLevel: bool
```

#### IsVisible
```lua
IsVisible() -> isVisible: bool
```
Flags: secret for aspect: Enum.SecretAspect.Shown

#### LockHighlight
```lua
LockHighlight()
```

#### Lower
```lua
Lower()
```
Flags: protected

#### Raise
```lua
Raise()
```
Flags: protected

#### RegisterAllEvents
```lua
RegisterAllEvents()
```

#### RegisterEvent
```lua
RegisterEvent(eventName: cstring) -> registered: bool
```
Flags: secret args only when untainted

#### RegisterEventCallback
```lua
RegisterEventCallback(eventName: cstring, cb: FrameEventCallbackType) -> registered: bool
```
Flags: secret args only when untainted

#### RegisterForDrag
```lua
RegisterForDrag(buttons: MouseButton)
```
Flags: secret args only when untainted

#### RegisterUnitEvent
```lua
RegisterUnitEvent(eventName: cstring, units: UnitTokenType) -> registered: bool
```
Flags: secret args only when untainted

#### RegisterUnitEventCallback
```lua
RegisterUnitEventCallback(eventName: cstring, cb: FrameEventCallbackType, units: UnitTokenType) -> registered: bool
```
Flags: secret args only when untainted

#### RemoveRoleset
> Removes a roleset tag from this frame.
```lua
RemoveRoleset(roleset: string)
```
Flags: protected, secret args only when untainted

#### ResizeToBoundsRect
```lua
ResizeToBoundsRect()
```
Flags: protected

#### RotateTextures
```lua
RotateTextures(radians: number, x: number, y: number)
```
Flags: secret args only when untainted

#### SetAlpha
```lua
SetAlpha(alpha: SingleColorValue)
```
Flags: secret args ok

#### SetAlphaFromBoolean
```lua
SetAlphaFromBoolean(value: bool, alphaIfTrue: SingleColorValue, alphaIfFalse: SingleColorValue)
```
Flags: secret args ok

#### SetAlphaGradient
```lua
SetAlphaGradient(index: number, gradient: Vector2DMixin)
```
Flags: secret args only when untainted

#### SetAttribute
```lua
SetAttribute(attributeName: cstring, value: cstring)
```
Flags: secret for aspect: Enum.SecretAspect.Attributes, secret args only when untainted

#### SetAttributeNoHandler
```lua
SetAttributeNoHandler(attributeName: cstring, value: cstring)
```
Flags: secret for aspect: Enum.SecretAspect.Attributes, secret args only when untainted

#### SetClampRectInsets
```lua
SetClampRectInsets(left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit)
```
Flags: protected, secret args only when untainted

#### SetClampedToScreen
```lua
SetClampedToScreen(clampedToScreen: bool)
```
Flags: no secret args, protected

#### SetClipsChildren
```lua
SetClipsChildren(clipsChildren: bool)
```
Flags: secret args only when untainted

#### SetDontSavePosition
```lua
SetDontSavePosition(dontSave: bool)
```
Flags: secret args only when untainted

#### SetDrawLayerEnabled
```lua
SetDrawLayerEnabled(layer: DrawLayer, isEnabled: bool)
```
Flags: secret args only when untainted

#### SetFixedFrameLevel
```lua
SetFixedFrameLevel(isFixed: bool)
```
Flags: protected, secret args only when untainted

#### SetFixedFrameStrata
```lua
SetFixedFrameStrata(isFixed: bool)
```
Flags: protected, secret args only when untainted

#### SetFlattensRenderLayers
```lua
SetFlattensRenderLayers(flatten: bool)
```
Flags: secret args only when untainted

#### SetFrameLevel
```lua
SetFrameLevel(frameLevel: number)
```
Flags: protected, secret args only when untainted

#### SetFrameStrata
```lua
SetFrameStrata(strata: FrameStrata)
```
Flags: protected, secret args only when untainted

#### SetHighlightLocked
```lua
SetHighlightLocked(locked: bool)
```
Flags: secret args only when untainted

#### SetHitRectInsets
```lua
SetHitRectInsets(left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit)
```
Flags: no secret args, protected

#### SetHyperlinkPropagateToParent
> Enables or disables propagating hyperlink events (ex. OnHyperlinkEnter, OnHyperlinkLeave, OnHyperlinkClick) to this frame's parent.
```lua
SetHyperlinkPropagateToParent(canPropagate: bool)
```
Flags: secret args only when untainted

#### SetHyperlinksEnabled
```lua
SetHyperlinksEnabled(enabled: bool)
```
Flags: no secret args, protected

#### SetID
```lua
SetID(id: number)
```
Flags: secret args ok, protected

#### SetIgnoreParentAlpha
```lua
SetIgnoreParentAlpha(ignore: bool)
```
Flags: secret args only when untainted

#### SetIgnoreParentScale
```lua
SetIgnoreParentScale(ignore: bool)
```
Flags: no secret args, protected

#### SetIgnoringChildrenForBounds
```lua
SetIgnoringChildrenForBounds(ignore: bool)
```
Flags: secret args only when untainted

#### SetIsFrameBuffer
```lua
SetIsFrameBuffer(isFrameBuffer: bool)
```
Flags: no secret args

#### SetMovable
```lua
SetMovable(movable: bool)
```
Flags: secret args only when untainted

#### SetOnUpdateMode
> Changes when OnUpdate scripts are executed for this object.
```lua
SetOnUpdateMode(onUpdateMode: OnUpdateMode)
```
Flags: secret args only when untainted

#### SetPropagateKeyboardInput
```lua
SetPropagateKeyboardInput(propagate: bool)
```
Flags: restricted, secret args only when untainted

#### SetResizable
```lua
SetResizable(resizable: bool)
```
Flags: secret args only when untainted

#### SetResizeBounds
```lua
SetResizeBounds(minWidth: uiUnit, minHeight: uiUnit, maxWidth: uiUnit?, maxHeight: uiUnit?)
```
Flags: secret args only when untainted

#### SetRolesets
> Sets the roleset tags for this frame, used by the UI mode system to gate visibility. Supports comma-separated names to assign multiple rolesets. Pass nil to clear.
```lua
SetRolesets(rolesetsString: cstring?)
```
Flags: protected, secret args only when untainted

#### SetScale
```lua
SetScale(scale: number)
```
Flags: protected, secret args only when untainted

#### SetShown
```lua
SetShown(shown: bool)
```
Flags: protected, secret args only when untainted

#### SetToplevel
```lua
SetToplevel(topLevel: bool)
```
Flags: protected, secret args only when untainted

#### SetUserPlaced
```lua
SetUserPlaced(userPlaced: bool)
```
Flags: secret args only when untainted

#### SetUsingParentLevel
```lua
SetUsingParentLevel(usingParentLevel: bool)
```
Flags: protected, secret args only when untainted

#### SetWindow
```lua
SetWindow(window: SimpleWindow?)
```
Flags: secret args only when untainted

#### Show
```lua
Show()
```
Flags: protected

#### StartMoving
```lua
StartMoving(alwaysStartFromMouse: bool)
```
Flags: protected, secret args only when untainted

#### StartSizing
```lua
StartSizing(resizePoint: FramePoint?, alwaysStartFromMouse: bool)
```
Flags: protected, secret args only when untainted

#### StopMovingOrSizing
```lua
StopMovingOrSizing()
```
Flags: protected

#### UnlockHighlight
```lua
UnlockHighlight()
```

#### UnregisterAllEvents
```lua
UnregisterAllEvents()
```

#### UnregisterEvent
```lua
UnregisterEvent(eventName: cstring) -> registered: bool
```
Flags: secret args only when untainted

## Tables (enums and structures)

### CreateRegionParams (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring? |  |
| `drawLayer` | DrawLayer? |  |
| `templateName` | cstring? |  |
| `subLevel` | number? |  |

### FrameEventCallbackType (CallbackType)

