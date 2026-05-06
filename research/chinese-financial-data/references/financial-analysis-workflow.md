# Chinese Stock Financial Analysis Workflow

## Complete Pipeline

```
Step 1: 实时行情 → hq.sinajs.cn (terminal)
Step 2: 财务摘要 → Sina profit table (browser console)
Step 3: 关键指标 → 10jqka DuPont analysis (browser console)
Step 4: 公司概况 → 10jqka company page (browser snapshot)
Step 5: 新闻催化 → Sina info-radar section (browser click)
Step 6: 综合研判 → synthesis
```

## Step-by-Step Tool Recipes

### Step 1: Real-time Quote

```bash
curl -sL "https://hq.sinajs.cn/list=sh{CODE}" -H "Referer: https://finance.sina.com.cn" \
  | iconv -f GBK -t UTF-8
```

Parsing pattern:
```
parts[0]=name, [1]=open, [2]=prev_close, [3]=current, [4]=high, [5]=low,
[8]=volume, [9]=turnover, [30]=date, [31]=time
```

### Step 2: Financial Statements (Browser)

Navigate to profit statement page, then extract:
```javascript
let tables = document.querySelectorAll('table');
let results = [];
for(let t of tables) {
    if(t.innerText.includes('营业收入') && t.innerText.includes('2024')) {
        results.push(t.innerText);
    }
}
results.join('\n===\n');
```

### Step 3: DuPont / Key Indicators (Browser)

Navigate to 10jqka financial analysis. Look for:
- ROE (净资产收益率) in the raw text
- 资产负债率
- 杜邦分析 section

Extraction approach: use `document.body.innerText.substring(start, end)` to find specific sections.

### Step 4: Company Profile (Browser)

```
https://basic.10jqka.com.cn/{CODE}/company.html
```
Use browser_snapshot to find:
- 主营业务
- 控股股东 / 实际控制人
- 所属行业
- 公司名称 / 英文名称

### Step 5: News & Announcements

From Sina stock page `finance.sina.com.cn/realstock/company/sh{CODE}/nc.shtml`:
- Look at the 信息地雷 list for recent events
- Click through to read key announcements
- Key categories to watch:
  - 拟披露年报/季报 → earnings dates
  - 实施其他风险警示 → ST designation
  - 国有股份划转 → share transfer
  - 获得批复 → new business approvals
  - 董事长离任 → management changes
  - 出售股权 → asset sales

## Financial Analysis Checklist

| Check | Why |
|-------|-----|
| 净利润趋势 (3年) | Growth trajectory |
| 扣非净利润 | Core business vs. one-time gains |
| ROE | Capital efficiency |
| 经营现金流 | Profit quality vs. cash reality |
| 资产负债率 | Financial leverage risk |
| TTM PE | Current valuation level |
| PB | Book value floor |
| 换手率 | Liquidity check |
| 大股东持股 | Control stability |
| 最近公告 | Near-term catalysts/risks |

## Profit Quality Assessment

For Chinese 金控/金融 companies, watch for **earnings quality flags**:

| Flag | Signal |
|------|--------|
| 公允价值变动收益 large | Profit depends on market cycles |
| 投资收益 > 营业利润 | Core business is weak |
| 经营现金流 negative while profit positive | Earnings quality concern |
| 非经常性损益 large | One-time items inflating profit |
| 营收同比 ↓ 但 净利同比 ↑ | Cost-cutting driven (usually temporary) |
