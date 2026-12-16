# Sentiment — QUBT as of 2026-12-16

> 資料品質警示：yf 工具走 cache fallback（Yahoo 連線被代理 403），recommendations 與 rec_summary 四個期間數字完全相同，判定為舊快取而非近期即時資料。Reddit、StockTwits 無法取得。下列結論信心偏低。

## Analyst consensus

| 項目 | 數值 |
|---|---|
| Strong Buy / Buy | 0 / 4 |
| Hold | 2 |
| Sell / Strong Sell | 0 / 0 |
| **BUY%（Buy + Strong Buy 占全部評等）** | **66.7%（4 / 6）** |
| 資料時效 | 快取，期間 0m 至 -3m 數字皆相同，無法判斷近期是否有變動 |

- 近期升降評：yf recommendations 未顯示期間內評等變動，無法確認近期升級或降級。
- 目標價：yf 未提供。網路搜尋結果僅有 2025 年底的資料（Wedbush 中性、目標價 12 美元；Ascendiant 買進，平均目標價約 20.40 美元；Investing.com 平均目標價約 18.33 美元）。這些是舊資料，不能當成 2026-12 的共識目標價。
- 結論：評等結構為多數買進，但因資料陳舊，只能當作方向參考。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。兩個搜尋端點皆無法連線（Claude Code 無法存取 www.reddit.com）。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（DNS ENOTFOUND），需在 session 網路設定中允許該網域。
- X / 新聞：網路搜尋找到的內容時間混雜。
  - 2026-12-03 一則 Finviz 文章提到量子糾錯技術投資與分析師情緒正面，股價當日上漲；該日期需再查證，因其他結果多為 2025 年。
  - Motley Fool 等評論偏保守，認為估值相對營收偏高、屬高風險投機標的。這些是 2025 年前後的文章，時效性不足。
- 聲量（mention count）：無法量化，DATA_UNAVAILABLE。
- 散戶傾向（bullish / bearish / mixed）：DATA_UNAVAILABLE。
- 主要主題（可從新聞推得，非散戶原文）：量子運算商業化進度、營收與估值比、量子安全密碼（post-quantum cryptography）相關政策題材。

## Insider activity

網路與 yf 近六個月（2026-06-16 至 2026-12-16）內共 4 筆紀錄，皆為 2026-08-20 的同一人：

- 淨額：open-market 買入 $0，賣出 $0。
- 唯一人物：HUANG YUPING（Chief Executive Officer）。
  - 股票獎勵（Stock Award / Grant）：584,897 股，帳面價值約 $5.23M（以 8.95 元計）。
  - 股票獎勵：584,897 股，帳面價值約 $4.76M（以 8.14 元計）。
  - 衍生性證券轉換（Conversion of Exercise of derivative security）：584,897 股，約 $4.76M，共 2 筆。
- 解讀：這些是獎勵與衍生性證券轉換，不是市場買賣，訊號強度低。
- 較早紀錄（不計入六個月）：2026-05-28 CEO 與其他高階主管有 0 元獎勵；2026-04-13 董事有每人約 22,123 股、約 $0.15M 的獎勵。
- 歷史紀錄中有 2025 年 CEO 與董事的賣出與贈與，但已超出六個月範圍。

## Ownership shifts

- 內部人持股：12.1%。
- 機構持股：48.7%（流通股占比 55.5%），機構數 443 家。
- 前十大機構（13F 截至 2026-09-30）：
  - 增持 6 家：Mirae Asset（+63.5%）、Susquehanna（+143%）、Morgan Stanley（+16.2%）、Geode（+1.6%）、State Street（+1.4%）、Vanguard Capital（+1.3%）。
  - 減持 4 家：BlackRock（-2.9%）、Defiance ETFs（-1.4%）、Penserra（-2.2%）、Vanguard Portfolio Management（-1.1%）。
- 前十大以被動與 ETF 持有為主，集中度偏高。
- 資料警示：yf 的 pctHeld 欄位數字（例如 BlackRock 59.3%）與一般流通股規模不符，不宜直接引用持股百分比，應以股數與變動方向為主。

## Net sentiment score

- 綜合判斷：**中性（偏多，信心低）**
  - 分析師：多數買進（66.7%），但資料為快取且目標價陳舊，權重降低。
  - 內部人：近六個月無市場買賣，僅獎勵與轉換，無明顯訊號。
  - 機構：前十大淨增減互見，增持略多於減持，屬中性偏正面。
  - 散戶：無資料，無法納入。
- 信心：低。主要因 Reddit、StockTwits 皆不可得，且分析師與價格資料皆為快取或舊資料。

- Divergence flag：**DATA_UNAVAILABLE**（無散戶傾向，無法判斷散戶與分析師是否背離）。

- 待補資料：
  1. 重新抓取 yf recommendations 與 rec_summary 的即時資料，確認 4 買 2 持是否為最新。
  2. 允許 api.stocktwits.com 與 Reddit 存取，補上散戶聲量與傾向。
  3. 查證 2026-12-03 與 12 月初股價資料（網路結果顯示 5.46 元，但年份不明）。

SENTIMENT REPORT COMPLETE
