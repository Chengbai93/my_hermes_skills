# Session Findings: 2026-04-30 International Sources

Key articles found via CNN Lite + Jerusalem Post during gold/Iran war research. These document specific article patterns to look for in future sessions.

Originally from `international-sources-access` skill (absorbed into umbrella).

## CNN Lite Articles Found

### 1. FOMC — Powell's Last Meeting (Apr 29, 2026)
- **URL pattern**: On lite.cnn.com, look for headline "Key takeaways from Powell's last meeting as Fed chair"
- **Author**: Bryan Mena
- **Key data points**:
  - Rate held at 3.50-3.75% (third consecutive hold)
  - Powell confirmed stepping aside May 15
  - Kevin Warsh (Trump nominee) cleared Senate Banking Committee
  - 3 hawkish voters opposed "easing bias" in statement
  - First time since Oct 1992 with 4 dissents
  - Statement: "Middle East developments contribute to high uncertainty"
  - Powell: "not close to hiking... but it's a perfectly good argument to be having"
- **Search term on lite.cnn.com**: Look for "Powell" or "FOMC" in headlines

### 2. Iran War Cost (Apr 29, 2026)
- **URL pattern**: "Pentagon's $25 billion cost estimate for Iran war is low"
- **Authors**: Natasha Bertrand, Zachary Cohen
- **Key data points**:
  - Pentagon official stated $25B total cost
  - Sources say real cost is $40-50B (including base repairs)
  - 9 US military sites damaged in 48 hours (Bahrain, Kuwait, Iraq, UAE, Qatar)
  - THAAD radar destroyed in Jordan
  - Pentagon requested $200B+ in additional funding
  - FY2027 defense budget $1.5T (42% increase)
- **Search term**: Look for "Pentagon" or "Iran" in headlines

### 3. Trump + Iran Strategy (Apr 29, 2026)
- **Headlines found**:
  - "Trump sees blockade extension as best option for forcing Iran back to the negotiating table"
  - "How traffic through the Strait of Hormuz shrank to a trickle – a visual deep dive"
- **Key data points**:
  - Trump prefers extending naval blockade over escalation
  - Hormuz Strait traffic "shrunk to a trickle"
  - WTI crude hit $119/barrel
  - World Bank warns 24% energy price surge if blockade continues into May
  - Trump on Iran: "A whole civilization will die tonight..."
- **Search term**: "Iran" or "Hormuz" or "blockade"

### 4. Trump + Artemis + Iran Q&A (Apr 29, 2026)
- **Headline**: "Trump welcomes Artemis II astronauts to Oval Office — and fields questions on Iran, Comey and UFOs"
- **Key quote**: Trump said Ukraine and Iran wars would end on a "similar timetable"
- **Search term**: "Artemis" or "astronauts"

## Jerusalem Post Articles Found

### 5. CENTCOM Strike Plans
- **Headline**: "CENTCOM prepares renewed strikes on Iran, NATO tensions rise over reopening of Strait of Hormuz"
- **Also**: "CENTCOM prepares 'short and powerful' wave of strikes on Iran, Trump to be briefed on plan - Axios"
- **Page**: `https://www.jpost.com/middle-east/iran-news`
- **Search term**: "CENTCOM" or "Iran" on jpost.com

### 6. Trump Blockade Policy
- **Headline**: "Trump: Iranian naval blockade stays until Tehran agrees to nuclear deal - Axios"
- **Page**: Same Iran news page
- **Search term**: "blockade" or "nuclear deal"

### 7. New Sanctions
- **Headline**: "US imposes fresh sanctions targeting Iran's covert 'shadow banking' financial network"
- **Also**: Sanctions on Chinese "teapot" refinery for buying Iranian oil
- **Search term**: "sanctions" or "shadow banking"

### 8. Israel-China-Iran Analysis
- **Headline**: "How do Israel, China view their dispute over Iran - analysis"
- **Author**: Yonah Jeremy Bob, Apr 29, 2026
- **Key angle**: China maintains positive relations with both Israel and Iran

## Market Structure Insight (from stock screening)

**Turnover rate vs market cap relationship**:
- A-shares with market cap > 100亿 have natural turnover rates of 0.2%-2%
- 3%-5% turnover with > 100亿 market cap is extremely rare — only Beijing Stock Exchange stocks meet this in the current market
- For stock screening tasks targeting "low volume sideways", the realistic turnover range is 0.1%-1.2%
- For "moderately active" screening, 1%-3% is the workable range for large caps

## Accessibility Notes (Apr 2026)

| Source | Status | Notes |
|--------|--------|-------|
| lite.cnn.com | ✅ Works | Fast, text-only, full articles |
| jpost.com | ✅ Works | Category pages load; individual articles may need JS |
| push2.eastmoney.com | ❌ Rate-limited | After ~5 calls returns empty |
| Sina hq.sinajs.cn | ✅ Works | Individual stock quotes always work |
| Sina openapi_proxy.php | ⚠️ Partial | Only returns BJ exchange stocks from China |
| iwencai.com | ⚠️ Free limited | 免费版无法筛选复杂条件 |
