# Fundamentals — AMD as of 2026-12-21

資料說明：分析基準日 2026-12-21。價格與 info 欄位來自 repo 快取（cache，cached_at 2026-12-20 11:57 UTC），屬基準日前資料。財報最新已揭露至 2026-09-30 (Q3 FY26)，於 2026-11-03 公布。基準日後的資料未使用。金額以 USD 計，單位為 B（十億美元）或 M（百萬美元）。

## Executive summary

AMD 財務體質明顯改善：FY2025 營收 34.64B USD 年增 34.3%，Q3 FY26 營收 13.38B USD 年增 44.7%，營業利益率由 FY2023 的 1.8% 升至 FY2025 的 10.7%，TTM 營業利益率約 17.7%；FY2025 自由現金流 6.74B USD 為淨利 4.34B 的 1.55 倍，淨現金約 6.6B USD。估值端則極度昂貴：以 TTM 計 P/E 約 109.6x（非 GAAP 約 77x）、EV/EBITDA 約 74.9x、P/FCF 約 115x，市場定價已包含預估 EPS 大幅攀升（forward EPS 17.64 對比 TTM 非 GAAP EPS 約 6.65）；forward P/E 29.1x 高度依賴預估兌現。分析師共識強烈買進（recommendationMean 1.33），平均目標價 643.13 USD，較現價 512.84 USD 高約 25%；近 6 個月內部人以賣出為主，無公開市場買入。

## Revenue & profitability

**營收成長（單位：B USD）**

| 年度 | 營收 | 年增 | 毛利 | 毛利率 | 營業利益 | 營業利益率 | 淨利 | 淨利率 |
|---|---|---|---|---|---|---|---|---|
| FY2022 | 23.60 | n/a | 10.60 | 44.9% | 1.26 | 5.4% | 1.32 | 5.6% |
| FY2023 | 22.68 | -3.9% | 10.46 | 46.1% | 0.40 | 1.8% | 0.85 | 3.8% |
| FY2024 | 25.79 | +13.7% | 12.73 | 49.3% | 2.09 | 8.1% | 1.64 | 6.4% |
| FY2025 | 34.64 | +34.3% | 17.15 | 49.5% | 3.69 | 10.7% | 4.34 | 12.5% |

- 3 年 CAGR（FY2022 至 FY2025）約 +13.7%；2 年 CAGR（FY2023 至 FY2025）約 +23.6%。FY2021 資料為空，未計入。
- 季度趨勢（B USD）：Q4 FY25 營收 10.27（年增 n/a，缺 Q4 FY24 資料）；Q1 FY26 10.25；Q2 FY26 11.54；Q3 FY26 13.38（較 Q3 FY25 的 9.25 年增 +44.7%）。
- TTM 營收由四季加總得 45.44B，與 info 的 totalRevenue 45.44B 一致。
- Q3 FY26 毛利率 53.9%（Q3 FY25 為 51.7%）、營業利益率 21.2%（Q3 FY25 為 13.7%）、淨利率 18.1%（Q3 FY25 為 13.4%）；Q3 單季獲利率明顯跳升。
- 研發費用 FY2025 為 8.09B（占營收 23.4%），FY2024 為 6.46B（占 25.0%），研發強度下降但絕對金額持續增加。
- 段落資料：info 的業務描述列出 Data Center、Client and Gaming、Embedded 三大部門，但工具未提供各部門營收占比，段落營收結構 **DATA_UNAVAILABLE**。

**ROE / ROIC**

- info 的 returnOnEquity（TTM）為 11.96%，returnOnAssets 為 5.90%。
- 以 FY2025 年底股東權益 63.00B 反算 ROE 約 6.9%（淨利 4.34B / 年底權益）。兩者差異來自 TTM 與年底權益口徑不同。
- ROIC 自算（非工具直接提供）：FY2025 EBIT 4.27B × (1 − 有效稅率 25.6%) ≈ NOPAT 3.18B，除以 FY2025 invested capital 66.22B，約 4.8%。
- FY2025 淨利含稅務利益（tax provision 為 -0.10B，稅前利潤 4.14B）與 unusual items 0.37B；正規化淨利（Normalized Income）為 4.00B，較報告淨利低約 8%。

## Cashflow & balance sheet

**現金流（B USD）**

| 年度 | 營業現金流 | 資本支出 | 自由現金流 | FCF / 淨利 | FCF 利潤率 |
|---|---|---|---|---|---|
| FY2022 | 3.57 | 0.45 | 3.12 | 2.36x | 13.2% |
| FY2023 | 1.67 | 0.55 | 1.12 | 1.31x | 4.9% |
| FY2024 | 3.04 | 0.64 | 2.41 | 1.47x | 9.3% |
| FY2025 | 7.71 | 0.97 | 6.74 | 1.55x | 19.4% |

- FCF / 淨利 連續 4 年 ≥ 1.3x，FY2025 為 1.55x，高於 0.9 的健康門檻。FY2025 FCF 增長主要來自營運現金流 (+153% YoY)，且資本支出僅占營收 2.8%。
- TTM FCF（info.freeCashflow）為 7.36B，TTM 營業現金流為 9.12B。

**資產負債表**

| 項目 | FY2025 (YE) | FY2024 (YE) | 備註 |
|---|---|---|---|
| 現金及約當現金 | 5.54B | 3.79B | 含短期投資之 cash+STI 為 10.55B（FY2024 為 5.13B） |
| 總負債 (Total Debt) | 3.85B | 2.21B | YE 增 74%；info 最新季度 totalDebt 為 9.21B |
| 淨現金 (cash+STI − debt) | +6.71B | +2.92B | info TTM 淨現金約 +6.57B（totalCash 15.78B − totalDebt 9.21B） |
| 流動比率 | 2.85x | 2.62x | info currentRatio（最新）為 2.73x |
| 負債權益比 (Debt/Equity) | 6.1% | 3.8% | info debtToEquity 為 13.5%（Yahoo 以百分比呈現，最新季度口徑） |
| 總資產 | 76.93B | 69.23B | |
| 股東權益 | 63.00B | 57.57B | 每股帳面價值 41.70 USD |
| 存貨 | 7.92B | 5.73B | 年增 +38%，略高於營收年增 34% |

- 利息保障倍數（FY2025 EBIT 4.27B / 利息費用 0.13B）約 32.6x，償債壓力低。
- 最新季度 info totalDebt 為 9.21B，高於 FY2025 年底之 3.85B，屬需留意的槓桿變化；需向後續 10-Q 核對。

## Capital allocation & insider signal

**資本配置**

- 資本支出：FY2022 0.45B → FY2023 0.55B → FY2024 0.64B → FY2025 0.97B，FY2025 年增 +53%，為連續擴張。
- 買回股票（Repurchase）：FY2022 4.11B、FY2023 1.41B、FY2024 1.59B、FY2025 1.92B。FY2025 買回占 FCF 約 28.5%。
- 股利：dividendRate 為 None，payoutRatio 為 0，**無配息**。
- 債務：FY2025 發行債務 2.44B、償還 0.95B，淨增債約 1.49B。
- 股本：年底普通股 1,630M 股（FY2024 為 1,622M）；info sharesOutstanding 為 1,655M，股數仍呈小幅增加，買回金額未能完全抵銷股權激勵稀釋。

**內部人交易（近 6 個月：2026-06-21 至 2026-12-21）**

- 公開市場賣出 18 筆，合計 374,634 股，依 Value 欄位加總約 182.7M USD。
- 買入：0 筆（近一年無公開市場買入；最後一筆為 2025-05-20，Guido Philip 買入 8,800 股，約 1.0M USD）。
- 依賣出金額排序：Lisa Su（CEO）107.3M USD；Forrest Norrod 35.2M USD；Mark Papermaster 20.7M USD；Paul Grasby 10.9M USD；Jean Hu（CFO）7.1M USD；Ava Hahn 1.5M USD。
- 賣出金額占市值（848.78B USD）比例約 0.02%，規模相對市值很小。
- 另有多筆贈與（Stock Gift）與期權行權轉換（Conversion of derivative security），未計入賣出金額。
- 結論：內部人以選擇權行權後分批出售為主，無公開市場買入，屬偏中性至略偏空的內部人訊號，但金額相對市值不大。

## Valuation

**價格基準**：現價 512.84 USD（cache，2026-12-20）；前收 507.18；50 日均線 494.03；200 日均線 452.35；52 週區間 188.22 至 658.52；beta 2.573。

| 指標 | 數值 | 計算口徑 |
|---|---|---|
| 市值 | 848.78B USD | info.marketCap |
| 企業價值 EV | 834.54B USD | info.enterpriseValue |
| Trailing P/E（GAAP，TTM EPS 4.68） | 109.6x | info.trailingPE |
| Trailing P/E（非 GAAP，季度 Reported EPS 加總約 6.65） | 約 77x | 自算，Q4 FY25 至 Q3 FY26 之 Reported EPS 2.09+1.66+1.37+1.53 |
| Forward P/E（forward EPS 17.64） | 29.1x | info.forwardPE |
| EV / EBITDA（TTM EBITDA 11.14B） | 74.9x | info.enterpriseToEbitda |
| P / FCF（TTM FCF 7.36B） | 約 115x | 市值 / TTM FCF，自算 |
| P / S（TTM 營收 45.44B） | 約 18.7x | 市值 / TTM 營收，自算 |
| P / B | 12.3x | info.priceToBook |
| PEG | 14.3x | info.pegRatio |

- 一致性檢核：TTM GAAP 淨利由四季加總為 7.62B；以 info 之 trailing EPS 4.68 × 流通股 1.655B 約 7.75B，兩者差距約 2%，屬合理範圍。
- 同業中位數：工具未提供 sector median，**DATA_UNAVAILABLE**。不以估計值代替。
- 估值判讀：以歷史獲利與現金流計算，估值屬極高水準；forward P/E 29x 之所以看似合理，是因為 forward EPS 17.64 較 TTM 非 GAAP EPS 約 6.65 高出約 2.65 倍，市場定價的是未來獲利大幅攀升。
- 分析師目標價：平均 643.13 USD（+25.4%）、最高 1,250 USD（+143.8%）、最低 500 USD（-2.5%）。最低目標價已接近現價。

## Key catalysts

- **下次財報**：yfinance 預估 2027-02-02（盤後，EPS 預估 2.93 USD）。此日期晚於基準日 2026-12-21，為預估日期。
- **歷史 EPS 超預期紀錄**：近 8 季中 7 季超預期。最近 4 季分別為 FY25 Q4（2026-02-03）+15.53%、FY26 Q1（2026-05-05）+5.82%、FY26 Q2（2026-08-04）+3.21%、FY26 Q3（2026-11-03）+7.44%（EPS 2.09 vs 預估 1.95）。2025-08-05 為唯一一次失誤（-3.48%）。
- **分析師評級變化**：近 4 個月內，hold 由 11 降至 6，strongBuy+buy 由 44 增至 48。最新 rec_summary 為 strongBuy 6 / buy 42 / hold 6 / sell 0 / strongSell 0（共 54 家），與 info 的 numberOfAnalystOpinions 49 略有口徑差異。
- **業績指引（guidance）**：工具未提供管理層指引數字，**DATA_UNAVAILABLE**。
- **部門結構變化**：工具未提供各部門營收，**DATA_UNAVAILABLE**。
- **Q4 FY26 財報尚未公布**：基準日前最新季度為 Q3 FY26（2026-09-30）。

## Metrics table

金額單位：B USD（十億美元）；比例為 %；倍數為 x。

| Metric | Latest | YoY | 同業中位數 | 判定 |
|---|---|---|---|---|
| 營收 (FY2025, B USD) | 34.64 | +34.3% | DATA_UNAVAILABLE | 高成長 |
| 營收 TTM (B USD) | 45.44 | 約 +44.7%（info revenueGrowth 44.7%） | DATA_UNAVAILABLE | 高成長 |
| 毛利率 (FY2025) | 49.5% | +0.2pt | DATA_UNAVAILABLE | 穩定偏高 |
| 毛利率 (Q3 FY26) | 53.9% | +2.2pt | DATA_UNAVAILABLE | 改善 |
| 營業利益率 (FY2025) | 10.7% | +2.6pt | DATA_UNAVAILABLE | 改善中 |
| 營業利益率 TTM (info) | 17.8% | n/a | DATA_UNAVAILABLE | 改善 |
| 淨利率 (FY2025) | 12.5%（含稅務利益） | +6.1pt | DATA_UNAVAILABLE | 改善，需留意一次性項目 |
| ROE (TTM, info) | 12.0% | n/a | DATA_UNAVAILABLE | 尚可 |
| ROIC (自算, FY2025) | 約 4.8% | n/a | DATA_UNAVAILABLE | 偏低 |
| FCF (FY2025, B USD) | 6.74 | +180% | DATA_UNAVAILABLE | 強 |
| FCF / 淨利 (FY2025) | 1.55x | +0.08x | 0.9 以上為健康 | 健康 |
| FCF 利潤率 (FY2025) | 19.4% | +10.1pt | DATA_UNAVAILABLE | 強 |
| 現金 + 短期投資 (FY2025, B USD) | 10.55 | +106% | DATA_UNAVAILABLE | 充裕 |
| 總負債 (FY2025, B USD) | 3.85 | +74% | DATA_UNAVAILABLE | 增加，需留意 |
| 淨現金 (FY2025, B USD) | +6.71 | +130% | DATA_UNAVAILABLE | 淨現金 |
| 流動比率 (FY2025) | 2.85x | +0.23x | DATA_UNAVAILABLE | 健康 |
| 負債權益比 (info, 最新) | 13.5% | n/a | DATA_UNAVAILABLE | 低 |
| 利息保障倍數 (FY2025) | 約 32.6x | n/a | DATA_UNAVAILABLE | 高 |
| 資本支出 (FY2025, B USD) | 0.97 | +53% | DATA_UNAVAILABLE | 擴張中 |
| 買回 (FY2025, B USD) | 1.92 | +21% | DATA_UNAVAILABLE | 持續 |
| 股息殖利率 | 0% | n/a | DATA_UNAVAILABLE | 無配息 |
| 內部人 6 個月淨買入 | 淨賣出 182.7M USD（0 筆買入） | n/a | DATA_UNAVAILABLE | 偏空（金額小） |
| Trailing P/E (GAAP) | 109.6x | n/a | DATA_UNAVAILABLE | 極高 |
| Trailing P/E (非 GAAP, 自算) | 約 77x | n/a | DATA_UNAVAILABLE | 極高 |
| Forward P/E | 29.1x | n/a | DATA_UNAVAILABLE | 偏高，依賴成長兌現 |
| EV / EBITDA (TTM) | 74.9x | n/a | DATA_UNAVAILABLE | 極高 |
| P / FCF (TTM, 自算) | 約 115x | n/a | DATA_UNAVAILABLE | 極高 |
| P / S (TTM, 自算) | 約 18.7x | n/a | DATA_UNAVAILABLE | 極高 |
| PEG | 14.3x | n/a | DATA_UNAVAILABLE | 偏高 |
| 分析師推薦均值 (1=強力買進) | 1.33 | n/a | DATA_UNAVAILABLE | 強烈買進共識 |
| 平均目標價 | 643.13 USD（+25.4%） | n/a | DATA_UNAVAILABLE | 上行空間 |

## Red flags

- 估值極高：TTM P/E 約 110x（非 GAAP 約 77x）、EV/EBITDA 約 75x、P/FCF 約 115x。獲利若不如預期，估值修正空間大。
- 預估 EPS 大幅攀升：forward EPS 17.64 對比 TTM 非 GAAP EPS 約 6.65，隱含約 2.65 倍的獲利增幅，屬估計風險最高的一項。
- 槓桿變化：總負債由 FY2025 年底 3.85B 升至最新 info 的 9.21B，需於後續財報核對增加原因（融資、租賃或其他）。
- 獲利品質留意：FY2025 淨利 4.34B 含稅務利益與 unusual items（約 0.37B），正規化淨利為 4.00B。
- 存貨成長：FY2025 存貨年增 38%，略高於營收年增 34%，需關注庫存周轉。
- 內部人持續賣出：近 6 個月賣出約 182.7M USD，CEO Lisa Su 占約 107.3M USD，且無公開市場買入。金額占市值比例小，但方向偏空。
- 股數仍增加：年底普通股 1,630M 股，info 流通股 1,655M，買回未能抵銷股權激勵稀釋。
- 股價波動高：beta 2.57，52 週區間 188.22 至 658.52，股價高於 50 日與 200 日均線。
- 最低目標價 500 USD 幾乎等於現價，分析師共識分歧有限，但 forward EPS 的單一來源仍需保留。
- 治理風險：info 之 compensationRisk 為 8（overallRisk 為 4），薪酬面向為主要治理關注點。
- 資料缺口：段落營收、業績指引、同業中位數、Q4 FY26 資料均 DATA_UNAVAILABLE；info 與 rec_summary 之分析師家數口徑不同（49 與 54）。

FUNDAMENTALS REPORT COMPLETE
