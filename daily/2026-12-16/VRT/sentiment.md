# Sentiment — VRT as of 2026-12-16

資料說明：本報告以 2026-12-16 為基準日，超過該日期的資訊一律視為未知。Reddit 與 StockTwits 直連在沙箱被封鎖，改以 WebSearch 取得間接引用；未找到任何 r/wallstreetbets 或 r/stocks 的直接討論串。yf 工具的 Yahoo 連線失敗，部分資料為快取回傳，且 rec_summary 的 0m 與 -1m 數字完全相同，判斷為快取值，可能未反映 11 月後的評等變動。

## Analyst consensus

yf rec_summary（最新快照）：**27 buy**（4 strong buy + 23 buy）/ **5 hold** / **0 sell**，共 32 家。三個月前為 25 buy（3 strong buy + 22 buy）/ 4 hold / 0 sell，買方數目小幅增加，但快照未反映近期降評，需以下列事件為準。

| 日期（2026） | 機構 | 動作 | 目標價（USD） | 備註 |
|---|---|---|---|---|
| 約 11/23（週一） | Baird（Luke Junk） | Outperform → Neutral | 320 → 200 | 理由偏向板塊情緒，「wall of worry 太高」，預期 AI 資料中心情緒改善前出現 buyers' strike |
| 11/24 | Evercore ISI | 維持 Outperform | 325 → 275 | 降目標價，評等不變 |
| 12/09（待查證） | Wolfe Research | Outperform → Peerperform | 無目標價 | 來源為 Fly 系列新聞摘要，日期需二次確認 |
| 日期不明 | Jefferies | 轉 Hold | 280 → 260 | 來源僅見二手報導 |
| 2026 年 10 月（待查證） | GLJ Research | Sell（初始覆蓋） | — | Trefis / FMP 報導；另一來源稱 6/18 由 Sell 升為 Hold，兩者衝突 |
| 2026 年 7 月 | RBC | 目標價 435 → 418 → 337 | 337 | 7/16、7/30 兩次調降 |
| 2026 年 5 月 | TD Cowen | 維持 Buy | 347 → 387 | 調升 |
| 日期不明 | KeyBanc | 初次 Overweight | 360 | 來源日期不明 |
| 日期不明（待查證） | Melius Research | 降至 Hold | 125 | 疑為較早期資料，不列入近期評估 |

共識目標價：各聚合源不一，TIKR 平均 333 USD，Benzinga 約 324 USD，另一來源約 338 USD。最近一筆可查價格為約 173.37 USD（11/26，Trade-Ideas 快照，近 1 個月跌 17%）。Trefis 另記 11/5 單日下跌 14.3%，市場報價 203.5 USD。以 173 USD 計，共識目標價隱含的上行空間仍高，但價格已較 5 月高點回落約 51%（TIKR 數據）。

## Retail social

- Reddit：WebSearch 未找到 r/wallstreetbets 或 r/stocks 的 VRT 討論串，無法取得直接樣本，此來源 soft-fail。間接指標：Tradestie 的 Reddit 情緒分數為 61/100（Hold），是 10/28 財報後的快照，當時 Reddit 提及量在 Q3 財報後飆升，約為基準線的 6.8 個標準差（時點較舊）。
- StockTwits：11/19 目標價調升後，零售情緒一度升至「extremely bullish」；11/23 Baird 降評當日，情緒仍停留在「Bearish」區間，即使盤前股價上漲。整體 11 月傾向由樂觀轉為偏空，但沒有完整月度讀數。
- X / 新聞：未找到可靠的 X 討論樣本，不納入評分。
- AltIndex 社群情緒綜合分數：74/100（Bullish），涵蓋 Reddit、StockTwits 與論壇，但日期不明，且較 30 日均值略為轉弱。
- 提及量（buzz volume）：定性判斷。10 月財報後為高峰，11 月下跌期間討論量仍高，但缺乏可比的量化基準，無法給出精確的相對於常態倍數。

**Retail tilt**：偏空至中性（mixed-to-bearish），以 11 月後的 StockTwits 讀數為主；AltIndex 綜合分數偏多，兩者有落差，主因是 AltIndex 包含較早期的資料。

**Top recurring themes**（來自新聞與社群引用的主題）：
- AI 資料中心需求與「buyers' strike」風險，是 11 月下跌的主因
- 估值：P/E 約 80（Nasdaq / Motley Fool 引用），部分文章認為增長已反映在價格中
- 液冷（liquid cooling）是核心成長驅動，多數正面論述集中於此
- 同業競爭（Eaton、Schneider Electric）與 Q1 營收 26.5 億 USD、年增 30% 的基本面表現

## Insider activity

6 個月窗口（2026-06-16 至 2026-12-16），以 yf insider 原始資料篩選：

| 日期 | 內部人 | 職位 | 交易 | 股數 | 金額（USD） |
|---|---|---|---|---|---|
| 09/01 | MONSER EDWARD L | Director | 公開市場賣出（249.43–256.36） | 15,287 | 3.88M |
| 09/01 | MONSER EDWARD L | Director | 選擇權行使（行使價 11.50） | 15,287 | 0.18M（非賣出） |
| 09/08 | ALBERTAZZI GIORDANO | CEO | 贈與（Gift） | 118,523 | 0（非市場交易） |
| 10/05 | RESHA MICHAEL | Officer | 股票獎勵 | 3,193 | 0.81M（獎勵，非買入） |
| 06/25 | 多位高管（CEO、CFO 等） | 各職位 | 股票獎勵 | 個位數至數十股 | 0 |

**淨額（6 個月）**：公開市場買入 0 USD，公開市場賣出約 3.88M USD（1 筆，董事 Monser）。未見 CEO 或 CFO 的公開市場買入或賣出。

**與其他來源不一致**：Quiver 的摘要提到「6 個月內 7 筆公開市場賣出」，但 yf 原始資料在同一窗口內只有 1 筆真正的賣出，差異可能來自時間範圍或統計口徑，本報告以 yf 為準。

## Ownership shifts

- 機構持股比例：83.9%（流通股比例 84.1%），機構數 2,675 家
- 內部人持股比例：0.25%
- 趨勢：工具僅提供當期快照，無歷史序列，無法判斷集中度是增加或減少。機構持股高且內部人持股極低，代表籌碼以機構為主。

## Net sentiment score

**Composite：neutral（信心：低）**

- 分析師面：偏多的結構（27 buy / 5 hold / 0 sell），但 11 月後連續出現 Baird、Evercore 降目標價、Wolfe 與 Jefferies 降評，邊際方向偏謹慎。
- 零售面：11 月後偏空（StockTwits 讀數），AltIndex 綜合分數偏多但資料較舊。
- 內部人：賣出金額小（單筆約 3.88M USD），無公開市場買入，訊號偏中性。
- 機構持股高，籌碼穩定，但無趨勢資料。

信心低的原因：Reddit 無直接樣本、StockTwits 無完整月度讀數、多筆評等日期與內容在來源間不一致（GLJ、Wolfe、Jefferies、Melius），且 yf 評等快照可能滯後。

**Divergence flag：yes（有限）**。以整體水位看，分析師共識仍偏多，零售情緒在 11 月後偏空，兩者方向相反，這通常是值得留意的訊號。但分析師邊際動作在近期也轉為謹慎，因此背離程度比單看快照時弱，這點應在後續確認。

SENTIMENT REPORT COMPLETE
