#!/usr/bin/env python3
"""Parse the latest portfolio xls file from a configured directory.

Detects the latest *我的持仓.xls file in CCLIST dir, decodes it (GBK, tab-sep),
and outputs structured per-stock data for consumption by Hermes cron jobs.

Output format (pipe-delimited key=value lines, one per stock):
  DATE=YYYYMMDD
  FILE=/path/to/file.xls
  HEADERS=col1|col2|...
  ---
  CODE=601398|NAME=工商银行|QTY=1800.0|COST_PRICE=7.308|COST_AMT=13155.25|PL_PCT=2.22|MARKET=上海A股|LATEST=7.47|MV=13446.0|PL=290.75|PREFIX=sh|ETF=False
  ...
  ---
  TOTAL_COST=61045.31
  TOTAL_MV=60917.10
  TOTAL_PL=-128.21
  TOTAL_PL_PCT=-0.21%

Designed to be used as the 'script' parameter in hermes cronjob create.
"""
import glob
import os
import re
import sys

CCLIST = os.environ.get("CCLIST_DIR", "/home/james/code/cclist")
files = sorted(glob.glob(os.path.join(CCLIST, "*我的持仓.xls")), reverse=True)

if not files:
    print("ERROR: No portfolio xls file found.")
    sys.exit(1)

latest = files[0]
basename = os.path.basename(latest)
date_part = basename.split()[0]

with open(latest, "rb") as f:
    raw = f.read()

text = raw.decode("gbk", errors="replace")
lines = text.strip().split("\r\n")

if len(lines) < 2:
    print("ERROR: File has no data rows.")
    sys.exit(1)

headers = lines[0].split("\t")
print(f"DATE={date_part}")
print(f"FILE={latest}")
print(f"HEADERS={'|'.join(headers)}")
print("---")

def clean(val):
    val = val.strip()
    m = re.match(r'^="(.*)"$', val)
    if m:
        return m.group(1)
    return val

for line in lines[1:]:
    if not line.strip():
        continue
    cells = [clean(c) for c in line.split("\t")]
    if len(cells) < 16:
        continue
    code = cells[0]
    name = cells[1]
    qty = float(cells[2]) if cells[2] else 0
    cost_price = float(cells[4]) if cells[4] else 0
    cost_amount = float(cells[5]) if cells[5] else 0
    pl_pct = float(cells[6]) if cells[6] else 0
    market = cells[12]
    latest_price = float(cells[13]) if cells[13] else 0
    market_value = float(cells[14]) if cells[14] else 0
    pl_amount = float(cells[15]) if cells[15] else 0

    prefix = "sh" if "上海" in market else "sz"
    is_etf = code.startswith(("51", "159", "16", "513", "588"))

    print(f"CODE={code}|NAME={name}|QTY={qty}|COST_PRICE={cost_price}|COST_AMT={cost_amount}|PL_PCT={pl_pct}|MARKET={market}|LATEST={latest_price}|MV={market_value}|PL={pl_amount}|PREFIX={prefix}|ETF={is_etf}")

# Summary
total_cost = sum(
    float(clean(c.split("\t")[5]))
    for c in lines[1:] if c.strip() and len(c.split("\t")) >= 16
)
total_mv = sum(
    float(clean(c.split("\t")[14]))
    for c in lines[1:] if c.strip() and len(c.split("\t")) >= 16
)
total_pl = sum(
    float(clean(c.split("\t")[15]))
    for c in lines[1:] if c.strip() and len(c.split("\t")) >= 16
)
print("---")
print(f"TOTAL_COST={total_cost:.2f}")
print(f"TOTAL_MV={total_mv:.2f}")
print(f"TOTAL_PL={total_pl:.2f}")
print(f"TOTAL_PL_PCT={(total_pl/total_cost*100) if total_cost else 0:.2f}%")
