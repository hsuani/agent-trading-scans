# Sentiment — DELL as of 2026-12-10

資料基準：yf 快取（prices/yf/DELL.json，refreshed 2026-12-09）；社群資料以 WebSearch 取得，Reddit / StockTwits 直連被封鎖，未取得即時原始貼文。股價 USD 341.99 為快取值，非當日即時報價。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| Strong Buy / Buy / Hold / Sell / Strong Sell（0m） | 5 / 14 / 10 / 0 / 0（共 29） | rec_summary 當期 |
| Buy 占比（SB+B） | 65.5%（19/29） | -3m 為 69.0%（20/29） |
| 目標價 mean / high / low（USD） | 477.24 / 700.00 / 325.00 | 快取 info 欄位，analyst 數 25 |
| 相對快取股價 USD 341.99 之隱含上行 | 約 +39.5%（以 mean 計） | 快取價，非即時 |

Recent moves: 近四個月評等分布變化很小（SB 6→5、Hold 9→10 為最近一個月唯一明顯移動，等同 1 檔由 Strong Buy 轉 Hold；rec_summary 只給月度計數，無個別評等紀錄，個別券商動作 DATA_UNAVAILABLE）。FY Q3 於 11/24 公布 EPS USD 9.45，對上預估 USD 6.59（+43.5%），但股價之後明顯走弱，WebSearch 顯示公布後多家券商調降目標價（Piper Sandler USD 555，11/25；Morgan Stanley USD 435，12/07；TD Cowen USD 325 為區間低點）。Morningstar 公允價值由 USD 490 下修至 USD 400（非券商評等，但屬偏空錨點）。以上券商價位來自新聞彙整，未經 yf 工具逐筆核對。

估值快照（快取）：trailing P/E 13.5、forward P/E 9.9；股價距 52 週高 USD 595.51 約 -43%；市值約 USD 217.4B。

## Retail social

- Reddit：即時資料 DATA_UNAVAILABLE（被封鎖，且搜尋未找到 12 月的 r/wallstreetbets 或 r/stocks 串文）。最近可得的讀數為 2026 年 3 月 24/7 Wall St 引用的 r/wallstreetbets 社群分數 82，標為 "very bullish"，屬於財報前後的舊資料。
- StockTwits：11 月 24–25 日前後，零售情緒由 bullish 升至 "extremely bullish"，11/25 訊息量約增 800%（平台資料，經 WebSearch 彙整）。同一期亦出現「財報亮眼但股價反應平淡」的討論。2026 年 6 月與 9 月的讀數曾為 bearish，表示情緒並非持續偏多。12 月的即時讀數 DATA_UNAVAILABLE。
- AltIndex 綜合社群分數 82/100，標示略低於 30 日均線（日期不明）。
- X：未取得可引用的近期貼文，DATA_UNAVAILABLE。
- 訊息量（相對典型）：財報週明顯放大（約數倍至十倍級，依 StockTwits 量化描述）；12 月目前水位無資料。

Retail tilt：偏多（bullish），但證據集中在 11 月財報週，屬於過時快照；12 月目前傾向無法確認。

Themes（重複出現的論點）：
- AI 伺服器訂單與 backlog 是多方主軸，股民認為財報 beat 證明需求。
- 空方論點集中在 AI 基礎建設支出放緩的風險，以及 PC 業務的上行空間受限。
- 「股價沒有因好財報上漲」成為多空爭論點，有人認為是預期已高，也有人認為是估值修正。
- 代表性標題（≤15 字）："Dell Stock Gets Slew Of Price Target Cuts"；"DELL Stock Heads For Worst Month Since 2021"。

## Insider activity

資料區間：2026-06-10 至 2026-11-23（快取最後一筆申報日；12 月申報未在快取內）。

| 類別 | 筆數 | 金額（USD B） | 股數 | 說明 |
|---|---|---|---|---|
| 公開市場買入 | 0 | 0.00 | 0 | 未見任何 open-market purchase |
| 10% 大股東（Silver Lake 系列實體）賣出 | 65 | 0.96 | 約 1.86M | 2026-07 至 2026-10 多批次，價格約 USD 405–591 |
| 高階主管賣出（CFO、GC、Officer） | 6 | 0.057 | 約 102K | 見下方 |
| 董事賣出（Radakovich） | 5 | 0.005 | 約 10K | 同時有選擇權行權轉換 |
| 授予 / 贈與（Award、Gift） | 7 | 0 | 約 12.6K | 非市場交易，不計入淨額 |

Net 6mo：USD 0.00B 買入，約 USD 1.02B 賣出（淨賣出約 USD 1.02B）。

Notable：
- Silver Lake 系列實體（部分標為 Director and Beneficial Owner）為最大賣方，2026-09-03 至 09-17 集中出清，佔整體賣出金額約三分之二（Jul / Oct 批次合計約三分之一）。
- CFO David Alan Kennedy 於 2026-09-17 賣出 23,896 股，約 USD 13.98M，價格 USD 584.98–586.03。
- Officer Peter Trizzino 於 2026-09-11 賣出 37,735 股，約 USD 21.14M，價格 USD 560.16。
- Officer Jennifer D. Saavedra 於 2026-09-04 賣出 25,251 股，約 USD 13.13M。
- GC Richard Jay Rothberg 於 09-11 與 09-17 合計賣出 10,000 股，約 USD 5.62M。
- 董事 Lynn Radakovich 於 07–11 月每月固定行權後賣出，屬規律性出售，非新增部位。

交叉檢核：Silver Lake 賣出 1.86M 股 / USD 963.6M，平均約 USD 517/股，落在申報價格區間 USD 405–591 內，與金額一致。

限制：快取未標示 10b5-1 計畫旗標，是否屬預設交易計畫 DATA_UNAVAILABLE；Silver Lake 無金額 rows（62 筆）之交易代碼無法從快取判定，未計入金額。多個 Silver Lake 實體對同一事件分別申報，加總為近似值。

## Ownership shifts

- 機構持股比例 75.7%（流通股 82.1%），機構家數 3,033。
- 內部人持股比例 7.7%，其中 Silver Lake 系列為主要部位。
- 機構持股的季度趨勢（歷史比較）DATA_UNAVAILABLE；快取只有期末快照，無法判斷增減趨勢。
- 集中度：前大股東（Silver Lake）持續減持，等同集中度下降，但大型機構仍持有約四分之三。

## Net sentiment score

Composite：**中性偏多（信心中等）**

- 分析師面：偏多（信心高）。65.5% Buy，mean 目標價隱含約 40% 上行，無 Sell 評等；但 3 個月內評等分布略轉弱，且財報後有目標價下修。
- 散戶面：偏多但資料陳舊（信心低）。11 月財報週為 "extremely bullish"，12 月無即時讀數，3 月社群分數 82 亦屬舊資料。
- 內部人面：偏空（信心中高）。6 個月內無公開市場買入，超過 USD 1B 賣出，主要來自大股東；高階主管的賣出規模相對小，但集中在 9 月。大股東賣出是否屬計畫性 DATA_UNAVAILABLE。

Divergence flag：**否**（散戶與分析師同向偏多）。注意次要分歧：內部人淨賣出與分析師偏多相反，但這不屬於散戶對分析師的分歧，列為獨立觀察項。

## Data gaps

- Reddit 即時資料、X 近期貼文、12 月 StockTwits 讀數：DATA_UNAVAILABLE。
- 個別券商評等變動與目標價時間序列：DATA_UNAVAILABLE（僅有月度計數與快取 mean / high / low）。
- 10b5-1 計畫旗標與 Silver Lake 無金額交易代碼：DATA_UNAVAILABLE。
- 機構持股季度變化：DATA_UNAVAILABLE。
- 快取股價為 2026-12-09 刷新值，與 2026-12-10 當日價格可能不同。
