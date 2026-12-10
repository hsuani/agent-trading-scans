# Fundamentals — ALB as of 2026-12-11

資料基準：價格與財報皆取自 pipeline/tools/yf 的 repo cache（source = cache，cached_at 2026-12-10），最新報價時間戳為 2026-12-09 收盤（regularMarketTime）。最新已公布季度為 2026-09-30（Q3 2026，財報日 2026-11-04）。未發現晚於 2026-12-11 的財報資料。新聞與管理層指引因 WebSearch 工具不可用，本報告未納入，列為 DATA_UNAVAILABLE。金額單位為 USD（B / M）。

## Executive summary
ALB 的財務體質在 2026 年明顯改善：TTM 營收約 USD 6,153M（Q3'26 年增 +18.8%），淨負債由 FY2025 的 USD 1,576M 降至 Q3'26 的 USD 35M，TTM 自由現金流約 USD 1,444M，流動比率 2.34。然而獲利品質仍有疑慮：TTM 普通股淨利 USD 515M 中，權益法投資收益約佔 96%，且 FY2024、FY2025 皆為淨虧損，股價 52 週跌幅 -40.2%、位於 50 日與 200 日均線之下。估值面以 forward P/E 10.9x、EV/EBITDA 7.3x、P/FCF 6.7x 相對偏低，但 trailing P/E 20.9x 與週期性（鋰價）疑慮仍在，估值便宜是否成立取決於獲利能否脫離權益法收益與價格循環。

## Revenue & profitability
**營收**
- 年度營收（Operating Revenue）：FY2022 USD 7,320.1M → FY2023 USD 9,617.2M → FY2024 USD 5,377.5M → FY2025 USD 5,142.7M。
- FY2022–FY2025 三年 CAGR 約 **-11.1%**（2022 為鋰價高點年度）。FY2021 資料為 null，無法計算 4–5 年 CAGR。
- 季度趨勢明顯回升：Q4'25 USD 1,428.0M、Q1'26 USD 1,428.7M、Q2'26 USD 1,743.3M、Q3'26 USD 1,553.1M；Q3'26 對 Q3'25（USD 1,307.8M）年增 **+18.8%**，與 info.revenueGrowth = 0.188 一致。
- TTM 營收 USD 6,153.1M（info.totalRevenue = 6,153,171,968）。
- 業務分部（依 info.longBusinessSummary）：Energy Storage（鋰化合物，電池與電網儲能）、Specialties（溴素與特化產品、鋰特化品）、Ketjen（加氫脫硫等石化觸媒）。yfinance 未提供分部營收數字，分部 mix 無法量化，標為 n/a。

**獲利能力（yfinance 推算，USD M）**

| 期間 | 營收 | 毛利 | 毛利率 | 營業利益 | 營業利益率 | 淨利（普通股） |
|---|---|---|---|---|---|---|
| FY2022 | 7,320.1 | 3,074.6 | 42.0% | 2,478.5 | 33.9% | 2,689.8（含 NCI 前） |
| FY2023 | 9,617.2 | 1,185.9 | 12.3% | 190.2 | 2.0% | 1,573.5 |
| FY2024 | 5,377.5 | 62.5 | 1.2% | -642.2 | -11.9% | -1,316.1 |
| FY2025 | 5,142.7 | 668.7 | 13.0% | 67.3 | 1.3% | -677.4 |
| Q3'26 | 1,553.1 | 300.7 | 19.4% | 156.2 | 10.1% | 255.1 |
| Q2'26 | 1,743.3 | 590.3 | 33.9% | 460.3 | 26.4% | 438.3 |
| Q1'26 | 1,428.7 | 501.0 | 35.1% | 354.4 | 24.8% | 277.4 |
| TTM（至 Q3'26） | 6,153.1 | 約 1,590（季度加總） | info grossMargins 26.2% | 約 1,001（季度加總） | info operatingMargins 17.1% | 514.9（info netIncomeToCommon） |

註：FY2025 淨利與 FY2024 淨利為虧損，主因 2025 年 Asset Impairment USD 426.7M 與 Special charges USD 434.4M（yfinance 列為 Total Unusual Items）。

**淨利率與權益報酬**
- TTM 普通股淨利率約 **8.4%**（514.9 / 6,153.1）；若含特別股股利前之淨利（Net Income），TTM 約 USD 681.7M、淨利率 11.1%（與 info.profitMargins 0.11078 一致）。
- info.netIncomeToCommon = USD 514.9M 扣除特別股股利約 USD 166.8M/年（季度約 USD 41.7M）。
- **ROE 7.05%**（info.returnOnEquity）；以 Q3'26 普通股權益 USD 8,306.5M 估算，與 info 數值一致。
- **ROIC（估算）約 7.3%**：TTM 營業利益 USD 1,001M × (1 − 25.6%) ÷ Q3'26 invested capital USD 10,187.8M。此估算不含權益法投資收益，tax rate 採 FY2025 的 25.57%。
- **權益法收益占比過高**：Earnings From Equity Interest 季度為 Q4'25 USD 40.6M、Q1'26 USD 96.3M、Q2'26 USD 151.6M、Q3'26 USD 205.4M，TTM 合計約 USD 493.8M，約為 TTM 普通股淨利 USD 514.9M 的 **96%**。若剔除此項，核心獲利能力遠弱於 GAAP 淨利所示。

## Cashflow & balance sheet
**現金流（USD M）**

| 期間 | 營業現金流 | 資本支出 | 自由現金流 | FCF/淨利（普通股） |
|---|---|---|---|---|
| FY2022 | 1,907.8 | 1,261.6 | 646.2 | 0.24x |
| FY2023 | 1,326.6 | 2,154.5 | -828.0 | n/a（淨利為正但 FCF 為負） |
| FY2024 | 687.9 | 1,680.5 | -992.7 | n/a（淨利為負） |
| FY2025 | 1,282.3 | 589.8 | 692.5 | n/a（淨利為負） |
| TTM（至 Q3'26） | 1,850.5 | 406.2 | 1,444.4 | 約 2.8x |

- TTM FCF margin 約 **23.5%**（1,444.4 / 6,153.1）；TTM OCF margin 約 30.1%。
- TTM FCF 由季度 FreeCashFlow 加總得出（Q4'25 233.1、Q1'26 247.6、Q2'26 638.3、Q3'26 325.4）。info.freeCashflow 為 USD 1,250.1M，與季度加總有差異，本報告以季度加總為準，並標示此差異。
- **FCF 品質提醒**：TTM OCF 內含 "Dividend Received CFO"（來自權益法被投資公司股利）合計約 USD 373M（Q4'25 4.7、Q1'26 0、Q2'26 131.7、Q3'26 236.7），屬非核心營運現金。
- FCF/NI 比值在 TTM 約 2.8x（以普通股淨利計），超過 0.9 健康門檻，但受 D&A（TTM USD 645.7M）與非現金減項影響，不代表獲利能力強。

**資產負債表（USD M）**

| 項目 | FY2025（12/31） | Q1'26（3/31） | Q2'26（6/30） | Q3'26（9/30） |
|---|---|---|---|---|
| 現金及約當現金 | 1,618.0 | 1,089.8 | 1,631.7 | 1,846.0 |
| 總債務 | 3,296.7 | 1,881.8 | 1,876.8 | 1,881.4 |
| 淨負債 | 1,575.5 | 792.0 | 245.1 | 35.4 |
| 流動資產 | 4,008.1 | 3,259.2 | 3,944.2 | 4,232.8 |
| 流動負債 | 1,798.0 | 1,575.9 | 1,891.1 | 1,806.1 |
| 股東權益（不含 NCI） | 9,533.4 | 9,850.2 | 10,275.2 | 10,541.6 |
| 普通股權益 | 7,298.3 | 7,615.1 | 8,040.1 | 8,306.5 |

- **淨負債**：由 FY2025 USD 1,575.5M 降至 Q3'26 USD 35.4M，降幅約 98%。主因 Q1'26 償還債務約 USD 1,307.8M（Repayment of Debt）與出售業務現金流入約 USD 525.2M（Sale of Business，當季認列 gain USD 95.0M）。
- **流動比率**：2.34（info.currentRatio），速動比率 1.44（info.quickRatio）。
- **負債權益比**：總債務 / 股東權益約 **17.8%**（USD 1,881.4M / USD 10,541.6M）；info.debtToEquity 為 18.47（yfinance 口徑）。
- **EBITDA 覆蓋**：淨負債 / info EBITDA（USD 1,696.2M）約 0.02x；TTM 利息費用約 USD 149.6M，TTM 營業利益 / 利息費用約 6.7x。
- **現金**：Q3'26 現金 USD 1,846.0M，較 FY2025 增加約 14%。
- **特別股**：Preferred Stock Equity USD 2,235.1M（2024 年發行，年股利約 USD 166.8M）。為普通股前順位的權益，估值時需納入。
- **存貨**：Q3'26 存貨 USD 1,392.6M，較 FY2025 USD 1,179.3M 增加約 18%，留意去化節奏。

## Capital allocation & insider signal
**資本支出**
- 資本支出（Capital Expenditure）：FY2022 USD 1,261.6M → FY2023 USD 2,154.5M（高峰）→ FY2024 USD 1,680.5M → FY2025 USD 589.8M → TTM USD 406.2M（FY2025 年減約 65%；TTM 較 FY2025 再減約 31%）。
- TTM 資本支出 / 折舊攤銷 約 **0.63x**（D&A TTM USD 645.7M）。資本支出低於折舊，代表擴產已明顯放緩，後續產能與維持性投資需要追蹤。
- TTM 資本支出 / 營收 約 6.6%。

**股利與回購**
- 普通股股利：info.dividendRate USD 1.64/股（季度 USD 0.41）；info.dividendYield 2.06%（5 年平均 1.03%）；payoutRatio 0.3916。
- TTM 普通股股利現金支出約 USD 190.8M；TTM FCF 覆蓋約 **7.6x**，以普通股淨利計覆蓋約 **2.7x**。
- 特別股股利：TTM 約 USD 166.8M，為現金支出的主要部分（與普通股股利合計 TTM 約 USD 357.5M）。
- 本次資料未見股票回購（Repurchase）紀錄。股本由 FY2022 117.2M 股增至 Q3'26 118.0M 股，年化約增加 0.2%，屬輕微稀釋。
- 下次除息日：2026-12-18，每股 USD 0.41（yfinance corporateActions）。

**內部人交易（最近 6 個月，即 2026-06-10 起算）**
- 公開市場買入：**0 筆**；公開市場賣出：**0 筆**。
- 期間內記錄皆為股票獎勵（Stock Award，價值 0）：CEO 以外高管 2026-09-14 獲配 Mummert 6,086 股、Gagarinas 5,217 股、Norris 10,867 股；Hood 2026-09-01 獲配 1,476 股；董事 2026-07 獲配合計約 7,800 股（以董事名單加總）。全期合計獎勵股數約 31,450 股，以現價 USD 81.84 估算約 USD 2.6M，佔市值約 0.03%。
- 期間外的近期交易（供背景參考）：CEO Masters 2026-05-15 賣出 16,393 股（價約 USD 183–185，約 USD 3.01M）；2026-03-10 賣出 11,783 股（約 USD 2.01M）；Norris 2026-02-20 賣出 5,692 股（約 USD 0.94M）；Anderson 2026-02-13 賣出 8,454 股（約 USD 1.38M）。2026 年 2–5 月公開市場賣出合計約 USD 7.3M，佔市值約 0.08%。
- 董事 Wolff 2025-10-01 買入 241 股（約 USD 17.9K）。
- 內部人持股比例 0.20%（heldPercentInsiders 0.00204）。
- 判讀：6 個月內無公開市場買賣，信號中性偏弱；且 2026 年上半年內部人賣出價位（USD 163–185）明顯高於現價 USD 81.84，屬高點減持而非低點承接。

**機構持股**
- 前十大機構合計持股約 48.4%（BlackRock 8.50%、Capital World 8.18%、Vanguard Capital 6.55%、Vanguard Portfolio 5.47%、State Street 5.36%、FMR 3.91%、Franklin Templeton 2.86%、Geode 2.66%、Morgan Stanley 2.58%、Primecap 2.26%）。
- 2026-09-30 季報中，Franklin Templeton 持股大幅增加（pctChange 6.02，即約 +602%），FMR 增加約 72%；Capital World 減持約 2.5%。
- yfinance 的 institutions 持股合計為 102.2%，超過 100%，屬資料口徑問題，僅供參考。
- short interest：sharesShort 108,956 股，shortPercentOfFloat 0.11%，數值異常偏低，列為資料疑點，不作為判讀依據。

## Valuation
以現價 USD 81.84（cache，2026-12-09 收盤）計算。市值 USD 9,657.9M（= 81.84 × 118.0M 股，已驗算）；企業價值（info.enterpriseValue）USD 12,323.7M。

- **Trailing P/E**：20.9x（info.trailingPE = 20.88；trailingEps 3.92）。
- **Forward P/E**：10.9x（forwardEps 7.53）；epsCurrentYear 10.46 對應 P/E 約 7.8x（priceEpsCurrentYear）。
- **EV/EBITDA**：7.3x（info.enterpriseToEbitda，EBITDA USD 1,696.2M）。若以 TTM EBIT + D&A（693.7 + 645.7 ≈ USD 1,339M）估算，EV/EBITDA 約 9.1x。
- **P/FCF**：約 6.7x（市值 / TTM FCF USD 1,444.4M）；以 info.freeCashflow USD 1,250.1M 計約 7.7x。
- **P/S（trailing）**：1.57x（info.priceToSalesTrailing12Months）。
- **P/B**：1.16x（info.priceToBook，bookValue USD 70.39/股）。
- **股價位置**：現價 USD 81.84；52 週區間 USD 76.34–221.00（距低點 +7.2%、距高點 -63.0%）；50 日均線 USD 93.20、200 日均線 USD 138.92，股價位於兩條均線之下。
- **分析師目標價**（21 位）：均值 USD 139.79、中位數 USD 135.00、高 USD 211.00、低 USD 86.00；所有目標價皆高於現價。recommendationMean 1.82（buy 區間）。
- **Beta**：1.37。

**同業比較（估計值，非工具輸出）**：以 Specialty Chemicals / 鋰與特化化學同業為參照，trailing P/E 約 18–25x、EV/EBITDA 約 10–12x、P/S 約 2x、P/FCF 約 15–20x、P/B 約 2–3x。以上為估計區間，工具未提供同業中位數。

**估值結論**：以 forward 與 FCF 口徑看偏便宜，以 trailing GAAP 口徑看合理偏貴。FCF 口徑的便宜程度部分來自 TTM 的一次性因素（權益法股利與 2026 年出售業務收益），需以 FY2026 正式財報校正。

## Key catalysts
- **下次財報**：yfinance 標示 2027-02-10（isEarningsDateEstimate = true，屬估計），Q4'26 EPS 估計 USD 1.24。上次財報 2026-11-04（Q3'26），EPS 實際 2.58 vs 估計 2.53（+2.0%）。
- **歷史 EPS 驚喜**：近四季 Q4'25 -0.53 vs -0.49、Q1'26 2.95 vs 1.31（+124.6%）、Q2'26 3.75 vs 3.24（+15.7%）、Q3'26 2.58 vs 2.53（+2.0%）。注意：earnings_dates 的 EPS 與 GAAP 季度淨利換算不一致（例如 Q3'26 GAAP 普通股淨利 USD 255.1M ÷ 118.0M 股 ≈ 2.16/股，低於表內 2.58），疑為調整後口徑，見紅旗。
- **股利**：2026-12-18 除息，USD 0.41/股。
- **會計年度結束**：FY2026 於 2026-12-31 結束，年度數據與全年指引將於 2027 年初財報揭露。
- **資產處分**：Q1'26 出售業務取得現金約 USD 525M，後續 TTM 數字需確認是否仍有一次性收益。
- **管理層指引與新聞**：本次無法取得（WebSearch 工具不可用），標為 DATA_UNAVAILABLE。鋰價與產能供需為影響獲利與毛利率的主要變數，需另行以新聞來源確認。

## Metrics table
單位：金額 USD M（除非另註 B）；比率為 %、x。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD M) | 6,153.1 | Q3'26 年增 +18.8% | n/a | 回升中 |
| 營收 CAGR FY22–25 | -11.1% | n/a | n/a | 弱（週期性） |
| 毛利率 TTM | 26.2%（info） | FY25 13.0%，FY24 1.2% | 約 25–30%（估計） | 中性，季度波動大 |
| 營業利益率 TTM | 17.1%（info） | FY25 1.3% | 約 12–15%（估計） | 正常化中 |
| 淨利率 TTM（普通股） | 8.4% | FY25 約 -13.2%（以普通股淨利 -677.4 / 5,142.7 計） | 約 8%（估計） | 轉正但依賴權益法 |
| ROE | 7.05%（info） | n/a | 約 10%（估計） | 偏弱 |
| ROIC（估算） | 約 7.3% | n/a | 約 8%（估計） | 中性 |
| 自由現金流 TTM (USD M) | 1,444.4 | FY25 692.5（FY24 -992.7） | n/a | 強 |
| FCF margin TTM | 23.5% | n/a | 約 10–15%（估計） | 強，但含非核心現金 |
| FCF / 淨利（普通股） | 約 2.8x | n/a | >0.9 健康 | 高，留意 D&A 與股利 |
| 淨負債 (USD M) | 35.4（Q3'26） | FY25 1,575.5 | n/a | 優 |
| 流動比率 | 2.34 | FY25 2.23 | 約 1.5–2.0（估計） | 良 |
| 負債權益比 | 17.8%（總債務/股東權益） | n/a | 約 40–60%（估計） | 優 |
| 現金 (USD M) | 1,846.0（Q3'26） | FY25 1,618.0（+14%） | n/a | 改善 |
| 資本支出 TTM (USD M) | 406.2 | FY25 589.8（-31% TTM vs FY） | n/a | 低於 D&A（0.63x），留意 |
| 股利殖利率 | 2.06% | 5 年均 1.03% | 約 2–3%（估計） | 偏高，覆蓋良好 |
| 股利 FCF 覆蓋 | 約 7.6x | n/a | >2x | 優 |
| 內部人 6 個月公開市場淨買賣 | 0 筆（僅獎勵） | 前期 2–5 月賣出約 USD 7.3M | n/a | 中性偏弱 |
| P/E (trailing) | 20.9x | n/a | 約 18–25x（估計） | 中性 |
| P/E (forward) | 10.9x | n/a | 約 15–20x（估計） | 偏便宜 |
| EV/EBITDA | 7.3x（info） | n/a | 約 10–12x（估計） | 便宜（EBITDA 口徑待校正） |
| P/FCF | 6.7x | n/a | 約 15–20x（估計） | 便宜 |
| P/S (trailing) | 1.57x | n/a | 約 2x（估計） | 中性 |
| P/B | 1.16x | n/a | 約 2–3x（估計） | 便宜 |
| 股價 vs 200 日均線 | 81.84 vs 138.92（-41.1%） | 52 週 -40.2% | n/a | 弱勢 |

## Red flags
- **獲利品質**：TTM 普通股淨利中約 96% 來自權益法投資收益，核心營運獲利難以從 GAAP 淨利判斷。
- **虧損歷史**：FY2024 淨利 USD -1,179.5M（含淨利口徑）、FY2025 淨利 USD -510.6M，FY2025 認列資產減損 USD 426.7M。
- **毛利率波動劇烈**：毛利率由 Q2'26 33.9% 驟降至 Q3'26 19.4%，原因未由工具資料揭露，需與鋰價與產能數據交叉確認。
- **資本支出低於折舊**：TTM 資本支出 / D&A 約 0.63x，產能維持性投資是否足夠需追蹤。
- **非核心現金流**：TTM 營業現金流中約 USD 373M 為權益法被投資公司股利，FCF 數字需扣除後判讀。
- **特別股負擔**：特別股權益 USD 2,235.1M，年股利約 USD 166.8M，普通股可分配現金較 FCF 數字低。
- **EPS 口徑不一致**：earnings_dates 的季度 EPS 與 GAAP 普通股淨利換算值不符，且 trailingEps 3.92 與季度 EPS 加總（約 8.75）差距大。估值比率以不同 EPS 口徑計算時結論會不同，需以 FY2026 正式財報校正。
- **股價趨勢與分析師目標價**：股價位於 50 日與 200 日均線之下，52 週跌 40%；所有分析師目標價皆高於現價，目標價是否反映最新鋰價假設存疑。
- **治理風險分數**：yfinance 的 overallRisk 7、auditRisk 9、shareHolderRightsRisk 8（數值越高代表風險越高，量表未在工具說明中標示，僅供參考）。
- **資料疑點**：機構持股合計 102.2%、short interest 0.11% 異常偏低，未納入判讀。
- **資料缺口**：分部營收、管理層指引、新聞與 WebSearch 結果不可得（DATA_UNAVAILABLE）；sector median 為估計值，非工具輸出。

FUNDAMENTALS REPORT COMPLETE
