# Sentiment — ALAB（Astera Labs）as of 2026-11-30

## Analyst consensus
目前 25 位分析師：18 Buy（6 Strong Buy + 12 Buy）/ 7 Hold / 0 Sell，**%BUY = 72%**。前一期（-1m）為 18 Buy / 8 Hold / 0 Sell（約 69%），再前一期（-2m）為 19 Buy / 7 Hold（約 73%）。評級近三個月幾乎沒有變化，無 Sell 評等。

Recent moves：`yf recommendations` 只回傳彙總分布，未提供逐筆升降評等與目標價變動明細，因此無法確認近期具體升降級。網路搜尋可見的零星資訊：Morgan Stanley 目標價約 $389（TIKR 轉述，未確認評等細節）；Benzinga 共識目標價約 $269.73（頁面日期不明，需保留保守看待）；JPMorgan 與 Stifel 維持買進方向（Stifel 出處為 Nasdaq 文章，日期不明）。Northland、Raymond James 等升降級資料多為 2025 年，已排除於 2026 年判斷之外。

股價脈絡（來自搜尋結果，未經交易所資料核對）：11 月初財報後股價由約 $259（10/30）跌至約 $191（11/6），之後反彈，11/13 前後約 $216。

## Retail social
- Reddit：WebFetch 對 reddit.com 遭拒（無法連線），無法直接取得 r/wallstreetbets 或 r/stocks 的貼文樣本與情緒比例。改以搜尋替代：AltIndex 估計 ALAB 在主要投資版約每日 5 次提及，較近期均值高約 114%，情緒指數 66/100（中性）。此為自動推估，僅供參考。
- StockTwits：api.stocktwits.com 無法解析（DNS 失敗，此沙盒網路未允許該網域）。無法取得訊息量與多空標籤。若需此來源，須於 session 網路設定中允許該網域。
- X / 新聞：搜尋顯示財報後討論升溫，多數論述聚焦於估值與 AI 基礎設施成長。Zacks 引述的多頭論點認為市場把 ALAB 誤歸為銅纜連接概念股，忽略其光學產品能力。空頭或保守論點集中在估值（Zacks 指 forward P/S 約 25x，遠高於產業 4.95x），以及客戶集中度。
- 主要主題：(1) 估值是否過高；(2) 光學與 Scorpio X 等新產品能否支撐下一段成長；(3) 內部人持續賣出的解讀；(4) 財報後下跌是否為買點。
- 整體傾向：**中性偏多（mixed）**。信心低，因為樣本不足，且 Reddit 與 StockTwits 無法直接取得。

## Insider activity
過去 6 個月（2026-06-01 至 2026-11-30）：**買入 $0；賣出約 $261.1M**（合計 $261.1M，`yf insider` 原始金額單位為 USD）。Form 4 紀錄中無公開市場買入。

| 內部人 | 職位 | 6 個月賣出（USD M） |
|---|---|---|
| Manuel Alba | Director | 132.5 |
| Sanjay Gajendra | President | 50.7 |
| Jitendra Mohan | CEO | 50.7 |
| Stefan Dyckerhoff | Director | 20.2 |
| Jack Lazar | Director | 3.6 |
| Philip Mazzara | General Counsel | 3.2 |
| Bethany Mayer | Director | 0.3 |

Notable：
- CEO Mohan 與 President Gajendra 於 2026-11-16 各有約 96,089 股、約 $19.9M 賣出（價格 $201.90–210.67），屬於近期最大筆之一。
- Director Alba 於 2026-07-01 賣出約 $60.5M 與 $16.8M 等多筆（價格約 $430–468），為 6 個月內最大賣方。
- 多數交易為定期 10b5-1 或稅務扣繳性質（搜尋結果如此描述，但各來源對金額與持股的說法不一致，未與 EDGAR 核對）。因此「賣出」未必代表對基本面看法轉弱。
- 2026-06-04 董事有例行股票授予（stock award），屬非市場交易。

## Ownership shifts
`yf major_holders`：機構持股 **74.36%**（流通股口徑 82.74%），機構數 **1,381**；內部人持股 10.13%。工具未提供歷史季度對比，因此無法判定機構持股趨勢方向。若需「流向」，需取得 13F 季度變化資料。目前可作的判斷僅止於：機構持股比例高、內部人持股不低。

## Net sentiment score
- 分析師：偏多（72% Buy，零 Sell）
- 內部人：偏空（6 個月約 $261M 賣出、零買入，但多屬預定計畫）
- 零售：中性偏多（mixed），信心低，來源受限
- 綜合：**中性（neutral），信心低**

Divergence flag：**是**。分析師評等偏多，但內部人持續賣出，零售論述偏向估值爭議而非明確看空。是否構成「零售與分析師反向」尚不明確，主要取決於 StockTwits 與 Reddit 數據能否補齊。

## Metrics table

| 指標 | 數值 | 備註 |
|---|---|---|
| 分析師 %BUY（最新） | **72%**（18/25） | 0 Sell，7 Hold |
| 分析師 %BUY（前一期 -1m） | 約 69%（18/26） | 趨勢持平 |
| 內部人 6 個月淨買入 | $0 | 淨賣出約 $261.1M（USD） |
| 機構持股比例 | 74.36% | 機構數 1,381 |
| **機構資金流向** | **無法判定（缺歷史資料）** | 需 13F 季度變化 |
| Reddit 提及度 | 約 5 次/日（AltIndex 推估，+114%） | 情緒 66/100，中性 |
| StockTwits | 無資料 | DNS 失敗 |
| 綜合情緒 | 中性，信心低 | 分歧旗標：是 |

資料來源：`pipeline/tools/yf ALAB` 的 rec_summary、recommendations、insider、major_holders（yahoo cookie/crumb 取得失敗，使用快取回退）；網路搜尋（TIKR、Zacks、Nasdaq、Benzinga、AltIndex、Quiver Quantitative、placera、insidertrades、mitrade 等，多為二手摘要，日期與數值不一致，未核對 EDGAR）。

SENTIMENT REPORT COMPLETE
