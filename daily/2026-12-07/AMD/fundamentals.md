# Fundamentals — AMD as of 2026-12-07

資料基準：yfinance 快取（`source: cache`，`cached_at` 2026-12-06 15:35 UTC）。最新收盤價 451.14 USD 的 `regularMarketTime` 為 2026-12-04。最新季度為 FY26 Q3（截至 2026-09-26）。未發現晚於 2026-12-07 的資料。單位：USD 以 B（十億美元）與 M（百萬美元）標示，本報告未使用 億。

## Executive summary
AMD 財務體質良好：FY25 營收 34.64B USD（YoY +34.3%），TTM 營收 45.44B USD（YoY +44.7%），Q3 FY26 轉為淨現金 6.86B USD，流動比 2.72，TTM FCF 約 7.06B USD。估值極度昂貴：trailing P/E 96.4x、EV/EBITDA 65.8x、P/FCF 約 101x、PEG 13.85，遠高於估計的半導體同業中位數。6 個月內內部人以公開市場賣出為主（合計約 2.20 億 USD，無買入），規模相對市值僅約 0.03%，但 CEO 持續減持值得追蹤。

## Revenue & profitability
- **營收趨勢**（USD B）：FY22 23.60 → FY23 22.68 → FY24 25.79 → FY25 34.64。FY22–FY25 3 年 CAGR 約 13.6%；FY25 YoY +34.3%，FY24 YoY +13.7%。yfinance 年度資料僅 4 年（2021 欄為 null），無法計算 3–5 年 CAGR 以外的長期區間。
- **季度趨勢**（USD B）：Q4 FY25 10.27、Q1 FY26 10.25、Q2 FY26 11.54、Q3 FY26 13.38。Q3 FY26 YoY +44.7%（對比 Q3 FY25 9.25）。
- **分部營收**：`longBusinessSummary` 列出 Data Center、Client and Gaming、Embedded 三大部門，但 yfinance 未提供分部營收數字，分部組合為 n/a（DATA_UNAVAILABLE）。
- **毛利率**：FY25 49.5%（FY24 49.3%，由 gross profit 12.73B / revenue 25.79B 推算）；TTM 53.7%（季度加總）；Q3 FY26 53.9%，對比 Q3 FY25 的 51.7%，YoY 約 +2.2 百分點。info 的 `grossMargins` 為 56.0%，與季度加總口徑不同。
- **營業利益率**：FY25 10.7%（FY24 約 8.1%）；TTM 17.7%；Q3 FY26 21.2%，對比 Q3 FY25 的 13.7%，YoY 約 +7.5 百分點。
- **淨利率**：FY25 12.5%（FY24 6.4%）；TTM 16.8%。
- **ROE / ROIC**：info ROE 12.0%；FY25 以平均權益推算 ROE 約 7.2%。ROIC 為推算值：TTM NOPAT（營業利益 8.05B × (1 − 25.6%)）÷ 投入資本（權益 68.39B + 總負債 8.92B − 現金 15.78B）約 9.7%；FY25 約 4.9%。
- **獲利品質提醒**：FY25 所得稅為 −103M USD（稅益），淨利 4.34B 高於稅前利潤 4.14B，屬一次性稅務利益，非經常性。

## Cashflow & balance sheet
- **現金流**：FY25 OCF 7.71B，FCF 6.74B（FY24 FCF 2.41B，FY23 1.12B）。FCF margin FY25 19.4%，TTM 15.5%（季度 FCF 加總 7.06B ÷ 營收 45.44B）。
- **FCF / NI**：FY25 1.55；TTM 0.93（以季度加總 FCF ÷ TTM 淨利 7.62B）。以 info `freeCashflow` 7.36B ÷ `netIncomeToCommon` 7.73B 計為 0.95。TTM 略高於 0.9 門檻，但 Q3 FY26 FCF 僅 0.55B（Q2 為 1.56B、Q1 為 2.57B），OCF 由 Q2 的 2.37B 降至 Q3 的 1.20B，需追蹤。
- **資產負債表（Q3 FY26，2026-09-26）**：現金與短期投資 15.78B（Dec-25 為 10.55B）；現金及約當 7.40B；總負債 8.92B（Dec-25 為 3.85B）；淨現金約 6.86B。info 的 `totalDebt` 為 9.21B（口徑可能含租賃），與季度 BS 略有差異。
- **負債結構變化**：長期負債由 Q2 FY26 的 2.35B 跳升至 Q3 FY26 的 7.08B，單季新增約 4.7B。資料未說明用途（可能與擴產或併購有關，需向公告確認）。
- **流動比率**：2.72（Q3 FY26），Q3 FY25 為 2.31。
- **負債權益比**：Q3 FY26 總負債 ÷ 權益 = 13.0%；info `debtToEquity` 13.47（單位為百分比）。
- **營運資金**：Q3 FY26 24.99B，Dec-25 為 17.49B。

## Capital allocation & insider signal
- **資本支出**：FY25 0.97B（營收占比 2.8%），FY24 0.64B（2.5%），FY23 0.55B（2.4%）。逐年提高，但占營收比重仍低。
- **買回**：FY25 1.92B，FY24 1.59B，FY23 1.41B，FY22 4.11B。TTM 合計 2.22B，其中 Q3 FY26 單季 1.50B 為最大一筆。
- **股利**：無（dividendYield 0，payoutRatio 0）。
- **股本稀釋**：流通股數 Dec-25 1,630M → Q3 FY26 1,640M（+0.6%），買回未能抵銷發行。SBC TTM 約 2.00B（營收占比 4.4%；FY25 SBC 1.64B）。
- **內部人交易（2026-06-07 至 2026-12-07，6 個月）**：
  - 公開市場賣出 17 筆，合計 448,134 股，約 219.8M USD；無公開市場買入。
  - CEO Lisa Su 於此期間賣出 305,000 股，約 148.4M USD（6/10、8/18、9/10、11/16）。
  - 其他賣出者：Forrest Norrod、Mark Papermaster、Jean Hu、Paul Grasby、Ava Hahn，以及董事 Nora Denzel。
  - 規模：賣出金額約為市值（746.67B USD）的 0.03%；賣出股數約為流通股數的 0.027%。
  - 另有約 12.7 萬股的贈與（Stock Gift）與約 16.3 萬股的選擇權行使轉換，屬非市場交易。
  - 2026-11-13 有多筆 0 金額、無說明文字的股份變動（疑為 RSU 歸屬或稅務扣繳），需向原始申報確認。
  - 最近 2 年，公開市場買入僅見於 2025-02-07（G. Philip，約 0.5M USD）與 2025-05-20（同人，約 1.0M USD），金額極小。
- **內部人持股**：heldPercentInsiders 0.45%；機構持股 75.3%（BlackRock 9.2%、Vanguard 6.5%、State Street 4.6%）。
- **做空**：sharesShort 49.0M，占流通股 2.97%。

## Valuation
- **估值倍數**（price 451.14 USD，marketCap 746.67B USD，EV 733.34B USD）：
  - trailing P/E 96.4x（trailingEps 4.68）；forward P/E 25.6x（forwardEps 17.61）
  - EV/EBITDA 65.8x（EBITDA TTM 11.14B USD）；EV/Revenue 16.1x
  - P/S 16.4x（TTM 營收 45.44B）；P/B 10.8x（bookValue 41.70）
  - P/FCF 約 101x（info FCF 7.36B）～106x（TTM 季度 FCF 7.06B）
  - PEG 13.85
- **Forward EPS 口徑風險**：yfinance 的 forwardEps 17.61 與 earnings_dates 的季度估計不一致。FY26 Q1–Q3 調整後 EPS 為 1.37 + 1.66 + 2.09 = 5.12，加上 Q4 FY26 估計 2.93，FY26 調整後 EPS 合計約 8.05，對應 P/E 約 56x。forwardEps 17.61 疑為 FY27 共識，無法由工具確認。
- **EPS 口徑差異**：季度 GAAP 稀釋 EPS 為 Q3 FY26 1.46，財報調整後 EPS 為 2.09，兩者差異大，估值比較需先統一口徑。
- **同業比較（估計，非工具回傳）**：大型半導體同業 trailing P/E 約 35x、forward P/E 約 28x、EV/EBITDA 約 25x、P/FCF 約 30x、P/S 約 8x、ROE 約 15%、毛利率約 55%、D/E 約 20%。以上為模型經驗值，僅供定性比較。
- **技術位置**（僅供估值背景）：price 較 50 日均線 530.90 低 15.0%，高於 200 日均線 440.37 約 2.4%；較 52 週高點 658.52（亦為歷史高點）低 31.5%；52 週漲幅 +104%，同期 S&P 500 約 +6.6%；beta 2.57。
- **分析師共識**：recommendationMean 1.35（Strong Buy）；目標價均值 646.82 USD（隱含上行約 43%）、中位數 650、最高 1,250、最低 500。`rec_summary` 0m 為 strongBuy 5 / buy 42 / hold 7 / sell 0，合計 54；與 `numberOfAnalystOpinions` 49 口徑不同，應視為統計差異。

## Key catalysts
- **最近一次財報（2026-11-03，FY26 Q3）**：調整後 EPS 2.09，超出估計 1.95，超出幅度 +7.4%。近 11 季中 10 季 EPS 超預期（唯 2025-08 為 −3.5%；2026-02 超出 +15.5%）。
- **下一次財報**：估計 2027-02-02（`isEarningsDateEstimate` = true），Q4 FY26 調整後 EPS 估計 2.93。
- **指引（guidance）**：n/a。新聞工具無快取回傳（DATA_UNAVAILABLE），無法確認最近的營收或毛利率指引。
- **分部變化**：分部營收數字 n/a（同上）。
- **資本結構**：Q3 FY26 長期負債大增，用途未知，為需追蹤的事件。
- **內部人**：CEO 持續減持；Q3 買回 1.50B USD 為近期資本配置重點。

## Metrics table
單位：USD B（十億美元）/ USD M（百萬美元）；比率為 %，倍數為 x。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 股價 (USD) | 451.14 (2026-12-04) | 52w +104.0% | n/a | 高波動（beta 2.57） |
| 市值 (USD B) | 746.67 | n/a | n/a | 大型股 |
| EV (USD B) | 733.34 | n/a | n/a | n/a |
| 營收 TTM (USD B) | 45.44 | +44.7% | ~15% 成長 | 優於同業 |
| 營收 FY25 (USD B) | 34.64 | +34.3% | n/a | 高成長 |
| 毛利率 TTM (%) | 53.7 | Q3 YoY +2.2pp | ~55% | 中性偏好 |
| 營業利益率 TTM (%) | 17.7 | Q3 YoY +7.5pp | ~20% | 改善中 |
| 淨利率 TTM (%) | 16.8 | FY25 12.5 vs FY24 6.4 | ~15% | 偏好 |
| ROE (info, %) | 12.0 | FY25 推算 7.2 | ~15% | 偏低 |
| ROIC TTM 推算 (%) | 9.7 | FY25 推算 4.9 | ~12% | 偏低 |
| FCF TTM (USD B) | 7.06 | FY25 6.74 vs FY24 2.41 | n/a | 強 |
| FCF margin TTM (%) | 15.5 | FY25 19.4 | ~20% | 中性 |
| FCF / NI TTM | 0.93 | FY25 1.55 | >0.9 | 臨界，需留意 |
| 現金+STI (USD B) | 15.78 | Dec-25 10.55 | n/a | 充足 |
| 總負債 (USD B) | 8.92 | Dec-25 3.85 | n/a | 上升，需追蹤 |
| 淨現金 (USD B) | 6.86 | 由淨現金轉正 | n/a | 強 |
| 流動比率 (x) | 2.72 | Q3 FY25 2.31 | ~2.0 | 強 |
| 負債權益比 (%) | 13.0 | Dec-25 6.1 | ~20% | 健康 |
| CapEx FY25 (USD B) | 0.97 | FY24 0.64 (+53%) | n/a | 增加中 |
| 買回 TTM (USD B) | 2.22 | FY25 1.92 | n/a | 持續 |
| 股利 | 0 | 無 | 部分有配息 | 不配息 |
| 流通股數 (M) | 1,640 (Q3 FY26) | Dec-25 1,630 (+0.6%) | n/a | 稀釋 |
| SBC TTM (USD B, % rev) | 2.00 (4.4%) | FY25 1.64 | ~3% | 偏高 |
| 內部人 6M 公開市場賣出 (USD M) | 219.8（無買入） | 占市值 0.03% | n/a | 偏賣，規模小 |
| trailing P/E (x) | 96.4 | n/a | ~35 | 極貴 |
| forward P/E (x) | 25.6 | n/a | ~28 | 略低於同業（口徑風險） |
| FY26 調整後 EPS 合計 P/E (x, 推算) | ~56 | n/a | n/a | 貴 |
| EV/EBITDA (x) | 65.8 | n/a | ~25 | 極貴 |
| P/FCF (x) | ~101 | n/a | ~30 | 極貴 |
| P/S (x) | 16.4 | n/a | ~8 | 極貴 |
| P/B (x) | 10.8 | n/a | n/a | 高 |
| PEG | 13.85 | n/a | n/a | 高 |
| 分析師目標價均值 (USD) | 646.82（隱含 +43%） | n/a | n/a | 共識偏多 |
| 做空比例 (% float) | 2.97 | n/a | n/a | 低 |

## Red flags
- **估值極端**：trailing P/E 96x、EV/EBITDA 66x、P/FCF 約 101x、PEG 13.85。獲利需大幅成長才能支撐目前股價。
- **Forward EPS 口徑不一**：forwardEps 17.61 與季度估計推算的 FY26 調整後 EPS 約 8.05 差距大，forward P/E 的參考價值有限。
- **負債快速上升**：總負債由 3.85B（Dec-25）增至 8.92B（Q3 FY26），長期負債單季增加約 4.7B，用途未在資料中揭露。
- **FCF 季度波動**：Q3 FY26 FCF 僅 0.55B、OCF 由 2.37B 降至 1.20B，TTM FCF/NI 0.93 接近 0.9 門檻。
- **股本仍在稀釋**：TTM 買回 2.22B，流通股數仍增加；SBC 占營收 4.4%。
- **FY25 稅益**：淨利受 −103M 稅益支撐，獲利品質需扣除一次性項目。
- **內部人賣出**：6 個月內 CEO 賣出 305,000 股（約 148.4M USD），無公開市場買入；規模占市值比例極小，但方向一致。
- **資料缺口**：分部營收、近期指引、新聞全部 n/a（新聞工具無快取）；同業中位數為估計值；analyst 人數 49 與 rec_summary 合計 54 不一致。
- **高 beta 與回檔**：beta 2.57，股價較 52 週高點低 31.5%，較 50 日均線低 15.0%，波動風險高。

FUNDAMENTALS REPORT COMPLETE
