# 十维 (10-Dimension) Value Investing Screening Framework

> Methodology absorbed from `six-dimension-stock-screening` skill. Full original SKILL.md content archived under `.archive/`.

## Overview

在原有六维体系（估值安全边际、盈利质量、成长持续性、财务健康、行业护城河、技术面确认）基础上，新增四个关键维度：行业景气度、机构持仓、股东增减持、业绩预期。总分 50 分。

## Quick Reference: 10 Dimensions

| # | 维度 | 满分 | 核心指标 | 数据来源 |
|---|------|------|---------|---------|
| 1 | 估值安全边际 | 6 | PE 5-20, PB 0.5-3, 股息率>3% | Sina hq.sinajs.cn curl |
| 2 | 盈利质量 | 6 | ROE>15%, OCF/Profit>1, 扣非比>90% | Sina利润表 browser |
| 3 | 成长持续性 | 5 | 营收CAGR>15%, 利润同比>20% | Sina利润表 browser |
| 4 | 财务健康 | 5 | 资产负债率<40%, 商誉/净资产<5% | Sina资产负债表 browser |
| 5 | 行业护城河 | 5 | 行业前3, 研发>10%, 毛利率>40% | 10jqka + Sina利润表 |
| 6 | 技术面确认 | 5 | 多头排列, 40-70%分位 | 行情计算 |
| 7 | 行业景气度 | 5 | 成长期, 政策支持, 供需改善 | 10jqka行业 + 搜索 |
| 8 | 机构持仓 | 5 | 基金>5%, 北向>3%, 机构家数增 | 10jqka股东研究 |
| 9 | 股东增减持 | 4 | 增持/回购 vs 减持/解禁 | 搜索 + 10jqka公告 |
| 10 | 业绩预期 | 4 | 覆盖>3家, 预期增速>20%, 目标价 | 东财研报 + 搜索 |

## Screening Pipeline

### Step 1: Full Market Coarse Filter
Use Sina VIP Stock API (fallback when East Money push2 is blocked):

```python
# Endpoint
https://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData

# Params: page, num=100, sort=turnoverratio, asc=1, node=sh_a|sz_a
# ⚠️ mktcap unit is 万元 (10,000 yuan)!
# Filter: tr 1-3%, mcap >= 500,000万元(50亿), PE > 0, non-ST
```

### Step 2: Industry Classification (for Dim7)
Fetch from 10jqka company page or Sina stock page.

### Step 2.5: Secondary Filter
When candidates > 30, filter PE 5-30, PB 0.5-5, mcap 100-2000亿.

### Step 3-6: Deep Analysis + Scoring + Ranking
Use data sources table above. Priority order when time-limited:
1. High: Dim1(估值), Dim7(行业), Dim8(机构), Dim9(增减持) — fastest
2. Medium: Dim2(盈利), Dim3(成长), Dim4(财务) — browser data
3. Low: Dim5(护城河), Dim6(技术), Dim10(业绩) — time permitting

## Scoring Summary

| 总分 | 评级 | 建议 |
|------|------|------|
| ≥42/50 | ⭐⭐⭐⭐⭐ | 强烈推荐 |
| 35-41 | ⭐⭐⭐⭐ | 重点关注 |
| 25-34 | ⭐⭐⭐ | 观察候补 |
| <25 | ⚠️ | 回避 |

## Key Pitfalls

- East Money push2 blocked from non-China → always fall back to Sina VIP API
- Sina API mktcap unit is 万元, not 元
- ROE on 10jqka is quarterly, not annualized
- PE is N/A for loss-making → switch to PB valuation
- 投资收益 (investment income) can mask core business losses
- Institutional holdings data lags 1-2 months (quarterly disclosure)
- 解禁 ≠ 减持 (check large shareholder nature: state vs VC)
- QDII ETFs can trade at >5% premium when quota exhausted

## Templates

- `templates/ten-dimension-daily-tracker.md` — daily price tracking + score table template
