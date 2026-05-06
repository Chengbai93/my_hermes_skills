# 通威股份 (600438) — Cyclical Company Analysis Worked Example

> This file documents the cyclical company analysis techniques used in the 2026-05-06 session.
> Use as a reference template for future loss-making / cyclical stock analysis.

## Company Profile

| Field | Value |
|-------|-------|
| Code | 600438 (Shanghai) |
| Industry | 电力设备 — 光伏设备 (PV/Solar) |
| Main products | 高纯晶硅, 太阳能电池/组件, 饲料 |
| Controller | 刘汉元 (36.21%) |
| Total shares | 45.02亿 |
| Market cap | 775亿 (at 17.22元) |

## Key Techniques Demonstrated

### 1. Multi-year Profit Trend (Full Cycle Coverage)

Extend beyond the default 3 years to capture the full cycle amplitude. Sina profit table URLs for each year:

```
http://money.finance.sina.com.cn/corp/go.php/vFD_ProfitStatement/stockid/600438/ctrl/2022/displaytype/4.phtml
http://money.finance.sina.com.cn/corp/go.php/vFD_ProfitStatement/stockid/600438/ctrl/2023/displaytype/4.phtml
http://money.finance.sina.com.cn/corp/go.php/vFD_ProfitStatement/stockid/600438/ctrl/2024/displaytype/4.phtml
http://money.finance.sina.com.cn/corp/go.php/vFD_ProfitStatement/stockid/600438/ctrl/2025/displaytype/4.phtml
http://money.finance.sina.com.cn/corp/go.php/vFD_ProfitStatement/stockid/600438/ctrl/2026/displaytype/4.phtml
```

Extract: `document.body.innerText.substring(document.body.innerText.indexOf('报表日期'), ...)`

Result:
| Year | 营收(亿) | 归母净利润(亿) | EPS | Phase |
|------|---------|--------------|-----|-------|
| 2022 | 1,424 | +257 | +5.71 | Peak |
| 2023 | 1,391 | +136 | +3.02 | Decline |
| 2024 | 920 | -70 | -1.58 | Loss begins |
| 2025 | 841 | -96 | -2.12 | Deep loss |
| 2026Q1 | 121 | -24 | -0.54 | Still loss |

### 2. Quarterly Decomposition (Isolate Impairment)

Full-year profit hides Q4 impairment spikes. The key calculation:

```
Q4_standalone = FY_profit - 9month_cumulative_profit
```

通威 example:
- 2025 Q1-Q3 cumulative: -52.70亿 → average per quarter: ~-17.57亿
- 2025 FY: -95.53亿
- 2025 Q4 standalone: -95.53 - (-52.70) = **-42.83亿** (vs avg -17.57 for Q1-Q3)
- This shows Q4 had ~25亿 of EXTRA losses beyond the operating run-rate → asset impairment

**Pattern interpretation:**
- All 4 quarters negative → structural operating loss
- Q4 >> Q1-Q3 avg → year-end write-downs (assets, goodwill, inventory)
- Use Q1-Q3 avg as the "normalized operating loss run-rate" for forecasting

### 3. Balance Sheet Health Check

Extract from: `http://money.finance.sina.com.cn/corp/go.php/vFD_BalanceSheet/stockid/600438/ctrl/2025/displaytype/4.phtml`

Key findings for 通威 (2025-12-31):
| Metric | Value | Assessment |
|--------|-------|------------|
| Asset-liability ratio | 72.6% | High — interest burden is 27亿/year |
| Short-term borrowing | 77亿 | Manageable |
| Long-term borrowing | 518亿 | Heavy — refinancing risk |
| Bonds payable | 159亿 | Includes convertible bonds |
| **Total interest-bearing debt** | **~754亿** | Serious for a loss-making company |
| Cash | 175亿 | Cushion but eroding |
| Fixed assets | 982亿 | Massive impairment risk |
| 归母股东权益 | 389亿 | Book value — PB = 775/389 = 1.99x |

### 4. PB Valuation (Not PE)

Since PE is N/A (negative EPS), use PB:
- Market cap = 45.02亿 shares × 17.22 = 775亿
- PB = 775 / 389 = **1.99x**
- For solar cyclicals, PB at historical bottoms has been 1.0-1.5x
- Current PB 2.0x is not "cheap" in absolute terms — reflects some recovery premium

### 5. Convertible Bond Distress Signal

Search news for "通22转债 回售". Found:
> "通威股份有限公司关于'通22转债'可选择回售的第七次提示性公告"
> "股票自2026年2月24日至2026年4月21日连续30个交易日收盘价格低于当期转股价格的70%"

This triggers the put option — bondholders can demand early repayment, creating a cash drain.

### 6. News Collection from Sina Search

Use: `https://search.sina.com.cn/search?q=通威股份&tp=news&sort=time`

Key articles found:
- "硅料业务修复，海外销售新高，一季度环比减亏" (时代周报)
- "通威、隆基连亏10个季度" (东方财富网)
- "光伏行业拐点何时到来？组件环节减亏" (上海证券报)
- "周期底部夯根基，锚定光伏复苏新起点" (侦碳家)

### 7. Scenario Analysis

| Scenario | Conditions | Implied Price |
|----------|-----------|---------------|
| 乐观 (2026H2 reversal) | 硅料价格回到盈利线以上 | 40-50元 |
| 中性 (2027 recovery) | 继续磨底，供需再平衡 | 15-25元 |
| 悲观 (prolonged downturn) | 需求放缓+贸易壁垒 | Below 10元 |
