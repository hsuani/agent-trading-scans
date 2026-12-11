# Sentiment — 6217.TWO (中探針) as of 2026-12-12

資料可得性總結: 分析師評等、內部人交易、Reddit、StockTwits 皆無法取得有效資料。僅 major_holders 取得快照, 且 WebSearch 結果沒有 2026年12月 的可用評論。整體判讀為資料不足, 信心低。

## Analyst consensus
DATA_UNAVAILABLE. yf recommendations 與 rec_summary 回傳空值 (Yahoo 相關主機被 proxy 以 403 擋下, cookie/crumb 取得失敗)。WebSearch 找不到任何目標價或買進/持有/賣出分布。Simply Wall St 估值頁顯示估值檢查 0/6, 但未列出目標價, 不能當作分析師意見。

## Retail social
- Reddit: DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 search.json 皆被擋, 無貼文樣本, 無法判斷多空傾向。
- StockTwits / X: DATA_UNAVAILABLE。api.stocktwits.com 解析失敗 (不在允許網域內), 需要使用者在 session 網路設定中允許該主機後才能重試。X 端沒有找到 2026年12月 的可用討論。
- 新聞與論壇 (WebSearch): 本次搜尋結果的日期分散在 2025 年至 2026 年 9 月之間, 不符合「只採用近期結果」的條件, 故排除於評分之外。例如 2026 年 4 月的台灣櫃買中心注意股與三大法人買超報導、2026 年 9 月的 AI 技術分析 (RSI 76.5, 超買, MACD 金叉), 都只作為背景, 不計入當前情緒。
- 聲量 (buzz volume): 無法量化, 定性判斷為低或不可得。
- Themes: 無可用的近期主題。背景上公司被描述為半導體測試介面供應商 (測試座與測試針, 供應封測廠), 相關論述以 AI 需求受惠為主軸, 但這是既有產業描述, 非本期散戶情緒。

## Insider activity
Net 6mo: DATA_UNAVAILABLE (yf insider 回傳空值)。無法判斷 CEO/CFO 或其他董監事的買賣方向與金額。
補充: major_holders 顯示內部人持股約 17.24%, 這是持股水準, 不是 6 個月內的交易流向, 不能當作內部人買賣訊號。

## Ownership shifts
- 內部人持股 (insidersPercentHeld): 約 17.2%
- 機構持股 (institutionsPercentHeld): 約 3.8%; 占浮動股數 (institutionsFloatPercentHeld) 約 4.5%
- 機構數 (institutionsCount): 8
- 注意: 此快照未附日期, 無法判斷與前期相比的增減趨勢。機構持股比例低, 且機構家數少, 這表示股票的機構定價參與度有限, 也可能讓股價更容易受少數大戶或短線資金影響, 但這只是結構上的觀察, 不是情緒方向。

## Net sentiment score
Composite: neutral (confidence: low)。
理由: 分析師、散戶、內部人三個主要來源皆不可得, 唯一可用的是持股結構快照, 它不具方向性。不應以此推論多頭或空頭傾向。

Divergence flag: no (無法判定)。因為分析師與散戶兩側皆無資料, 無法判斷兩者是否背離。

注意事項:
- 本報告日期為 2026-12-12, 但執行環境的系統日期為 2026-12-11, 兩者差一天。本報告依任務指定的 2026-12-12 標示。
- 本報告不提供交易建議。

## 指標表 (Metrics)

| 指標 | 數值 | 單位 / 說明 | 狀態 |
|---|---|---|---|
| 分析師買進家數 | DATA_UNAVAILABLE | 家數 | 不可得 |
| 分析師持有家數 | DATA_UNAVAILABLE | 家數 | 不可得 |
| 分析師賣出家數 | DATA_UNAVAILABLE | 家數 | 不可得 |
| 近期評等變動 | DATA_UNAVAILABLE | 升級 / 降級 | 不可得 |
| 目標價變動 | DATA_UNAVAILABLE | 元 (TWD) | 不可得 |
| Reddit 貼文數 (WSB + stocks) | DATA_UNAVAILABLE | 篇 | 來源被擋 |
| Reddit 多空傾向 | DATA_UNAVAILABLE | 多 / 空 / 中性 | 來源被擋 |
| StockTwits 訊息數與多空標籤 | DATA_UNAVAILABLE | 則 | 主機無法解析 |
| 散戶聲量 (定性) | 低或不可得 | 定性 | 無近期來源 |
| 6 個月內部人淨買賣 | DATA_UNAVAILABLE | 金額 (TWD 億 或 USD) | 不可得 |
| 內部人持股比例 | 約 17.2% | % | 快照, 無日期 |
| 機構持股比例 | 約 3.8% | % | 快照, 無日期 |
| 機構持股比例 (占浮動股) | 約 4.5% | % | 快照, 無日期 |
| 機構家數 | 8 | 家 | 快照, 無日期 |
| 綜合情緒 | 中性 | 多 / 中性 / 空 | 信心低 |
| 背離旗標 | no (無法判定) | yes / no | 資料不足 |

SENTIMENT REPORT COMPLETE
