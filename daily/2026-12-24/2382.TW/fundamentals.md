# Fundamentals — 2382.TW (廣達 Quanta Computer) as of 2026-12-24

## Executive summary
廣達營收爆發式成長，FY2025 營收 21,236.9億TWD（YoY +50.5%），2026 年前三季季營收持續墊高，Q3'26 營收 11,155.4億TWD（YoY +125.2%）；但毛利率與淨利率同步被壓縮（Q3'26 毛利率 4.75%、淨利率 2.55%），且 TTM 自由現金流為負（-554.9億TWD），營運資金（存貨、應收、應付）大幅膨脹，帶動總負債與短期債務快速上升。估值面，以 Yahoo 口徑計算 trailing P/E 13.1x、forward P/E 9.0x、EV/EBITDA 9.9x，盈餘倍數偏低，但市場給出的低估值同時反映低毛利、負 FCF 與增資稀釋（股數 +6.4%）等風險，財務體質屬於「高成長、高營運資金佔用、現金流待驗證」。本報告為基本面量化整理，不構成交易建議。

資料來源注意：`info` 為 cache 來源（cached_at 2026-12-23T13:33:44Z）；即時 feed 因 proxy 限制未取得。`insider`、`inst_holders` 為空陣列，已標示 DATA_UNAVAILABLE。

## 資料與工具說明
- 本次實際呼叫的 `pipeline/tools/yf.py` 子命令：`info`、`financials`、`quarterly_fin`、`balance_sheet`、`quarterly_bs`、`cashflow`、`quarterly_cf`、`earnings_dates`、`rec_summary`、`insider`、`major_holders`、`inst_holders`。
- 任務指定的 `statements`、`ratings`、`holders` 不是此工具的合法子命令，以 `financials` / `balance_sheet` / `cashflow`（與季度版）取代 `statements`，`rec_summary` 取代 `ratings`，`major_holders` + `inst_holders` 取代 `holders`。
- 時間切點：最新季度為 2026-09-30（Q3'26），最新市價時間戳為 2026-12-23 13:30（台北時間，市場已收盤）。未使用 2026-12-24 之後的實際數據。2027-02-25 的 Q4'26 財報日為 Yahoo 估計值（`isEarningsDateEstimate = True`）。
- 單位：TWD 金額一律以 億TWD 表示（1億 = 100,000,000），全文不混用 B。股數以百萬股表示。

## Revenue & profitability

### 營收成長
| 年度 | 營收（億TWD） | YoY |
|---|---|---|
| FY2022 | 12,804.3 | — |
| FY2023 | 10,856.1 | -15.2% |
| FY2024 | 14,107.6 | +30.0% |
| FY2025 | 21,236.9 | +50.5% |

- 3 年 CAGR（FY2022→FY2025）：+18.4%。資料僅有 FY2022-FY2025 四個年度，無 5 年資料（FY2021 為 null）。
- 季度趨勢（億TWD）：Q4'25 6,386.4 → Q1'26 8,092.2 → Q2'26 10,365.9 → Q3'26 11,155.4，連續三季加速，Q3'26 QoQ +7.6%，Q3 YoY +125.2%（對比 Q3'25 4,952.6）。
- TTM 營收 36,000.0億TWD（Yahoo `totalRevenue` 3,599,995,764,736 TWD 校對一致）。
- 分部結構：`longBusinessSummary` 僅列產品線（筆電、伺服器/儲存/網路交換器、相機、智慧醫療、IoT、AR/VR 等），無分部營收占比。AI 伺服器占比 DATA_UNAVAILABLE。

### 獲利能力趨勢
| 年度 | 毛利率 | 營業利益率 | 淨利率 | 淨利（億TWD） |
|---|---|---|---|---|
| FY2022 | 5.54% | 2.44% | 2.26% | 289.6 |
| FY2023 | 7.82% | 4.01% | 3.65% | 396.8 |
| FY2024 | 7.85% | 4.37% | 4.23% | 597.0 |
| FY2025 | 6.98% | 4.12% | 3.53% | 749.9 |

- FY2025 淨利 YoY +25.6%，低於營收 +50.5%，顯示營收擴張的邊際獲利下降。
- 季度惡化更明顯：Q3'25 → Q3'26 毛利率由 6.85% 降至 4.75%（-210bps），營業利益率由 3.71% 降至 2.89%（-82bps），淨利率由 3.32% 降至 2.55%（-77bps）。
- TTM：毛利率 5.12%（Yahoo 5.12%，一致）、營業利益率 3.15%（Yahoo 3.15%，一致）、淨利率 2.79%（Yahoo 2.79%，一致）。
- 研發費用率：FY2025 1.75%（FY2024 2.05%），Q3'26 單季 R&D 127.8億TWD（較 Q2'26 97.0億 上升）。
- 有效稅率 TTM 約 18.1%（Q3'26 單季 17.9%）。

### ROE / ROIC
- ROE：Yahoo `returnOnEquity` 34.75%（TTM 口徑）；本報告以 TTM 淨利 1,004.6億 ÷ Q3'26 期末股東權益 3,441.6億 計算為 29.2%（期末口徑，估算）。
- ROIC（估算）：TTM 營業利益 1,134.9億 × (1 − 18.1%) ≈ NOPAT 929.5億；投入資本 ≈ 總債務 3,966.2億 + 總權益（含少數股權）3,565.7億 − 現金與短期投資 3,131.4億 = 4,400.5億；ROIC ≈ 21.1%。此為簡化計算，非 Yahoo 欄位。

## Cashflow & balance sheet

### 現金流品質
| 期間 | 營業現金流（億TWD） | 資本支出（億TWD） | 自由現金流（億TWD） | FCF/淨利 | FCF margin |
|---|---|---|---|---|---|
| FY2022 | 114.2 | 173.1 | -58.9 | -0.20 | -0.46% |
| FY2023 | 1,250.0 | 92.7 | 1,157.3 | 2.92 | 10.66% |
| FY2024 | -395.2 | 135.0 | -530.2 | -0.89 | -3.76% |
| FY2025 | -103.6 | 151.7 | -255.4 | -0.34 | -1.20% |
| TTM（Q4'25–Q3'26，季度加總） | -189.1 | 365.8 | -554.9 | -0.55 | -1.54% |

- FY2025 與 TTM 的 FCF/淨利比率皆為負，遠低於 0.9 健康門檻。FY2023 為正值的特例（營運資金釋放），不應視為常態。
- 營運資金是主因：FY2025 `Change In Working Capital` 為 -1,040.7億（Inventory -2,510.9億、Receivables -1,233.5億、Payables +2,591.1億）。
- 季度來看，Q2'26 單季 FCF 為 +1,225.0億（應收、應付波動造成），Q3'26 單季 FCF 為 +112.5億，Q4'25 與 Q1'26 各為 -909.0億 與 -983.5億。季度波動極大，不宜以單季外推。
- 利息 TTM 約 137.8億，EBIT / 利息 ≈ 8.2x，利息保障倍數尚可。

### 資產負債表
| 項目 | Q3'25 | Q3'26 | YoY |
|---|---|---|---|
| 總資產（億TWD） | 10,519.6 | 23,060.2 | +119.2% |
| 存貨（億TWD） | 3,346.2 | 8,560.6 | +155.8% |
| 應收帳款（億TWD） | 4,298.2 | 9,317.9 | +116.8% |
| 應付款項 Payables（億TWD） | 4,856.4 | 13,455.7 | +177.1% |
| 總債務（億TWD） | 2,040.3 | 3,966.2 | +94.4% |
| 其中：短期債務（億TWD） | 1,689.1 | 3,338.2 | +97.6% |
| 現金與短期投資（億TWD） | 1,740.5 | 3,131.4 | +79.9% |
| 淨負債，Yahoo 口徑（億TWD） | 458.4 | 1,006.7 | +119.6% |
| 股東權益（億TWD） | 2,135.3 | 3,441.6 | +61.2% |

- 淨負債兩種口徑：Yahoo `Net Debt` 1,006.7億；以總債務減現金與短期投資計算為 834.8億；Yahoo 口徑與自算口徑差異來源未說明，本報告兩者並列。淨負債 / TTM EBITDA（1,284.3億）：約 0.65x（自算）。
- 短期債務占總債務 84.2%，再融資與流動性風險顯著。
- 流動比率 Q3'26 1.15（Q3'25 1.21），速動比率 0.666（Yahoo）。流動負債主要為應付款項（Q3'26 13,455.7億，占流動負債約 72%）。
- 負債權益比（含少數股權）：Q3'26 111.2%（Q3'25 90.6%）。Yahoo `debtToEquity` 111.233 一致。
- 現金：Q3'26 現金與約當現金 2,808.5億、現金與短期投資 3,131.4億（Yahoo `totalCash` 313,105,973,248 TWD 一致）。

## Capital allocation & insider signal

### 資本支出與股利
- 資本支出：FY2025 151.7億，YoY +12.4%；FY2025 資本支出 / 折舊攤提 = 1.22x（D&A 124.4億），屬擴充型投資。Q3'26 單季資本支出 108.5億，較 Q3'25 的 36.3億 大幅增加（季度值 Q3'25 為 36.3億）。
- 股利：FY2025 現金股利支付 502.1億（YoY +44.4%，FY2024 為 347.6億）。
- 股利覆蓋：FY2025 淨利覆蓋 1.49x；FCF 為負，股利未由自由現金流覆蓋。
- Yahoo `dividendRate` 15.6 TWD，殖利率 5.45%（以前收盤價計）；EPS 口徑 payout ≈ 70.7%（15.6 ÷ 22.06）。Yahoo `payoutRatio` 回報 0.0，與計算值不一致，本報告以計算值為準並標示。
- 最近一次除息日 2026-07-16（已過）。

### 增資 / 股本變化
- 普通股股數：2026-06-30 為 3,854.5百萬股，2026-09-30 為 4,099.5百萬股，單季增加 245.0百萬股（+6.4%）。權益由 2,436.2億 增至 3,441.6億（Q3 單季）。
- 工具未提供增資明細；上述股數變化與權益增幅一致，推估為一次股本增加，性質與定價 DATA_UNAVAILABLE。
- 庫藏股 0.0081 億股（8.1 百萬股），影響極小。無買回（`Repurchase Of Capital Stock` 為 null）。

### 內部人與機構持股
- `insider`（近 6 個月內部人交易）：回傳空陣列，**DATA_UNAVAILABLE**。內部人淨買賣金額與市值比例無法計算。
- `major_holders`：內部人持股 29.7%；機構持股 34.4%（占已發行股數），占流通股 49.0%；機構數量 307 家。
- `inst_holders`（前十大機構明細）：回傳空陣列，**DATA_UNAVAILABLE**。
- 流通股數 2,881.3百萬股（占已發行 70.3%）。
- 公司 officer 清單中，各人 exercisedValue / unexercisedValue 皆為 0，無法判讀個人股權變動。

## Valuation

以 Yahoo 欄位與 TTM / Q3'26 數字交叉計算。市值與企業價值以億TWD 表示。

| 項目 | 數值 | 說明 |
|---|---|---|
| 現價（TWD） | 289.5 | 2026-12-23 收盤，市場已收盤 |
| 市值（億TWD） | 11,868.1 | 289.5 × 4,099.5百萬股，校對一致 |
| 企業價值 EV（億TWD） | 12,704.3 | Yahoo `enterpriseValue` |
| Trailing P/E | 13.1x | Yahoo `trailingPE`（EPS 22.06） |
| Trailing P/E（季報 EPS 加總） | 11.6x | 季報 EPS 加總 24.96，與 Yahoo 22.06 不一致，見紅旗 |
| Forward P/E | 9.0x | Yahoo `forwardPE`（forwardEps 32.31） |
| 當年度 P/E | 10.8x | `priceEpsCurrentYear`（epsCurrentYear 26.73） |
| EV/EBITDA（TTM） | 9.9x | EBITDA 1,284.3億 |
| P/S（TTM） | 0.33x | 市值 / TTM 營收 |
| P/B | 3.45x | 現價 / 每股淨值 83.95 |
| P/FCF | n/a | TTM FCF 為負 |
| PEG | 0.59 | Yahoo `pegRatio` |
| Beta | 0.755 | Yahoo `beta` |

- 同業中位數：工具未提供同業資料，**DATA_UNAVAILABLE**。本報告不以主觀估計替代。
- 價格位置：52 週區間 247.5–438.0 TWD，現價高於低點 17.0%、低於高點 33.9%；相對 50 日均線 +0.3%、相對 200 日均線 -9.8%。
- 分析師（20 位）：`recommendationMean` 1.65（偏 Buy）。近期分布：Strong Buy 6、Buy 11、Hold 2、Sell 0、Strong Sell 1。
- 目標價：平均 390.25 TWD（較現價 +34.8%）、中位數 382.5（+32.1%）、最高 626.0（+116.2%）、最低 270.0（-6.7%）。

## Key catalysts
- 下一次財報：Yahoo 估計 2027-02-25（Q4'26 / FY2026 年報），`isEarningsDateEstimate = True`，Q4'26 EPS 一致預估 6.54（`earnings_dates`）。
- 最近一次財報：2026-11-11（Q3'26），EPS 實際 6.82 vs 預估 7.15，**低於預期 4.56%**。
- 前幾季 EPS 超預期紀錄：Q2'26 +15.95%、Q1'26 +8.68%、Q4'25 +24.05%（2026-03-03 公告），Q3'26 為近 9 季（2024 年起）唯一一次不及預期。
- 季度營收動能：Q3'26 營收 11,155.4億，持續加速；毛利率壓縮是否延續為主要觀察點。
- 營運資金與再融資：短期債務 3,338.2億（占總債務 84.2%），Q4'26 至 2027 年初的現金流與債務到期結構為關鍵變數。
- 增資後股本 4,099.5百萬股：後續 EPS 比較基準改變，每股指標需以新股數重估。
- 股利：下一次配息 DATA_UNAVAILABLE（僅有最近一次 15.6 TWD 與除息日 2026-07-16）。

## Metrics table

金額單位：億TWD（除非另標示）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 FY2025（億TWD） | 21,236.9 | +50.5% | DATA_UNAVAILABLE | 高速成長 |
| 營收 Q3'26 單季（億TWD） | 11,155.4 | +125.2% | DATA_UNAVAILABLE | 高速成長 |
| 營收 3 年 CAGR（FY22–FY25） | +18.4% | — | DATA_UNAVAILABLE | 成長穩健，波動大 |
| 毛利率 TTM | 5.12% | Q3 -210bps | DATA_UNAVAILABLE | 偏低，壓縮中 |
| 營業利益率 TTM | 3.15% | Q3 -82bps | DATA_UNAVAILABLE | 偏低 |
| 淨利率 TTM | 2.79% | Q3 -77bps | DATA_UNAVAILABLE | 偏低 |
| 淨利 FY2025（億TWD） | 749.9 | +25.6% | DATA_UNAVAILABLE | 成長但落後營收 |
| ROE（Yahoo TTM） | 34.75% | — | DATA_UNAVAILABLE | 高（槓桿與獲利共同貢獻） |
| ROIC（估算） | ~21.1% | — | DATA_UNAVAILABLE | 尚可，為估算值 |
| FCF FY2025（億TWD） | -255.4 | 較 FY24 -530.2 改善 | DATA_UNAVAILABLE | 負值，警示 |
| FCF TTM（億TWD） | -554.9 | — | DATA_UNAVAILABLE | 負值，警示 |
| FCF / 淨利 FY2025 | -0.34 | — | 健康門檻 > 0.9 | 不健康 |
| 資本支出 FY2025（億TWD） | 151.7 | +12.4% | DATA_UNAVAILABLE | 擴充中 |
| 總債務 Q3'26（億TWD） | 3,966.2 | +94.4% | DATA_UNAVAILABLE | 快速上升 |
| 淨負債 Yahoo 口徑 Q3'26（億TWD） | 1,006.7 | +119.6% | DATA_UNAVAILABLE | 上升中 |
| 流動比率 Q3'26 | 1.15 | -0.06 | DATA_UNAVAILABLE | 偏低，可接受 |
| 負債權益比（含少數股權）Q3'26 | 111.2% | +20.6pts | DATA_UNAVAILABLE | 偏高 |
| 利息保障倍數 TTM（EBIT / 利息） | ~8.2x | — | DATA_UNAVAILABLE | 尚可 |
| 現金與短期投資 Q3'26（億TWD） | 3,131.4 | +79.9% | DATA_UNAVAILABLE | 改善 |
| 股利 FY2025 現金支付（億TWD） | 502.1 | +44.4% | DATA_UNAVAILABLE | 未由 FCF 覆蓋 |
| 股利殖利率 | 5.45% | — | DATA_UNAVAILABLE | 高 |
| 普通股股數 Q3'26（百萬股） | 4,099.5 | +6.4%（單季） | DATA_UNAVAILABLE | 增資稀釋 |
| 內部人持股 | 29.7% | — | DATA_UNAVAILABLE | 內部人交易 DATA_UNAVAILABLE |
| 機構持股（占已發行） | 34.4% | — | DATA_UNAVAILABLE | 機構 307 家，明細 DATA_UNAVAILABLE |
| Trailing P/E（Yahoo） | 13.1x | — | DATA_UNAVAILABLE | 低 |
| Forward P/E | 9.0x | — | DATA_UNAVAILABLE | 低 |
| EV/EBITDA（TTM） | 9.9x | — | DATA_UNAVAILABLE | 中性偏低 |
| P/S（TTM） | 0.33x | — | DATA_UNAVAILABLE | 低（薄利結構） |
| P/B | 3.45x | — | DATA_UNAVAILABLE | 偏高 |
| P/FCF | n/a | — | DATA_UNAVAILABLE | FCF 為負 |
| 分析師平均評等（1 = 最佳） | 1.65 | — | DATA_UNAVAILABLE | Buy |
| 目標價平均 vs 現價 | +34.8% | — | DATA_UNAVAILABLE | 上行空間 |

## Red flags
- 自由現金流為負：FY2025 FCF -255.4億，TTM FCF -554.9億，FCF / 淨利 -0.34 至 -0.55，遠低於 0.9 健康門檻。營運資金（存貨、應收）吸收大量現金。
- 毛利率與淨利率持續壓縮：Q3'26 毛利率 4.75%（Q3'25 6.85%），營收雖大幅成長，獲利率下降。
- 債務快速擴張：總債務 YoY +94.4%，短期債務占 84.2%，淨負債 YoY +119.6%，再融資風險上升。
- 營運資金膨脹：存貨 YoY +155.8%、應收 YoY +116.8%、應付 YoY +177.1%，應付款項支撐了流動比率，依賴供應商信用。
- 股利未被自由現金流覆蓋：FY2025 股利支付 502.1億，FCF 為負；EPS 口徑 payout 約 70.7%。
- 增資稀釋：Q3'26 單季股數 +245.0百萬股（+6.4%），每股指標需以新股數重估。增資性質與定價 DATA_UNAVAILABLE。
- 最近一季 EPS 不及預期：Q3'26 實際 6.82 vs 預估 7.15（-4.56%）。
- 資料一致性問題（見下）。

## 資料一致性與缺漏
- TTM 自由現金流：Yahoo `freeCashflow` 為 -95.05B TWD（即 -950.5億）；季度加總（OCF 減 Capex）為 -554.9億。本報告採季度加總，並標示差異。
- Trailing EPS：Yahoo `trailingEps` 22.06，季報 EPS 加總（Q4'25 5.56、Q1'26 5.50、Q2'26 7.08、Q3'26 6.82）為 24.96；TTM 淨利 / 4,099.5百萬股 ≈ 24.5。三者不一致，本報告 P/E 兩者並列。
- 淨負債：Yahoo `Net Debt` 1,006.7億 vs 自算（總債務 − 現金與短期投資）834.8億，口徑未說明。
- 股利 payout：Yahoo `payoutRatio` 0.0，與 EPS 口徑 70.7% 不一致。
- Q3'26 EPS：實際 6.82 與 Q3 淨利 284.2億 ÷ 期末股數 4,099.5百萬股 ≈ 6.93 有差異，股數加權口徑未說明。
- 分部營收、AI 伺服器占比、同業中位數、內部人交易、機構持股明細、增資明細：DATA_UNAVAILABLE。
- 資料來源為 cache：`info` 等欄位 cached_at 2026-12-23T13:33:44Z，即時 feed 未取得。未進行重試或診斷，依任務規範使用 cache。
- 本報告未使用 2026-12-24 之後的數據。

FUNDAMENTALS REPORT COMPLETE
