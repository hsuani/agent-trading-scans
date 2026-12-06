# Sentiment — ANT as of 2026-12-07

## 標的識別與警示
- yf info 解析結果: **ANT = Anthropic, PBC**（Nasdaq 上市，2026 年 11 月 IPO，發行價 $83）。產業為 Software - Application，sector Technology。
- 歧義: `ANT` 在其他來源可對應 Antero Resources（舊代號 AR 不符，但搜尋結果曾混入）、ANT Coin（加密資產）、Antalpha（ANTA）等。本報告一律以 Anthropic 為準。
- 日期警示: 今日實際日期為 2026-12-06，as-of 2026-12-07 為未來日期。本報告所有市場資料止於 2026-12-03 至 12-01 之間可查到的最新數據，並非 12-07 收盤後資料。

## Analyst consensus
- rec_summary（最新快照 period 0m）: **14 buy（含 strong buy 3）/ 3 hold / 0 sell / 1 strong sell**，合計 18 家。
- 趨勢（僅兩個有效快照）:
  - -1m: 14 buy / 3 hold / 0 sell / 0 strong sell（合計 17 家）
  - 0m: 14 buy / 3 hold / 0 sell / 1 strong sell（合計 18 家）
  - 唯一變動是新增 1 家 strong sell 與覆蓋家數 17 → 18。-2m 快照全為 0，視為無資料。
- 近期評等動作（網路報導，未經 yf 確認）: HSBC 首次覆蓋 Hold，目標價 $90；CLSA 示警估值後風險；Dan Ives 正面；Canaccord 給出約 60% 上漲空間（對應 IPO 價附近）。目標價區間約 $90–$125。
- 註: 網路彙整（Koyfin 經 Stocktwits）稱 14 buy / 4 hold，與 yf 快照的 3 hold 不符，以 yf 快照為準，差異列為待核實。
- 彙整: 分析師整體偏多，但估值與 IPO 後回檔是主要保留理由。

## Retail social
- Reddit: 本次無法直接取得 r/wallstreetbets、r/stocks 的 JSON 搜尋（WebFetch 於沙盒被封鎖），以 WebSearch 代替。未找到 ANT 專屬的 WSB 或 r/stocks 主題串，無法評估 Reddit 提及量與 tilt，標為**資料缺口**。
- StockTwits: 近期文章顯示情緒標籤多次變動。IPO 後一度為 "extremely bullish"（接近 98/100），之後降為 "bullish"，最新一則報導為 "bearish"，同時訊息量大增。Symbol 頁面顯示 Bullish 分數 70，但無日期，參考價值有限。
- 民調: StockTwits 民調逾 17,000 票中約 84% 表示不打算買進回檔。
- X 與新聞: Kobeissi Letter 等 X 帳號曾指出 $ANT 為散戶當日買進第二多的股票；Motley Fool 報導 IPO 有最多 20% 配售給散戶。
- Blind 與 Digg（匿名、AI 摘要，未驗證）: 有人認為公司趕在獲利前 IPO 讓早期股東套現，也有人認為估值過高、未獲利。
- 代表性散戶言論（引述 ≤15 字）: 
  - 「retail traders wait for a better entry」（StockTwits 標題語意）
  - 「they may just sell it off」（Blind 留言）
- 主題（themes）: (1) IPO 後回檔是否跌破發行價 $83；(2) 估值與 AI 競爭壓縮毛利；(3) 散戶是否追高或等待；(4) 內部人 IPO 售股。
- 散戶傾向: **偏空至中性（mixed，近期偏空）**。IPO 初期偏多，近期轉為觀望或偏空。

## Insider activity
- yf insider 工具回傳空陣列（快取缺漏）。**6 個月淨額無法由工具確認。**
- 網路報導（二手來源，待 EDGAR 核實）:
  - Dario Amodei（CEO）與 Daniela Amodei 各於 IPO 售出 3,378,378 股 Class A，價格 $83，每人約 $280M，合計約 $560M。計算核對: 3.378M × $83 ≈ $280M，與報導相符。
  - Krishna Rao（CFO）於 11/27 行使選擇權後賣出 830,000 股，平均約 $90.60，約 $75M。計算核對: 830,000 × $90.60 ≈ $75M，與報導相符。
- 性質: 以上多為 IPO 配售或 IPO 後的大額賣出，不等同公開市場的看空判斷，但在淨額計算上以賣出為主。
- 買入: 聚合網站（Fintel、SecForm4、InsiderScreener）顯示少量董事買入，數字與上述大額售出不一致，未採用。
- insidersPercentHeld: 21.7%（yf major_holders）。

| 期間 | 買入 | 賣出 | 主要人員 |
|---|---|---|---|
| 6 個月淨額（USD M，待核實） | 約 0（未確認） | 約 $635M+（Amodei 合計約 $560M + CFO 約 $75M） | CEO、CFO（CEO 與 CFO 為 IPO 相關大額售出） |

- 註: 表中 $M 單位，為 USD 百萬；本報告無 TWD / KRW 金額。

## Institutional flow
- yf inst_holders 回傳空陣列；institutionsPercentHeld 與 institutionsCount 皆為 0.0，**明顯為資料缺口而非真實 0**（IPO 後機構必有持股）。
- 機構集中度趨勢: 無法判定。
- 網路訊息: 指數納入預期（如 Total Market、MSCI 相關基金）會帶來被動買盤，但時程與實際持股未驗證。

## Net sentiment score
- 分析師（偏多）: 14 buy / 18，約 78% 買進評等，但 1 家 strong sell 出現在最新快照，且目標價離散度大。
- 散戶（偏空至中性，近期轉弱）: IPO 初期極度樂觀，之後情緒轉差，且 84% 民調不打算追買。
- 內部人（偏空/賣出為主）: 大額 IPO 售出，但多為配售性質。
- **綜合: 中性（neutral），信心中低。** 分析師偏多與散戶偏空抵消，內部人資料不完整拉低信心。
- **分歧旗標 (Divergence flag): YES。** 分析師整體偏多，而散戶近期偏空、民調顯示觀望。依規則，這種分歧通常具參考價值，但因 Reddit 缺資料、insider 與 institutional 資料不完整，信心中低。

## 資料缺口與待核實
1. Reddit JSON 未能抓取（WebFetch 封鎖），WSB 與 r/stocks 缺資料。
2. yf insider 與 inst_holders 回傳空陣列，insider 金額與機構持股僅能依二手報導。
3. 分析師 hold 數量：yf 3 家 vs 網路 4 家。
4. 報導中的價格與估值數字（$110.76 於 12/01 收盤、$119.41 於 12/03、市值約 $1.63T）來自不同日期且未經交叉驗證，不作為本報告結論依據。
5. 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
