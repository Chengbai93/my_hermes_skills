---
name: us-stock-ipo-scanner
description: |
  美股IPO机会扫描与早期信号捕获。用于发现美股新股、IPO、直接上市、基金等投资机会。
  当用户提到：美股、IPO、新股、上市、new listing、IPO scanner、IPO机会、错过股票、VCX、Fundrise等关键词时触发此技能。
  包含三层信号源架构：Layer 1新机会发现、Layer 2起飞信号、Layer 3爆发确认，以及关键词监控列表。
---

# 美股IPO机会扫描 🍇

## 核心理念

**真正有价值的信号顺序是：Twitter → Reddit → Benzinga → 新闻媒体**

大多数人的问题是"只看新闻"，错过了早期信号。

---

## 三层信号源架构

### 🟢 Layer 1：新机会发现（核心）

| 来源 | RSS地址 | 用途 |
|------|---------|------|
| Invezz IPO Feed（强烈推荐） | https://invezz.com/news/stocks/ipos/feed/ | 覆盖全球IPO + listing + 新基金 |
| Nasdaq IPO页面 | 需用RSS.app转：https://www.nasdaq.com/market-activity/ipos | 隐藏金矿 |
| CNBC IPO News | https://www.cnbc.com/id/100003114/device/rss/rss.html | 偏慢但有确认价值 |
| Seeking Alpha IPO | https://seekingalpha.com/market-news/ipos.xml | 交易视角 |

**Reddit搜索RSS：**
- https://www.reddit.com/search.rss?q=IPO
- https://www.reddit.com/search.rss?q=new+listing
- https://www.reddit.com/search.rss?q=AI+stock

### 🟡 Layer 2：起飞信号

| 来源 | RSS地址 | 用途 |
|------|---------|------|
| Benzinga 通用新闻 | https://www.benzinga.com/feed | 必须重仓的信号源 |
| Benzinga Markets | https://www.benzinga.com/markets.rss | 市场异动 |
| Benzinga Trading Ideas | https://www.benzinga.com/trading-ideas.rss | 交易思路 |
| Benzinga Stock Ideas | https://www.benzinga.com/stock-ideas.rss | 个股推荐 |
| Invezz AI热点 | https://invezz.com/news/stocks/artificial-intelligence/feed/ | 题材热点 |

**Twitter关键词RSS（最重要）：**
用 https://rss.app 生成，监控关键词：
- $VCX（已有标的变化）
- "new listing"
- "direct listing"
- "closed-end fund"
- "AI exposure"
- "pre IPO exposure"
- "SpaceX fund"
- "new ETF"

### 🔴 Layer 3：爆发确认

| 来源 | RSS地址 | 用途 |
|------|---------|------|
| Reddit WSB | https://www.reddit.com/r/wallstreetbets/.rss | 妖股爆发前夜 |
| Reddit stocks | https://www.reddit.com/r/stocks/.rss | 股票讨论 |
| Benzinga Breaking | https://www.benzinga.com/feed | 突发新闻 |

---

## VCX类标的专用关键词

当发现类似VCX（Fundrise Innovation Fund）的机会时，监控这些关键词：

```
new listing
direct listing
closed-end fund
AI exposure
pre IPO exposure
SpaceX fund
VC fund
new ETF
$XXX (具体股票代码)
```

---

---

## 实战已知问题 / Pitfalls (2026-05-06实测)

### 信号源可用性

大多数国际网站有强力反爬/Cloudflare防护，`curl` 直接抓 RSS 经常被挡。实测情况：

| 源 | 状态 | 绕过方法 |
|---|------|---------|
| **Seeking Alpha IPO RSS** | ✅ **实测可用** | 必须用 **browser_navigate**（非 curl），然后用 `browser_console()` 执行 `document.body.innerText` 提取 XML 全文。curl 返回空。 |
| **CNN Lite** (lite.cnn.com) | ✅ 可用 | 轻量无 JS，适合宏观/新闻背景 |
| **Invezz IPO Feed** | ❌ Cloudflare 挑战 | curl 和浏览器均被挡 |
| **Nasdaq IPO 页面** | ❌ HTTP2 协议错误 | 浏览器无法加载 |
| **CNBC IPO RSS** | ❌ 403 Access Denied | 限制了直接访问 |
| **Reddit (所有 RSS)** | ❌ 连接重置/超时 | 浏览器也无法加载 |
| **Benzinga** | ❌ 超时 | 全部超时 |
| **MarketBeat / Yahoo Finance** | ❌ Cloudflare / 区域限制 | 不可用 |

### 推荐工作流

```
# 步骤1：用浏览器打开 Seeking Alpha IPO RSS
browser_navigate(url="https://seekingalpha.com/market-news/ipos.xml")

# 步骤2：提取 XML 全文
browser_console(expression="document.body.innerText")

# 步骤3：手动解析 items（每个 <item> 含 <title>, <link>, <pubDate>, <category>）
# 步骤4：点击最有希望的 article link 获取详情（注意 Seeking Alpha 会触发二次验证）
# 步骤5：用 CNN Lite 补充宏观/行业背景
browser_navigate(url="https://lite.cnn.com/")
```

### 其他注意
- 用户有 VPN，不要求 Sina 兜底 —— 直接用国际源
- Seeking Alpha 文章页面有 bot 检测（"Press & Hold to confirm you are human"），无法自动绕过 —— 只能依赖 RSS 摘要
- RSS 解析后输出格式：标题、链接、发布时间、关联标的

---

## 进阶：自动雷达（可选）

如需更自动化，可以实现：

1. **RSS → NLP → 打标签 → 自动提醒**
2. **设置类似VCX标的出现的推送**

详细内容见 [sources.md](references/sources.md)

---

## 使用方式

1. 定期扫描 Layer 1 sources 获取新机会
2. 发现潜在标的后，用 Layer 2 关键词监控进一步确认
3. 参考 Layer 3 确认市场情绪
4. 符合条件时推送提醒用户

---

## 输出格式

扫描报告包含：
- 📌 新发现标的（来源、关键词、初步分析）
- 🔥 起飞信号（Layer 2 验证情况）
- 📊 市场情绪（Layer 3 参考）
- 💡 建议（是否需要深入研究）