# Sentiment — HON as of 2026-12-22

資料限制: Reddit 與 StockTwits 皆無法取得 (見下方), 零售情緒無法量化。內部交易與分析師資料來自 yf 工具, Yahoo 相關端點於執行中出現 403 / cookie 失敗, 資料時效未經獨立驗證。

## Analyst consensus
24 位分析師: 3 strong buy / 10 buy / 10 hold / 0 sell / 1 strong sell。買方側 (strong buy + buy) 13 位 (約 54%), 持有 10 位 (約 42%), 賣方側 1 位 (約 4%)。

| 期間 | strong buy | buy | hold | sell | strong sell | 合計 |
|---|---|---|---|---|---|---|
| 當期 (0m) | 3 | 10 | 10 | 0 | 1 | 24 |
| -1m | 3 | 11 | 9 | 0 | 1 | 24 |
| -2m | 3 | 11 | 9 | 0 | 1 | 24 |
| -3m | 3 | 11 | 9 | 0 | 1 | 24 |

近期變化: 相較 -1m, 買方側由 14 降為 13, 持有由 9 增為 10, 一位分析師由買轉持有 (或以彙總數字而言, 一檔評級下調)。過去三個月其餘期間無變動。yf 僅提供彙總數字, 未提供個別券商名稱與調評紀錄, 因此無法確認是哪一家機構。

目標價: yf 未提供目標價變化資料。外部搜尋的次要來源 (日期不明或早於 2026 年 12 月) 提及: J.P. Morgan 於 7/30 維持 Buy, 目標價 $262; Wolfe Research 於 2/27 升評至 Outperform; TipRanks 顯示 13 位分析師平均目標價約 $248 (日期不明)。這些數字未經交叉驗證, 僅供參考。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 無法取得 (WebFetch 回報無法連線至 reddit.com), 本次未取得任何樣本貼文。
- StockTwits: 無法取得 (api.stocktwits.com 無法解析, 需在 session 網路設定中允許該網域後才能重試)。
- X / 新聞: 單次搜尋 (WebSearch) 未找到 2026 年 12 月的零售情緒貼文。可見的文章多為財經媒體與券商評論, 非散戶論壇。
- 提及量: 無法判定相對於一般水準的高低。
- 散戶傾向: 無法判定 (資料不足)。

Themes (來自新聞與媒體, 非散戶貼文):
- 基本面: 第三季財報超越預期並上修全年展望, 但淨利與 EPS 較前一年下滑 (Trefis 與 Barchart 轉述)。
- 相對表現: 過去一年股價漲幅 (約 7%) 落後 S&P 500 (約 20%); 自 2026/5/31 至 12/14 下跌約 9.6% (Trefis)。
- 公司事件: 網路標題提及 Solstice 分拆後遭雙重評級下調, 但分析師認為仍有上行空間。日期不明, 未核實。
- 價格位置: 約 $225 (Trefis, 12/15), 低於內部人 7 至 8 月出售價 ($243-$245)。

## Insider activity
統計區間: 2026-06-22 至 2026-12-22 (6 個月)。金額單位: USD M。

| 日期 | 內部人 | 職位 | 交易 | 股數 | 金額 (USD M) | 價格 (USD) |
|---|---|---|---|---|---|---|
| 2026-07-27 | WEST KENNETH J | Officer | 賣出 | 17,032 | 4.15 | 243.77 |
| 2026-10-26 | KAPUR VIMAL M | CEO | 賣出 | 6,459 | 1.43 | 220.99 |
| 2026-10-26 | LU SU PING | General Counsel | 賣出 | 2,943 | 0.65 | 221.18 |
| 2026-08-03 | WEST KENNETH J | Officer | 賣出 | 316 | 0.08 | 245.47 |

- 6mo 有價賣出合計: USD 6.31M (4 筆, 3 位內部人)。
- 6mo 有價買入: 無紀錄。
- 同期選擇權 / 衍生性證券轉換 (與賣出同日或同期): USD 4.76M (KAPUR 0.99M、LU 0.46M、WEST 3.31M)。這些多為行權後賣出, 不是買入, 不應計入淨買入。
- 無價格紀錄的表單: 15 筆 (CFO STEPNIAK MICHAL 3 筆, CEO KAPUR 2 筆, GC LU 3 筆, 其他官員與 HAMMOUD、MASSO、REILLY 等)。性質未知 (常見為股權獎酬歸屬或稅款扣繳), 本報告不計入買賣方向。
- 董事會: 6 個月內無有價交易; 2026-04-15 的董事股權獎酬超出區間。
- 淨方向: 有價交易淨額為賣出 USD 6.31M, 無買入。

Notable:
- WEST KENNETH J (Officer): 7/27 單日賣出約 USD 4.15M, 為區間內最大單筆, 同日亦有 USD 3.31M 的衍生性證券轉換。
- KAPUR VIMAL M (CEO): 10/26 賣出 USD 1.43M, 同日轉換 USD 0.99M。
- LU SU PING (General Counsel): 10/26 賣出 USD 0.65M, 同日轉換 USD 0.46M。
- STEPNIAK MICHAL (CFO): 區間內無有價交易, 僅有無價格紀錄。

## Ownership shifts
- 機構持股: 82.49% (institutionsPercentHeld), 機構數 2,864。
- 內部人持股: 0.058%。
- 趨勢: yf 僅提供單一時點快照, 無法判斷機構集中度的變化方向。

## Net sentiment score
Composite: **neutral** (信心: 低)。
- 分析師: 偏多 (買方側約 54%, 賣方側僅 1 位, 三個月內無明顯惡化)。信心中等。
- 內部人: 偏空 (6 個月無買入, 有價賣出 USD 6.31M, 含 CEO 與 GC)。內部人賣出常見於分散持股或獎酬行權, 其訊號強度較弱。
- 零售: 無法判定 (資料缺)。

Divergence flag: **無法判定**。零售資料缺, 無法比較零售與分析師的傾向。分析師與內部人之間存在明顯分歧 (分析師偏多、內部人淨賣出), 此為本次可確認的一項分歧, 但解讀仍需參考內部人賣出的一般性因素。

重新檢查建議 (非交易建議): 待 api.stocktwits.com 與 reddit.com 納入允許網域後重跑零售部分; 確認 yf 資料時效 (Yahoo 端點失敗); 取得個別分析師調評與目標價變化紀錄。

SENTIMENT REPORT COMPLETE
