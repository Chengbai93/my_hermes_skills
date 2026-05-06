# Session Analysis Notes — 2026-04-29

Three stock analyses performed in this session. Key patterns and data points recorded for future reference.

---

## 1. ST Stock Analysis Pattern — 洲际油气 (600759)

**Catalyst:** User asked "why is it ST?" — required analyzing the reason behind the designation, not just identifying that it was ST'd.

**Workflow:**
1. Identify stock code via stock name query (Sina suggest API)
2. Get real-time quote to confirm ST status (name shows "ST洲际", -5% daily limit)
3. Search news via East Money API for "洲际油气 ST 风险警示" → found the announcement
4. Read the announcement article for specific details (audit opinion type, violation details)
5. Present: cause summary + timeline + risk assessment

**Key data points for ST analysis:**

| Question | Answer source |
|----------|--------------|
| Why ST? | 内控审计报告被出具否定意见 |
| What was the violation? | Read the announcement article |
| When effective? | Sina 信息地雷 or news article |
| Any financial loss? | Check P&L — may be profitable despite ST |
| Can it recover? | Assess if the issue is fixable |

**ST Reasons encountered:** 内控否定意见 due to 关联方披露违规 + 关联方非经营性资金占用

---

## 2. State Grid Financial Stock — 国网英大 (600517)

**Type:** 央企金控平台 (multi-financial: trust, securities, carbon assets + electrical equipment)

**Architecture:**
- 国务院国资委 → 国网英大国际控股集团 (65.53%) → 国网英大
- 非银金融 — 多元金融
- 全流通 (57.18亿 shares)

**Earnings quality concern:** Revenue includes large 公允价值变动收益 (11.99亿 in 2025 Q1-Q3) which is market-dependent. Operating cash flow was -19.41亿 despite 22.33亿 profit — classic financial holding pattern where P&L ≠ cash.

**Key metric:** PE(TTM)=15.59, ROE≈11%, good for a state-owned financial conglomerate.

**Report format used:** Company table, financial trend table, pros/cons/rating.

---

## 3. New IPO Renewable Energy Stock — 华电新能 (600930)

**Type:** Pure-play wind+solar power generation, subsidiary of 中国华电集团 (央企)

**Critical structural feature:**
- Total shares: 417.14亿
- Circulating shares: 32.30亿 (only **7.7%** free float!)
- IPO date: 2025-07-16 (less than 10 months ago)
- Issue price: 3.18元, current: 6.29元 (nearly 2x)

**Balance sheet:** 5347亿 total assets, 3795亿 total debt (71% leverage), 1552亿 equity. Typical for power utilities with massive capex programs.

**Key metrics from 10jqka DuPont:**
- ROE (2026Q1): 1.52% — this is QUARTERLY, so annualized ~6%
- 资产负债率: 70.97%
- 销售净利率: 22.04% — good for a utility
- 总资产周转率: 0.02 — extremely low, heavy capital industry

**Risk flags found:**
1. Free float trap (7.7% circulating)
2. Lock-up expiry risk (92.3% shares still locked)
3. PE 31.4x for 6-7% ROE — expensive vs fundamentals
4. 493亿 receivables (subsidy payment backlog)
5. Revenue growth slowing to 14.8%

**Format enhancement:** Added balance sheet structure tree-diagram, debt maturity breakdown (long-term vs short-term), and industry peer comparison context.
