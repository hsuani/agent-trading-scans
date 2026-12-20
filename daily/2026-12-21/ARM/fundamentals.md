# Fundamentals — ARM as of 2026-12-21

資料說明：分析時點 2026-12-21。`yf` 的 info 與 fast_info 來自快取（cached_at 2026-12-20），價格 195.25 USD 為 2026-12-20 快取價，非 12-21 收盤價。財報以 FY 結束日 2026-03-31（FY2026）與季度至 2026-09-30 為準，未見 2026-12-21 之後的實際財報數據。`statements` 不是有效的 `yf.py` 子命令，改用 `financials` / `balance_sheet` / `cashflow` / `quarterly_fin`。金額單位統一為 USD B（十億美元）與 USD M。同業中位數無工具資料，表中標示為估計值。

## Executive summary

ARM 的財務體質穩健：FY2026 營收 4.92 B USD、YoY +22.8%，毛利率 97.6%，FCF 0.949 B USD，淨現金約 3.14 B USD，流動比率約 6.0x。然而估值極度昂貴，TTM P/E 224.4x、forward P/E 63.1x、EV/EBITDA 182.5x，且 SBC（1.052 B USD）高於 FCF，扣除 SBC 後 FCF 為負。6 個月內內部人只有賣出、沒有買進，分析師平均目標價 264.9 USD 高於現價 36%，但市場與目標價之間的分歧需要由後續研究判斷。

## Revenue & profitability

- **營收成長**：FY2023 2.679 B → FY2024 3.233 B → FY2025 4.007 B → FY2026 4.920 B USD。YoY 分別為 FY24 +20.7%、FY25 +23.9%、FY26 +22.8%；FY23–FY26 三年 CAGR 約 22.4%。
- **最新季**：2026-09 季營收 1.443 B USD，對比 2025-09 的 1.135 B USD 為 +27.1%（與 info 的 revenueGrowth 0.271 一致）。TTM 營收 5.464 B USD。
- **分部**：yfinance 沒有分部營收拆分。業務描述包含 CPU IP、GPU / NPU、系統 IP、CSS 與軟體工具，但無分部金額，記為 n/a。
- **毛利率**：FY23 96.0%、FY24 95.2%、FY25 97.0%、FY26 97.6%，授權模式使毛利率長期接近 97%。
- **營業利益率**：FY23 25.3%、FY24 3.6%（同期 R&D 由 1.133 B 增至 1.979 B USD）、FY25 20.7%、FY26 18.5%。FY26 較 FY25 下降約 2.2 個百分點。
- **R&D 占比**：FY26 R&D 2.776 B USD，占營收 56.4%（FY25 為 51.7%）；SG&A 1.115 B USD。
- **淨利率**：FY25 19.8%、FY26 18.4%。最新季淨利 0.130 B USD，淨利率 9.0%，對比 2025-09 的 21.0%，YoY 淨利下降 45.4%（info earningsQuarterlyGrowth -0.454）。
- **淨利下滑的主因**：2026-09 季稅前利益 0.208 B USD、稅費 0.078 B USD，有效稅率約 37.5%，前一年同季約 21%（0.064 / 0.302）；非營業收入也由 0.112 B USD 降至約 -0.022 B USD。營業利益本身 YoY +23%（0.201 vs 0.163 B USD），下滑集中在非營業與稅費，需由後續季報確認是否屬一次性。
- **ROE**：FY26 淨利 0.904 / 期末權益 8.286 = 10.9%（info 為 11.3%）。
- **ROIC（估計）**：NOPAT ≈ EBIT 0.908 × (1 − 稅率 21.9%) = 0.709 B USD；投入資本 ≈ 權益 8.286 + 負債 0.457 − 現金與短投 3.601 = 5.142 B USD，ROIC ≈ 13.8%。

## Cashflow & balance sheet

- **營運現金流**：FY23 0.739、FY24 1.090、FY25 0.397、FY26 1.524 B USD。FY26 OCF 為淨利的 1.69 倍。
- **自由現金流 (FCF)**：FY23 0.646、FY24 0.947、FY25 0.158、FY26 0.949 B USD。FY26 FCF margin 19.3%（FY25 為 3.9%）。
- **FCF / NI**：FY23 1.23、FY24 3.10（淨利基期低）、FY25 0.20、FY26 1.05。FY26 達到 0.9 的健康門檻，但 FY25 明顯低於門檻，波動大。
- **SBC 調整後的 FCF**：FY26 SBC 1.052 B USD，占營收 21.4%（FY25 為 20.5%）。FCF 0.949 − SBC 1.052 = **-0.103 B USD**。此為本報告最重要的品質警訊之一。
- **資產負債表（FY26，2026-03-31）**：
  - 總資產 10.703 B USD；總負債 2.417 B USD；股東權益 8.286 B USD。
  - 現金與短期投資 3.601 B USD（現金及約當 2.751 B USD、短投 0.850 B USD）；總負債（有息）0.457 B USD。
  - **淨現金約 3.144 B USD**；info 最新值為 totalCash 3.621 B、totalDebt 0.500 B USD，淨現金約 3.121 B USD。
  - 流動比率 6.0x（資產 6.236 / 負債 1.040 B USD）；負債/權益 5.5%。
  - 商譽 1.623 B USD，約占總資產 15%。
- **資金流向**：FY26 OCF 1.524 B USD，CapEx 0.575 B USD，FCF 0.949 B USD。現金及短投由 2.825 B（FY25）增至 3.601 B USD。

## Capital allocation & insider signal

- **CapEx**：FY23 0.093 → FY24 0.143 → FY25 0.239 → FY26 0.575 B USD。FY26 CapEx 為 FY25 的 2.4 倍，占營收 11.7%（FY25 為 6.0%），約為折舊 0.249 B USD 的 2.3 倍，屬於擴張性支出。
- **股利**：無配息（dividendYield 0，payoutRatio 0）。
- **買回**：現金流量表無 Repurchase Of Capital Stock 數據，記為 n/a。
- **股本**：FY25 1.057 B 股 → FY26 1.064 B 股，+0.7%，主要來自 SBC 稀釋。info sharesOutstanding 1.070 B 股，floatShares 144.5 M 股（流通比例約 13.5%）。
- **內部人交易（窗口：2026-06-21 至 2026-12-21）**：
  - 公開市場賣出 4 筆，合計 36,962 股，金額約 8.79 M USD：
    - CHILD JASON E（CFO）2026-08-27，10,400 股，@255.33，2.66 M USD
    - CHILD JASON E（CFO）2026-09-21，10,400 股，@300.00，3.12 M USD
    - GRISENTHWAITE RICHARD ROY（Officer）2026-11-17，5,762 股，@180.40，1.04 M USD
    - CHILD JASON E（CFO）2026-11-19，10,400 股，@189.73，1.97 M USD
  - **買進：0 筆**。
  - 窗口內另有 2026-11-16 多筆無金額的申報（CHILD、ABBEY、COLLINS、GRISENTHWAITE、EATON、BARTELS，合計約 130 K 股），交易類型未標示，可能為 RSU 歸屬或稅款扣繳，未經證實，不計入賣出。
  - 2026-08-07 SINE JEFFREY A.（董事）贈與 9,572 股（金額 0）；2026-08-31 CEO HAAS RENE A 獲發放股票授予 64 股（約 15 K USD）。
  - 窗口外（2026-06-01/02）另有 ABBEY WILLIAM 2.64 M USD、BARTELS LAURA KATHLEEN 4.44 M USD 的賣出，不計入上述統計。
  - 規模：8.79 M USD 占市值 208.9 B USD 的 0.004%，份額極小，但方向一致為淨賣出。內部人持股僅 0.076%（heldPercentInsiders 0.00076）。
- **機構持股**：機構持股 95.8%，共 1,315 家機構；前幾大為 Invesco 1.24%、DZ Bank 0.46%、Morgan Stanley 0.36%、Goldman Sachs 0.33%。持股比例皆低，集中度低。
- **做空**：shares short 19.31 M 股，占流通股 13.1%，days to cover 約 2.9。
- **母公司**：info 指出 ARM 為 SoftBank Group 的子公司。major_holders 未列出母公司持股比例，記為 n/a。

## Valuation

以 2026-12-20 快取價 195.25 USD 計算，市值 208.9 B USD，企業價值 205.8 B USD。

- **P/E（TTM，GAAP EPS 0.87）**：224.4x。
- **P/E（forward，forwardEps 3.094）**：63.1x。另有 epsCurrentYear 2.263 對應 P/E 86.3x（info priceEpsCurrentYear）。
- **EV/EBITDA**：TTM 182.5x（EBITDA 1.128 B USD）；FY26 Normalized EBITDA 1.151 B USD 對應 178.8x。
- **P/FCF**：TTM 183.7x（FCF 1.137 B USD）；FY26 FCF 0.949 B USD 對應 220x。
- **P/S**：TTM 38.2x；EV/Revenue 37.7x。
- **P/B**：23.0x。PEG 22.4。
- **注意事項**：TTM EPS（GAAP）與 consensus EPS（多為 non-GAAP）基礎不同，forward P/E 不宜直接與 GAAP 比較。
- **同業中位數**：工具無資料，以下為估計值，僅供參考。半導體 IP 或大型半導體的 forward P/E 約 25–35x、EV/EBITDA 約 20–30x、P/S 約 8–12x。ARM 的各項倍數約為其 3–8 倍，屬於極端溢價。
- **股價位置**：現價 195.25 USD，低於 50 日均線 193.0 USD 的 +1.2%，低於 200 日均線 238.5 USD 的 -18.1%；52 週高點 452.7 USD（亦為歷史高點），現價較其回落 56.9%；52 週變動 +72.3%（自 52 週低點 100.02 USD 反彈）。Beta 3.98。

## Key catalysts

- **下次財報**：2027-02-03（yfinance 標示非估計，EPS 一致預期 0.56 USD）。
- **最近財報**：2026-11-04，EPS 0.52 vs 預估 0.48（+9.3%）；前一季 2026-07-29，EPS 0.45 vs 0.40（+11.4%）；2026-05-06 EPS 0.60 vs 0.58（+3.6%）；2026-02-04 EPS 0.43 vs 0.41（+5.1%）。近 13 季中 12 季優於一致預期，1 季（2025-07-30）為 -0.3%，幾乎持平。
- **指引（guidance）**：yfinance 無公司指引數據，記為 n/a。
- **分部變化**：無分部金額數據，記為 n/a。
- **分析師評級**：近期評級結構穩定，見下表。
  - 0m：strongBuy 8、buy 22、hold 13、sell 1、strongSell 0（rec_summary 合計 44；info 為 40 位分析師，計算口徑可能不同）。
  - -3m：strongBuy 8、buy 21、hold 12、sell 1、strongSell 1。
  - 平均評級 recommendationMean 1.86（averageAnalystRating "1.9 - Buy"）。
  - 目標價：平均 264.9 USD（+35.7%）、中位數 260.0 USD（+33.2%）、最高 500.0 USD、最低 125.0 USD。
- **CapEx 擴張**：FY26 CapEx 大增 2.4 倍，後續資本支出走勢與 FCF 能否回升為關鍵。

## Metrics table

| Metric | Latest | YoY | 同業中位數（估計） | Verdict |
|---|---|---|---|---|
| 營收 (USD B, FY26) | 4.920 | +22.8% | 估計 YoY 10–15% | 優 |
| 營收 3 年 CAGR (FY23–FY26) | 22.4% | — | 估計 10–15% | 優 |
| TTM 營收 (USD B) | 5.464 | 最新季 +27.1% | n/a | 優 |
| 毛利率 (FY26) | 97.6% | +0.6 pt | 估計 55–60% | 優 |
| 營業利益率 (FY26) | 18.5% | -2.2 pt | 估計 25–35% | 中 |
| 淨利率 (FY26) | 18.4% | -1.4 pt | 估計 20–25% | 中 |
| 最新季淨利 (USD B, 2026-09) | 0.130 | -45.4% | n/a | 警示 |
| ROE (FY26, 期末權益) | 10.9% | — | 估計 15–25% | 中 |
| ROIC (估計) | 13.8% | — | 估計 15–20% | 中 |
| OCF (USD B, FY26) | 1.524 | +284% | n/a | 優 |
| FCF (USD B, FY26) | 0.949 | +501% | n/a | 優 |
| FCF margin (FY26) | 19.3% | +15.4 pt | 估計 20–30% | 中 |
| FCF / NI (FY26) | 1.05 | — | 估計 ≥ 0.9 | 優 |
| SBC / 營收 (FY26) | 21.4% | +0.9 pt | 估計 5–10% | 警示 |
| FCF 扣除 SBC (USD B, FY26) | -0.103 | — | n/a | 警示 |
| CapEx / 營收 (FY26) | 11.7% | +5.7 pt | 估計 5–10% | 中 |
| 現金及短投 (USD B, FY26) | 3.601 | +27.5% | n/a | 優 |
| 有息負債 (USD B, FY26) | 0.457 | +28.4% | n/a | 優 |
| 淨現金 (USD B, FY26) | 3.144 | — | n/a | 優 |
| 流動比率 (FY26) | 6.0x | — | 估計 2–3x | 優 |
| 負債/權益 (FY26) | 5.5% | — | 估計 20–50% | 優 |
| 股利 / 買回 | 無 / n/a | — | n/a | 中 |
| 股本變動 (FY26) | +0.7% | — | 估計 0–2% | 中 |
| P/E (TTM, GAAP) | 224.4x | — | 估計 30–40x | 警示 |
| P/E (forward) | 63.1x | — | 估計 25–35x | 警示 |
| EV/EBITDA (TTM) | 182.5x | — | 估計 20–30x | 警示 |
| P/FCF (TTM) | 183.7x | — | 估計 30–40x | 警示 |
| P/S (TTM) | 38.2x | — | 估計 8–12x | 警示 |
| P/B | 23.0x | — | 估計 5–10x | 警示 |
| 內部人淨買賣 (6 個月) | 淨賣 8.79 M USD（4 筆，無買進） | — | n/a | 警示 |
| 做空佔流通股 | 13.1% | — | n/a | 警示 |
| 分析師平均目標價 | 264.9 USD（+35.7%） | — | n/a | 中 |
| 分析師平均評級 | 1.86（Buy） | — | n/a | 優 |

## Red flags

- **估值極端**：TTM P/E 224.4x、forward P/E 63.1x、EV/EBITDA 182.5x、P/FCF 約 184x。獲利與現金流的小幅偏離即會造成股價大幅波動（beta 3.98）。
- **SBC 大於 FCF**：FY26 SBC 1.052 B USD，高於 FCF 0.949 B USD，扣除 SBC 後 FCF 為 -0.103 B USD，股權稀釋與獲利品質需要注意。
- **最新季淨利 YoY -45%**：營收 +27%、營業利益 +23%，但淨利下降，原因為稅率由約 21% 升至約 37.5%，以及非營業收入轉負。需確認是否屬一次性或趨勢性。
- **營業利益率下滑**：FY25 20.7% → FY26 18.5%；R&D 占營收 56%。
- **內部人淨賣出**：6 個月內 4 筆 CFO 與高階主管賣出、0 筆買進，合計 8.79 M USD。金額相對市值極小，但方向一致。
- **股價弱於目標價**：現價較 52 週高點回落 56.9%，低於 200 日均線 18.1%；分析師目標價仍高於現價 36%，評價差距大。
- **流通股偏少、做空比率高**：流通比例約 13.5%，做空佔流通股 13.1%，days to cover 約 2.9。
- **CapEx 翻倍**：FY26 CapEx 0.575 B USD，為 FY25 的 2.4 倍，後續投入報酬尚未驗證。
- **資料限制**：info 與 fast_info 來自快取（2026-12-20）；分部營收、公司指引、母公司 SoftBank 持股、買回數據與同業中位數皆無工具資料，已標示 n/a 或估計值。

FUNDAMENTALS REPORT COMPLETE
