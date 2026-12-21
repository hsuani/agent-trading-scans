# Sentiment — 6510.TWO (中華精測) as of 2026-12-21

資料可得性說明: Yahoo Finance 端點在本次 session 經 agent proxy 回 403，`insider` 與 `inst_holders` 回傳空陣列；Reddit、StockTwits 無法連線。以下以 `rec_summary` / `recommendations` 工具輸出、`major_holders` 快取值，以及 WebSearch 新聞為主。搜尋結果最新僅到 2026 年 4 月，2026-12-21 當日的評等與股價未能確認。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| 目前 (0m) 評等分布 | 10 buy / 0 hold / 0 sell | strongBuy 4、buy 6 |
| 買進比例 | 100% (10/10) | 無持有、無賣出 |
| 3 個月前 (-3m) | 9 buy / 0 hold / 0 sell | strongBuy 4、buy 5 |
| 近 3 個月變化 | +1 buy，無降評 | 評等結構一直偏多 |

近期評等動態:
- 2025 年 9 月: 中性調升至「區間操作」，目標價 2050 元 (WebSearch 新聞)。
- 2026 年 4 月: 中信投顧維持「買進」，合理股價推估 5400 元，看好全年營收逐季成長 (WebSearch 新聞)。
- 2026 年 12 月: 未找到新的評等或目標價變動報導，DATA_UNAVAILABLE。
- 目標價共識 (FactSet): 搜尋到的鉅亨報導引用 800 元中位數目標價，但該文無日期且與 2026 年股價水準明顯不符，判定為舊資料，不採用。

## Retail social

- Reddit: DATA_UNAVAILABLE。r/stocks 與 r/wallstreetbets 搜尋無法連線 (WebFetch 回報無法存取 www.reddit.com)。
- StockTwits / X: DATA_UNAVAILABLE。api.stocktwits.com 無法解析 (DNS 失敗)，需 session 網路設定允許該網域。X 端未以 WebSearch 取得可用的 2026-12 貼文樣本。
- 中文財經媒體語氣 (替代指標，非散戶原始貼文): 2026 年 4 月前後報導偏多，主軸為 Q1 財報成長 (營收 13.57 億，季增 13.5%，年增 17.8%)、AI/HPC 測試需求、產能擴充。此為媒體與法人觀點，不等同散戶情緒。
- Themes (由媒體與法人報導歸納): AI GPU / ASIC 測試需求、2–3 奈米製程測試地位、產能於 2026 年 8 月底前提升至現有 1.5–2 倍、2027 年前目標 2–3 倍、高股利 (每股 15.3 元，配發率 50%)。
- 量能: 無法量化 (DATA_UNAVAILABLE)。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。`insider` 工具回傳空陣列，無法區分買賣方向與金額，亦無法確認 CEO/CFO 交易。

## Ownership shifts

- 內部人持股 (insidersPercentHeld): 36.8%
- 機構持股 (institutionsPercentHeld): 28.0%；占浮動股比例 44.4%
- 機構家數 (institutionsCount): 74
- 趨勢: DATA_UNAVAILABLE。`major_holders` 為單一時點值，`inst_holders` 回傳空陣列，無法判斷季度增減。
- 資料時點: 工具未附日期，視為不確定。

基本面數字 (來自 WebSearch 新聞，單位已換算):
- 2025 年營收 48.06 億 TWD，年增 33.3%；毛利率約 56%；歸屬母公司淨利 9.97 億 TWD；EPS 30.41 TWD。
- 核對: 淨利 9.97 億 / EPS 30.41 ≈ 3,280 萬股，與 10 億 TWD 級資本額推估一致，單位無誤。
- 2026 年 Q1 營收 13.57 億 TWD；單季 EPS 10.43 TWD。

## Net sentiment score

Composite: **bullish (信心: 低)**

- 分析師面: 高度偏多 (10 buy / 0 hold / 0 sell，3 個月內僅升評，未見降評)。
- 媒體與法人面: 偏多，但資料最新僅到 2026 年 4 月。
- 散戶面: 無資料 (Reddit、StockTwits 不可用)。
- 內部人面: 無資料 (insider 回傳空值)。
- 機構面: 持股比例 28.0%，無季度趨勢資料，中性。

信心偏低的原因: 散戶與內部人兩個面向完全缺資料，分析師與媒體資料距今至少 8 個月，評等更新可能已落後於股價變化。

Divergence flag: **無法判定 (DATA_UNAVAILABLE)**。散戶語氣缺失，無法比較散戶與分析師方向是否相反。

## 資料缺口與後續建議

1. Yahoo 端點 (query1/query2/guce/fc.yahoo.com) 經 proxy 回 403，需於網路設定允許後重跑 `insider`、`inst_holders`。
2. api.stocktwits.com 與 www.reddit.com 無法連線，需允許網域後才能取得散戶樣本。
3. 目前缺 2026 年 5 至 12 月的評等與股價新聞，建議補抓法說會與券商報告。

SENTIMENT REPORT COMPLETE
