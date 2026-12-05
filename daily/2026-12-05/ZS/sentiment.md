# Sentiment — ZS as of 2026-12-05

資料說明: `yf.py` 不支援 `ratings` 與 `holders` 子命令，改用 `rec_summary`、`recommendations`、`major_holders`、`inst_holders`、`insider`。部分數據來自 repo cache (屬預期)。Reddit 與 StockTwits 無法直接存取 (sandbox 封鎖)，改以 WebSearch 聚合，多數結果日期不明，可信度偏低。

## Analyst consensus
目前 43 家分析師: 20 買進 (Strong Buy 3 + Buy 17) / 22 持有 / 1 賣出 (Strong Sell 1)。
百分比: Buy 46.5% / Hold 51.2% / Sell 2.3%。

評等分布趨勢 (家數):

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 買進類合計 | 買進類佔比 |
|---|---|---|---|---|---|---|---|
| 本月 (0m) | 3 | 17 | 22 | 0 | 1 | 20 / 43 | 46.5% |
| 上月 (-1m) | 4 | 17 | 22 | 0 | 0 | 21 / 43 | 48.8% |
| 2 個月前 (-2m) | 7 | 29 | 11 | 0 | 0 | 36 / 47 | 76.6% |
| 3 個月前 (-3m) | 7 | 29 | 10 | 0 | 0 | 36 / 46 | 78.3% |

Recent moves: 工具回傳的 `recommendations` 與 `rec_summary` 相同，只有彙總計數，沒有逐筆升降評等紀錄，也沒有目標價資料，因此無法列出個別 upgrade / downgrade。從彙總推斷，約 2 至 3 個月前到上月之間出現明顯降評潮 (買進類由 36 降至 21，持有由 11 升至 22)，本月再新增 1 家 Strong Sell。此為彙總趨勢的推斷，並非逐筆確認。網路聚合器上的目標價中位數 ($200) 與 Buy 評等來源日期為 2024 年，已排除不用。

## Retail social
- Reddit: r/wallstreetbets 與 r/stocks 無法直接存取。WebSearch 未找到 2026 年 WSB 專屬 ZS 討論串。AltIndex 追蹤顯示約 2 mentions/day (跨多個投資版)，月提及數由 2026-05 的 11 降至 2026-10 的 2，聲量位於近期低檔。情緒分數 73/100 標示為 neutral，但該頁為付費牆摘要，可信度低。
- StockTwits: API 未取得。一則快照 (日期不明) 顯示情緒 Neutral 49 分、股價約 $255 (當日 +7%)，文中提到 11/24 財報。另一則財報後快照顯示情緒 22/100 (extremely bearish)。情緒在財報前後劇烈擺盪。
- X / 新聞: Quiver 的 AI 摘要指出社群討論集中在財報後股價下跌與保守營收預期，並提及高層人事異動。新聞標題代表性樣本: "ZScaler Stock Tanks, So Does Retail Sentiment On Dim Earnings Outlook" (StockTwits 新聞)。
- Buzz volume: 定性判斷為低於 2026 年 5 月高點，與近期均值大致相當。
- Themes:
  1. FY27 ARR 成長放緩 (指引約 16% 至 17%)
  2. 財報營收超預期但指引保守的爭議
  3. AI 替代與資安板塊擔憂
  4. 內部人大量賣出
  5. 股價自高點大幅回落後的估值討論
- Retail tilt: 中性偏分歧 (mixed)，無一致多方或空方敘事。

## Insider activity
近 6 個月 (2026-06-05 至 2026-12-05): 公開市場買進 0 筆 ($0)，賣出約 $15.05M USD (不含 conversion 與 grant)。以下為依 insider 資料彙總的賣出明細:

| 內部人 | 職稱 | 6 個月賣出股數 | 賣出金額 (M USD) |
|---|---|---|---|
| Adam Geller | Officer | 41,621 | 8.57 |
| Kevin E. Rubin | CFO | 13,196 | 2.25 |
| Robert S. Schlossman | Officer | 10,987 | 1.94 |
| Michael J. Rich | Officer | 8,292 | 1.32 |
| Jagtar Singh Chaudhry | CEO | 5,730 | 0.91 |
| James Alexander Beer | Director | 354 | 0.06 |

Notable:
- CEO Chaudhry 於 2026-09-16 以約 $192.76 賣出 2,852 股 (約 $0.55M)。
- Geller 於 2026-10-12 行使 25,000 股衍生性證券 (行權價 $205.61) 後，隨即以 $225 至 $236 賣出，金額約 $5.65M，屬行權後即賣出的模式。
- 資料無法判斷是否為 10b5-1 預定交易計畫，需另行查證。

## Ownership shifts
- 機構持股 54.7% (佔流通股 83.6%)，機構家數 1,277。
- 內部人持股 34.5% (yfinance 欄位，可能包含大股東，與一般內部人定義不同)。
- 前幾大持倉變動 (2026-09-30 13F):
  - BlackRock: 8.80M 股，-11.0%
  - Vanguard Portfolio Management: 6.28M 股，+1.3%
  - AQR Capital: 5.04M 股，約 +270%
  - Vanguard Capital: 4.71M 股，-0.1%
  - First Trust: 3.70M 股，+4.7%
- 方向: 機構整體混合。大型指數型基金持平或小幅減持，主動型基金有加碼者 (AQR)。
- 持股市值欄位隱含約 $297/股，與同期內部人交易價 (約 $192 至 $200) 不一致，故未採用市值數字。

## Net sentiment score
- 分析師: 中性偏正。買進類仍為多數 (46.5%)，賣出極少 (2.3%)，但 3 個月內買進類佔比由約 78% 降至約 47%，趨勢轉弱。
- 內部人: 偏負。0 筆公開買進，約 $15.05M 賣出，且含 CEO 與 CFO。
- 機構: 中性。大型指數基金持平至減持，AQR 加碼。
- 散戶: 中性。聲量低，觀點分歧，財報前後情緒搖擺。
- Composite: 中性偏謹慎 (neutral with bearish tilt)。
- Confidence: 低至中。Reddit 與 StockTwits 無直接資料，財報日期與股價快照互相矛盾。

Divergence flag: 否。散戶未明顯偏多，分析師也非強烈看多，兩者方向大致同為保守，未形成明確背離。

## Data gaps / conflicts
- 財報日期: 一說為 2026-11-24，另一說為 2026-12-02 (未確認)。
- Q1 FY27 結果 (報導日期不明): 營收 $949.3M，高於指引 $935M 至 $939M，YoY 約 +20.4% (949.3 / 788.1)；股價隨後約 +17.7% 至約 $229。此與 StockTwits 快照的 $255 不一致，需以公司 IR 或即時報價確認。
- 目標價: 工具未提供，網路來源日期陳舊，未納入。

SENTIMENT REPORT COMPLETE
