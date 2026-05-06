---
name: international-sources-access
description: Access international (non-Chinese) financial markets, gold/oil/forex pricing, and geopolitical news sources from within China's internet environment where most Western sites are blocked by the Great Firewall. Covers accessible workarounds, known-blocked sites, and fallback strategies.
tags: []
related_skills: [chinese-financial-data]
---

# International Sources Access (from within China)

Access international news and financial data from outside China's great firewall. Many major Western sites (Reuters, Bloomberg, Yahoo Finance, BBC, The Guardian, AP News, Wikipedia, etc.) are blocked and will time out. This skill documents which sources work and which do not.

## When to Use

- User asks for gold/silver/oil/forex prices from international markets (London, COMEX, NYMEX)
- User asks for non-Chinese perspective on geopolitical events (Iran war, Fed policy, etc.)
- User wants to compare Chinese financial media coverage with international coverage
- User explicitly requests "非中文消息源 / outside-China sources"

## Sources That WORK (accessible from China)

### 1. CNN Lite (lite.cnn.com) — ✅ Highly Recommended

**Best for**: US politics, Middle East war coverage, Fed/FOMC coverage, Pentagon reporting, breaking news.

```
browser_navigate(url="https://lite.cnn.com/")
```

- Full headlines list on homepage — click any link to read full text
- No JavaScript required, loads fast
- No bot detection
- Covers: Iran war, FOMC/Fed, gold/oil prices context, geopolitics
- CNN's main site (cnn.com) is blocked but lite.cnn.com works

**How to read articles:**
1. Navigate to lite.cnn.com for headline list
2. Click the link (by ref or text) for the desired article
3. The lite version renders clean text with no ads/paywalls

### 2. Jerusalem Post (jpost.com) — ✅ Works

**Best for**: Middle East conflict, Iran updates, Israel-Gaza, Strait of Hormuz, CENTCOM operations.

```
browser_navigate(url="https://www.jpost.com/middle-east/iran-news")
```

- Category pages load with headlines and summaries
- Individual articles may be behind JS-heavy layout — use browser_snapshot() with full=true or browser_console() to extract text
- Some article URLs may 404 if incorrectly guessed; always click from category page

### 3. Sina Finance — International Markets API (hq.sinajs.cn) — ✅ Works (Chinese proxy)

**Best for**: Getting actual price quotes for international markets via non-blocked endpoints.

```bash
# London spot gold (XAU/USD)
curl -sL "https://hq.sinajs.cn/list=hf_XAU" -H "Referer: https://finance.sina.com.cn"

# COMEX gold futures
curl -sL "https://hq.sinajs.cn/list=hf_GC" -H "Referer: https://finance.sina.com.cn"

# COMEX silver
curl -sL "https://hq.sinajs.cn/list=hf_SI" -H "Referer: https://finance.sina.com.cn"

# USD/CNY onshore rate
curl -sL "https://hq.sinajs.cn/list=fx_susdcny" -H "Referer: https://finance.sina.com.cn"

# Shanghai Gold Au(T+D) daily K-line
curl -sL "https://stock.finance.sina.com.cn/futures/api/jsonp.php/.../InnerFuturesNewService.getDailyKLine?symbol=au0&datalen=1"
```

**Parsing:**
- hf_GC/hf_XAU format: `"settle,?,current,open,high,low,time,prev_settle,?,?,?,?,date,name,?"`
- fx_susdcny format: `"time,rate,bid,ask,change_pips,mid,..."`
- Always decode GBK: `iconv -f GBK -t UTF-8` in shell or `.decode('gbk')` in Python

## Sources That ARE BLOCKED — Do Not Attempt

The following sites will time out (CDP command timeout, browser navigation timeout, or connection reset):

| Site | Type | Error pattern |
|------|------|-------------|
| reuters.com | News/Finance | Browser timeout |
| bloomberg.com | Finance | Browser timeout |
| cnbc.com | Finance | Browser timeout |
| finance.yahoo.com | Finance | Redirects to "not available in mainland China" page |
| kitco.com | Gold | Browser timeout |
| investing.com | Finance | Cloudflare "Just a moment..." block |
| bbc.com/news | News | Browser timeout |
| theguardian.com | News | Browser timeout |
| apnews.com | News | Browser timeout |
| politico.eu | News | Browser timeout |
| euronews.com | News | Browser timeout |
| en.wikipedia.org | Reference | Browser timeout |
| marketwatch.com | Finance | Likely blocked |
| ft.com | Finance | Paywall + blocked |
| wsj.com | Finance | Paywall + blocked |

## Workflow for International News/Gold/Geopolitics Research

```
Step 1: Fetch price data from Sina APIs (hf_XAU, hf_GC, hf_SI, fx_susdcny)
Step 2: Read CNN Lite for latest news context (FOMC, Iran, geopolitics)
Step 3: Read Jerusalem Post for Middle East-specific coverage
Step 4: Cross-reference with Chinese sources (chinese-financial-data skill) for domestic angle
Step 5: Compile with source attribution per news item
```

### Required Report Format (for international-vs-Chinese comparison tasks)

When the user asks for non-Chinese sourced analysis, produce a report with:

1. **Sources section** — each source listed with: name, URL, article title, date, author (if available), key quotes/points
2. **Categorization** — what each source covers (gold outlook vs. Iran war vs. Fed policy)
3. **Synthesis** — cross-source analysis and conclusion
4. **Key differences** — note where international coverage differs from Chinese domestic coverage
5. **⚠️ Disclaimer** — "All information sourced from publicly available international media reports"

### Price Data Encoding (Sina API)

```bash
# All in one curl
curl -sL "https://hq.sinajs.cn/list=hf_XAU,hf_GC,hf_SI,fx_susdcny" \
  -H "Referer: https://finance.sina.com.cn" | iconv -f GBK -t UTF-8
```

**XAU/USD (hf_XAU) fields**: settle, ?, current, open, high, low, time, prev_settle, ?, ?, ?, ?, date, "伦敦金（现货黄金）"

**COMEX Gold (hf_GC) fields**: settle, ?, current, open, high, low, time, prev_settle, ?, ?, ?, ?, date, "纽约黄金"

**USD/CNY (fx_susdcny) fields**: time, rate, bid, ask, pips_change, mid_rate, bid_rate, ask_rate, name, change_pct, change_val, change_pips

### Price Calculation

```python
# Convert international gold to RMB/gram
usd_per_oz = 4566.41   # XAU/USD
usd_cny = 6.8369       # USD/CNY
oz_to_gram = 31.1035
rmb_per_gram = usd_per_oz * usd_cny / oz_to_gram
print(f"¥{rmb_per_gram:.2f}/克")

# Calculate change
change_pct = (current - prev_close) / prev_close * 100
```

## Pitfalls

- **DO NOT use delegate_task/subagent** for international source access -- the subagent will also face the same network blocks and will time out (takes 600s). Direct browser_navigate is the correct approach.
- **CNN Lite is fragile** -- it sometimes redirects to error pages. If article URL doesn't work, go back to lite.cnn.com and try clicking a different article.
- **Jerusalem Post JS rendering** -- individual article pages may not render text in the snapshot. Use browser_snapshot(full=true) on the category page instead, or use browser_console() with `document.body.innerText` extractors.
- **Sina API not always available** -- gold futures API returns historical data for au0 (Shanghai gold). The latest entry is the most recent trading day.
- **GBK encoding** -- Sina APIs still return GBK. Always decode with iconv or Python .decode('gbk').
- **Referer header required** -- Sina hq.sinajs.cn needs `Referer: https://finance.sina.com.cn`.
- **Bloomberg/Yahoo/Reuters data** -- if user specifically wants data from these sources, explain they are inaccessible from China's network and offer Sina API alternatives.
- **CNN Lite article URL patterns**: The lite site uses a flat path format `/2026/04/29/politics/story-slug/index.html`. If a URL returns an error page, navigate back to lite.cnn.com and click the article by its text link instead of guessing the URL.
- **FOMC coverage**: The term "FOMC落地" in Chinese means "FOMC决议公布" -- the Fed's interest rate decision announcement. When users ask about this, they want to know whether the Fed meeting outcome is known and what it means for markets. Use CNN Lite for the most recent Fed coverage.

## Reference Files

- `references/session-2026-04-30-key-articles.md` -- Specific articles found and their content patterns from the 2026-04-30 research session (FOMC, Iran war cost, Hormuz blockade, CENTCOM strikes). Contains exact search terms for finding these again.
