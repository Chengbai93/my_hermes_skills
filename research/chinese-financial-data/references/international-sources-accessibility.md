# International News Source Accessibility from China

Verified 2026-04-30. Status may change over time.

## ✅ WORKS (accessible)

| Source | URL | Notes |
|--------|-----|-------|
| CNN Lite | `https://lite.cnn.com/` | Text-only version. Full articles readable. Best for FOMC, Iran, Pentagon, gold news. |
| Jerusalem Post | `https://www.jpost.com/` | Full site accessible. Use `/middle-east/iran-news` for Iran-specific. JS-heavy; use browser_snapshot. |

## ❌ TIMED OUT / BLOCKED (do not attempt)

| Source | URL | Failure Mode |
|--------|-----|-------------|
| Reuters | `reuters.com` | Page.navigate timeout |
| Bloomberg | `bloomberg.com` | Page.navigate timeout |
| CNBC | `cnbc.com` | Page.navigate timeout |
| AP News | `apnews.com` | Page.navigate timeout |
| BBC | `bbc.com` | Page.navigate timeout |
| The Guardian | `theguardian.com` | Page.navigate timeout |
| Yahoo Finance | `finance.yahoo.com` | Redirects to China-blocked page |
| Kitco | `kitco.com` | Page.navigate timeout |
| Investing.com | `investing.com` | Cloudflare challenge |
| MarketWatch | `marketwatch.com` | Page.navigate timeout |
| Financial Times | `ft.com` | Page.navigate timeout |
| Wikipedia | `en.wikipedia.org` | Intermittent timeout |
| Newsweek | `newsweek.com` | Intermittent timeout |
| Politico | `politico.eu` | Page.navigate timeout |
| Euronews | `euronews.com` | Page.navigate timeout |

## 🛠️ Workaround — Sina Search as Proxy

When you cannot access an international source directly, use Sina Search to find articles that cite or summarize international reporting:

```
https://search.sina.com.cn/search?q=goldman+sachs+gold+2026&tp=news
```

Chinese financial media frequently translate and quote Goldman Sachs, JPMorgan, World Gold Council, and World Bank reports. The Sina search results give enough to extract institutional views even when the original source is blocked.
