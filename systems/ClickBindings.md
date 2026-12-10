# ClickBindings (`C_ClickBindings`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ClickBindings.CanSpellBeClickBound(spellID)` | canBeBound | ✅ | ✅ | secret args ok |
| `C_ClickBindings.ExecuteBinding(targetToken, button, modifiers)` |  | ✅ | ✅ | restricted |
| `C_ClickBindings.GetBindingType(button, modifiers)` | type | ✅ | ✅ |  |
| `C_ClickBindings.GetEffectiveInteractionButton(button, modifiers)` | effectiveButton | ✅ | ✅ |  |
| `C_ClickBindings.GetProfileInfo()` | infoVec | ✅ | ✅ |  |
| `C_ClickBindings.GetTutorialShown()` | tutorialShown | ✅ | ✅ |  |
| `C_ClickBindings.ResetCurrentProfile()` |  | ✅ | ✅ | restricted |
| `C_ClickBindings.SetProfileByInfo(infoVec)` |  | ✅ | ✅ | restricted |
| `C_ClickBindings.SetTutorialShown()` |  | ✅ | ✅ |  |

### Signatures

#### C_ClickBindings.CanSpellBeClickBound
```lua
C_ClickBindings.CanSpellBeClickBound(spellID: SpellIdentifier) -> canBeBound: bool
```
Flags: secret args ok

#### C_ClickBindings.ExecuteBinding
```lua
C_ClickBindings.ExecuteBinding(targetToken: cstring, button: cstring, modifiers: number)
```
Flags: restricted, secret args only when untainted

#### C_ClickBindings.GetBindingType
```lua
C_ClickBindings.GetBindingType(button: cstring, modifiers: number) -> type: ClickBindingType
```
Flags: secret args only when untainted

#### C_ClickBindings.GetEffectiveInteractionButton
```lua
C_ClickBindings.GetEffectiveInteractionButton(button: cstring, modifiers: number) -> effectiveButton: cstring
```
Flags: secret args only when untainted

#### C_ClickBindings.GetProfileInfo
```lua
C_ClickBindings.GetProfileInfo() -> infoVec: ClickBindingInfo[]
```

#### C_ClickBindings.GetTutorialShown
```lua
C_ClickBindings.GetTutorialShown() -> tutorialShown: bool
```

#### C_ClickBindings.ResetCurrentProfile
```lua
C_ClickBindings.ResetCurrentProfile()
```
Flags: restricted

#### C_ClickBindings.SetProfileByInfo
```lua
C_ClickBindings.SetProfileByInfo(infoVec: ClickBindingInfo[])
```
Flags: restricted, secret args only when untainted

#### C_ClickBindings.SetTutorialShown
```lua
C_ClickBindings.SetTutorialShown()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CLICKBINDINGS_SET_HIGHLIGHTS_SHOWN` | showHighlights | ✅ | ✅ |  |

