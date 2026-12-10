# Fundamentals — MP as of 2026-12-11

WebSearch 工具在本次任務不可用，新聞、指引（guidance）與分部營收無法驗證，已標示 DATA_UNAVAILABLE。

## Executive summary
MP Materials 目前財務體質偏弱：TTM 營收約 375.5M USD，營業利益與淨利皆為負（TTM 淨利 -39.5M），TTM 自由現金流約 -537M USD，且 2026 年 Q1 至 Q3 淨負債由 114M 擴大到 676M（現金與約當現金口徑）。估值以前瞻 EPS 計為 123.8x，已明顯反映市場對產能與後續獲利的預期，而 16 位分析師平均目標價 64.0 USD 高於現價 38.73 USD；基於目前財務數據，估值吸引力不足以彌補現金流與獲利面的風險。資料快取有多處內部不一致（詳見「Red flags」），數字使用前應以季度報表為準。

## Revenue & profitability
- 年度營收（USD M）：2022 517.3 → 2023 253.4 → 2024 203.9 → 2025 224.4。2022–2025 三年複合年增率（CAGR）約 -24.3%；2025 年 YoY +10.1%。2021 年資料為 null，無法計算四年 CAGR。
- 季度營收（USD M）：2025Q4 55.2、2026Q1 92.2、2026Q2 108.5、2026Q3 119.6。2026Q3 對 2025Q3（52.8）YoY 約 +126%，顯示季度營收仍在快速上升。
- 段落結構：yfinance 的 longBusinessSummary 指出兩個分部，Materials（Mountain Pass 稀土礦與加工）與 Magnetics（NdPr 金屬與 NdFeB 永磁）。分部營收與毛利工具未提供，記為 DATA_UNAVAILABLE。
- 獲利能力（年度）：
  - 毛利（Operating Revenue − Cost Of Revenue）：2023 105.0M（41.4%）、2024 -66.8M（-32.8%）、2025 -57.6M（-25.7%）。
  - 營業利益：2023 3.6M、2024 -163.7M、2025 -145.1M（營益率 -64.7%）。
  - 淨利：2023 24.3M、2024 -65.4M、2025 -85.9M（淨利率 -38.3%）。
- 獲利能力（TTM，依季度加總，營收 375.5M）：
  - 毛利率約 -1.6%（季度毛利加總 -6.0M）；Q3 以營收減成本計算為 -2.2M，與工具報的 gross profit 25.9M 不一致，見 Red flags。
  - 營益率 -12.3%（營業利益 -46.3M）；淨利率 -10.5%（淨利 -39.5M）。
- ROE（TTM 淨利 / 2026Q3 股東權益 1,950.1M）約 -2.0%；工具 info 報 returnOnEquity -1.67%，同方向。
- ROIC：2025 年 NOPAT 估計約 -106M（營業利益 -145.1M × (1 − 27.1% 稅率)），投入資本 2,977.5M，ROIC 約 -3.6%。實質為負。
- EPS：trailingEps -0.21；epsForward 0.313；季度 EPS 來源為 earnings_dates（可能為調整後口徑，見 Red flags）。

## Cashflow & balance sheet
- 營運現金流（OCF）：2022 343.5M、2023 62.7M、2024 13.3M、2025 -155.8M。TTM -54.6M（與 info operatingCashflow -54.6M 一致）。
- 資本支出（Capex）：2022 326.6M、2023 261.9M、2024 186.4M、2025 172.4M；TTM 482.7M（2026Q2 單季 230.3M），TTM Capex/營收約 129%。
- 自由現金流（FCF = OCF − Capex）：2022 16.9M、2023 -199.2M、2024 -173.1M、2025 -328.1M；TTM 依季度加總 -537.3M，FCF margin 約 -143%。
- FCF/NI：淨利與 FCF 皆為負，比率無意義（n/m）。
- 資產負債（2026-09-30，USD M）：
  - 總資產 3,786.5；總負債 1,836.4；股東權益 1,950.1。
  - 現金與短期投資 1,337.9（現金與約當現金 260.3）。
  - 總債務 936.3（工具 info 報 totalDebt 983.6，兩者不同）。
  - 淨負債（工具 Net Debt，定義為總債務減現金與約當現金）675.9；若以現金加短期投資計算為淨現金 401.7。
  - 流動比率 6.75x（流動資產 1,654.8 ÷ 流動負債 245.0），與 info currentRatio 6.755 一致。
  - 負債/股東權益 0.48x（936.3 ÷ 1,950.1）；info debtToEquity 41.6（%）。
- 淨現金變化：2025-12-31 現金加短期投資 1,830.3、總債務 1,007.2，淨現金 +823.1M；2026-09-30 淨現金縮為 +401.7M（以 info totalCash 1,337.9 與 BS 總債務 936.3 計）。以現金與約當現金口徑，2026Q1 淨負債 114.2M → Q2 505.5M → Q3 675.9M，快速惡化。
- 有形帳面價值（Tangible Book）2025 年 1,972.6M。

## Capital allocation & insider signal
- 資本配置：
  - 2025 年發行股票 1,046.9M（Issuance Of Capital Stock），為主要資金來源。
  - 2024 年發行債務 747.5M、償還債務 431.1M，同年買回股票 225.1M。
  - 2025 年買回股票 31.1M；2026Q1–Q3 買回欄位為 null 或 0。
  - 無股利（dividendYield 0）。
  - 股本：2025-12-31 普通股 177.4M 股，2026-09-30 為 178.2M 股，稀釋幅度有限。
- 股票補償（SBC）：2025 年 30.2M，2026 年 Q1–Q3 合計約 35.7M。
- 內部人交易：yfinance insider 回傳空清單（近六個月無交易紀錄，此為快取資料，不能確定實際無交易）。內部人持股 19.7%（heldPercentInsiders）。淨買賣規模 n/a（無資料）。
- 機構持股：79.3%，968 家機構。前十大持股：BlackRock 8.64%、Hancock Prospecting Pty Ltd 8.34%、State Street 4.89%、Vanguard（兩實體合計約 7.75%）、Shaw D.E. 3.64%、Morgan Stanley 3.34%、UBS 2.62%、Bank of America 2.60%、Van Eck 2.45%。
- 空方部位：sharesShort 36.3M，佔流通股 22.2%（shortPercentOfFloat），shortRatio 5.17 天；較上月 +1.5%。

## Valuation
- 報價：currentPrice 38.73 USD（快取，cached_at 2026-12-10T10:02Z），前收 36.45，當日區間 36.88–40.00。
- 市值 6.90B USD（38.73 × 178.27M 股，已驗算）；info enterpriseValue 6.96B USD。
- 股價位置：52 週區間 31.9–76.8；低於 50 日均線 39.66 與 200 日均線 51.95；52 週漲跌 -37.2%，同期 S&P 500 +5.4%；beta 2.108。
- 本益比：trailing P/E n/m（EPS 為負）；forward P/E 123.8x（forwardEps 0.313）。
- EV/EBITDA：info 111.7x（EBITDA 62.3M）。以季度 EBIT + D&A 重算 TTM EBITDA 約 107.4M，對應約 61–65x。以季度 normalized EBITDA 加總 143.0M，對應約 47x。三者不一致，以區間呈現。
- P/S：TTM（營收 375.5M）為 18.4x；info priceToSalesTrailing12Months 13.3x（以 info totalRevenue 518.5M 計）。
- P/FCF：n/m（FCF 為負）。
- P/B：3.54x（每股帳面價值 10.94）。
- 分析師共識（16 位）：推薦平均 1.28（strong_buy），目標價 高 100 / 平均 64.0 / 中位數 60 / 低 40；平均目標價相對現價隱含 +65%。
- 同業中位數（估計，非工具數據）：金屬與礦業類股中位數 P/S 約 2–3x、EV/EBITDA 約 10–15x、P/B 約 1.5–2.5x；前瞻 P/E 約 15–20x。MP 所有倍數均明顯高於估計同業區間，且目前沒有正獲利基礎。

## Key catalysts
- 上次財報：2026-11-05（Q3 2026），報告 EPS 0.04 對預估 -0.01，驚喜 +515.8%。注意此 EPS 與 GAAP 淨利方向不一致，應為調整後口徑。
- 下次財報：2027-02-25（工具標示為預估，isEarningsDateEstimate = true），EPS 預估 -0.06。
- 本財務年度結束：2026-12-31。
- 近期管理層指引（guidance）：DATA_UNAVAILABLE。
- 分部變化（Materials 與 Magnetics 營收）：DATA_UNAVAILABLE。
- 內部人交易、分析師目標價修正：目標價為快取值，修正日期 n/a。

## Metrics table
單位：USD M（除非標示 B）。

| Metric | Latest | YoY | Sector median (estimate，非工具數據) | Verdict |
|---|---|---|---|---|
| 營收（TTM，USD M） | 375.5 | 2026Q3 YoY +126% | n/a | 快速成長但規模小 |
| 年營收（2025，USD M） | 224.4 | +10.1% | n/a | 三年 CAGR -24.3%，偏弱 |
| 毛利率（TTM） | -1.6% | n/a | 約 20–30% | 差 |
| 營益率（TTM） | -12.3% | n/a | 約 10–15% | 差 |
| 淨利率（TTM） | -10.5% | n/a | 約 5–10% | 差 |
| ROE（TTM） | -2.0% | n/a | 約 8–12% | 差 |
| ROIC（2025 估計） | -3.6% | n/a | 約 7–10% | 差 |
| TTM OCF（USD M） | -54.6 | n/a | 正值 | 差 |
| TTM FCF（USD M） | -537.3 | n/a | 正值 | 差，燒錢 |
| FCF/NI | n/m | n/a | >0.9 | 不適用 |
| 流動比率 | 6.75x | n/a | 約 1.5–2.5x | 優，但 2026 年流動資產下降 |
| 淨負債（現金與約當現金口徑，USD M） | 675.9 | 2025-12-31 為 -158.8（淨現金） | 約 0 至 2x EBITDA | 惡化 |
| 負債/股東權益 | 0.48x | n/a | 約 0.5x | 中性 |
| 市值（B USD） | 6.90 | n/a | n/a | 中小型 |
| Trailing P/E | n/m | n/a | 約 20x | 不適用 |
| Forward P/E | 123.8x | n/a | 約 15–20x | 極高 |
| EV/EBITDA（info） | 111.7x | n/a | 約 10–15x | 極高 |
| P/S（TTM） | 18.4x | n/a | 約 2–3x | 極高 |
| P/B | 3.54x | n/a | 約 1.5–2.5x | 偏高 |
| 內部人淨買賣（6 個月） | 無資料（空清單） | n/a | n/a | 無法判定 |
| 空方比例（佔流通股） | 22.2% | 1 個月 +1.5% | 約 3–5% | 偏高 |
| 分析師平均目標價 | 64.0 USD | 現價 38.73 | n/a | 隱含 +65% 空間，但離散大 |

## Red flags
- 獲利與現金流雙雙為負：TTM 營業利益 -46.3M、OCF -54.6M、FCF -537.3M，燒錢速度高於營收規模。
- 淨負債快速擴大：現金與約當現金口徑由 2026Q1 的 114.2M 增至 Q3 的 675.9M；現金加短期投資由 1,830.3M（2025 年底）降至 1,337.9M。
- 資本支出（TTM 482.7M）大幅超過 OCF，後續資金仰賴外部籌資（2025 年股權發行 1,046.9M）。
- 估值與獲利脫節：forward P/E 123.8x、EV/EBITDA 約 61–112x。
- 空方比例 22.2%、beta 2.1，股價 52 週跌 37.2%，低於 200 日均線。
- 資料不一致（工具內部矛盾，使用前需確認）：
  - info totalRevenue 518.5M 與季度加總 375.5M 不符；info revenueGrowth +190.9% 與季度數字不一致。
  - info freeCashflow -410.4M 與季度 FCF 加總 -537.3M 不符。
  - info ebitda 62.3M 與季度 EBIT + D&A（約 107.4M）不符；info enterpriseValue 6.96B 與市值加淨負債推算值不符。
  - info grossMargins 46.5% 與季度毛利（負值）不符。
  - Q3 2026 季度 gross profit 25.9M 與營收減成本（-2.2M）不符。
  - 季度 EPS（0.04）與同季 GAAP 淨利（-20.7M）方向相反，應為調整後口徑，兩者不宜直接比較。
- 治理風險（info）：overallRisk 10（工具標示滿分風險）、compensationRisk 10、boardRisk 7、auditRisk 8；分類依 yfinance 標示，判讀請參考原始來源。
- 資料時效：快取時間 2026-12-10T10:02Z，最新季報為 2026-09-30，未見超過 2026-12-11 的資料；info regularMarketTime 約為 2026-12-09。報價為快取，非盤中即時價。
- 無法驗證項目：分部營收、管理層指引、近期新聞（WebSearch 不可用），均為 DATA_UNAVAILABLE。

FUNDAMENTALS REPORT COMPLETE
