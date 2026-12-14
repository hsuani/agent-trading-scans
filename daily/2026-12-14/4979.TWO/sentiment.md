# Sentiment — 4979.TWO (華星光) as of 2026-12-14

資料完整度說明：Yahoo 相關端點在本環境多數連線遭 proxy 403 拒絕，yf 工具回傳的是快取資料（rec_summary 僅涵蓋 2 位分析師）。台灣本地券商評等改以 WebSearch 補足，日期分散於 2026 年 7 月至 11 月之間。Reddit、StockTwits 與 X 的直接查詢未取得可用資料，標記為 DATA_UNAVAILABLE。

## Analyst consensus

**yf 彙整（Yahoo 口徑，cache）**：2 buy-side 評等（1 strongBuy + 1 buy）/ 0 hold / 0 sell。0m、-1m、-2m 三期完全相同，近三個月無評等變動。覆蓋面偏窄，不代表台股完整券商共識。

**台灣本地券商（WebSearch，各家日期不同）**：

| 券商 | 評等 | 目標價（TWD） | 2026E EPS | 2027E EPS | 近期動作 |
|---|---|---|---|---|---|
| 統一投顧 | 買進（首次） | 800 | 7.69 | 15.88 | 約 2026-08 底首次給予買進 |
| 台新投顧 | 買進（維持） | 500 | 7.72 | 16.13 | 維持，預估明年獲利翻倍 |
| 華南投顧 | 買進（維持） | 643 | 7.18 | 11.27 | 目標價由 630 上調至 643 |
| 中信投顧 | 增加持股 | 656 | 6.10 | 10.94 | 目標價由 746 下調至 656 |

- 上述四家合計為 4 買進類、0 持有、0 賣出（中信「增加持股」視為正向評等）。
- Investing.com 彙整（資料停留於 2026-07）：12 個月平均目標價 TWD 475、高點 700、低點 250，僅計入 2 位分析師，與本地券商數字不一致，僅供參考。
- 目標價分歧大（500 至 800），主因是各家 2027E EPS 假設差距大（10.94 至 16.13）。下修者（中信）與上修者（華南）並存，代表分析師對獲利節奏仍有分歧。
- 2026 年前三季營收約 41.12 億 TWD（年增 27.29%），統一與台新估 2026 全年營收約 60.62 億 TWD，隱含 Q4 約 19.5 億 TWD，與 1-9 月實際月均約 4.6 億 TWD 的走勢相符，數量級無誤。

**Recent moves**：本地券商近期以上調或維持為主（華南上調、統一首評買進），中信為唯一下修目標價者。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**：DATA_UNAVAILABLE。WebSearch 僅回傳 Applied Optoelectronics（AAOI，美股）相關的第三方彙整，與本檔標的 4979.TWO 無直接對應，不納入計算。
- **StockTwits**：DATA_UNAVAILABLE（未在本次工具範圍內取得資料）。
- **X / 新聞論壇**：WebSearch 未找到 2026 年 12 月的 PTT 或 Dcard 討論串。找到一篇 Dcard 個股分析文，但頁面未顯示發文日期，無法確認時效。
- **散戶討論量（定性）**：無法量化。已知 2026 年 10 月有「注意股」標示及注意交易資訊公告，短期交易關注度有上升跡象，但無法換算成提及次數。
- **Themes（從財經媒體與論壇轉述中歸納）**：
  - CPO（共封裝光學）與矽光子題材，華星光被定位為外置雷射光源（磷化銦、雷射元件）的卡位者。
  - 800G 放量至 1.6T 小量出貨，2027 年成長動能。
  - 桃園新廠（投資逾 10 億 TWD，產能約 2027 下半年後開出）與美系網通大廠供應鏈切入。
  - 估值與追高風險：本益比與股價大幅上漲後的回檔（2026-11-16 單日下跌約 9.9%）。
  - 量產時程不確定（CPO 規模量產普遍被認為落在 2026 下半年後、2027 年逐步放量）。
- **Retail tilt（推定）**：偏多但波動大，分歧集中在估值與量產時程。此判斷主要來自媒體與分析師專欄的語氣，非直接的散戶貼文樣本，信心低。

## Insider activity

- yf insider 回傳空陣列（[]），但同次呼叫伴隨多個 Yahoo 端點 403，無法確認這是「無申報」還是「資料抓取失敗」，因此 6 個月淨買賣金額標記為 DATA_UNAVAILABLE。
- 本地官方來源為公開資訊觀測站（MOPS）董監持股異動申報，本次 WebSearch 未取得相關內容。
- 結論：無法判斷 CEO、CFO 或其他董監事的買賣方向與金額。

## Ownership shifts

- yf major_holders（快照，無時間序列）：內部人持股 11.99%、法人持股 31.77%（占流通股 36.10%）、法人機構數 40。
- 無法比較近期法人持股增減趨勢，標記為 DATA_UNAVAILABLE（趨勢）。

## Net sentiment score

**Composite：偏多（bullish），信心低。**

- 分析師面：偏多。4 家本地券商皆為買進或增加持股，目標價區間 500 至 800，無賣出評等。但 yf 口徑僅 2 位分析師，覆蓋面窄。
- 散戶面：偏多但未能驗證，以 CPO 題材為主，夾雜估值與波動疑慮。
- 內部人面：無法判斷（DATA_UNAVAILABLE）。
- 綜合：以分析師正向評等為主要支撐，散戶面因缺乏 2026 年 12 月樣本，信心降低。

**Divergence flag：no（無法確認）。** 目前沒有證據顯示散戶與分析師明顯反向。但散戶端證據薄弱，若取得 PTT、Dcard 或 StockTwits 的 12 月樣本後可重新判斷。

## Data gaps

- Reddit、StockTwits、X：DATA_UNAVAILABLE
- Insider 6 個月買賣：DATA_UNAVAILABLE
- 法人持股時間序列：DATA_UNAVAILABLE
- 2026-12 當月股價：來源不一致（同期頁面間互相矛盾），本檔未採用任何股價數字
- 分析師評等日期多為 2026 年 7 至 11 月，未必反映 12 月的最新共識

## Sources (WebSearch)

- https://goodinfo.tw/tw/StockDetail.asp?STOCK_ID=4979
- https://money.udn.com/money/amp/story/5607/9150834
- https://www.moneyweekly.com.tw/_Article?AID=255510
- https://hk.investing.com/equities/luxnet
- https://wantrich.chinatimes.com/news/20261111900007-420101
- https://wantrich.chinatimes.com/news/20260831900390-420101
- https://wantrich.chinatimes.com/news/20261211900001-420101
- https://money.udn.com/money/amp/story/5607/9419821
- https://money.udn.com/money/amp/story/5607/9455655
- https://money.udn.com/money/amp/story/5607/9432384
- https://www.dcard.tw/f/stock/p/259625801
- https://www.cnyes.com/twstock/cb.aspx?code=4979
- https://www.statementdog.com/analysis/4979

SENTIMENT REPORT COMPLETE
