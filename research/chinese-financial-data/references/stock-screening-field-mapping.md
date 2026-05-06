# East Money Push2 API — Stock Screening Field Mapping

Quick reference for the `fields` parameter in `push2.eastmoney.com/api/qt/clist/get`.

| Code | Field Name | Type | Example | Notes |
|------|-----------|------|---------|-------|
| f2 | 最新价 | float | 6.14 | "-" = suspended |
| f3 | 涨跌幅% | float | -0.59 | +/- |
| f4 | 涨跌额 | float | -0.04 | |
| f5 | 成交量(手) | int | 117567 | In lots (100 shares) |
| f6 | 成交额 | float | 723230444 | In yuan |
| f7 | 振幅% | float | 2.61 | |
| f8 | 换手率% | float | 0.38 | Based on circulating shares |
| f9 | 市盈率(动态) | float | 68.22 | TTM if available; empty for loss |
| f10 | 量比 | float | 0.85 | |
| f12 | 股票代码 | str | 600048 | 6-digit |
| f14 | 股票名称 | str | 保利发展 | |
| f15 | 最高价 | float | 6.20 | |
| f16 | 最低价 | float | 6.04 | |
| f17 | 今开盘 | float | 6.14 | |
| f18 | 昨收盘 | float | 6.14 | |
| f20 | 总市值 | float | 73526400000 | In yuan |
| f21 | 流通市值 | float | 73526400000 | |
| f22 | 涨速 | float | -0.00 | |
| f23 | 市净率 | float | 0.62 | PB |
| f24 | 60日涨跌幅% | float | -6.26 | |
| f25 | 年初至今涨跌幅% | float | -4.51 | |
| f37 | 加权市盈率 | float | — | |
| f38 | 总股本 | int | — | |
| f39 | 流通股本 | int | — | |

## Common Filter Strings (fs)

```
# All A-shares (Shanghai + Shenzhen + Beijing, exclude ST)
m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23,m:0+t:81+s:2048

# CSI 300 constituents
m:0+t:1,m:1+t:1

# Just Shanghai A
m:0+t:6

# Just Shenzhen + GEM
m:1+t:2,m:1+t:23

# Board-specific:
# t:6  = Shanghai A
# t:80 = Shanghai STAR (科创板)
# t:1  = Shanghai Index constituent
# t:2  = Shenzhen A
# t:23 = Shenzhen GEM (创业板)
# t:81 = Beijing
# +s:2048 = exclude ST

# Add market filter for specific sectors:
# +m:0 — Shanghai
# +m:1 — Shenzhen
```

## Sort Fields (fid)

```
fid=f3    — sort by % change (top gainers/losers)
fid=f20   — sort by market cap (largest first)
fid=f23   — sort by turnover rate
fid=f8    — sort by volume ratio
fid=f2    — sort by price
```

> Note: In the response JSON, `po=1` means descending (largest first), `po=0` means ascending (smallest first).
