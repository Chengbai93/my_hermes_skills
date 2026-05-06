---
name: chinese-financial-data
description: Retrieve real-time and historical data from Chinese financial markets — A-share stock quotes, indices, gold/forex, news, and company announcements. Covers free (API-key-free) data sources, encoding quirks, and parsing patterns.
---

# Chinese Financial Data Retrieval

Fetch data from Chinese financial markets (A股, indices, commodities, forex) using free, no-API-key sources. Chinese data sources have specific quirks: GBK encoding, required HTTP Referer headers, JSONP responses, and encoding-aware data structures.

## When to Use

- User asks for China A-share stock prices, indices (上证, 深证, 沪深300, 科创50, 创业板)
- User asks about why a Chinese stock got ST/*ST designation
- User asks for news, announcements, or earnings data for a Chinese-listed company
- User needs to look up stock codes or financial metrics for Chinese companies
- User asks for gold prices (international + domestic), silver, USD/CNY rates
- User asks for a comprehensive multi-market report on a commodity
- User asks about QDII funds, ETFs (场内/场外), or funds investing in specific foreign markets (韩国, 日本, 美国, etc.)
- User asks to research fund holdings, fund managers, or fund performance

## Tool of choice: `terminal` (curl + python3)

Do NOT use the browser for routine data fetches — Sina Finance and East Money APIs are faster and more reliable than scraping sites.

## ⚠️ IMPORTANT: East Money API Availability

East Money `push2.eastmoney.com` may be COMPLETELY BLOCKED from this environment (returns empty reply). Before attempting East Money, first test connectivity with a quick curl. If it fails, use the **Sina VIP Stock API fallback** below (section 11) which is the most reliable alternative.

If East Money works, use section A-Share Stock Screening below. Otherwise jump to section 11.

## A-Share Stock Screening via East Money API

When the user asks to "find stocks at low volume/sideways" or "screen A-shares by criteria", use the East Money `push2.eastmoney.com` API endpoint:

### API Endpoint

```
GET http://push2.eastmoney.com/api/qt/clist/get
```

### Key Parameters

| Parameter | Description |
|-----------|-------------|
| `pn` | Page number (1-indexed) |
| `pz` | Page size (max ~200 per page) |
| `po` | Sort order: 0=ascending, 1=descending |
| `fid` | Field to sort by (e.g., `f20`=market cap, `f23`=turnover rate) |
| `fs` | Market filter: `m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23,m:0+t:81+s:2048` (all A-shares) |
| `fields` | Comma-separated field codes |

### Field Codes

| Code | Meaning | Type |
|------|---------|------|
| `f2` | Latest price | float |
| `f3` | Change % | float |
| `f5` | Volume (shares) | int |
| `f6` | Turnover amount | float |
| `f9` | PE ratio | float |
| `f12` | Stock code | string |
| `f14` | Stock name | string |
| `f15` | Day high | float |
| `f16` | Day low | float |
| `f17` | Open price | float |
| `f18` | Prev close | float |
| `f20` | Total market cap | int |
| `f23` | Turnover rate % | float |

### Example: Find low-turnover, large-cap stocks

```bash
curl -sL "http://push2.eastmoney.com/api/qt/clist/get?pn=1&pz=200&po=0&np=1&fields=f12,f14,f2,f3,f9,f20,f23&fltt=2&invt=2&fs=m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23,m:0+t:81+s:2048&fid=f23" -H "Referer: https://quote.eastmoney.com"
```

The response is clean JSON (no wrapper):
```json
{"rc":0,"data":{"total":5849,"diff":[{"f12":"600016","f14":"民生银行","f2":3.70,"f3":-1.07,"f23":0.28},...]}}
```

Parse: `data['data']['diff']` is the array of stocks. Each item uses the f-prefixed field codes above.

### Screening Workflow

```
Step 1: Fetch pages 1-5 (pz=200 each) sorted by market cap descending (fid=f20, po=1)
Step 2: Filter in Python: turnover_rate between 0.1-1.2%, mcap > 50亿, price > 0, non-ST names
Step 3: Sort results by turnover rate ascending to find quietest stocks
Step 4: Pick top 8-10 candidates for deep financial analysis
Step 5: For each candidate, use Sina profit table pages to fetch 3 years of revenue/profit/EPS data
```

### Pitfall — NaN values
Some stocks return `"-"` as price (suspended/marginally traded). Filter these out with `if p == "-" or not p: continue`.
ST/*ST stocks have negative f23 (turnover rate) values — filter these out explicitly.
Newly listed stocks (name contains "N" with length <= 5) should also be excluded.

## Data Sources

### 1. Sina Finance — Real-time Quotes (hq.sinajs.cn)

Best for: current prices, index values, daily open/high/low/prev-close.

```bash
# Index codes:
#  sh000001 - 上证指数 (Shanghai Composite)
#  sz399001 - 深证成指 (Shenzhen Component)
#  sz399300 - 沪深300 (CSI 300)
#  sh000688 - 科创50 (STAR 50)
#  sz399006 - 创业板指 (ChiNext)

curl -sL "https://hq.sinajs.cn/list=sh000001,sz399001" \
  -H "Referer: https://finance.sina.com.cn"
```

Response is GBK-encoded JS variable assignments:
```
var hq_str_sh000001="上证指数,open,prev_close,current,high,low,...date,time";
```

**Key parsing steps:**
1. Convert GBK→UTF-8: `iconv -f GBK -t UTF-8` (or Python's `.decode('gbk')`)
2. Split on `="` then `,`
3. Fields: name, open, prev_close, current, high, low, ... date, time

**Required header:** `Referer: https://finance.sina.com.cn` — without this, the API returns an error.

### 2. Sina Finance — Individual Stocks

Stock code format: `sh600759` (Shanghai) or `sz000001` (Shenzhen).

Same API endpoint returns: name, open, prev close, current, high, low, volume, turnover, bid/ask levels, market cap, PE ratio, date, time.

### 3. Precious Metals & Forex Data

Gold, silver, and forex data use the **same `hq.sinajs.cn` infrastructure** as stocks but with different code prefixes.

#### API Codes

| Instrument | Sina Code | Data Source |
|-----------|----------|-------------|
| 伦敦金（现货黄金 XAU/USD） | `hf_XAU` | hq.sinajs.cn |
| COMEX黄金期货 | `hf_GC` | hq.sinajs.cn |
| COMEX白银期货 | `hf_SI` | hq.sinajs.cn |
| 美元/人民币（在岸） | `fx_susdcny` | hq.sinajs.cn |
| 上海黄金 Au(T+D) 日K线 | `au0` (via futures API) | stock.finance.sina.com.cn |

#### Real-time Quotes

```bash
# Get live gold/silver/forex prices in one call
curl -sL "https://hq.sinajs.cn/list=hf_GC,hf_SI,hf_XAU,fx_susdcny" \
  -H "Referer: https://finance.sina.com.cn" | iconv -f GBK -t UTF-8
```

**Response format varies by instrument:**

**COMEX / London gold (`hf_GC`, `hf_SI`, `hf_XAU`):**
```
var hq_str_hf_XAU="latest,prev_close,current,open,high,low,time,...,date,伦敦金（现货黄金）";
```
Fields: latest-trade, prev-close, current, open, high, low, time, bid, ask, ..., date, name

```python
# Parse COMEX gold
parts = line.split('"')[1].split(',')
# hf_GC: [settle?, ?, current, open, high, low, time, bid, ask, ...]
current = parts[2]; open_ = parts[3]; high = parts[4]; low = parts[5]
name = parts[-2]  # e.g. "纽约黄金"
```

**USD/CNY (`fx_susdcny`):**
```
var hq_str_fx_susdcny="time,bid,ask,open,change_pips,prev_close,high,low,latest,在岸人民币,...";
```
Key field: latest at position 8 (0-indexed).

#### Shanghai Gold Au(T+D) Historical Data

The `au0` code on Sina's **futures API** returns Au(T+D) daily K-line data:

```bash
curl -sL "https://stock.finance.sina.com.cn/futures/api/jsonp.php/var%20x=/InnerFuturesNewService.getDailyKLine?symbol=au0" \
  -H "Referer: https://finance.sina.com.cn" | iconv -f GBK -t UTF-8
```

⚠️ **Pitfall — massive response:** This API returns ALL historical data back to 2008 (~500K+ chars) regardless of the `datalen` parameter (which appears to be ignored). You must extract the last entry yourself:

```python
import json, sys
raw = sys.stdin.read()
# Strip JSONP wrapper
json_str = raw[raw.index('['):raw.rindex(']')+1]
data = json.loads(json_str)
latest = data[-1]  # Most recent trading day
# Fields: d=date, o=open, h=high, l=low, c=close, v=volume
print(f"Date: {latest['d']}, Close: {latest['c']}, High: {latest['h']}, Low: {latest['l']}")
```

#### Cross-Market Gold Price Calculation

To convert international gold prices to RMB/gram:

```python
usd_per_oz = 4566.41          # London spot
usd_cny = 6.8369              # USD/CNY rate
oz_to_gram = 31.1035           # 1 troy ounce
rmb_per_gram = usd_per_oz * usd_cny / oz_to_gram
# Result: ~¥1,004/gram (compare to Shanghai Au(T+D) ¥1,012/gram for ~0.8% premium)
```

#### Pitfalls — Gold/Forex Data

- **London spot vs COMEX**: London gold (hf_XAU) is OTC spot; COMEX (hf_GC) is futures. They differ by ~$8-15/oz typically. Use London spot for "current gold price" references, COMEX for futures trading.
- **SGE vs international premium**: Shanghai Gold Exchange Au(T+D) typically trades at a ¥5-15/gram premium over the London-converted price due to import restrictions and capital controls.
- **COMEX `hf_GC` field ordering**: The field positions differ from stock quotes. Field 0 appears to be previous settle, field 2 is current/last, field 3 is open, field 4 is high, field 5 is low.

### 4. East Money Search API — News & Announcements

Best for: finding news articles, ST announcements, financial reports, analyst coverage.

```bash
curl -sL "https://search-api-web.eastmoney.com/search/jsonp?cb=jQuery&param=$(python3 -c 'import json, urllib.parse; print(urllib.parse.quote(json.dumps({
  "uid":"",
  "keyword":"洲际油气 ST",
  "type":["cmsArticleWebOld"],
  "client":"web",
  "clientType":"web",
  "param":{"cmsArticleWebOld":{"searchScope":"default","sort":"default","pageIndex":1,"pageSize":10}}
})))')" -H "User-Agent: Mozilla/5.0"
```

Response is JSONP. Strip the callback wrapper and parse JSON.

## 5. Browser-Based Financial Data Extraction

For detailed financial data (profit tables, balance sheets, ROE, DuPont analysis), use the browser tool on Sina Financial report pages or 10jqka F10. These are JavaScript-heavy pages that curl can't parse.

**Why browser, not curl:** Sina's financial report pages and 10jqka's financial analysis use dynamically loaded tables. The browser tool is the right tool here — the skill's "do NOT use the browser" advice applies to quick quotes, not deep financials.

### Sina Financial Report Pages

**URL patterns:**
```
# Profit statement (利润表)
https://vip.stock.finance.sina.com.cn/corp/go.php/vFD_ProfitStatement/stockid/{code}/ctrl/part/displaytype/4.phtml

# Financial summary (财务摘要)
https://vip.stock.finance.sina.com.cn/corp/go.php/vFD_FinanceSummary/stockid/{code}.phtml

# Balance sheet (资产负债表)
https://vip.stock.finance.sina.com.cn/corp/go.php/vFD_BalanceSheet/stockid/{code}/ctrl/part/displaytype/4.phtml
```

**Extraction method (browser console) — two approaches, try #1 first:**

**Approach #1 — table selector (fast, works on clean pages):**
```javascript
let tables = document.querySelectorAll('table');
let found = [];
for(let t of tables) {
    if(t.innerText.includes('营业收入') || t.innerText.includes('净利润')) {
        found.push(t.innerText);
    }
}
found.join('\\n===\\n');
```

**Approach #2 — body text substring (fallback when #1 returns empty, works on cluttered pages):**
```javascript
// Navigate to year first, then extract the tab-delimited table directly from body text
document.body.innerText.substring(
    document.body.innerText.indexOf('报表日期'),
    document.body.innerText.indexOf('报表日期') + 3000
);
```

**Why both are needed:** Sina financial pages are heavily cluttered with sidebar tables (recently viewed stocks, index data, navigation menus). These sidebars often contain the words '营业收入' or '净利润', causing approach #1 to match the wrong table. Approach #2 finds the actual financial data table by anchoring on the '报表日期' header row, which only appears in the real data table.

**Historical year navigation:** The profit/balance sheet pages show one year at a time with year links near the top. Navigate to prior years using URL patterns:
```
http://money.finance.sina.com.cn/corp/go.php/vFD_ProfitStatement/stockid/{code}/ctrl/{year}/displaytype/4.phtml
http://money.finance.sina.com.cn/corp/go.php/vFD_BalanceSheet/stockid/{code}/ctrl/{year}/displaytype/4.phtml
```
Note: subdomain is `money.` (not `vip.stock.finance.`). Years work back to at least 2016.

**Profit table fields:** 报表日期, 营业总收入, 营业收入, 营业成本, 销售费用, 管理费用, 财务费用, 研发费用, 投资收益, 营业利润, 利润总额, 所得税, 净利润, 归属于母公司所有者的净利润, 基本每股收益

### 10jqka — Company Profile & Background

Best for: company description, controlling shareholder, actual controller, industry classification, main business, product lines.

```
https://basic.10jqka.com.cn/{code}/company.html
```

Extract key info from the page's tables using browser snapshot.

### 10jqka — Financial Indicators & DuPont Analysis

Navigate to `https://emweb.securities.eastmoney.com/PC_HSF10/FinanceAnalysis/Index?type=web&code=SH{code}#lbbx-0`
Or use 10jqka's 财务分析 tab (click `e30` or ref matching '财务分析').

**Key metrics to extract:**

From the DuPont analysis (杜邦分析) section:
- 净资产收益率 (ROE) — both 摊薄 and 加权
- 资产负债率
- 权益乘数
- 总资产收益率
- 销售净利率
- 总资产周转率

From the 指标变动说明 section:
- Key variance items and reasons (e.g., why profit changed, why cash flow changed)

### Sina Search — Alternative News Source (when East Money API is blocked)

If the East Money search API returns blocked/empty, use Sina Search via browser:

```
https://search.sina.com.cn/?q=<keyword>&c=news&range=all
```

Example: navigate browser to `https://search.sina.com.cn/search?q=航天科技 000901&tp=news`

The search results page is clean and parseable via browser_snapshot. Results include article title, source, timestamp, and a short excerpt — enough to identify relevant news about earnings, announcements, and price-move catalysts.

### Sina Search — Institutional View Collection (Commodities)

For multi-market reports (gold, silver, etc.), search Sina News for institutional analysis:

```
https://search.sina.com.cn/search?q={keyword}&tp=news&sort=time
```

Parse results via browser_snapshot. Key excerpt patterns to extract:
- "黄金投资是走还是留" → Goldman Sachs views
- "山东黄金分析师" → analyst forecasts
- "世界黄金协会" → WGC demand data
- "世界银行" → World Bank commodity outlooks
- "申银万国" / "东吴期货" → Chinese brokerage short-term views

### Stock Quote Page — News & Catalysts

The Sina stock page `https://finance.sina.com.cn/realstock/company/sh{code}/nc.shtml` contains an **信息地雷** section that lists recent announcements — click through these for details on:
- Earnings dates (拟披露年报/季报)
- ST designations (实施其他风险警示)
- Share transfers (国有股份划转)
- New business approvals (碳排放权交易获批)

## 6. Stock Analysis Pipeline

When the user asks for stock analysis, follow this workflow in order:

```
Step 1: Real-time quote (hq.sinajs.cn) — check price, PE, PB, market cap
Step 2: Financial summary (browser → Sina profit table) — revenue, profit, EPS over 3+ years
Step 3: Key indicators (browser → 10jqka/EM) — ROE, asset-liability ratio, DuPont
Step 4: Company profile (browser → 10jqka) — controlling shareholder, industry, business lines
Step 5: News & catalysts (browser → Sina info-radar section) — recent announcements
Step 6: Synthesis — pros/cons, rating, valuation assessment, actionability
```

### 💡 Cyclical & Loss-Making Company Analysis

When a company has **negative EPS** (PE is N/A), the standard pipeline above needs adjustments:

**1. Valuation switches from PE to PB**
- PB = market cap / 归母股东权益 (not total equity — use 归属于母公司股东权益)
- Market cap = 总股本(总股本 from 注册资金 area on 10jqka) × current price
- PB < 1.0 = below book value (potential value trap for cyclicals)
- For cyclical bottoms, PB of 1.0-2.0x is typical; PB above 3x when loss-making is expensive

**2. Multi-year profit trend over 4-5 years (not 3)**
- Extend the history back to the last peak: for solar/commodity cyclicals, go back to 2022
- This shows the full cycle amplitude:
  ```
  | 2022 | +257亿 (peak) | EPS 5.71 |
  | 2023 | +136亿 (decline) | EPS 3.02 |
  | 2024 | -70亿 (loss begins) | EPS -1.58 |
  | 2025 | -96亿 (deep loss) | EPS -2.12 |
  | 2026Q1 | -24亿 (still loss) | EPS -0.54 |
  ```

**3. Quarterly profit decomposition (mandatory for cyclicals)**
Full-year net profit hides Q4 impairment spikes. Break each year into quarters:
```python
# For each year, isolate Q4 from operating quarters
q4_profit = fy_profit - fy_q3_profit  # Full-year minus 9-month cumulative
# If Q4 is much worse than Q1-Q3 average → likely asset impairments
# If all quarters are consistently negative → structural operating loss
```
- **Operating loss pattern**: Q1=Q2=Q3=Q4 all negative and similar magnitude → ongoing business problem
- **Impairment pattern**: Q1-Q3 moderate loss, Q4 massive loss → year-end asset write-downs, less persistent

**4. Balance sheet health check**
Key ratios to extract for loss-making cyclicals:
- **资产负债率**: >70% is dangerous when losses are ongoing (利息支出 eats cash)
- **有息负债估算**: 短期借款 + 长期借款 + 应付债券 = total debt burden
- **利息支出**: from 财务费用 in profit table
- **货币资金 vs 短期借款**: if cash < short-term debt, liquidity risk is real
- **固定资产**: for cyclicals, massive fixed assets (硅料厂, 光伏产线) + losses = imminent impairment risk
- **应收账款**: check for bad debt risk when customers are also suffering

**5. Convertible bond distress check**
Search for 可转债 (convertible bonds) issued by the company. Key red flag:
```
股价连续30天低于转股价70% → 触发回售条款 (put option)
```
This means bondholders can demand early repayment — a cash drain when the company can least afford it.
Check news for terms like "可选择回售" or "回售公告".

**6. Scenario analysis framework**
Always present 3 scenarios for cyclical turnarounds:
```
情景一（乐观）：行业X年H2反转 → target price range
情景二（中性）：行业X年复苏 → price range
情景三（悲观）：行业持续低迷 → downside risk
```
- Identify the single most important **trigger indicator** for the cyclical turn (e.g., polysilicon price, PV installation data, inventory destocking signs)
- The user's task is watching that trigger, not predicting it

**Format for the final analysis (user-tested, no corrections needed):**
- Company overview table (name, code, industry, controller, market cap)
- Financial trend table (3+ years of revenue, profit, EPS, YoY%)
- Key metrics (PE, PB, ROE, debt ratio, turnover)
- Pros (bullet points, ✅)
- Cons/risks (bullet points, ❌)
- Rating system (1-5 stars per dimension)
- Actionable recommendation (持有/建仓/回避 with reasoning)
- ⚠️ Disclaimer

### Stock Screening Report Template (缩量横盘筛选)

When the user asks to find "stocks at low positions with low volume/sideways trading", compile a report using this format:

```markdown
# 低位缩量横盘 A股筛选报告

> 筛选条件：换手率X%~X% | 总市值＞X亿 | 非ST | 排除新股
> 数据采集时间：{date}

---

## 一、精选标的总览

| # | 名称 | 代码 | 行业 | 现价 | 换手率 | PE | 总市值 |
|---|------|------|------|------|--------|-----|--------|

## 二、近三年财务数据明细

| 名称 | 代码 | 2023营收 | 2024营收 | 2025营收 | 2023利润 | 2024利润 | 2025利润 | 23EPS | 24EPS | 25EPS |

## 三、综合评估

| 排名 | 名称 | 核心逻辑 | 建议 |
|------|------|---------|------|
| ⭐⭐⭐⭐ | {Name} | {brief thesis} | ✅ {entry range} |
| ⭐⭐⭐ | {Name} | {brief thesis} | ✅ {entry range} |
| ⚠️ | {Name} | {risk summary} | ⚠️ wait |
| ❌ | {Name} | {fatal flaw} | ❌ avoid |

> 免责声明：以上分析基于公开市场数据，不构成投资建议。
```

```markdown
## {Stock Name}（{Code}）基本面与可操作性分析

---

### 📋 公司概况

| 项目 | 内容 |
|------|------|
| 行业 | 所属行业 |
| 主营业务 | 核心业务线 |
| 控股股东 | X（持股X%） |
| 实控人 | 最终实控人 |
| 上市日期 | / 总股本 / 流通股本 |
| 总市值 | X亿 |

### 📊 当前行情

| 指标 | 数值 |
|------|------|
| 今日收盘 | X元（±X%） |
| PE（TTM/MRQ） | X倍 |
| PB | X倍 |
| 换手率 | X% |
| 成交量 / 成交额 | X手 / X亿 |

### 📈 财务全景

#### 利润趋势（归母净利润）

| 年份 | 归母净利润 | 同比增长 | EPS |
|------|-----------|---------|-----|
| 2022 | X亿 | — | X |
| 2023 | X亿 | +X% | X |
| 2024 | X亿 | +X% | X |
| 最新报告期 | X亿 | +X% | X |

#### 关键财务指标

- ROE: X%
- 资产负债率: X%
- 销售毛利率: X%
- 销售净利率: X%
- 经营现金流: X亿

#### 资产负债表结构

```
总资产: X亿
├── 流动资产: X亿
└── 非流动资产: X亿
总负债: X亿 (负债率X%)
净资产: X亿
```

### ✅ 核心看点（利好）

- Bullet points with specific data
- Include industry tailwinds, competitive advantages

### ❌ 风险/隐忧

- Bullet points with specific concerns
- Include valuation, liquidity, structural risks

### 🎯 操作建议

| 维度 | 评分（1-5） |
|------|-----------|
| 赛道前景 | ⭐⭐⭐ |
| 股东背景 | ⭐⭐⭐ |
| 业绩增长 | ⭐⭐⭐ |
| 估值吸引力 | ⭐⭐⭐ |
| 综合推荐 | ⭐⭐⭐ |

- 已持有: specific advice
- 考虑建仓: specific entry/exit strategy
- 观望: scenario for re-entry

> ⚠️ 免责声明：以上分析基于公开数据，不构成投资建议。
```

## 7. Stock Screening via East Money Push2 API

Screen A-share stocks by criteria (turnover rate, market cap, PE, price change) using the East Money `push2.eastmoney.com` API. This is useful for finding low-volume sideways stocks, high-turnover momentum stocks, or any custom screen.

### API Endpoint

```bash
# Base URL
http://push2.eastmoney.com/api/qt/clist/get

# Required params:
#   pn=1              — page number
#   pz=200            — page size (max 200 per page)
#   po=1              — sort order (1=descending, 0=ascending)
#   np=1              — no pagination flag
#   fltt=2            — format flag
#   invt=2            — investment type
#   fs=m:0+t:6,...    — market filter (see below)
#   fid=f23           — sort field ID
#   fields=f12,f14,...— fields to return

# Market filter strings (fs param):
#   m:0+t:6   — Shanghai A
#   m:0+t:80  — Shanghai STAR (科创板)
#   m:1+t:2   — Shenzhen A
#   m:1+t:23  — Shenzhen GEM (创业板)
#   m:0+t:81  — Beijing
#   Combine with +s:2048 — exclude ST
```

### Field Codes

| Code | Meaning | Notes |
|------|---------|-------|
| f2 | Current price | "-" if suspended |
| f3 | Change % | +/- percentage |
| f5 | Volume (shares) | Raw number |
| f6 | Turnover amount | In yuan |
| f7 | Amplitude % | Intraday range |
| f9 | PE ratio | TTM if available |
| f12 | Stock code | 6-digit |
| f14 | Stock name | Chinese name |
| f15 | High price | Day high |
| f16 | Low price | Day low |
| f17 | Open price | Day open |
| f18 | Prev close | Yesterday close |
| f20 | Total market cap | In yuan |
| f23 | Turnover rate % | Circulating-based |

### Screening Recipes

**Recipe 1: Low-turnover large-cap stocks (低位缩量横盘)**

```bash
# Sort by turnover rate ascending (po=0, fid=f23)
curl -sL "http://push2.eastmoney.com/api/qt/clist/get?pn=1&pz=200&po=0&np=1&fltt=2&invt=2&fs=m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23,m:0+t:81+s:2048&fid=f23&fields=f12,f14,f2,f3,f9,f20,f23" -H "Referer: https://quote.eastmoney.com"
```

Post-process in Python:
```python
# Filter criteria:
# • turnover rate 0.1% ~ 1.2% (above 0.1% = not illiquid, below 1.2% = low activity)
# • market cap > 50亿 (avoid penny stocks)
# • non-ST (already excluded via +s:2048)
# • price > 0 (not suspended)
for s in items:
    tr = float(s.get('f23', 0))
    mc = float(s.get('f20', 0))
    price = s.get('f2', '-')
    name = s.get('f14', '')
    if price == '-' or tr <= 0 or tr > 1.2 or mc < 5000000000: continue
    if name.startswith('*') or name.startswith('ST'): continue
```

**Recipe 2: Multiple pages for comprehensive scan**

```bash
# Loop pages 1-5 to get ~1000 candidates
for page in 1 2 3 4 5; do
  curl -sL "http://push2.eastmoney.com/api/qt/clist/get?pn=$page&pz=200&po=1&np=1&fltt=2&invt=2&fs=m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23,m:0+t:81+s:2048&fid=f20&fields=f12,f14,f2,f3,f9,f20,f23" -H "Referer: https://quote.eastmoney.com"
done
```

### Pitfalls

- **Turnover rate can be negative** for ST stocks or suspended stocks — filter for `f23 > 0`
- **f2 = "-"** means stock is suspended — skip these
- **Rate limiting**: The API is fast but don't spam >10 concurrent calls
- **No historical screening** — this only returns TODAY's data. For historical patterns, stack multiple days of results
- **Hidden ST**: The `+s:2048` filter excludes most but not all ST/*ST. Always double-check name prefix.

### After Screening: Deep Dive

Once candidates are identified, use the **Stock Analysis Pipeline** (section 6) to do full financial analysis on each candidate:

```python
# For each candidate stock code:
# 1. Fetch real-time quote via Sina
# 2. Navigate browser to Sina profit statement for 3 years
# 3. Extract: 营业总收入, 归母净利润, EPS
# 4. Check balance sheet for 资产总计, 负债率
# 5. Cross-reference with latest news
# 6. Compile comparison table
```

### Key Screening Checks (from experience)

When analyzing low-turnover candidates, always check these red flags:

1. **Q4 losses**: If quarterly data shows Q4 consistently losing money (e.g., 协鑫能科 2024Q4 -1.17亿, 2025Q4 -3.58亿), this suggests year-end write-offs or seasonal structure issues.
2. **投资收ovip（投资收益）dominance**: If 投资收益 > 归母净利润 for any year, the core business is not self-sustaining.
3. **Shareholder count explosion**: If 股东户数 increased 100%+ in one quarter while price is falling, it signals distribution (大户派发 to 散户接盘).
4. **Main force outflow**: Check 主力净流入 trends across 5/10/20-day windows via Sina stock page data.

### See Also

- See `references/stock-screening-field-mapping.md` for quick reference of all f-codes
- See `references/cyclical-company-analysis-tongwei.md` for a worked example of loss-making cyclical company analysis (quarterly decomposition, PB valuation, convertible bond distress, scenario framework)
- Stock Analysis Pipeline in section 6 below for the deep-dive workflow

## 8. Multi-Market Data Aggregation & Report Generation

When the user asks for a comprehensive report on a market/commodity (not just a stock), use this pipeline:

```
Step 1: Fetch real-time prices from all relevant markets (one curl call)
Step 2: Retrieve historical trend data (K-line API for price context)
Step 3: Search for news & institutional views (Sina Search + International sources via browser)
Step 4: Compile structured markdown report
Step 5: Save to user-specified path
Step 6: Send digest via WeChat if requested
```

When the user specifically requests "non-Chinese" or "international" sources for a research report (e.g., gold + geopolitics), use this two-pronged approach:

**Chinese domestic sources** (Sina Search, 10jqka, Sina quote API) — for price data and domestic institutional views.

**International sources accessible from China** (verified working as of 2026-04):
- `lite.cnn.com` — CNN's text-only version. Full articles accessible. Use for: FOMC/Powell coverage, Iran/Middle East war reporting, Pentagon/policy news.
- `www.jpost.com` — Jerusalem Post. Use for: Iran conflict, Middle East military analysis, CENTCOM operations. Some articles may be behind JS-dependent rendering; use browser_snapshot.
- `www.newsweek.com` — Works intermittently. Use as fallback.
- `en.wikipedia.org` — May time out from China. Use as last resort for conflict timelines.

**Blocked/timed-out sites (do not attempt):** reuters.com, bloomberg.com, cnbc.com, apnews.com, bbc.com, theguardian.com, kitco.com, investing.com, finance.yahoo.com, marketwatch.com, ft.com — all either redirect to China-based versions, hit Cloudflare, or time out.

**Workflow for international source collection:**
1. Load CNN Lite homepage: `browser_navigate("https://lite.cnn.com/")`
2. Scan headlines for relevant topics: Iran, FOMC, gold, oil, Powell, Middle East
3. Click article links to read full text; extract key quotes, data, and timestamps
4. For Iran-specific: load Jerusalem Post Iran page: `browser_navigate("https://www.jpost.com/middle-east/iran-news")` — scan headlines for CENTCOM, blockade, sanctions
5. Compile sources with: source name, article title, publication date, author, key excerpts
6. Structure findings by topic (gold outlook vs. Iran war direction)

**Important:** International financial sites aggressively block programmatic access. The CNN Lite text-only version is the single most reliable source. Do not waste time attempting to load Reuters, Bloomberg, or Yahoo Finance from within China. If a source page times out after 30+ seconds, skip and note the blockage in your report.

### Commodity Report Template

```markdown
# {Commodity} 价格汇总报告

> 数据采集时间：{timestamp}

---

## 一、各市场现价

### 1. 国际现货 {name}（{ticker}）
| 指标 | 数值 |
|------|------|
| 最新价格 | **$X.XX** |
| 日内最高/最低 | $X.XX / $X.XX |
| 日内涨跌 | ±X.XX (±X%) |

### 2. {Futures Market}（{ticker}）
| 指标 | 数值 |
|------|------|

### 3. 国内 {market}（{code}）
| 指标 | 数值 |
|------|------|

### 4. 汇率参考
...

---

## 二、近期走势概况

| 时间节点 | 价格 | 事件 |
|----------|------|------|
| YYYY-MM | X | 原因 |

---

## 三、机构观点汇总

### 🏦 {机构名称}
- 观点：...
- 来源：...
- 理由：...

---

## 四、综合操作建议

### 短期（1~3个月）
### 中期（3~12个月）
### 长期（1年以上）

---

### ⚠️ 风险提示
...
> 以上数据来源于公开信息，不构成投资建议。
```

### Multi-Market WeChat Digest Pattern

When pushing a report to WeChat, use this proven compact format:

```
📊 {标题} — {日期}

━━━━━━━━━━━━━━━━

🔶 **{市场1}**
$X.XX  ({±X%})
高 $X / 低 $X

🔶 **{市场2}**
$X.XX
...

━━━━━━━━━━━━━━━━

📈 **年内走势**
• 年初: $X
• 高点: $X（{时间}）
• 当前: $X（较高点回撤X%）

━━━━━━━━━━━━━━━━

🏦 **机构观点摘要**

✅ **{机构}**：看多/看空观点
⚠️ **{机构}**：风险提示

━━━━━━━━━━━━━━━━

🎯 **操作建议**
• 短期：...
• 中期：...
• 长期：...

━━━━━━━━━━━━━━━━

⚠️ 以上不构成投资建议。
完整报告：{file_path}
```

### International Perspectives Report Template (dual-source report)

When the user asks for "non-Chinese sources" or "international perspective" on a topic (gold + Iran war, etc.), compile this dual-source format:

```markdown
# 国际视角：{Topic A}与{Topic B}报告

> 数据来源：CNN、Jerusalem Post、{other accessible sources}
> 报告时间：{date}
> ⚠️ 本报告所有信息均来自境外消息源（非中文媒体）

---

## 一、消息源及核心内容汇总

### 📰 消息源 1：CNN — {Headline}

**发布日期**：{date}
**作者**：{author}
**核心内容**：

- Bullet points of key facts
- Policy decisions, data points, quotes
- {Impact on topic}: ✅/❌/⚠️

(Repeat for each source: CNN, Jerusalem Post, etc.)

---

## 二、综合走势分析

### {Topic A} 走势判定

```
短期（1-3个月）：{bearish/neutral/bullish}
  ├─ Factor 1
  ├─ Factor 2
  └─ Factor 3

中期（3-12个月）：{view}
长期（1年+）：{view}
```

### {Topic B} 走向判定

| 情景 | 概率 | 判断 |
|------|------|------|
| 情景一：{Scenario} | ⭐⭐⭐⭐⭐ | {key reasoning} |
| 情景二：{Scenario} | ⭐⭐⭐⭐ | {key reasoning} |

---

## 三、操作建议（国际视角）

| 时间维度 | 建议 | 核心逻辑 |
|---------|------|---------|
| {period} | ✅/⚠️/❌ {action} | {logic} |

### 关键事件日历

| 时间 | 事件 | 重要性 |
|------|------|--------|
| {date} | {event} | ⭐⭐⭐⭐⭐ |

---

> ⚠️ 免责声明：本报告所有信息来源于公开的境外媒体报道，不构成投资建议。
```

When creating dual-source reports:
1. First gather price/market data from Chinese sources (Sina API) since those are more reliable
2. Then load international sources for policy/geopolitical context
3. Present Chinese and international sources side-by-side in the same report
4. The WeChat digest should highlight what the international sources say DIFFERENTLY from Chinese sources

## 8. Daily Portfolio Monitoring (持仓日报 Cron Job)

### When to Use This Pattern

- User asks to set up daily automated analysis of their brokerage portfolio
- User has an xls export from their broker with holdings data
- User wants daily WeChat summary of portfolio P&L with stock analysis

### Workflow Overview

This pattern combines three components:

```
Cron Job (17:00 daily)
  │
  ├─ script: parse_portfolio.py  →  parses brokerage xls → structured output
  │
  ├─ Skill: chinese-financial-data  →  fetches Sina quotes, company profiles
  │
  ├─ Report: {date}_分析.md  →  saved to workdir
  │
  └─ WeChat Push: send_message  →  digest to user's WeChat
```

### Step 1: Brokerage XLS Parsing Script

Place a parsing script at `~/.hermes/scripts/parse_portfolio.py`. The script reads the latest `*我的持仓.xls` file from a configured directory (default `/home/james/code/cclist/`), decodes GBK, and outputs structured pipe-delimited key=value data.

See `references/portfolio-xls-schema.md` for the complete column schema.

To make the script available in the skill, save it under the skill's scripts dir:
```
skill_manage(action='write_file', name='chinese-financial-data',
  file_path='scripts/parse_portfolio.py', file_content='...')
```

### Step 2: Create the Cron Job

```bash
hermes cronjob create \
  --name "每日持仓分析与推送" \
  --schedule "0 17 * * *" \
  --script parse_portfolio.py \
  --skills chinese-financial-data \
  --workdir /home/james/code/cclist \
  --deliver local \
  --prompt "..."  # see below
```

**Key parameters:**
- `--script parse_portfolio.py` — must be in `~/.hermes/scripts/`, referenced by filename only (no path)
- `--skills chinese-financial-data` — loads the analysis skill
- `--workdir /home/james/code/cclist` — directory with the xls files and output location
- `--deliver` — **IMPORTANT**: `"local"` means save-only, NO push to any messaging platform. To send to WeChat, use `--deliver "weixin:USER_ID@im.wechat"`. See the actual user's WeChat ID in memory under "Daily stock portfolio cron job".
- `--schedule` — use `"0 17 * * 1-5"` for weekdays-only (A-shares don't trade on weekends). Chinese holidays on weekdays are handled naturally: the `parse_portfolio.py` script won't find an xls file and will exit.

**Schedule note:** Always use `0 17 * * 1-5` (Mon-Fri) for A-share portfolio cron jobs, not `0 17 * * *` (every day). Non-trading days produce stale data and unnecessary runs.

**Prompt structure** (the actual analysis instructions sent to the agent each run):
1. Parse script output (auto-injected into context) to get stock list
2. Fetch real-time quotes via Sina API for all stocks (one curl call with all codes)
3. For top 3 holdings by market value, fetch company profile via browser (10jqka)
4. Compile analysis in the daily report format (see below)
5. Save report to `/home/james/code/cclist/{DATE}_分析.md`
6. Send WeChat digest to `weixin:...@im.wechat`

### Step 3: Real-time Quote Fetch in Cron

Use one curl call for all stocks to avoid rate limits:
```bash
# Build comma-separated list: sh601398,sz002714,...
curl -sL "https://hq.sinajs.cn/list=sh601398,sz002714,..." \
  -H "Referer: https://finance.sina.com.cn" \
  | iconv -f GBK -t UTF-8
```

Parse each `hq_str_XXXX="..."` line:
```python
parts = line.split('"')[1].split(',')
name=parts[0]; open=parts[1]; prev_close=parts[2]; current=parts[3]
high=parts[4]; low=parts[5]; volume=int(parts[8]); turnover=float(parts[9])
change = (float(current) - float(prev_close)) / float(prev_close) * 100
```

### Step 4: Daily Report Format

Save as `{DATE}_分析.md`. Use this proven template:

```markdown
# 持仓日报 - YYYY-MM-DD

---

## 📊 组合概览

| 指标 | 数值 |
|------|------|
| 总成本 | X 元 |
| 总市值 | X 元 |
| 浮动盈亏 | X 元（±X%） |
| 持仓数量 | X 只（含 X 只 ETF） |

## 📋 持仓明细

| 序号 | 名称 | 代码 | 持仓 | 成本价 | 现价 | 今日涨跌 | 浮盈/亏 | 盈亏% |
|------|------|------|------|--------|------|----------|---------|-------|
| 1 | XXX | XXXXXX | X股 | X.XX | X.XX | ±X% | ±X | ±X% |

> 📌 今日涨跌 = (Sina当前价 - 昨收) / 昨收 × 100%

## 📈 重点个股分析（前3大持仓 + 当日异动）

### 🏦 [股票名称]（代码）
- 公司背景（1行）
- 当日行情分析（今开→收盘，日内区间，成交量）
- 基本面简评
- 建议

## 💰 盈亏贡献榜

按浮盈金额排序 Top 3 盈利 / Top 3 亏损

## 🎯 今日总结与明日策略
```

### Step 5: WeChat Push

Use the `send_message` tool directly within the cron prompt:

```
send_message(
  target="weixin:o9cq8014LlYI_cgG58VDQSxyTqfg@im.wechat",
  message="精简版报告文本..."
)
```

**WeChat message format** (proven — concise, emoji-rich, single-column):
- Start with header line: `📊 持仓日报 YYYY-MM-DD`
- Brief summary: total MV + floating P/L
- Table of all holdings with % change and emoji direction indicators
- Key highlights (top movers, biggest gainer/losers)
- Tomorrow's watchlist (3 bullet points max)
- Disclaimer line

### Cron Job Pitfalls

- **Script path**: Cron job `--script` parameter takes only the filename, relative to `~/.hermes/scripts/`. Using an absolute path or `./` prefix causes an error.
- **File naming**: Brokerage xls must match `*我的持仓.xls` glob pattern. If renamed or different date format, adjust the script.
- **Non-trading days**: If run on weekends/holidays, the Sina quote data will be stale (last trading day's close). Report should note "今日为非交易日".
- **Browser timeout**: Sina financial report pages and 10jqka may time out under load. For cron jobs, prioritize Sina quote API (lightweight) and only browser for top 1-2 holdings.
- **WeChat deliverability**: If WeChat message fails, check that the send_message target is correct. The error will show in cron job status.
- **WeChat rate limiting**: `send_message` to WeChat has a rate limit (~1 message per 30-60s). If multiple sends fail with `rate limited`, wait 30s+ between retries or consolidate into a single digest. The cron job should emit one concise message, not sequence several. Sending the same message twice in quick succession also triggers the limit — check `last_delivery_error` before retrying.
- **Run immediate test**: After creating the cron job, run with `hermes cronjob run --job-id <id>` to verify it works, then check for the output file in the workdir.

## 9. Analysis Code Snippets

### Parse Sina stock quote
```bash
curl -sL "https://hq.sinajs.cn/list=sh600517" -H "Referer: https://finance.sina.com.cn" 2>/dev/null | iconv -f GBK -t UTF-8 | python3 -c "
import sys
line = sys.stdin.read().strip()
parts = line.split('\"')[1].split(',')
name=parts[0]; o=float(parts[1]); pc=float(parts[2]); c=float(parts[3])
h=float(parts[4]); l=float(parts[5])
vol=int(parts[8]); amt=float(parts[9]); dt=parts[30]; tm=parts[31]
chg=c-pc; pct=(chg/pc)*100
print(f'{name} ({code})')
print(f'时间: {dt} {tm}')
print(f'最新: {c:.2f}  涨跌: {chg:+.2f} ({pct:+.2f}%)')
print(f'今开: {o:.2f}  昨收: {pc:.2f}  最高: {h:.2f}  最低: {l:.2f}')
print(f'成交量: {vol/10000:.2f}万手  成交额: {amt/100000000:.2f}亿')
"
```

### Calculate TTM PE
```python
# TTM = (latest FY net profit - same-period-last-year + current-period)
# Example: 2024FY profit - 2024Q3 profit + 2025Q3 profit = TTM
ttm_profit = fy2024_profit - fy2024_q3_profit + fy2025_q3_profit
ttm_eps = ttm_profit / total_shares
ttm_pe = current_price / ttm_eps
```

### IPO-Specific Analysis

Newly IPO'd stocks (上市不到2年) require extra analysis steps:

1. **Distinguish total shares vs circulating shares**: Total shares includes locked-up strategic/founding shares. Circulating shares may be only 5-15% of total.
   ```python
   free_float_pct = circulating_shares / total_shares * 100
   # free_float_pct < 20% means thin trading and high volatility risk at lockup expiry
   ```

2. **Check lockup expiry timeline**: IPO strategic investors and founding shareholders have lockup periods (typically 6-12 months for PE/VC, 36 months for controlling shareholders). Search for lockup schedule in IPO prospectus or recent announcements.

3. **Compare current price vs IPO issue price**: If current price is 2x+ the issue price, early investors have substantial profit-taking incentive at lockup expiry.

4. **Beware of PE distortion**: PE for newly listed stocks may be calculated on a different share base (only circulating) vs total. Always calculate EPS using total shares.

5. **Financial data for pre-IPO periods**: For companies that reorganized pre-IPO (like 华电新能), old-period data may show "—" or may not be comparable.

### PE Metric: MRQ vs TTM

Different Chinese financial sites use different PE metrics:
- **市盈率MRQ** (Most Recent Quarter) — EPS based on the most recent single quarter × 4 (simple annualization). Can be misleading if the quarter is unusually good/bad.
- **市盈率TTM** (Trailing Twelve Months) — EPS based on the sum of the latest 4 reported quarters. More reliable.

Sina shows whichever is available. For newly listed stocks, only MRQ may be shown. Always validate by calculating TTM yourself:

```python
ttm_profit = fy2024_profit - fy2024_q3_profit + fy2025_q3_profit
ttm_eps = ttm_profit / total_shares
ttm_pe = current_price / ttm_eps
```

### ROE Annualization

The 杜邦分析 on 10jqka shows **quarterly ROE**, not annualized. For the period "2026-03-31" (Q1 only), ROE of 1.52% (摊薄) or 1.74% (加权) is just one quarter.
- To annualize: multiply quarterly ROE by ~4 (rough approximation)
- Or look at full-year data periods (2025-12-31) for true annual ROE

### Cash Flow Quality

Always check 经营现金流 alongside net profit. Known examples:
- 国网英大 had profit of 22.33亿 but operating cash flow of -19.41亿 — a red flag that profit was driven by financial asset gains (unrealized/fair value)
- 华电新能 had high 应收账款 (493亿) indicating customer payment delays common in the subsidy-dependent renewables sector

### Investment Income Red Flag

Compare 营业利润 (operating profit) to 投资收益 (investment income) for ANY company, not just financial ones. A consistent rule: if 投资收益 > 归母净利润 and 营业利润 < 投资收益, the core business is unprofitable. Example: 航天科技 (an industrial company) had 2025 FY net profit of 0.70亿 but 投资收益 of 1.21亿 — meaning the core operating business was actually losing ~0.5亿.

### 指标变动说明 (Variance Notes) — Gold Mine

The 指标变动说明 section on 10jqka's financial analysis page is the single most valuable section. It explains WHY numbers changed:
- "资本市场波动影响金融产品处置收益和市值变化" → profit from market gains, not core business
- "基建及技改工程转固" → new assets coming online
- "受消纳情况和分时电价影响，收入增长受限" → demand/price headwinds

Extract it from the page body text at its natural location.

## 10. Pitfalls

- **GBK encoding**: Sina API returns GBK-encoded Chinese. Always decode. `iconv -f GBK -t UTF-8` or Python `response.decode('gbk')`. If you don't do this, stock names render as garbled text (乱码).
- **Referer header required**: Sina hq.sinajs.cn blocks requests without `Referer: https://finance.sina.com.cn`. Missing this returns empty/error response.
- **JSONP wrapper**: East Money wraps JSON in `jQuery({...})`. Strip `jQuery(` and trailing `)` before parsing.
- **Stock code prefixes**: Shanghai stocks use `sh` prefix, Shenzhen use `sz`. Wrong prefix → no data.
- **Suspension**: Chinese stocks that are ST/*ST may be suspended for 1 day before the ST label takes effect. Check for停牌 (suspension) dates.
- **Daily limit**: ST stocks have 5% daily price limit (not 10%). First ST day often hits limit-down.
- **Browser anti-bot**: Sites like Bloomberg, MarketWatch, Baidu, and Yahoo Finance aggressively block programmatic access. Use the Sina/East Money APIs instead.
- **API calls blocked by user**: The user may block East Money financial API calls (`datacenter.eastmoney.com`). When this happens, fall back to browser-based extraction from Sina/10jqka pages.
- **Investment income masking**: Compare 营业利润 to 投资收益 for any company. If 投资收益 > 归母净利润 and 营业利润 < 投资收益, the core business is unprofitable.
- **Financial profit quality**: Chinese financial companies (金控/信托/证券) may have large 公允价值变动收益 (fair value gains) and 投资收益 that inflate net profit. Always check the 指标变动说明 section to see if profit growth is driven by market volatility.
- **换手率 (turnover rate)**: Below 1% indicates low liquidity. For market cap >300亿, turnover < 0.5% means very thin trading.
- **PE calculation**: Use TTM PE (trailing 12 months) rather than static annual PE. Calculate: TTM Net Profit = latest 4 quarters' net profit.
- **PE metric label confusion**: Sina displays different PE labels depending on the stock. Some show "市盈率TTM" (trailing twelve months), others show "市盈率MRQ" (most recent quarter). For newly listed stocks, MRQ is more common. Calculate TTM yourself for accuracy.
- **ROE displayed is quarterly, not annual**: 10jqka's DuPont analysis shows ROE for the specific reporting period. For Q1 (2026-03-31), ROE=1.52% is ONE QUARTER, not annual. Multiply by 4 for rough annual estimate, or use full-year data periods.
- **Newly IPO'd free float trap**: Stocks like 华电新能 (only 7.7% circulating) have massive lock-up expiry risk. The tiny free float can make the stock volatile, and once 92% of shares unlock, the supply shock can crush the price.
- **IPO issue price comparison**: Always compare current price to the IPO issue price. If the stock is trading 2x+ above issue price and is less than 12 months from IPO, early investors have strong incentive to sell at lockup expiry.
- **Financial diagnosis qualitative summary**: 10jqka provides a text summary of the financial diagnosis (盈利能力维持稳定, 成长能力放缓, etc.). This is useful for quick orientation but sometimes is inconsistent — verify with actual numbers.
- **Asset-heavy company analysis**: For power/utility companies with 70%+ asset-liability ratios, the massive asset base (华电新能: 5347亿) doesn't mean the company is "big" — it means the company is highly leveraged. Focus on equity, earnings power, and ability to service debt.
- **Au(T+D) K-line API returns all history**: The `au0` endpoint on Sina's futures API returns ALL data back to 2008 (~500K chars) regardless of `datalen` parameter. Extract last entry manually from the list.
- **East Money screening API**: The `push2.eastmoney.com` API returns at most 200 items per page regardless of pz parameter. Use pagination (pn=1..5) to cover the full market. Some stocks return `-` for price -- these are suspended or marginally traded. ST stocks have negative turnover rate values. Filter all of these out in Python.
- **East Money rate limiting**: After ~5-10 API calls to `push2.eastmoney.com` within a short window, the API begins returning empty responses. Mitigations: batch calls with pz=200, use Sina VIP Stock API fallback (section 11), cache results.
- **Sina openapi_proxy.php fallback (deprecated)**: The Sina openapi_proxy only returns BJ stocks from this environment. Use the Sina VIP Stock API (section 11) instead for full SH/SZ coverage.
- **International news from China**: CNN Lite (`lite.cnn.com`) and Jerusalem Post (`jpost.com`) are the MOST RELIABLE international news sources accessible from China. Do not waste time on Reuters, Bloomberg, Yahoo Finance, BBC, or Guardian — they all time out or hit Cloudflare. If a site doesn't load within 30 seconds, move on immediately.
- **Q4 loss pattern**: Always check each year's Q4 standalone profit (full-year minus 9-month cumulative). Consecutive Q4 losses suggest year-end write-offs, seasonal revenue recognition, or recurring impairment issues. Example: 协鑫能科 2024Q4 -1.17亿, 2025Q4 -3.58亿. For cyclical companies like 通威股份, Q4 2025 was -42.41亿 (vs Q1-Q3 avg -17.82亿) — indicating massive year-end asset impairment, not just operating loss.
- **PE is N/A for loss-making stocks**: When EPS is negative, the standard PE ratio is meaningless. Switch to PB (市净率) for valuation. For cyclical bottoms, check whether PB has historically bottomed at 1.0-1.5x or 2.0-2.5x for this specific industry. Also calculate market cap via: 总股本 × 当前价 (total shares from 10jqka company profile).
- **Convertible bond distress signal**: When a company has outstanding 可转债 and the stock price stays below 70% of the conversion price for 30+ consecutive days, bondholders can trigger 回售 (put option), forcing the company to repay early. This is a liquidity risk on top of operating losses. Search for "回售公告" or "可选择回售" in recent news.
- **Loss-making cyclical report structure**: For companies in losses, the standard report template needs extra sections: (1) quarterly profit decomposition to separate impairment from operating loss, (2) balance sheet health with debt burden calculation, (3) 3-scenario analysis (optimistic/neutral/pessimistic) tied to a specific trigger indicator, (4) PB-based valuation not PE-based. See section 6's Cyclical & Loss-Making Company Analysis sub-section for the full framework.
- **Shareholder count spike**: A 100%+ increase in 股东户数 with falling prices signals distribution from large holders to retail. Check 股东人数 change from Sina stock page or news. Example: 协鑫能科 had 119% increase in one quarter while price dropped.
- **Complex inline Python with f-strings**: When using `execute_code()` with multi-line shell+python scripts containing f-strings, nested shell quoting causes SyntaxErrors. Workaround: write the Python logic to a temp .py file with `write_file()`, then `terminal("python3 /path/to/script.py")`.
- **QDII ETF premium trap**: QDII ETFs that track surging foreign markets can trade at enormous premiums (10%+) to NAV due to QDII quota exhaustion. The exchange may suspend trading. Never buy at premium >5% — wait for the suspension to lift and the premium to compress. Check the fund page's `交易状态` for `限大额` signs, and check the quote page's `昨收` vs the fund's 单位净值 to calculate the premium.
- **Subagent for international sources**: NEVER use delegate_task/subagent for accessing international websites from China — the subagent faces the same network blocks and will time out after 600s. Always do the work directly with browser_navigate.

## 11. Sina VIP Stock API — Primary Fallback for Stock Screening

When East Money `push2.eastmoney.com` is blocked (empty reply), use the **Sina VIP Stock API** as the primary fallback. This is the most reliable A-share screening API available from this environment.

### API Endpoint

```
GET https://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData
```

### Parameters

| Parameter | Description |
|-----------|-------------|
| `page` | Page number (1-indexed) |
| `num` | Items per page (max 100) |
| `sort` | Field to sort by (e.g., `turnoverratio`, `symbol`, `changepercent`) |
| `asc` | Sort order: 1=ascending, 0=descending |
| `node` | Market: `sh_a` (Shanghai A), `sz_a` (Shenzhen A), `hs_a` (all including BJ) |

### Available Fields

| Field | Meaning | Notes |
|-------|---------|-------|
| `code` | Stock code | 6-digit |
| `name` | Stock name | Chinese |
| `trade` | Current price | String |
| `changepercent` | Change % | Float |
| `per` | PE ratio | Can be negative (loss) |
| `pb` | PB ratio | Float |
| `mktcap` | Market cap | **In 万元 (10,000 yuan)!** |
| `nmc` | Negotiable market cap | In 万元 |
| `turnoverratio` | Turnover rate % | Float |

**⚠️ CRITICAL: mktcap unit is 万元, not 元.** When filtering by market cap, compare against `500000` (50亿 = 500,000万) not `5000000000`.

### Example: Screen stocks by turnover rate

```bash
# Shanghai A shares sorted by turnover ratio ascending (lowest first)
curl -sL "https://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData?page=1&num=100&sort=turnoverratio&asc=1&node=sh_a&symbol=&_s_r_a=init" \
  -H "Referer: https://vip.stock.finance.sina.com.cn" \
  -H "User-Agent: Mozilla/5.0"
```

Response is clean JSON array (no wrapper):
```json
[{"symbol":"sh600000","code":"600000","name":"浦发银行","trade":"9.270","per":6.099,"mktcap":30874512.1041,"turnoverratio":0.23551},...]
```

### Full Screening Workflow (Python)

```python
import urllib.request, json, time

def fetch_sina_page(node, page, num=100, sort='turnoverratio', asc=1):
    url = f"https://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData?page={page}&num={num}&sort={sort}&asc={asc}&node={node}"
    req = urllib.request.Request(url, headers={
        "Referer": "https://vip.stock.finance.sina.com.cn",
        "User-Agent": "Mozilla/5.0"
    })
    resp = urllib.request.urlopen(req, timeout=15)
    return json.loads(resp.read().decode("utf-8").strip())

# Scan SH + SZ for stocks with turnover 1-3%, mcap >= 50亿, PE > 0
all_candidates = []
for node in ["sh_a", "sz_a"]:
    for page in range(1, 31):
        items = fetch_sina_page(node, page)
        if not items: break
        for d in items:
            try:
                tr = float(d.get('turnoverratio', 0) or 0)
                mcap = float(d.get('mktcap', 0) or 0)  # 万元!
                per = float(d.get('per', 0) or 0)
                name = d.get('name', '')
            except: continue
            if 'ST' in name or '*' in name: continue
            if tr < 1 or tr > 3: continue
            if mcap < 500000: continue  # 50亿 = 500,000 万元
            if per <= 0: continue
            all_candidates.append({'code':d['code'],'name':name,'price':d['trade'],
                'pe':per,'mcap_yi':round(mcap/10000,2),'turnover_rate':round(tr,2)})
        # Early stop if turnover exceeds range
        tr_vals = [float(d.get('turnoverratio',0)or 0) for d in items if d.get('turnoverratio')]
        if tr_vals and max(tr_vals) > 3 and min(tr_vals) > 1: break
        time.sleep(0.3)
```

### Differences from East Money API

| Aspect | East Money push2 | Sina VIP Stock API |
|--------|-----------------|-------------------|
| Max per page | 200 | 100 |
| Sorting | Via `fid` param | Via `sort` + `asc` params |
| Market cap unit | 元 (yuan) | 万元 (10,000 yuan) |
| Availability | Often blocked | Reliable |
| Rate limit | Strict (102 error) | Generous (0.3s delay fine) |
| Response format | Clean JSON | Clean JSON (no wrapper) |

### After Screening

Once candidates are identified, use the deep-dive pipeline (section 6):
- Fetch real-time quotes via `hq.sinajs.cn` to verify data
- Get financial statements via Sina browser pages
- Check company profile via 10jqka
- Compile full analysis

## 12. QDII/ETF Fund Research via East Money (天天基金网)

When the user asks about funds (基金, ETF) — especially QDII funds that invest in foreign markets, or funds holding specific foreign stocks — use East Money's 天天基金网 (fund.eastmoney.com) as the primary data source.

### Why Browser, Not API

Unlike A-share stock data, there is no reliable free API for Chinese fund holding data. 天天基金网 renders fund info dynamically. You must use the browser tool:
- Navigate to the fund's page
- Extract holdings via browser_console

### Fund Page URLs

```
# Fund overview (净值, 规模, 类型, 基金经理)
https://fund.eastmoney.com/{CODE}.html

# Fund holdings (基金持仓) — key for finding exposure to specific stocks
https://fundf10.eastmoney.com/ccmx_{CODE}.html
```

**Examples:**
- `https://fund.eastmoney.com/513310.html` — 中韩半导体ETF overview
- `https://fundf10.eastmoney.com/ccmx_513310.html` — its holdings
- `https://fund.eastmoney.com/539002.html` — 建信新兴市场混合 overview
- `https://fundf10.eastmoney.com/ccmx_539002.html` — its holdings

### Extracting Holdings Data

After navigating to the `ccmx_` page, click the "基金持仓" link (use its `ref` from snapshot), then extract the holdings table using browser_console:

```javascript
// Extract holdings table from page body text
document.body.innerText.substring(
    document.body.innerText.indexOf('占净值比例'),
    document.body.innerText.indexOf('占净值比例') + 500
);
```

The response shows a tab-delimited table with these columns:
```
序号	股票代码	股票名称	最新价	涨跌幅	相关资讯	占净值比例	持股数（万股）	持仓市值（万元人民币）
```

**Key fields to extract:**
- `股票代码` — includes exchange prefix for foreign stocks (TSM=US, 000660=Korea, 005930=Korea)
- `股票名称` — stock name
- `占净值比例` — % of fund NAV (the most important field for exposure analysis)
- `持仓市值` — position value in 万元 RMB

### Finding Funds by Investment Theme

When you don't know the fund code, search via browser:

1. Bing search for keywords like `QDII 韩国 存储 ETF` or `QDII 半导体 基金`
2. East Money fund search: `https://fund.eastmoney.com/fund.html#1;key:{search_term}`
3. Look at news articles (e.g., from 雪球, 新浪财经) discussing specific fund categories

### OTC vs ETF (场内 vs 场外)

| Aspect | 场内ETF | 场外联接基金 |
|--------|---------|-------------|
| Code example | 513310 | 019454 (A类), 019455 (C类) |
| Purchase | Stock account required | Any fund platform (支付宝, 天天基金) |
| Trading | Real-time, like stock | T+1 or T+2, end-of-day NAV |
| Access | Usually unlimited | ⚠️ Often QDII-quota-limited |

**Key check on fund page** — look for `交易状态`:
- `场内交易` — ETF only, needs stock account
- `限大额` / `暂停申购` — QDII quota full, may have daily cap (e.g., 10元/日 or 20元/日)
- `开放申购` — can buy freely

### Fund Info to Collect

From the fund overview page, extract:

| Field | Meaning | Example |
|-------|---------|---------|
| 单位净值 | NAV per unit | 3.8673 |
| 累计净值 | Cumulative NAV | 3.8673 |
| 近1年 / 近3年 | Returns | +161.62% / +247.47% |
| 类型 | Fund type | 指数型-海外股票 |
| 规模 | AUM (latest period) | 52.15亿元 |
| 基金经理 | Fund manager | 柳军等 |
| 成立日 | Inception date | 2022-11-02 |
| 管理人 | Fund family | 华泰柏瑞基金 |
| 跟踪标的 | Benchmark index | 中证韩交所中韩半导体指数 |

### Analyzing Cross-Border ETF Holdings

For cross-border ETFs (like 中韩半导体ETF), the holdings typically mix:
- **Foreign stocks** listed on overseas exchanges (三星电子, SK海力士) — shown with foreign codes (005930, 000660)
- **Chinese A-share stocks** (寒武纪, 海光信息, 中芯国际) — shown with Chinese codes (688256, 688041)

**Calculate foreign-market exposure:**
```python
# Sum the %NAV of all foreign stocks to get geographic exposure
# e.g., 三星18.84% + SK海力士15.53% + Hanmi Semicon3.74% = ~38% Korean exposure
korean_exposure = 18.84 + 15.53 + 3.74  # = 38.11%
```

### QDII Fund Quota Pitfall

Many QDII funds are **heavily quota-restricted** when the foreign market they track is surging:
- Check the fund page for `交易状态` field
- If it says `限大额` or `暂停申购`, note the daily cap
- The cap is often absurdly low (10元/day or 20元/day) — basically non-functional for new money
- **Workaround**: If an ETF has a "场内" version and the user has a stock account, the ETF can be traded freely on the secondary market regardless of QDII quota

### ETF Suspension & Premium Detection

QDII ETFs can be **suspended from trading** (临时停牌) due to excessive premium — this is a key risk when foreign markets rally faster than QDII quotas allow.

#### Detection Method

When the user mentions an ETF is "停牌" (suspended), verify via the East Money quote page:

```\nhttps://quote.eastmoney.com/sh{CODE}.html\n```

**Signs of suspension on the quote page:**
- `昨收` has a value (e.g., 4.291) — last trading day's close
- All other trading fields show `--` : 今开: -, 最高: -, 成交量: -, 成交额: -
- `换手: 0.00%`
- The data timestamp shows a pre-market time (e.g., "08:30:04")

#### Premium Calculation

Compare the suspended ETF's last traded price (昨收) with its NAV (单位净值 from fund page):

```
premium_pct = (market_price - nav) / nav * 100%
```

Where:
- `market_price` = 昨收 from quote.eastmoney.com page
- `nav` = 单位净值 from fund.eastmoney.com page (often a day or two stale)

**Benchmarks:**
| Premium | Risk Level | Action |
|---------|-----------|--------|
| < 3% | Normal | Acceptable for QDII ETFs |
| 3-5% | Elevated | Caution advised |
| 5-8% | High | Suspension likely |
| > 8% | Critical | Almost certain suspension |

#### Finding Suspension Announcements

On the ETF's quote page (`quote.eastmoney.com/sh{CODE}.html`), extract announcements via browser_console:

```javascript\ndocument.body.innerText.substring(\n    document.body.innerText.indexOf('溢价风险'),\n    2000\n);\n```

This reveals the timeline of suspension events and premium warnings:
```
05-06 华泰柏瑞...二级市场交易价格溢价风险提示及临时停牌公告
04-30 溢价风险提示公告1
04-30 溢价风险提示公告
04-28 中韩半导体ETF(513310)将于2026年4月29日开市起至当日10:30停牌
```

#### Root Cause: QDII Quota Exhaustion

The suspension chain works like this:
1. Foreign market rallies (e.g., Korean HBM stocks surge)
2. Fund gets massive capital inflows but QDII quota is fixed
3. Can't create new ETF units → supply fixed
4. Market price deviates from NAV → premium appears
5. Premium attracts momentum buyers → premium widens further
6. Fund manager issues warnings
7. Exchange suspends trading to cool off

**Signs of QDII quota exhaustion:**
- 联接基金 (OTC link funds) show `限大额` or `暂停申购` with tiny caps (10元/日, 20元/日)
- ETF trades at persistent premium (>3%)
- Multiple premium warnings in recent weeks

#### What Happens After Suspension

- ETF typically resumes trading within 1 day (often same day after ~1hr)
- Upon resumption, the market price tends to **gap down** toward NAV (premium compression)
- After the gap-down, the cycle can repeat if QDII quota remains exhausted
- Example: 513310 had premium ~11% when suspended; premium usually compresses to 3-5% after resuming

#### Pitfall — Don't Buy at High Premium

⚠️ **Buying a QDII ETF at >5% premium means you're overpaying by 5%+ relative to the actual assets.** Even if the underlying stocks go up, you start with a structural disadvantage. Wait for suspension to lift and premium to compress before buying.

### See Also

- See `references/korean-semiconductor-qdii-funds-2026-q1.md` for a complete worked example of Korean storage fund research including premium/suspension history
- See `references/international-sources-key-articles.md` for a session log of specific international source articles found via CNN Lite + Jerusalem Post (FOMC, Iran war, Hormuz blockade, CENTCOM)
- See `references/ten-dimension-scoring-framework.md` for the 十维 (10-dimension) value investing screening framework methodology
- See `templates/ten-dimension-daily-tracker.md` for the daily price tracking + score table template used with the 10-dimension framework
