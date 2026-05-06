# Brokerage Portfolio XLS Schema

## File Format

Chinese brokerages (券商) export portfolio data as `.xls` files that are actually **HTML/TSV text files** with GBK encoding, not real binary xls. The extension `.xls` is misleading.

| Property | Value |
|----------|-------|
| Actual format | Tab-separated text with CRLF line endings |
| Encoding | GBK (must decode to UTF-8) |
| Extension | `.xls` (not a real binary xls) |
| File naming | `YYYYMMDD 我的持仓.xls` (common pattern) |

**Parsing approach:** Use Python with GBK decode:
```python
with open(path, "rb") as f:
    raw = f.read()
text = raw.decode("gbk", errors="replace")
lines = text.strip().split("\r\n")
```

Tab-separated; first line is column headers.

### Cell Format Quirks

Some cells use Excel formula format instead of raw values:
```text
="002714"    → 002714
="0"         → 0
="0304725824" → 0304725824
```

Strip these with:
```python
import re
def clean(val):
    val = val.strip()
    m = re.match(r'^="(.*)"$', val)
    return m.group(1) if m else val
```

## Column Schema (16 columns)

| Index | Chinese Header | English | Type | Notes |
|-------|----------------|---------|------|-------|
| 0 | 证券代码 | Stock Code | str | May be wrapped in ="..."; prefix with sh/sz for Sina API |
| 1 | 证券名称 | Stock Name | str | UTF-8 after GBK decode |
| 2 | 证券数量 | Quantity | float | Number of shares/units held |
| 3 | 可卖数量 | Sellable Qty | float | Shares available to sell |
| 4 | 成本价 | Cost Price | float | Average cost per share |
| 5 | 成本金额 | Cost Amount | float | Total cost = qty × cost_price |
| 6 | 盈亏比例(%) | P/L % | float | (current - cost) / cost × 100 |
| 7 | 买入冻结 | Buy Freeze | str/float | Frozen buy orders |
| 8 | 卖出冻结 | Sell Freeze | str/float | Frozen sell orders |
| 9 | 在途买入 | In-transit Buy | str/float | Pending buy orders |
| 10 | 在途卖出 | In-transit Sell | str/float | Pending sell orders |
| 11 | 股东代码 | Shareholder Code | str | Account identifier |
| 12 | 交易市场 | Market | str | 上海A股 or 深圳A股 |
| 13 | 最新价 | Latest Price | float | Last traded price |
| 14 | 最新市值 | Latest Market Value | float | Current position value |
| 15 | 浮动盈亏 | Floating P/L | float | Unrealized gain/loss |

## Stock Code Prefix Rules

Use the **Market column** (index 12), not the code prefix, to determine Sina API prefix:

| Market | Sina Prefix | Example |
|--------|-------------|---------|
| 上海A股 | `sh` | sh601398 (工商银行) |
| 深圳A股 | `sz` | sz002714 (牧原股份) |

**Important:** Some stocks starting with `5` (like 513850 美国50ETF) are listed in 上海, not 深圳. Using code-prefix logic alone gives wrong prefix. Always use the market column.

## ETF Detection

Known ETF code prefixes: `51`, `159`, `16`, `513`, `588`

Zero-quantity items (QTY=0) like residue holdings (农业银行, 卖出冻结=300, 成本=55.13) should still be listed but marked clearly.
