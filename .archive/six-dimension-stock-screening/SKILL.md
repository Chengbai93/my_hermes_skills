---
name: six-dimension-stock-screening
description: "Upgraded 十维价值投资选股体系 — 10 dimensions including 行业景气度, 机构持仓, 股东增减持, 业绩预期. Screens A-shares by multi-factor criteria: valuation, earnings quality, growth, financial health, moat, technical + 4 new dimensions. Score-based (50 pts)."
version: 2.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [stock-screening, value-investing, a-shares, multi-factor, ten-dimension, institutional-holdings, industry-analysis]
    related_skills: [chinese-financial-data]
---

# ⭐ 十维价值投资选股体系 (升级版)

## Overview

在原有六维体系（估值安全边际、盈利质量、成长持续性、财务健康、行业护城河、技术面确认）基础上，新增四个关键维度：

1. **行业景气度** — 行业生命周期 + 政策方向 + 供需格局
2. **机构持仓** — 基金/北向/社保/险资持仓比例及变化趋势
3. **股东增减持** — 大股东/管理层增减持 + 回购 + 解禁压力
4. **业绩预期** — 分析师一致预期 + 业绩预告 + 目标价空间

总分从 40 分升级至 **50 分**，每个维度独立评分。

**适用场景：**
- 用户要求系统性选股（非单一股票分析），希望用全方位多维框架代替单一指标
- 用户特别关注机构动向、产业趋势、或业绩预期
- 用户对原有六维体系熟悉，需要更全面的升级版本

**与 chinese-financial-data 的关系：** 本技能负责"选什么"（筛选框架+评分体系），chinese-financial-data 负责"怎么查"（具体API调用、编码处理、页面提取）。两个技能配合使用。

## 筛选条件总览

### 基础准入条件

| 条件 | 阈值 | 说明 |
|------|------|------|
| 换手率 | **1% ~ 3%** | 过低则流动性差，过高则投机性强 |
| 总市值 | **≥ 50亿** | 覆盖中小盘价值股 |
| 非ST/*ST | `+s:2048` + 名称检查 | 排除风险警示股 |
| 非亏损 | PE > 0 且最新净利润 > 0 | 排除连续亏损股 |
| 上市满1年 | 排除上市不足1年新股 | 避免换手率失真（流通比例低） |

### 十维评分体系 (总分 50 分)

#### 维度 1：估值安全边际（估值）— 6 分

| 指标 | 理想区间 | 评分 |
|------|---------|------|
| PE(TTM) | 5~20倍 | 2分：5-20；1分：20-30或3-5；0分：>30或<3 |
| PB | 0.5~3倍 | 2分：0.5-3；1分：3-5；0分：>5或<0.5 |
| 股息率 | >3% | 2分：>3%；1分：1-3%；0分：<1% |

**数据来源：** Sina 行情 (PE/PB/股息率) → hq.sinajs.cn；EPS需手动计算TTM PE验证

---

#### 维度 2：盈利质量 — 6 分

| 指标 | 理想区间 | 评分 |
|------|---------|------|
| ROE | >15% | 2分：>15%；1分：10-15%；0分：<10% |
| 经营现金流/净利润 | >1.0 | 2分：>1.0；1分：0.8-1.0；0分：<0.8 |
| 扣非净利润/归母净利润 | >90% | 2分：>90%；1分：70-90%；0分：<70% |

**数据来源：** Sina利润表（浏览器提取）+ 10jqka 杜邦分析

**关键检查：** 若有 `投资收益 > 归母净利润 且 营业利润 < 投资收益`，核心业务不赚钱，扣非占比项直接0分。

---

#### 维度 3：成长持续性 — 5 分

| 指标 | 理想区间 | 评分 |
|------|---------|------|
| 近3年营收CAGR | >15% | 2分：>15%；1分：5-15%；0分：<5% |
| 最新季度利润同比 | >20% | 2分：>20%；1分：0-20%；0分：负增长 |
| 连续正增长 | 营收连续3年正增长 | 1分：是；0分：否 |

**数据来源：** Sina利润表浏览器（3年营收+利润数据）

**额外检查：** 连续多年Q4亏损（全年-前三季度<0）扣1分。

---

#### 维度 4：财务健康 — 5 分

| 指标 | 理想区间 | 评分 |
|------|---------|------|
| 资产负债率 | <40% | 2分：<40%；1分：40-60%；0分：>60% |
| 商誉/净资产 | <5% | 2分：<5%；1分：5-20%；0分：>20% |
| 流动比率 | >1.5 | 1分：>1.5；0分：<1.5 |

**数据来源：** Sina资产负债表（浏览器）

---

#### 维度 5：行业护城河（公司个体竞争优势）— 5 分

| 指标 | 理想区间 | 评分 |
|------|---------|------|
| 行业地位 | 细分行业前3 | 2分：龙头(份额>10%)；1分：前3；0分：前10或更后 |
| 研发投入占比 | >10% | 2分：>10%；1分：3-10%；0分：<3% |
| 毛利率(定价权) | >40% | 1分：>40%；0分：<40% |

**数据来源：** 10jqka公司背景页面 (行业地位, 竞争对手) + Sina利润表 (研发费用, 毛利率)

---

#### 维度 6：技术面确认 — 5 分

| 指标 | 条件 | 评分 |
|------|------|------|
| 均线形态 | 多头排列 | 3分：MA5>MA20>MA60>MA120且全部上翘；2分：120日线走平或上翘；0分：120日线下行 |
| 价格位置(180日) | 40~70%分位 | 2分：50-70%；1分：40-50%或70-80%；0分：<40%或>80% |

**数据来源：** 行情数据计算（可从东财API或Sina获取历史高低点）

---

#### 维度 7：行业景气度 — 5 分 (NEW)

| 指标 | 理想区间 | 评分 |
|------|---------|------|
| 行业生命周期 | 成长期或成熟期前期 | 2分：成长期/导入期（如半导体、创新药、AI应用）；1分：成熟期（如消费电子、汽配）；0分：衰退期（如纯地产、传统煤炭、低端制造） |
| 政策支持力度 | 国家战略支持 | 2分：国家重点扶持产业（新能源、芯片、AI、生物医药、高端制造）；1分：中性/地方性支持；0分：政策受限（两高一剩、房地产严格调控） |
| 供需格局/行业毛利率趋势 | 改善或稳定 | 1分：行业整体毛利率向上（供给出清、格局优化）；0.5分：稳定；0分：下行（产能过剩、价格战） |

**数据来源：**
- 10jqka公司背景页面的**行业分类** → 定位生命周期
- 浏览器搜索：`{行业名称} 行业现状 供需` 或 `{行业名称} 景气度`
- Sina/East Money行业板块涨跌幅（判断资金偏好）
- 如果时间有限，优先判断政策支持力度（最直接影响估值）

**典型行业定位参考：**

| 行业 | 生命周期 | 政策 | 评分指南 |
|------|---------|------|---------|
| 半导体/芯片 | 成长期 | 强支持 | ⭐ 通常4~5分 |
| 创新药/生物医药 | 成长期 | 强支持 | ⭐ 通常4~5分 |
| AI/智算/机器人 | 导入-成长期 | 强支持 | ⭐ 通常4~5分 |
| 新能源(光伏/储能) | 成长期(但面临过剩) | 支持 | 注意供需格局：2+2+0~0.5 |
| 消费(白酒/食品) | 成熟期 | 中性 | 1+1+0.5 = 2.5分 |
| 银行/保险 | 成熟期 | 中性 | 1+1+0.5 = 2.5分 |
| 传统地产开发 | 衰退期 | 受限 | 通常0~1分 |
| 煤炭/钢铁(纯上游) | 衰退-成熟 | 受限 | 通常0~1分 |

---

#### 维度 8：机构持仓 — 5 分 (NEW)

| 指标 | 理想区间 | 评分 |
|------|---------|------|
| 基金持股比例 | >流通股本5% | 2分：>5%；1分：1-5%；0分：<1%或0 |
| 北向资金持股 | >3% | 1分：>3%；0.5分：有持股但<3%；0分：无 |
| 机构家数变化(近季) | 增加 | 2分：增加明显；1分：基本持平；0分：减少 |
| 社保/养老金/险资重仓 | 前十大流通股东中有 | 奖励+0.5分（视为长线资金背书） |

**数据来源：**
- 10jqka 股东研究 → `https://basic.10jqka.com.cn/{CODE}/holders.html`
  - 提取：前十大流通股东、基金持股比例、机构家数
  - 可用 browser_console 执行 JS 提取表格数据
- East Money F10 主力持仓 → `https://emweb.securities.eastmoney.com/PC_HSF10/HoldTenant/Index?type=web&code=SH{CODE}`
- Sina 股东页面 → 搜索 `{股票名称} 机构持仓` 找到数据

**浏览器提取示例（10jqka 股东研究）：**
```javascript
// 在 browser_console 中执行
let txt = document.body.innerText;
let idx = txt.indexOf('最新主要股东');
if(idx===-1) idx = txt.indexOf('前十大股东');
let section = idx>=0 ? txt.substring(idx, idx+2000) : txt.substring(0, 2000);
section;
```

---

#### 维度 9：股东增减持 — 4 分 (NEW)

| 指标 | 评分 |
|------|------|
| 近6个月大股东增持 | 1.5分：增持（金额>1000万或比例>0.5%）；0分：无变化或减持 |
| 近3个月管理层增持 | 1.5分：有；0分：无或减持 |
| 股份回购 | 1分：回购已实施/正在进行中（金额>5000万）；0.5分：发布回购预案；0分：无 |
| 解禁压力 | -1分：未来3个月有大额解禁（>3%总股本）；0分：无临近大额解禁 |

**评分注意：** 减持和解禁是扣分项，增持/回购是加分项。如果大股东大幅减持（>5%），整项上限为1分。

**数据来源：**
- 10jqka → 搜索 `{股票代码} 股东增减持`
- East Money 增减持 → `https://emweb.securities.eastmoney.com/PC_HSF10/CoreConception/Index?type=web&code=SH{CODE}`
- 浏览器搜索：`{股票代码} 增持` / `{股票代码} 减持` / `{股票代码} 回购`
- 10jqka 公告 → `https://basic.10jqka.com.cn/{CODE}/announcement.html` 筛选"增减持"类公告
- 解禁查询：搜索引擎 `{股票代码} 限售股解禁`

**浏览器提取示例（搜索增持公告）：**
```python
# 在 browser 中搜索
# navigate to: https://basic.10jqka.com.cn/{CODE}/announcement.html
# 或在 browser 中搜索
# https://search.sina.com.cn/?q={股票代码}+增持&c=news&range=all
# 提取：增持人、增持数量、增持时间、增持后持股比例
```

---

#### 维度 10：业绩预期 — 4 分 (NEW)

| 指标 | 评分 |
|------|------|
| 分析师覆盖 | 1分：3家以上券商覆盖并给出评级；0.5分：1-2家；0分：无 |
| 一致预期净利润增速 | 1分：预期增速>20%；0.5分：0-20%；0分：负增长 |
| 业绩预告/快报 | 1.5分：预增/扭亏/大幅上升；0.5分：略增/续盈；-1分：预减/预亏/大幅下降 |
| 目标价空间 | 0.5分：目标价中值较现价有>30%上涨空间 |

**数据来源：**
- East Money 研报 → `https://data.eastmoney.com/report/stock/{CODE}.html`
  - 提取分析师一致预期（营收、净利润、EPS）
- 10jqka 研报/一致预期 → `https://basic.10jqka.com.cn/{CODE}/research.html` 或 `https://basic.10jqka.com.cn/{CODE}/consensus.html`
- 业绩预告 → 10jqka公告或搜索 `{股票代码} 业绩预告`
- 如果浏览器无法获取，可搜索 `{股票代码} 一致预期` 和 `{股票代码} 研报 目标价`

**浏览器提取示例（东财研报）：**
```javascript
// 从 data.eastmoney.com/report/stock/{CODE}.html 页面提取一致预期
let body = document.body.innerText;
let idx = body.indexOf('一致预期');
if(idx>=0) {
  body.substring(idx, idx+1500);
}
```

**如果数据难以获取（时间有限时），简化处理：**
- 至少搜索该股票是否有近期研报覆盖（有1分，无0分）
- 搜索业绩预告（搜索结果标题包含"业绩预告""业绩快报"等关键词）
- 目标价空间 → 搜索 `{股票代码} 目标价` 取最新研报目标价

---

### 总分评级

| 总分 | 评级 | 建议 |
|------|------|------|
| ≥ 42/50 | ⭐⭐⭐⭐⭐ 强烈推荐 | 全面优秀，可重仓建仓 |
| 35~41 | ⭐⭐⭐⭐ 重点关注 | 多数维度优秀，可建仓 |
| 25~34 | ⭐⭐⭐ 观察候补 | 有亮点也有硬伤，等待更好时机 |
| < 25 | ⚠️ 回避 | 硬伤明显，不参与 |

---

## 选股执行流程

### Step 1：全市场粗筛

#### 方案A：East Money API（首选，可能被环境阻断）

使用 East Money `push2.eastmoney.com` API，但注意此API**可能被环境阻断**（返回空响应/Empty reply from server）。如遇阻断立即切换方案B。

```bash
# 按市值降序拉取全市场数据
curl -sL "http://push2.eastmoney.com/api/qt/clist/get?pn=1&pz=200&po=1&np=1&fltt=2&invt=2&fs=m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23,m:0+t:81+s:2048&fid=f20&fields=f12,f14,f2,f3,f9,f20,f23" -H "Referer: https://quote.eastmoney.com"
```

**Python 过滤脚本（放宽版）：**
```python
import json, urllib.request, urllib.parse

def fetch_all_stocks():
    all_items = []
    for page in range(1, 11):
        url = f"http://push2.eastmoney.com/api/qt/clist/get?pn={page}&pz=200&po=1&np=1&fltt=2&invt=2&fs=m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23,m:0+t:81+s:2048&fid=f20&fields=f12,f14,f2,f3,f9,f20,f23"
        try:
            req = urllib.request.Request(url, headers={"Referer": "https://quote.eastmoney.com"})
            resp = urllib.request.urlopen(req, timeout=10)
            data = json.loads(resp.read().decode("utf-8"))
            items = data.get("data", {}).get("diff", [])
            if not items: break
            all_items.extend(items)
        except Exception as e:
            print(f"Page {page}: {e}")
            break
    return all_items

def filter_candidates(items):
    candidates = []
    for s in items:
        name = s.get("f14", "")
        if name.startswith("*") or name.startswith("ST"):
            continue
        price = s.get("f2", "-")
        if price == "-" or price is None:
            continue
        try:
            mcap = float(s.get("f20", 0))
            tr = float(s.get("f23", -1))
            pe = float(s.get("f9", 0))
        except (ValueError, TypeError):
            continue
        if mcap < 5_000_000_000:  # 市值≥50亿
            continue
        if tr < 1.0 or tr > 3.0:  # 换手率1%~3%
            continue
        if pe <= 0:  # 非亏损
            continue
        candidates.append({
            "code": s["f12"],
            "name": name,
            "price": price,
            "change_pct": s.get("f3", 0),
            "pe": pe,
            "mcap": mcap,
            "turnover_rate": tr,
        })
    return sorted(candidates, key=lambda x: x["turnover_rate"])
```

#### 方案B：Sina VIP Stock API（East Money被阻断时的可靠备用方案）

如果 East Money push2 API 返回空响应（Empty reply），使用 Sina 备用API。已验证此方案在East Money被阻断的环境下稳定工作。

**API endpoint：**
```
https://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData
```

**参数：**
| 参数 | 说明 |
|------|------|
| `page` | 页码(1开始)，每页最多100条 |
| `num` | 每页数量（最大100） |
| `sort` | 排序字段（推荐：`turnoverratio` 换手率、`mktcap` 市值） |
| `asc` | 1=升序, 0=降序 |
| `node` | `sh_a`=上海A股, `sz_a`=深圳A股, `hs_a`=全部(但只返回BJ) |

**⚠️ 关键陷阱：mktcap 字段单位是 万元（10,000 yuan），不是 元！** 
- 50亿 = 500,000 万元
- 过滤市值≥50亿需用：`mcap_wan >= 500000`（不是 `5_000_000_000`）

**Python 扫描脚本（带换手率排序）：**

```python
import urllib.request, json, time

def fetch_sina_page(node, page, num=100):
    """Fetch one page of A-share data from Sina, sorted by turnover ratio ascending."""
    url = f"https://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData?page={page}&num={num}&sort=turnoverratio&asc=1&node={node}&symbol=&_s_r_a=init"
    req = urllib.request.Request(url, headers={
        "Referer": "https://vip.stock.finance.sina.com.cn",
        "User-Agent": "Mozilla/5.0"
    })
    resp = urllib.request.urlopen(req, timeout=15)
    raw = resp.read().decode("utf-8").strip()
    return json.loads(raw)

def scan_sina_full_market(node="sh_a"):
    """Scan all pages for one exchange, filter by turnover 1-3% and mcap >= 50亿."""
    candidates = []
    for page in range(1, 31):  # Up to 30 pages (3000 stocks)
        items = fetch_sina_page(node, page)
        if not items:
            break
        for d in items:
            try:
                # ⚠️ mktcap is in 万元 (10,000 yuan)
                tr = float(d.get('turnoverratio', 0) or 0)
                mcap_wan = float(d.get('mktcap', 0) or 0)  # 万元
                per = float(d.get('per', 0) or 0)
                name = d.get('name', '')
            except:
                continue
            if 'ST' in name or '*' in name:
                continue
            if tr < 1 or tr > 3:
                continue
            if mcap_wan < 500000:  # 50亿 = 500,000万元
                continue
            if per <= 0:
                continue
            candidates.append({
                'code': d.get('code'),
                'name': name,
                'price': d.get('trade'),
                'change_pct': float(d.get('changepercent', 0) or 0),
                'pe': per,
                'mcap_wan': mcap_wan,
                'mcap_yi': round(mcap_wan / 10000, 2),  # 转为亿
                'turnover_rate': round(tr, 2)
            })
        # Stop when turnover exceeds our upper bound
        tr_values = [float(d.get('turnoverratio', 0) or 0) for d in items]
        max_tr = max(tr_values) if tr_values else 0
        if max_tr > 3:
            break
        time.sleep(0.3)
    return candidates

# 调用方式：
# sh_candidates = scan_sina_full_market("sh_a")
# sz_candidates = scan_sina_full_market("sz_a")
# all_candidates = sh_candidates + sz_candidates
# all_candidates.sort(key=lambda x: x['turnover_rate'])
```

**返回字段说明：**
| 字段 | 含义 | 备注 |
|------|------|------|
| `symbol` | 带前缀代码 | sh600000 / sz000001 |
| `code` | 6位代码 | 600000 |
| `name` | 股票名称 | 中文 |
| `trade` | 当前价 | 字符串 |
| `changepercent` | 涨跌幅% | float |
| `per` | PE | float，可能有负值(亏损) |
| `pb` | PB | float |
| `mktcap` | 总市值 | **万元** (⚠️需÷10000得亿) |
| `nmc` | 流通市值 | 万元 |
| `turnoverratio` | 换手率% | float |

---

### Step 2：获取行业分类（为维度7准备）

从东财API返回的数据中，**东财原始数据不含行业分类字段**。需要用以下方式获取：

**方法一（推荐）：10jqka 公司背景**
```bash
# 为每个候选获取行业分类
# 浏览器导航至 https://basic.10jqka.com.cn/{code}/company.html
# 用 browser_snapshot 提取 "所属行业" 字段
```

**方法二（快捷）：Sina 股票页面**
```bash
# 浏览器导航至 https://finance.sina.com.cn/realstock/company/sh{code}/nc.shtml
# 页面顶部包含行业信息
```

**方法三（批量）：东财板块API**
```
# 使用东财板块API批量获取行业
# URL: http://push2.eastmoney.com/api/qt/slist/get?...
# 或使用东方财富行业板块分类
```

**方法四（快速fallback）：** 直接搜索 `{股票名称} {股票代码} 所属行业` 获取行业信息。

---

### Step 2.5：候选二次过滤（当候选池>30只时）

Sina VIP API 初步筛选后可能仍有数百只候选（实测 1,067→269 只）。使用 **二次过滤** 缩小到可分析范围（12-20只）：

**推荐二次过滤条件：PE 5~30**
```python
# 在 Python 中过滤：
filtered = [c for c in candidates if 5 < c['pe'] < 30]
filtered.sort(key=lambda x: x['turnover_rate'])
top_n = filtered[:12]
```
- PE < 5 → 金融/周期股为主，利润有水分或被高估
- PE 5~20 → 估值合理，优先深度分析
- PE 20~30 → 估值偏高但仍可接受，备选
- PE > 30 → 太贵，跳过（除非有特殊理由）

**其他可选二次过滤条件：**
- PB 0.5~5（排除极端值）
- 市值 100~2000亿（排除小盘微盘和超大市值）
- 分红率 > 2%（价值倾向）
- 排除北交所（流动性可能虚高）

### Step 3：候选深度分析（前8~12只）

对 Step 1 筛选出的候选，逐一做十维深度分析。**数据获取顺序**（从快到慢）：

#### 3A — 快捷维度（不依赖浏览器）

**① 估值(Dim1) + 技术面(Dim6)：** Sina 实时行情（一次curl获取所有代码）
```bash
curl -sL "https://hq.sinajs.cn/list=sh{CODE1},sh{CODE2},..." -H "Referer: https://finance.sina.com.cn" | iconv -f GBK -t UTF-8
```
提取：当前价、昨收（算涨跌幅）、PE、PB（部分代码无PB，需单独查）、52周高低

#### 3B — 浏览器深度分析

**② 盈利质量(Dim2) + 成长(Dim3) + 财务健康(Dim4)：** Sina利润表 + 资产负债表
```
https://vip.stock.finance.sina.com.cn/corp/go.php/vFD_ProfitStatement/stockid/{code}/ctrl/part/displaytype/4.phtml
https://vip.stock.finance.sina.com.cn/corp/go.php/vFD_BalanceSheet/stockid/{code}/ctrl/part/displaytype/4.phtml
```

**③ 护城河(Dim5) + 行业(Dim7)：** 10jqka公司背景
```
https://basic.10jqka.com.cn/{code}/company.html
```

**④ 机构持仓(Dim8)：** 10jqka股东研究
```
https://basic.10jqka.com.cn/{code}/holders.html
```

**⑤ 股东增减持(Dim9)：** 搜索 + 10jqka公告
```
搜索关键词: {股票代码} 增持 减持 回购
https://basic.10jqka.com.cn/{code}/announcement.html
```

**⑥ 业绩预期(Dim10)：** 搜索研报与业绩预告
```
搜索关键词: {股票代码} 研报 一致预期
搜索关键词: {股票代码} 业绩预告
https://data.eastmoney.com/report/stock/{code}.html
```

---

### Step 4：TTM PE 计算（验证东财PE）

```python
# 从 Sina 利润表提取：
# fy2024_profit  = 2024年全年归母净利润
# fy2024_q3_profit = 2024年Q1-Q3累计
# fy2025_q3_profit = 2025年Q1-Q3累计
ttm_profit = fy2024_profit - fy2024_q3_profit + fy2025_q3_profit
ttm_eps = ttm_profit / total_shares
ttm_pe = current_price / ttm_eps
```

---

### Step 5：十维评分汇总

为每个候选生成评分表：

```markdown
## {名称}({代码}) — 十维评分

| 维度 | 得分 | 最大 | 关键数据 |
|------|------|------|---------|
| 估值安全边际 | X | 6 | PE X PB X 股息率 X% |
| 盈利质量 | X | 6 | ROE X% 现金流比 X 扣非比 X% |
| 成长持续性 | X | 5 | 营收CAGR X% 利润同比 X% |
| 财务健康 | X | 5 | 负债率 X% 商誉比 X% 流动比 X |
| 行业护城河 | X | 5 | 行业排名 X 研发比 X% 毛利率 X% |
| 技术面确认 | X | 5 | 均线形态 X 价格分位 X% |
| 行业景气度 | X | 5 | 生命周期 X 政策 X 供需 X |
| 机构持仓 | X | 5 | 基金 X% 北向 X% 机构变化 X |
| 股东增减持 | X | 4 | 大股东 X 管理层 X 回购 X 解禁 X |
| 业绩预期 | X | 4 | 覆盖 X 预期增速 X 预告 X 目标价 X |
| **总分** | **X** | **50** | **评级: ⭐⭐⭐⭐** |
```

---

### Step 6：最终排名与建议

```markdown
# 十维选股结果 — {date}

> 筛选条件：换手率1%~3% | 总市值≥50亿 | 非ST/非亏损
> 候选池：{N}只 → 深度分析：{M}只

## 排名总览

| 排名 | 名称 | 代码 | 总分 | PE | 换手率 | 市值 | 建议 |
|------|------|------|------|-----|--------|------|------|
| 1 | XXX | XXXXXX | 42/50 | 8.5 | 1.2% | 580亿 | ⭐⭐⭐⭐⭐ |
| ... | ... | ... | ... | ... | ... | ... | ... |

## 深度分析

### 🥇 {名称}（{代码}）— {总分}/50

**核心逻辑：** 1-2句话该标的核心吸引力

**十维评分明细：**
- ✅ 估值安全边际：5/6 — PE X PB X...
- ✅ 盈利质量：5/6 — ...
- ⚠️ 财务健康：3/5 — 负债率偏高（X%）...
- 🔥 机构持仓：5/5 — 基金重仓+北向持续加仓
- ...

**操作建议：** {建仓/观察/回避}，{具体入场区间或等待条件}

---

### Step 7（可选）：生成持续追踪表

分析完成后，将精选标的整理为 `~/stock/十维选股追踪_{date}.md`（用户明确要求的路径），格式见 `templates/daily-tracker-template.md`。

包含：
- 每日价格追踪表格（日期/现价/涨跌%/PE/PB/换手率/操作信号 列）
- 关键价格区间（止损/加仓/减仓/目标）
- 操作备忘录（当前状态/下一步动作/触发条件/时间节点）
- 评分明细对比表

如此后续可以快速更新价格数据，对照区间做出买卖决策。<｜end▁of▁thinking｜>

## 深度分析

### 🥇 {名称}（{代码}）— {总分}/50

**核心逻辑：** 1-2句话该标的核心吸引力

**十维评分明细：**
- ✅ 估值安全边际：5/6 — PE X PB X...
- ✅ 盈利质量：5/6 — ...
- ⚠️ 财务健康：3/5 — 负债率偏高（X%）...
- 🔥 机构持仓：5/5 — 基金重仓+北向持续加仓
- ...

**操作建议：** {建仓/观察/回避}，{具体入场区间或等待条件}

---

> ⚠️ 免责声明：以上分析基于公开市场数据，不构成投资建议。
```

---

## 数据来源速查表

| 维度 | 数据类型 | 推荐来源 | 工具 |
|------|---------|---------|------|
| Dim1 估值 | PE/PB/股息率 | Sina hq.sinajs.cn / 东财API | curl |
| Dim2 盈利 | ROE/现金流/扣非 | Sina利润表浏览器 + 10jqka杜邦 | browser |
| Dim3 成长 | 营收/利润趋势 | Sina利润表浏览器（3年） | browser |
| Dim4 财务 | 负债率/商誉/流动比 | Sina资产负债表浏览器 | browser |
| Dim5 护城河 | 排名/研发/毛利率 | 10jqka公司背景 + Sina利润表 | browser |
| Dim6 技术 | 均线/价格位置 | 行情数据计算（Sina或东财） | curl + 计算 |
| Dim7 行业景气 | 生命周期/政策/供需 | 10jqka行业 + 搜索 | browser + search |
| Dim8 机构持仓 | 基金/北向/机构家数 | 10jqka股东研究 | browser |
| Dim9 增减持 | 增减持/回购/解禁 | 搜索 + 10jqka公告 | browser + search |
| Dim10 业绩预期 | 研报/预告/目标价 | 搜索 + 东财研报 | browser + search |

---

## 效率优化策略

### 并行任务分配

当候选池 > 5 只时，使用 delegate_task 并行分析：

```
Task A: 处理候选 1-3 号（全维度分析）
Task B: 处理候选 4-6 号（全维度分析）
Task C: 处理候选 7-9 号（全维度分析）
```

**⚠️ max_concurrent_children=3 限制：** `delegate_task` 每次最多 3 个并发子任务。如果候选 > 9 只，拆分多个 `delegate_task` 调用，每批 3 个任务。

**替代方案（为行业分类等轻量任务）：** 将多个股票的同类操作（如批量获取行业分类）打包进**一个** delegate_task，让子任务用 browser 依次处理所有股票。例如 11 只股票一起发送给一个子任务比 11 个独立子任务更高效且避免并发限制。

每个子任务中，按 3A (curl快查) → 3B (浏览器详见) 的顺序。

### 优先级排序（时间有限时）

如果深度分析时间不足（如 cron job 运行窗口短），按以下优先级获取数据：

```
高优先级（必做，影响最大）：
  Dim1 估值  → 最快（curl）
  Dim7 行业  → 快（1次browser搜索 + 判断）
  Dim8 机构  → 快（10jqka股东页面）
  Dim9 增减持 → 快（搜索增持公告）
  
中优先级（重要，但数据量大）：
  Dim2 盈利  → 浏览器利润表
  Dim3 成长  → 浏览器利润表（同上）
  Dim4 财务  → 浏览器资产负债表
  
低优先级（有时间再做）：
  Dim5 护城河 → 浏览器公司背景
  Dim6 技术  → 需要计算历史价格
  Dim10 业绩  → 搜索研报
```

---

## 调参指南

| 用户反馈 | 调整策略 |
|---------|---------|
| "标的太少" | 放宽换手率到 0.5%~3%，或市值降到 30亿 |
| "标的太多" | 收紧换手率到 1.5%~2.5%，增加PE上限 5-15 |
| "成长性不够" | 提高营收CAGR到 >10%，季度利润同比>20% |
| "太贵" | PE上限降到15倍，增加股息率>3% |
| "不要小盘" | 市值升到 200亿+ |
| "想跟机构" | 提高机构持仓维度权重（Dim8权重加倍到10分） |
| "关注产业趋势" | 重点分析Dim7行业景气，政策支持项加权 |
| "怕减持" | 设置Dim9股东增减持 ≤ 0分则一票否决 |

---

## 自动化执行（CRON 模式）

如果用户要求定期运行选股：

```bash
hermes cronjob create \
  --name "十维选股周报" \
  --schedule "0 9 * * 0" \
  --skills six-dimension-stock-screening,chinese-financial-data \
  --workdir /home/james/code/cclist \
  --prompt "请执行十维选股流程：Step1东财API粗筛 → Step2获取行业分类 → Step3候选深度分析(优先高优先级维度) → Step4 TTM PE验证 → Step5十维评分汇总 → 保存到十维选股_{date}.md"
```

---

## Common Pitfalls

**原有六维体系陷阱（全部保留）：**
1. East Money rate limiting → 批量调用（pz=200）避免频繁请求
2. 换手率取反 → ST/*ST股的f23可能是负值
3. PE不准确 → 务必手动计算TTM PE验证
4. ROE是季度值 → 10jqka杜邦分析显示的是单季度ROE，看12-31报告期才是完整的年ROE
5. 经营现金流≠净利润 → 对比两者比值，<0.5是重大预警
6. 北交所流动性虚高 → 去掉m:0+t:81或单独处理
7. 新股流通比例陷阱 → 上市不足2年检查流通股本占比
8. Q4亏损模式 → 连续多年Q4亏损扣成长分
9. 投资收益依赖 → 营业利润<投资收益，Dim2扣非比会暴露
10. 日落行业 → 纯地产/煤炭等Dim7行业景气直接低分

**新增维度特有陷阱：**

11. **行业判断主观性：** 行业生命周期判断有主观成分。半导体可能是成长期也可能是成熟早期，取决于细分。尽量使用**官方分类**（如信创/战略新兴产业名录）作为客观依据。

12. **机构持仓滞后性：** 10jqka股东数据是季报披露的（滞后1-2个月），不代表最新情况。如果板块已经大涨30%，可能存在"机构已在减仓但季报未体现"的问题。对于热门股，搜索 `{代码} 北向资金` 获取更实时数据。

13. **增持公告的真伪：** 有的公司发布增持公告但实际增持金额极小（如几十万），属于"象征性增持"。评级时应考虑增持金额占比（增持金额/市值>0.1%才算有意义）。

14. **解禁不等于减持：** 限售股解禁不一定都卖。但对于解禁比例>10%且当前股价较高位不远的情况，要高度警惕。查看大股东性质（国资一般不解禁就卖，创投大概率会卖）。

15. **研报噪音：** 券商研报一致预期可能有乐观偏差（为了拿上市公司IR业务）。对于已有3份以上研报且目标价比现价高50%+的情况，取中间值而非平均值。

16. **业绩预告可靠性：** 预增股票可能在正式报告前发预增公告拉高股价，然后正式报告时"利好出尽"。检查预增原因（主营增长还是非经常性损益？）。

17. **纯地产/煤炭等行业：** 这类公司在旧体系中可能因为PE低、股息高而在估值维度得高分，但新体系的Dim7行业景气会直接扣分。**两相抵消后，总分通常不会高于25分**，系统会自动回避。

18. **Sina API mktcap 单位陷阱：** Sina VIP stock API 的 `mktcap` 字段单位是 **万元**（10,000元），不是元。过滤市值≥50亿时要用 `mcap_wan >= 500000`（不是 `5_000_000_000`）。忘记这个转换会导致所有候选被错误过滤掉（因为350亿的市值会被读成350元）。

19. **East Money push2 被环境阻断：** 从中国大陆以外的环境（包括WSL）访问 `push2.eastmoney.com` 会返回"Empty reply from server"（HTTP和HTTPS均被阻）。此时不要反复重试，直接切换到方案B的Sina VIP API。browser内尝试fetch也会失败（TypeError: Failed to fetch），因为服务器直接中断连接，不是简单的跨域问题。

20. **Sina openapi_proxy 只返回北交所股票：** `money.finance.sina.com.cn/d/api/openapi_proxy.php/?__s=[["hq","hs_a","",0,1,2000]]` 只返回约60只北交所股票，不是完整的A股市场数据。不要将此作为全市场筛选的备用方案。

---

## Verification Checklist

- [ ] API数据获取成功，非空响应
- [ ] 换手率过滤正确（排除负值和超范围值）
- [ ] ST/*ST 双重过滤（API + 名称检查）
- [ ] 停牌股（f2="-"）已过滤
- [ ] 候选数量控制在 20 只以内
- [ ] 深度分析覆盖至少 5 只最高分候选
- [ ] 行业分类已获取（Dim7需要）
- [ ] TTM PE 手动验证（尤其PE<10或>50的候选）
- [ ] 四维新指标数据已尽最大努力获取
- [ ] 最终报告包含评分明细和操作建议
- [ ] 免责声明已包含
