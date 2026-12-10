# SplashScreen (`C_SplashScreen`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SplashScreen.AcknowledgeSplash()` |  | ✅ | ✅ |  |
| `C_SplashScreen.CanViewSplashScreen()` | canView | ✅ | ✅ |  |
| `C_SplashScreen.RequestLatestSplashScreen(fromGameMenu)` |  | ✅ | ✅ |  |
| `C_SplashScreen.SendSplashScreenActionLaunchedTelem()` |  | ✅ | ✅ | restricted |
| `C_SplashScreen.SendSplashScreenCloseTelem()` |  | ✅ | ✅ | restricted |

### Signatures

#### C_SplashScreen.AcknowledgeSplash
```lua
C_SplashScreen.AcknowledgeSplash()
```

#### C_SplashScreen.CanViewSplashScreen
```lua
C_SplashScreen.CanViewSplashScreen() -> canView: bool
```

#### C_SplashScreen.RequestLatestSplashScreen
```lua
C_SplashScreen.RequestLatestSplashScreen(fromGameMenu: bool)
```
Flags: secret args only when untainted

#### C_SplashScreen.SendSplashScreenActionLaunchedTelem
```lua
C_SplashScreen.SendSplashScreenActionLaunchedTelem()
```
Flags: restricted

#### C_SplashScreen.SendSplashScreenCloseTelem
```lua
C_SplashScreen.SendSplashScreenCloseTelem()
```
Flags: restricted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `OPEN_SPLASH_SCREEN` | info | ✅ | ✅ |  |

## Tables (enums and structures)

### SplashScreenInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `textureKit` | textureKit |  |
| `minDisplayCharLevel` | number |  |
| `minQuestDisplayLevel` | number |  |
| `soundKitID` | number |  |
| `allianceQuestID` | number? |  |
| `hordeQuestID` | number? |  |
| `header` | string |  |
| `topLeftFeatureTitle` | string |  |
| `topLeftFeatureDesc` | string |  |
| `bottomLeftFeatureTitle` | string |  |
| `bottomLeftFeatureDesc` | string |  |
| `rightFeatureTitle` | string |  |
| `rightFeatureDesc` | string |  |
| `shouldShowQuest` | bool |  |
| `screenType` | SplashScreenType |  |
| `gameMenuRequest` | bool |  |

