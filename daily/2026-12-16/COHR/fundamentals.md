# Fundamentals — COHR as of 2026-12-16

## Executive summary
COHR（Coherent Corp.，FY 6 月結）獲利能力明顯改善：最新季 (2026-09-30) 營收 2.37 B USD、YoY +49.9%，營業利益率 16.3%，TTM 淨利 0.96 B USD；但自由現金流持續深度為負（TTM 約 -1.84 B USD），主因 AI 資料中心相關資本支出快速擴張（TTM capex 1.78 B USD，佔營收 22.5%），資金來源依賴舉債與股權增發（FY26 普通股發行約 2.00 B USD，流通股 Sep-25 至 Sep-26 增加約 25%）。估值面：trailing P/E 51.9x、EV/EBITDA 31.6x、P/S 6.2x 明顯偏高；yfinance 的 forward P/E 15.9x 與季度 EPS 共識推算值（約 26x）不一致，屬資料疑點。分析師平均目標價 368.96 USD 較現價 251.85 高 46.5%。近六個月內部人淨買入約 44 M USD（買進 53.3 M / 賣出 9.1 M），以董事 Pagliuca 的公開市場買進為主，占市值約 0.1%。

資料基準日：2026-12-16。Yahoo 即時價量在本次執行中部分連線失敗（fast_info 回報 403 錯誤），價格欄位取自 pipeline 回傳值，未能確認為 12-16 收盤價。財報與內部人交易資料均在 12-16 之前，未發現需排除的 post-date 財報資料。`compensationAsOfEpochDate` 指向 2026-12-31，為 post-date 欄位，本報告不採用。

## Revenue & profitability

**營收與獲利（單位：USD B，比率為 %）**

| 年度 (FY, 6/30) | 營收 | YoY | 毛利率 | 營業利益率 | 淨利 | 淨利率 |
|---|---|---|---|---|---|---|
| FY23 | 5.16 | — | 31.4% | 1.6% | -0.26 | -5.0% |
| FY24 | 4.71 | -8.8% | 30.9% | 2.6% | -0.16 | -3.3% |
| FY25 | 5.81 | +23.4% | 35.2% | 9.2% | 0.05 | 0.8% |
| FY26 | 7.12 | +22.5% | 37.5% | 12.7% | 0.81 | 11.3% |

- 3 年營收 CAGR（FY23→FY26）約 11.3%。FY23–FY24 受景氣下滑影響，FY25 起加速成長。工具僅提供 4 年年度資料，無法計算 5 年 CAGR，屬工具限制。
- TTM（2025-12 至 2026-09 四季合計）營收 7.91 B USD，與 yfinance info `totalRevenue` 7.907 B 一致；TTM 營收成長採 info `revenueGrowth` 為 +49.9%。
- 季度趨勢：毛利率由 2025-09 的 36.6% 逐季升至 2026-09 的 39.1%；營業利益率由 10.9% 升至 16.3%，改善趨勢明確。

**業務結構**：yfinance `longBusinessSummary` 將業務分為 Datacenter & Communications（收發模組 transceivers、co-packaged optics、optical circuit switches、VCSEL/EEL 雷射等）與 Industrial（excimer / solid-state / CO2 雷射、半導體設備、材料）兩大部門。工具未提供分部營收數字，**分部占比 n/a**。從業務描述推論成長主要來自資料中心光通訊，屬推論而非工具數據。

**獲利能力**
- 毛利率 TTM 38.2%（info `grossMargins`），營業利益率 TTM 14.1%，淨利率 TTM 12.2%（info `profitMargins`）。
- FY26 淨利 0.81 B USD 含一次性項目：`Gain On Sale Of Business` 0.12 B USD。扣除後獲利基礎較低，應以 TTM 或季度數字判讀。
- ROE 9.3%（info `returnOnEquity`）。ROIC 為本報告估算：TTM 營業利益 1.12 B USD，以 21% 稅率估 NOPAT 約 0.88 B USD，除以 2026-09 Invested Capital 15.33 B USD，約 5.7%（估算值，非工具直接提供）。
- 利息保障倍數：2026-09 季 EBIT 0.41 B / 利息費用 0.046 B ≈ 8.7x；FY26 EBIT 1.04 B / 利息 0.19 B ≈ 5.5x。

**EPS**：info `trailingEps` 4.83（GAAP 口徑）；季度報告 EPS 合計（2025-12 至 2026-09 四季）為 1.29 + 1.41 + 1.74 + 2.09 = 6.53，屬調整口徑。兩者口徑不同，本報告兩者並列標示。

## Cashflow & balance sheet

**現金流（單位：USD B）**

| 期間 | 營運現金流 (OCF) | Capex | FCF | FCF / 淨利 |
|---|---|---|---|---|
| FY23 | 0.63 | -0.44 | 0.20 | n/m（淨利為負） |
| FY24 | 0.55 | -0.35 | 0.20 | n/m（淨利為負） |
| FY25 | 0.63 | -0.44 | 0.19 | 3.9x（淨利基數低） |
| FY26 | 0.08 | -1.11 | -1.03 | 負值（不健康） |
| TTM（至 2026-09） | -0.06 | -1.78 | -1.84 | 負值 |

- TTM FCF margin 約 -23.3%（-1.84 / 7.91）；FY26 FCF margin -14.5%。
- TTM OCF（-0.06 B）由季度相加推算（2025-12 / 2026-03 / 2026-06 / 2026-09 分別約 +0.06、-0.09、+0.07、-0.09 B），與 info `operatingCashflow` -0.059 B 一致。info `freeCashflow` 為 -1.68 B，與季度相加 -1.84 B 差約 0.16 B，定義不同，本報告採季度相加值。
- 結論：FCF / NI 遠低於 0.9 的健康門檻，現金流品質目前為弱項。主因是資本支出擴張；TTM OCF 已由 FY25 的 0.63 B 明顯轉弱，需留意營運資金變化。

**資產負債（單位：USD B，時點 2026-09-30）**
- 總債務 (Total Debt) 4.35 B，較 2026-06 的 3.54 B 增加 0.81 B，較 2025-09 的 3.51 B 增加約 24%。
- 淨負債 (Net Debt，Yahoo 定義) 2.45 B，較 2026-06 的 2.06 B 增加約 0.39 B；與 2025-09 的 2.46 B 相近。
- 現金：Cash Flow 表期末現金 2.14 B；info `totalCash` 1.75 B（口徑不同，本報告以 2.14 B 為 2026-09 期末現金）。
- 淨負債 / TTM 正常化 EBITDA：約 1.4x（以季度 Normalized EBITDA 合計 1.81 B 計）；以 info `ebitda` 1.66 B 計約 1.5x。
- 流動比率 2.29、速動比率 0.97；營運資金 4.47 B USD（2026-09）。
- 負債權益比 (D/E) 37.3%（info `debtToEquity` 37.276，分母含少數股權權益）；普通股股東權益 11.33 B USD（2026-09）。
- 有形淨值 (Tangible Book Value) 由 2025-09 的 -1.78 B USD 轉正至 2026-09 的 4.07 B USD，主因 2025-12 特別股轉為普通股（特別股權益由 2.51 B USD 歸零）。

## Capital allocation & insider signal

**資本配置**
- 資本支出：FY26 1.11 B USD（佔營收 15.6%），高於 FY25 的 0.44 B（7.6%）。TTM capex 1.78 B，為 TTM 折舊攤提 (Reconciled Depreciation 0.55 B) 的約 3.3 倍，屬大規模擴產期。
- 股息：FY25 與 FY26 現金股利皆為 11.4 M USD（性質未在工具中說明）；2025-12 之後季度現金股利為 0；info `dividendYield` 0.0、`dividendRate` n/a。目前無普通股股息，股息覆蓋率 n/a。
- 買回：無（`Repurchase Of Capital Stock` 為 n/a）。
- 增發：FY26 普通股發行現金流入 2.00 B USD；普通股數由 2025-09 的 156.95 M 股增至 2026-09 的 196.93 M 股，增幅約 25%（含特別股轉換）。另有 2025-11 Bain Capital 以 143.37 USD 出售 7.5 M 股的二級市場交易（非公司發行）。
- 債務：FY26 償還 2.40 B USD、新增 1.92 B USD；2026-09 季單季新增 0.79 B USD，仍在融資擴張。

**內部人交易（近六個月：2026-06-16 至 2026-12-15）**

| 類別 | 金額 (USD M) | 占市值 (49.36 B USD) |
|---|---|---|
| 公開市場買進 | 53.3 | 約 0.11% |
| 公開市場賣出 | 9.1 | 約 0.02% |
| 淨買進 | +44.2 | 約 +0.09% |

- 主要買方：董事 Stephen G. Pagliuca（2026-11-20 至 11-25 共約 52.1 M USD，價格區間 183.70 – 221.52）；董事 Enrico DiGirolamo 2026-11-10 買 0.22 M USD；CEO James Robert Anderson 2026-11-09 買 5,000 股（約 1.00 M USD，@199.48）。
- 主要賣方：CTO Julie Sheridan Eng（2026-09-01 約 3.58 M USD；2026-12-01 約 0.15 M USD）；董事 DiGirolamo（2026-09-11 約 1.63 M USD；08-31 約 0.63 M USD）；董事 Skaggs（08-31 約 0.63 M USD）；CFO Sherri Luther（07-22 約 0.31 M USD；08-18 約 0.97 M USD）；Officer Robert Beard（09-09 約 0.15 M USD；11-30 約 0.49 M USD）；董事 Lisa Neal-Graves（09-02 約 0.59 M USD）。
- 解讀：2026-11 股價回落至 183–222 區間時，董事與 CEO 集中公開買進，為近期最明確的內部人正向訊號。但 Pagliuca 與 Bain Capital 關係密切（Bain 為 10% 以上股東），買進者的獨立性需納入考量。前六個月的賣出多集中在 2026-08/09 股價 270–310 區間，偏向獲利了結或既定計畫性出售，非強烈負面警訊。
- 機構持股 88.5%、內部人持股 4.4%；short % of float 5.97%。

## Valuation

**估值倍數（價格 251.85 USD，市值 49.36 B USD，EV 52.58 B USD）**

| 指標 | 數值 | 備註 |
|---|---|---|
| Trailing P/E (GAAP EPS 4.83) | 51.9x | info `trailingPE` |
| Trailing P/E (季度調整 EPS 合計 6.53) | 約 38.6x | 本報告計算 |
| Forward P/E (info) | 15.9x | 基於 forwardEps 15.79，**與季度共識不符，見紅旗** |
| Forward P/E（季度共識推算） | 約 26x | FQ2 FY27 EPS 共識 2.40 × 4 ≈ 9.6 |
| EV/EBITDA (TTM, info) | 31.6x | info `enterpriseToEbitda` |
| P/S (TTM) | 6.2x | 市值 / TTM 營收 7.91 B |
| P/FCF | n/m | TTM FCF 為負 |
| P/B | 4.4x | info `priceToBook` 4.36 |

- 價格位置：現價 251.85 USD；50 日均 238.02（現價高於 +5.8%）；200 日均 296.60（現價低於 -15.1%）；52 週區間 160.23 – 440.00（現價距高點 -42.8%，距低點 +57.2%）；beta 2.16。
- 分析師：26 位，`recommendationKey` strong_buy；目標價平均 368.96、最高 524.96、最低 228.00（最低目標價低於現價）。
- 同業中位數：工具未提供產業中位數，以下為本報告估計值，僅供參考。

## Key catalysts
- 下次財報：2027-02-03（yfinance 日期，約為 FQ2 FY27），EPS 共識 2.40 USD。前次 2026-11-04 公布 EPS 2.09，優於共識 1.97（+6.0%）。
- 近八季 EPS 皆優於共識（最近一季 +6.0%、前一季 +7.6%、2025-11 季 +11.3%），盈餘品質趨於穩定。
- 資本支出與資料中心業務擴張為主要成長驅動。若 capex 持續高於營運現金流，融資需求（債務與股權）可能持續。
- 分部營收與管理層指引：工具未提供，**n/a**。需以官方財報稿或電話會議逐字稿補充。
- 治理評分：info `overallRisk` 8（滿分 10）、`shareHolderRightsRisk` 9、`compensationRisk` 7，治理評分偏高。

## Metrics table

單位標示：營收、淨利、現金流、債務、市值為 USD B；內部人交易為 USD M；股數為百萬股 (M)。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 7.91 | 季度 +49.9%（2026-09 vs 2025-09） | 估計 CAGR 8–10% | 優 |
| 營收 FY26 (USD B) | 7.12 | +22.5% | — | 優 |
| 毛利率 (2026-09 季) | 39.1% | +2.5pp（vs 36.6%） | 約 40% | 持平 |
| 營業利益率 (2026-09 季) | 16.3% | +5.4pp（vs 10.9%） | 約 12–15% | 優 |
| 淨利率 TTM | 12.2% | FY25 0.8% → FY26 11.3% | 約 10% | 優（含一次性收益） |
| ROE | 9.3% | n/a | 約 12–15% | 偏弱 |
| ROIC（估算） | 約 5.7% | n/a | 約 8–10% | 偏弱 |
| FCF margin TTM | -23.3% | FY25 +3.3% → FY26 -14.5% | 約 +5% | 紅 |
| FCF / NI (FY26) | 負值 | n/a | >0.9 健康 | 紅 |
| 營運現金流 TTM (USD B) | -0.06 | 2025-09 季 -0.02 → 2026-09 季 -0.09 | — | 紅 |
| Capex / 營收 TTM | 22.5% | FY25 7.6% → FY26 15.6% | 約 6–8% | 紅（擴產期） |
| 淨負債 (USD B) | 2.45 | 2025-09：2.46（持平） | — | 中性 |
| 淨負債 / EBITDA | 約 1.4–1.5x | n/a | 約 2.0x | 良 |
| 總債務 (USD B) | 4.35 | +24%（vs 3.51） | — | 中性偏警 |
| 流動比率 | 2.29 | n/a | 約 2.0 | 良 |
| D/E | 37.3% | n/a | 約 50% | 良 |
| 流通股數 (M) | 196.9 | +25.5%（vs 157.0） | 約 +1–3% | 紅（稀釋） |
| 利息保障倍數 (2026-09 季) | 約 8.7x | n/a | 約 8x | 良 |
| 股息殖利率 | 0% | 無 | 約 0.5–1% | 中性 |
| Trailing P/E (GAAP) | 51.9x | n/a | 約 35x | 偏貴 |
| Forward P/E (info) | 15.9x | n/a | 約 25x | 需複核（與共識不符） |
| EV/EBITDA TTM | 31.6x | n/a | 約 20x | 偏貴 |
| P/S TTM | 6.2x | n/a | 約 4x | 偏貴 |
| P/FCF | n/m（負值） | n/a | 約 25x | n/a |
| P/B | 4.4x | n/a | 約 3x | 偏貴 |
| 內部人淨買進 6 個月 (USD M) | +44.2（買 53.3 / 賣 9.1） | n/a | — | 正向 |
| 分析師目標價均值 (USD) | 368.96（+46.5%） | n/a | — | 正向 |

註：「Sector median (estimate)」為本報告依產業常識之估計，未由 pipeline 工具取得，僅作粗略參考。

## Red flags
- **自由現金流深度為負**：TTM FCF 約 -1.84 B USD（FY26 -1.03 B），資本支出 1.78 B USD 遠超 TTM 營運現金流 -0.06 B USD，對外融資依賴度高。
- **債務與股權同時擴張**：2026-09 總債務 4.35 B USD（較 2026-06 增加約 0.81 B），FY26 股權增發約 2.00 B USD；流通股 Sep-25 至 Sep-26 增加約 25%，每股稀釋明顯。
- **估值偏高且 forward 數據不一致**：trailing P/E 51.9x、EV/EBITDA 31.6x。info `forwardEps` 15.79 與季度 EPS 共識（下一季 2.40）推算的全年約 9.6 有明顯落差。若 forward 15.8x 為正確，後續三季合計需約 11.3 USD，與季度共識不符，視為資料疑點，不應直接採信低 forward P/E。
- **盈餘含一次性收益**：FY26 淨利含 0.12 B USD 出售事業收益（Gain On Sale of Business），非經常性。
- **FCF 與現金定義不一致**：info `freeCashflow` -1.68 B vs 季度相加 -1.84 B；info `totalCash` 1.75 B vs Cash Flow 期末現金 2.14 B。本報告分別標示，需以官方財報核對。
- **股價技術面弱勢**：現價低於 200 日均 15.1%、距 52 週高點 -42.8%，beta 2.16，波動大。但 50 日均線已回升至 238，短期有止跌跡象。
- **治理評分偏高**：info `overallRisk` 8、`shareHolderRightsRisk` 9。大股東 Bain Capital 於 2025-11 大量二級市場出售，股權結構變化需留意。
- **資料缺口**：分部營收、管理層指引、產業中位數均由工具無法取得（n/a），本報告之分部與同業比較僅為估計。

FUNDAMENTALS REPORT COMPLETE
