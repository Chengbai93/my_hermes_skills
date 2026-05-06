# Chinese Financial Data API Endpoints

## 1. Sina Finance Real-time Quotes

**URL:** `https://hq.sinajs.cn/list={codes}`

**Method:** GET

**Required Headers:**
```
Referer: https://finance.sina.com.cn
```

**Parameters:**
- `list`: comma-separated stock/index codes with exchange prefix

**Exchange Prefixes:**
| Exchange | Prefix | Example |
|----------|--------|---------|
| Shanghai A | `sh` | sh600519 (茅台) |
| Shenzhen A | `sz` | sz000001 (平安银行) |
| Shanghai Index | `sh` | sh000001 (上证指数) |
| Shenzhen Index | `sz` | sz399001 (深证成指) |

**Common Index Codes:**
| Code | Name | Description |
|------|------|-------------|
| sh000001 | 上证指数 | Shanghai Composite |
| sz399001 | 深证成指 | Shenzhen Component |
| sz399300 | 沪深300 | CSI 300 |
| sh000688 | 科创50 | STAR 50 |
| sz399006 | 创业板指 | ChiNext |

**Response Format (raw GBK):**
```
var hq_str_sh000001="上证指数,4061.8221,4078.6374,4107.5144,4112.1518,4061.8221,0,0,614221451,1126615371065,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2026-04-29,15:27:33,00,";
```

**Field Index (comma-separated):**
| Index | Field |
|-------|-------|
| 0 | Name |
| 1 | Open |
| 2 | Previous Close |
| 3 | Current Price |
| 4 | High |
| 5 | Low |
| ... | (other fields vary) |
| 30 | Date |
| 31 | Time |

## 2. East Money Search

**URL:** `https://search-api-web.eastmoney.com/search/jsonp`

**Method:** GET

**Parameters:** `cb` (callback name), `param` (URL-encoded JSON)

**Search Param JSON Schema:**
```json
{
  "uid": "",
  "keyword": "search query",
  "type": ["cmsArticleWebOld"],
  "client": "web",
  "clientType": "web",
  "param": {
    "cmsArticleWebOld": {
      "searchScope": "default",
      "sort": "default",
      "pageIndex": 1,
      "pageSize": 10
    }
  }
}
```

**Response:** JSONP (`jQuery({...})`) — strip wrapper before parsing.

**Result Fields (cmsArticleWebOld):**
| Field | Description |
|-------|-------------|
| date | Publish datetime |
| title | Article title (may contain `<em>` highlight tags) |
| content | Article excerpt/abstract |
| url | Link to full article |
| mediaName | Source outlet |

## 3. East Money Full Article Pages

**URL Pattern:** `http://finance.eastmoney.com/a/{articleId}.html`

**Method:** GET

No special headers needed. The `<p>` tags contain the article body — extract via `BeautifulSoup` or regex, or view in browser tool.

## 4. Sina Finance Announcements Page

**URL:** `https://vip.stock.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?stockid={code}`

Shows list of recent company announcements.

## Encoding

Sina: GBK → decode with `iconv -f GBK -t UTF-8` or Python `requests.Response` auto-detect usually works if you set `.encoding = 'gbk'`, but `iconv` is more reliable.

East Money: UTF-8 (no conversion needed).
