# WeatherScript (`C_Weather`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_Weather.GetCurrentWeather()` | info |  |

### Signatures

#### C_Weather.GetCurrentWeather
> C_Weather the outlook is favorable.
```lua
C_Weather.GetCurrentWeather() -> info: WeatherInfo
```

## Events

| Event | Payload | Notes |
|---|---|---|
| `WEATHER_CHANGED` |  | unique |

## Tables (enums and structures)

### WeatherInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | WeatherType | default Clear |
| `intensity` | number |  |

