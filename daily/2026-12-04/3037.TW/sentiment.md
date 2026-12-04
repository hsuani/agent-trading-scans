# Sentiment — 3037.TW 欣興電子 (Unimicron) as of 2026-12-04

> 資料品質註記：yf 工具 cookie/crumb 取得失敗，全部數據為快取回退 (cache fallback)，快取時間戳未知。Reddit / StockTwits 無法直接存取；WebSearch 未取得 2026 年 12 月的散戶討論內容。以下凡無可靠來源者一律標示 DATA_UNAVAILABLE。

## Analyst consensus

rec_summary（快取）：18 家分析師，**5 Strong Buy / 12 Buy / 1 Hold / 0 Sell / 0 Strong Sell**，買進佔比約 94%。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m（當期） | 5 | 12 | 1 | 0 | 0 | 18 |
| -1m | 5 | 12 | 1 | 0 | 0 | 18 |
| -2m | 6 | 12 | 1 | 0 | 0 | 19 |
| -3m | 6 | 12 | 1 | 0 | 0 | 19 |

- 近三個月評級結構極穩定，最近一期比 -2m 少一家 Strong Buy，屬小幅下修，未見 Sell 評級出現。
- yf `recommendations` 端點只回傳各期評級計數，**未提供逐筆升降評等紀錄**，因此「近期個別調評」只能依 WebSearch 補充：
  - 高盛（Goldman）：目標價由 170 元上修至 370 元，但維持「中立」(Neutral)，理由是股價上漲空間有限（報導日期未在結果中標明）。
  - 2026 年 7 月法說後，多家外資調升目標價至 1200–1500 元區間。
  - UBS：2026-07-29 維持 Buy，目標價 1300 元（來源為 WebSearch 摘要，未經 yf 驗證）。
- 目標價 (Investing.com 摘要，2026 年 8 月快照)：平均約 1,241 元，最高 1,700 元，最低 650 元。此為 8 月資料，**不代表 12 月現況**。
- 2026 年 4 月官股投顧給予 Buy、目標價 530 元，與 7 月後的 1200 元以上目標價差距很大，主要反映評價基礎與時點不同，不宜直接比較。

## Retail social

- **Reddit**：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 直接存取受限；台股散戶討論本就不以 Reddit 為主）。
- **StockTwits / X**：DATA_UNAVAILABLE（StockTwits 未覆蓋台股；WebSearch 未回傳 X 上的 2026 年 12 月貼文）。
- **台灣論壇 (PTT / Mobile01 / poorstock)**：WebSearch 僅回傳舊年度頁面，無法判定 2026 年 12 月的聲量或多空比例。聲量相對基準：DATA_UNAVAILABLE。
- **Themes（僅依媒體與法人報導歸納，非散戶原文）**：
  - 「ABF 超級循環」：高盛認為 2026 下半年供需缺口擴大並延續至 2028 年。
  - 「AI 伺服器拉動高階 ABF 需求」與產品組合升級。
  - 「股價落後基本面」：2026 年 11 月報導指出 ABF 三雄（欣興、景碩、南電）自 10 月初高點回檔約 25%–33%，基本面轉好但股價下修。
  - 風險面：EMIB-T 載板 2027 年量產的初期良率、HDI 業務獲利與執行風險。
- 散戶原文引述：無可靠來源，不引用。

## Insider activity

- yf `insider`：回傳空陣列 `[]`，**6 個月內部人交易淨額 DATA_UNAVAILABLE**，不可推論為零交易。
- 持股結構（yf `major_holders`，快取）：內部人持股 15.87%，機構持股 44.02%（佔流通股 52.33%），機構數 361 家。
- 人事異動（WebSearch，2026-02-24 中央社）：董事長曾子章退休，聯電共同總經理簡山傑接任董事長，屬世代交替。
- 董監事持股申報（增減持）WebSearch 未取得資料，建議直接查公開資訊觀測站「董監事持股查詢」。

## Ownership shifts

- 機構持股 44.02%，yf 只有單一時點快取，**無法判定趨勢方向**（DATA_UNAVAILABLE for 季度變化）。
- 2026 年 2 月標題提及聯電參與欣興現金增資（statementdog 標題摘要，細節與金額未驗證，列為待確認事項）。

## Price and fundamental context（非散戶情緒，僅供交叉檢查）

- 2026 年 5 月底股價觸及 1,130 元新高（WebSearch 摘要）。
- 2026 年 Q2 合併營收 428.89 億元、稅後淨利 131.14 億元，創歷史新高。
- 2026 年 Q3 營收季增 22.8%、年增 54.9%，優於預期，法人上修 2026、2027 年獲利預估。
- 資本預算相關報導數字互相矛盾（254 億、340 億、537 億元多見於不同標題），**本報告不採用**。
- 12 月 4 日當日股價：DATA_UNAVAILABLE（未取得當日行情，不沿用舊報告數字）。

## Net sentiment score

- **Composite：偏多 (bullish-leaning)，信心：低至中。**
  - 分析師端：強烈偏多（94% 買進評等，目標價普遍高於 1,200 元區間，但資料為 8 月前後快取）。
  - 散戶端：DATA_UNAVAILABLE，無法納入評分。
  - 內部人端：DATA_UNAVAILABLE，無法納入評分。
  - 媒體/法人觀點：整體偏多，但伴隨 11 月回檔後「基本面好、股價弱」的分歧與高盛「中立」評等的保留態度。
- 信心偏低的原因：(1) 快取資料時間戳不明；(2) 散戶與內部人交易資料缺失；(3) 2026 年 12 月的近期資料未取得。

**Divergence flag：無法判定（DATA_UNAVAILABLE）。** 散戶情緒缺失，無法比較散戶與分析師的傾向。唯一可見的分歧為賣方內部：多數 Buy 對比高盛 Neutral，屬於估值立場差異，而非散戶與法人的反向。

本報告不含交易建議。

SENTIMENT REPORT COMPLETE
