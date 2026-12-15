# Sentiment — GLW (Corning) as of 2026-12-16

資料說明：今日實際日期為 2026-12-15，報告以 2026-12-16 為基準日。2026-12-16 之後的資料一律視為未知。yf 工具的 Yahoo 連線被代理拒絕，analyst / insider / holders 數據為快取。Reddit 直接存取與 StockTwits API 在本環境不可用，社群面僅能透過 WebSearch 的第三方摘要取得，無法做貼文層級抽樣。

## Analyst consensus

快取 rec_summary（幣別：份數，非金額）：當前 19 家，1 strong buy / 14 buy / 4 hold / 0 sell / 0 strong sell。即 **15 buy（含 strong buy）/ 4 hold / 0 sell**。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 當期 (0m) | 1 | 14 | 4 | 0 | 0 |
| -1m | 1 | 14 | 4 | 0 | 0 |
| -2m | 1 | 13 | 4 | 0 | 0 |
| -3m | 0 | 13 | 5 | 0 | 0 |

趨勢：3 個月內 buy 系（含 strong buy）由 13 增至 15，hold 由 5 降至 4，無 sell。

近期評等動作（WebSearch 摘要，可信度不一）：
- **Morgan Stanley**：維持 Equal Weight（中性），目標價由 $82 上調至 $98。來源日期標示 Dec 16 但未註明年份，另一來源標示 Dec 17（晚於基準日）。日期不確定，視為未確認。
- **UBS**：目標價上調至 $109（12/3），僅見單一來源（Tickeron），未與一手資料核對。
- **JPMorgan**：下調至 Neutral，目標價 $175（2026-04-16），屬較早期動作。
- **Jefferies**：以 $134 首次覆蓋（11/11）。
- **Seeking Alpha 文章**：評等下調至 Sell（10/17），理由為估值與 AI photonics 風險。屬獨立分析師意見，不計入上方統計。
- **目標價共識衝突**：Tickeron 給 Moderate Buy、平均目標 $94.54；Investing.com 另給平均目標 $171.89、最高 $220。兩者差距過大，且 $94.54 與近期成交價（約 $146–152）不相符，本報告不採用 $94.54。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**：直接 JSON 端點不可用。以 AltIndex 摘要（自動化 NLP，非原始貼文）推估，GLW sentiment 分數 93/100，判讀為 bullish，但該摘要的時間點不明。另一篇 247WallStreet（2026-04）報導 r/wallstreetbets 情緒於財報前一週維持 80–85 高檔。兩者皆非 12 月資料。
- **StockTwits / X**：StockTwits 新聞標題曾報導「GLW 因與 NVIDIA 光連接合作逼近歷史新高」（2026-05 前後），屬 retail 追價語境。無 12 月貼文樣本。
- **Autobound 的 "263 Reddit mentions"**：為 Corning 公司名稱的廣域匹配，非 GLW ticker 討論量，不採用。
- **聲量（相對）**：無法量化。現有資料都無 12 月的提及數，只能定性描述「2026 年上半年至中段聲量高、語氣偏多」，12 月聲量未確認。

Themes（依 WebSearch 摘要歸納的重複主題）：
1. **AI 光連接 / 資料中心**：多數正面論述的核心，與 NVIDIA 合作相關。
2. **大型客戶合約**：Meta 多年期約 $6B 合作被視為營收能見度依據。
3. **NVIDIA warrant 稀釋疑慮**：依 SEC 申報，Corning 發行可購買至多 15M 股、行權價 $180 的 warrant，屬少數偏空的討論點。
4. **估值與 AI 風險**：JPMorgan 下調、Seeking Alpha 下調之論述集中於此，是主要空方論點。
5. **內部人出售**：零星出現於討論中，多作為估值偏高的佐證。

Quote samples（標題層級，非貼文原文）：
- 「GLW Stock On Track For Record High On Optical Connectivity Tie-Up With NVIDIA」（StockTwits 新聞標題，2026-05 前後）
- 「Is Wall Street Bullish or Bearish on Corning Stock?」（Yahoo Finance 分析文標題，日期不明）

## Insider activity

金額單位：USD，以 M 表示。6 個月窗口為 2026-06-16 至 2026-12-16。

| 期間 | 買入 | 賣出 | 筆數與備註 |
|---|---|---|---|
| 6mo 窗口內 | $0.00M | $3.48M | 2 筆公開市場賣出，0 筆公開市場買入 |
| 2026-05 叢集（窗口外，供脈絡） | $0.00M | 約 $35.4M | 約 11 筆公開市場賣出，集中 5/6–5/22 |

窗口內明細：
- 2026-09-04 GULLO MICHELLE L（Officer）：賣出 9,874 股 @ $152.29，約 $1.50M
- 2026-08-28 STEVERSON LEWIS A（Officer）：賣出 13,100 股 @ $151.29，約 $1.98M

窗口外重點（脈絡）：
- 2026-06-09 WEEKS WENDELL P.（CEO）：選擇權行權 100,000 股後賣出 100,000 股 @ $186.46，約 $18.65M。屬窗口邊緣外（6/9 早於 6/16）。
- 2026-05-22 AMIN JAYMIN（CTO）：賣出 27,395 股 @ $192.14，約 $5.26M。
- 2026-05-08 STEVERSON LEWIS A（Officer）：賣出 27,750 股 @ $196.06，約 $5.44M。

觀察：
- 賣價由 5 月約 $185–208 降至 8–9 月約 $151–152，同一時期 insider 賣出規模與頻率明顯下降。
- 大多數 CEO / CFO / COO 的大額賣出集中於 2026 年 5–6 月，多為行權或有計畫性質的出售，未見高階主管公開市場買入。
- 資料最後一筆為 2026-09-04。9/4 至 12/16 之間的 Form 4 可能未被快取，窗口內數字可能低估，需再以一手來源（SEC EDGAR）確認。
- 持股層面：insider 持股 8.14%（holders 快取）。

## Ownership shifts

快取 major_holders：
- 機構持股占已發行股數 72.97%，占流通股數 79.43%，機構數量 3,009 家。
- Insider 持股 8.14%。

趨勢：快取只有當期快照，無歷史序列，無法判斷機構集中度是增加或減少。需要 13F 季度資料才能判斷。

## Net sentiment score

- **分析師面**：偏多（15 buy / 4 hold / 0 sell，近 3 個月 buy 增加）。但 Morgan Stanley / JPMorgan 為中性，Seeking Alpha 有 Sell 論述，且目標價資料互相矛盾，共識強度中等。
- **散戶面**：偏多（AltIndex 93/100、WSB 4 月高檔）。但資料多為 2026 上半年，無 12 月樣本，時效性弱。
- **內部人面**：偏空（6mo 窗口內 $3.48M 賣出、0 買入；2026 上半年大量賣出）。但多為行權後賣出，不一定是看空訊號。
- **綜合判讀**：**偏多（neutral-to-bullish）**，信心度**低至中**。主要扣分因素是散戶資料過時、目標價共識無法核實、內部人在股價較高時大量減持。

Divergence flag：**是（部分）**。
- 散戶與分析師方向大致一致（皆偏多），兩者沒有明顯背離。
- Insider 行為與分析師及散戶方向相反：分析師與散戶偏多，但高階主管在 5–6 月高價區大量賣出，之後僅小額零星賣出。此背離值得留意，但 insider 賣出的解讀需結合行權到期與計畫性交易。

資料限制摘要：
1. yf 的 Yahoo 端點被代理拒絕，analyst / insider / holders 為快取，最後更新時間不明。
2. Reddit 直接存取與 StockTwits API 不可用，社群面為第三方摘要，無 12 月貼文。
3. 目標價與股價來源互相矛盾，部分數字已排除。
4. Morgan Stanley 12/16 與 12/17 日期衝突，依基準日規則，12/17 視為未知。

SENTIMENT REPORT COMPLETE
