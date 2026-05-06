---
name: weather-forecast
description: >-
  Free weather forecast retrieval using Open-Meteo API and wttr.in. No API key
  required. Supports 3-16 day forecasts, historical data, and global locations
  by coordinates or city name.
category: data-science
triggers:
  - weather
  - forecast
  - 天气
  - 预报
  - temperature
---

# Weather Forecast

Free weather data from two public APIs — **Open-Meteo** (primary, 16-day) and **wttr.in** (quick 3-day, city name).

## Quick Start (Open-Meteo — primary)

Open-Meteo needs latitude/longitude. For Chinese cities, look up coordinates first.

```bash
# 1. Get coordinates (replace with city name)
curl -s "https://geocoding-api.open-meteo.com/v1/search?name=五台山&count=3&language=zh&format=json"

# 2. Get 7-day forecast
curl -s "https://api.open-meteo.com/v1/forecast?latitude=39.05&longitude=113.56&daily=temperature_2m_max,temperature_2m_min,weathercode,precipitation_probability_max,wind_speed_10m_max&timezone=Asia/Shanghai&start_date=2026-05-01&end_date=2026-05-04"
```

**Key parameters:**
| Parameter | Values | Description |
|-----------|--------|-------------|
| `daily` | Comma-sep: `temperature_2m_max`, `temperature_2m_min`, `weathercode`, `precipitation_probability_max`, `wind_speed_10m_max`, `sunrise`, `sunset`, `uv_index_max` | What data to fetch |
| `timezone` | `Asia/Shanghai` for China | Timezone |
| `start_date` / `end_date` | `YYYY-MM-DD` | Date range (max ~16 days) |

## Quick Start (wttr.in — fallback)

Simple 3-day forecast by city name. No coordinates needed.

```bash
# JSON format
curl -s "wttr.in/Shanghai?format=j1"

# Compact one-liner
curl -s "wttr.in/Shanghai?format=%C+%t+%w+%h"
```

**Limitations:** Only returns 3 days of forecast data (today + 2 days).

## WMO Weather Code Mapping (Chinese)

Use this Python dict to decode `weathercode`:

```python
codes = {
    0:'☀️ 晴', 1:'🌤 晴', 2:'🌤 晴间多云', 3:'⛅ 多云',
    45:'🌫 雾', 48:'🌫 雾凇',
    51:'🌦 小毛毛雨', 53:'🌦 毛毛雨', 55:'🌦 大雨毛毛雨',
    56:'🌧 冻毛毛雨', 57:'🌧 冻毛毛雨',
    61:'🌦 小雨', 63:'🌦 中雨', 65:'🌧 大雨',
    66:'🌧 冻雨', 67:'🌧 冻雨',
    71:'❄️ 小雪', 73:'❄️ 中雪', 75:'❄️ 大雪', 77:'❄️ 雪粒',
    80:'🌦 阵雨', 81:'🌦 中阵雨', 82:'🌧 大阵雨',
    85:'❄️ 小阵雪', 86:'❄️ 大阵雪',
    95:'⛈ 雷暴', 96:'⛈ 冰雹雷暴', 99:'⛈ 冰雹雷暴'
}
```

## Recommended Output Format

Present as a compact table with emoji:

```
| 日期 | 天气 | 🌡 温度 | 💨 风速 | 🌧 降水概率 |
|------|:----:|:-------:|:-------:|:----------:|
| 5/1 | ⛅ 多云 | 4~13°C | 14 km/h | 0% |
```

For single-day queries, a compact one-liner with key info works well.

## Reference Files

- `references/open-meteo-api.md` — Full API parameter reference (daily, hourly, geocoding, timezones)

## Pitfalls

1. **wttr.in JSON format limitation**: The `?format=j1` parameter returns only 3 days regardless of `?days=N`. Use Open-Meteo for longer ranges.
2. **wttr.in city name recognition**: Some Chinese locations may not resolve correctly via English names. Try Pinyin or fall back to Open-Meteo with coordinates.
3. **Weather.com / Baidu blocking**: These sites often block automated requests with CAPTCHAs. Prefer the free APIs above.
4. **High altitude locations**: Wutai Mountain (2283m), Lhasa, etc. have large diurnal temperature swings. Always mention min/max range and wind chill.
