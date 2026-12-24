# Sentiment — ABBNY (ABB Ltd ADR) as of 2026-12-25

資料說明：本檔為 TradingAgents Phase 1「robotics」sector scan 的情緒分析。Yahoo 來源多數被 proxy 封鎖（fc.yahoo.com、query2.finance.yahoo.com、guce.yahoo.com 回 403），yf 工具僅回傳 repo 快取或部分欄位。Reddit、StockTwits 無法直接存取。2026-12-25 之後的資料一律視為未知。

## Analyst consensus

| 來源 | Strong Buy | Buy | Hold | Sell | Strong Sell | 覆蓋家數 | 時點 |
|---|---|---|---|---|---|---|---|
| yf rec_summary（0m） | 0 | 0 | 5 | 0 | 1 | 6 | 快照，未標明日期 |
| yf rec_summary（-3m） | 0 | 0 | 3 | 0 | 2 | 5 | 快照 |
| Earnings Whispers | — | 5 | 14 | 0 | — | 19 | 2026-12-04 |
| Investing.com（ADR） | — | 0 | 3 | 2 | — | 5 | 未標明日期 |

共識：中性偏保守（Neutral / Hold）。三個來源對買賣分布的描述互相矛盾：yf 顯示零 Buy、一 Strong Sell；Earnings Whispers 顯示 5 Buy、0 Sell。差異可能來自覆蓋家數、統計時點或來源定義不同，無法從現有資料單獨判定。

近期評等變動（網路搜尋結果，以 ABBN 瑞士掛牌為主，非 ADR 專屬）：
- 2026-12-02：Citigroup 由 Neutral 升至 Buy，目標價 85 CHF。
- 2026-12-14：Barclays 由 Equal Weight 降至 Underweight，目標價由 78 CHF 降至 59 CHF，理由是 AI 資料中心投資放緩的風險。
- yf 的 recommendations 歷史顯示 -3m 至 0m 期間 Strong Sell 由 2 降為 1、Hold 由 3 增為 5，但快照無逐筆評等日期，無法對應到上述個別事件。
- 目標價的 ADR 版本：DATA_UNAVAILABLE。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。主機被網路封鎖，且網路搜尋未找到相關 r/wallstreetbets 討論串。
- StockTwits：DATA_UNAVAILABLE。未取得資料。
- X / 其他社群：網路搜尋只找到零散內容。Investing.com 與 TradingView 有使用者自行發布的多空投票或技術圖評論，但未取得可計數的樣本，無法估計提及量。
- 提及量（相對典型水準）：DATA_UNAVAILABLE。
- 整體傾向：無法可靠判定。能查到的公開敘述偏中性至略偏空，主軸是 AI 資料中心需求的持續性。
- 代表性公開觀點（僅摘要，未逐字轉載）：
  - 空方：Barclays 降評的核心論點是 AI 資料中心支出可能放緩，ABB 屬於電力與自動化供應商，會受連帶影響。
  - 多方：Citigroup 升評與 Simply Wall St 社群敘述強調資料中心與電氣化需求為成長主軸。
- 主題（recurring themes）：AI 資料中心需求與景氣循環、電氣化與自動化的長期成長、估值（Simply Wall St 社群的公允價值看法分歧，約 CHF 78 附近與認為高估並存）。

股價脈絡（ABBN，CHF）：據網路報導，2026-12-22 約 CHF 69，較近十二個月最高收盤價 CHF 88.56（2026-06）回落約 22%。此為瑞士掛牌價格，ADR 價格未取得。

## Insider activity

Net 6mo（ABBNY）：DATA_UNAVAILABLE。
- yf insider 工具回傳空陣列 `[]`。這可能代表期間內無交易，也可能是 feed 被封鎖後的回退結果，無法區分。
- 網路搜尋的 Form 4 資料結果不完整，且多數來自 ABBN 瑞士掛牌，未確認是否適用 ADR。
- 參考（ABBN，未驗證 ADR 適用性）：
  - 2026-05-04：多位董事買入，包括主席 Peter Voser（報導約 CHF 4.1M，價格 CHF 466.22，此價格與目前股價水準不一致，應視為資料品質待確認）。另有 Xin-Zhe Li、Denise Johnson、David Constable 等董事的買入紀錄。
  - 2026-02-12：Peter Voser 賣出 30,000 股，價格 CHF 70.25。
  - 2025 年：執行長級（Timo Ihamuotila、Sami Atiya、Peter Terwiesch）以賣出為主。
- 結論：內部人淨買賣金額無法確認。不應依上述 ABBN 紀錄推定 ADR 的內部人情緒。
- 注意：搜尋結果中有若干頁面（MarketScreener 上的 Nova Dynamics、Helios Materials 等）與 ABB 無關，已排除。

## Ownership shifts

- yf major_holders：`institutionsPercentHeld` 回傳 0.00149（約 0.15%），`institutionsCount` 為 82。前者數值明顯不合理（大型工業股機構持股通常遠高於此），判定為 feed 單位或欄位錯誤，不採用。
- 機構持股比例趨勢：DATA_UNAVAILABLE（只有 0.15% 一個不可信數字，無時間序列）。
- 內部人持股比例（insidersPercentHeld）：回傳 0.0，同樣與 ABB 實際情況不符，判定為缺漏值。
- 機構家數 82 可作為粗略參考，但無前期比較，無法判定集中度變化方向。

## Net sentiment score

**Composite：中性（neutral），信心：低（low）。**

評分依據：
- 分析師共識：中性。yf 快照偏保守，Earnings Whispers 偏正面，兩者無法調和。
- 零售情緒：DATA_UNAVAILABLE（Reddit、StockTwits 皆無）。可見的公開觀點偏中性至略偏空，以 AI 資料中心風險為主軸。
- 內部人情緒：DATA_UNAVAILABLE。
- 股價走勢（ABBN）：自 6 月高點回落約 22%，屬於中性偏弱的市場脈絡，但這不是情緒指標本身。

信心低的原因：Reddit、StockTwits、內部人與機構資料皆缺漏或不可信，且分析師數字在來源間衝突。

**Divergence flag：無法判定（DATA_UNAVAILABLE）。**
- 分析師傾向為中性，零售傾向無可靠資料，因此無法判斷兩者是否相反。
- 若只看網路上可見的公開觀點，空方論點（Barclays）與多方論點（Citigroup）並存，兩方都有，並非明顯的單邊分歧。

限制與後續建議：
1. 若要補足零售情緒，需在可連線環境查看 r/stocks、r/investing 的 Reddit 討論，或 StockTwits 串流。
2. 內部人資料需直接查 SEC EDGAR（ABB Ltd）的 Form 4 申報，確認 ADR 相關交易。
3. 機構持股需以可用的 13F 來源重取，目前 yf 數字不可用。
4. 預定財報日為 2027-01-28，屬於 2026-12-25 之後的未來事件，僅作為日程參考，尚未發生。

SENTIMENT REPORT COMPLETE
