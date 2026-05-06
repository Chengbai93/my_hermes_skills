# Open-Meteo API Reference

Free weather API, no key required. https://open-meteo.com/

## Base URLs

| Service | URL |
|---------|-----|
| Forecast | `https://api.open-meteo.com/v1/forecast` |
| Geocoding | `https://geocoding-api.open-meteo.com/v1/search` |
| Historical | `https://archive-api.open-meteo.com/v1/archive` |
| Air Quality | `https://air-quality-api.open-meteo.com/v1/air-quality` |

## Forecast Daily Parameters

Comma-separated in `daily=` parameter:

| Parameter | Unit | Description |
|-----------|------|-------------|
| `temperature_2m_max` | °C | Daily max temp |
| `temperature_2m_min` | °C | Daily min temp |
| `apparent_temperature_max` | °C | Daily max feels-like |
| `apparent_temperature_min` | °C | Daily min feels-like |
| `precipitation_sum` | mm | Total precipitation |
| `precipitation_probability_max` | % | Max precip probability |
| `weathercode` | WMO code | Weather condition |
| `wind_speed_10m_max` | km/h | Max wind speed |
| `wind_gusts_10m_max` | km/h | Max wind gusts |
| `sunrise` / `sunset` | ISO | Times |
| `uv_index_max` | 0-11+ | UV index |
| `shortwave_radiation_sum` | MJ/m² | Solar energy |

## Hourly Parameters

Replace `daily=` with `hourly=`. Same parameter naming:
`temperature_2m`, `relative_humidity_2m`, `apparent_temperature`,
`precipitation`, `rain`, `snowfall`, `weathercode`, `cloud_cover`,
`wind_speed_10m`, `wind_direction_10m`, `uv_index`, etc.

## Geocoding

```
GET https://geocoding-api.open-meteo.com/v1/search?name={city}&count=5&language=zh&format=json
```

Returns: `{results: [{id, name, latitude, longitude, country, admin1, ...}]}`

## Date Range

Max 16 days for forecast. Use `start_date` and `end_date` (YYYY-MM-DD).
For historical data (1940-now), use the archive API.

## Common Country Timezones

| Country | timezone |
|---------|----------|
| China | `Asia/Shanghai` |
| Japan | `Asia/Tokyo` |
| US East | `America/New_York` |
| US West | `America/Los_Angeles` |
| UK | `Europe/London` |
