# Fundamentals — TLN (Talen Energy Corporation) as of 2026-12-01

資料時點：價格取自 2026-11-30 盤中快照（regularMarketTime 2026-11-30 19:01 UTC）；財報以 2026-09-30 季報為最新（Q3 FY2026）。所有數值未超過 as-of 日期；未發現 post-date 資料。幣別 USD。

## Executive summary
Talen 財務體質偏弱：TTM 營收 USD 4.48B（較去年同期大幅成長，Q3 YoY +96%），但 TTM 淨虧損 USD -254M，淨負債 USD 9.23B，帳面權益僅 USD 1.58B（D/E 約 6.0x），流動比率 0.89，利息保障倍數 (EBIT/利息) 僅約 0.6x–1.2x。估值上 Forward P/E 11.6x 與分析師平均目標 USD 452.65（較現價 +21.7%）顯示市場與賣方對 2027 獲利復甦有高期待，但以 TTM 口徑看 EV/EBITDA 達 36.9x、P/FCF 約 58x，估值並不便宜，成敗取決於獲利兌現。近 6 個月內部人為淨賣出（USD 24.0M，約市值 0.15%），無公開市場買進紀錄。

## Revenue & profitability

**營收與成長**
- 年度營收（USD M）：FY2021 1,775、FY2022 2,412、FY2024 2,073、FY2025 2,626。FY2023 欄位在 yfinance 缺漏（n/a）。
- FY2025 YoY：+26.7%（2,626 / 2,073）。
- 4 年 CAGR（FY2021→FY2025）：約 +10.3%；3 年 CAGR（FY2022→FY2025）：約 +2.9%（FY2022 為 2022 年起點，含 FY2023 缺漏區間，僅供參考）。
- 季度營收（USD M）：Q3'25 770、Q4'25 771、Q1'26 1,241、Q2'26 959、Q3'26 1,510。Q3'26 YoY 為 +96.1%（1,510 / 770）。Q1'25、Q2'25 季度欄位 n/a，無法計算其 YoY。
- TTM 營收（Q4'25 至 Q3'26 加總）：USD 4,481M，與 info.totalRevenue 4,480,999,936 一致。
- 分部（segment）結構：yfinance 未提供分部營收；longBusinessSummary 僅描述 約 13.1 GW 電源資產，燃料包括核能、燃氣、燃油、煤。分部營收 DATA_UNAVAILABLE。

**獲利能力（毛利 / 營業 / 淨利）**

| 期間 | Revenue (USD M) | Gross margin | Operating margin (Yahoo Operating Income) | Net margin |
|---|---|---|---|---|
| FY2021 | 1,775 | 13.6% | -25.1% | -55.7% |
| FY2022 | 2,412 | 31.9% | 4.3% | -53.4% |
| FY2024 | 2,073 | 32.0% | 8.0% | 48.1%（含 USD 886M 資產處分利益，非經常性） |
| FY2025 | 2,626 | 38.1% | 0.6% | -8.3% |
| TTM (Q4'25–Q3'26) | 4,481 | 42.7% | 15.3%（季度加總）／1.8%（as-reported 加總） | -5.7% |

- 毛利率由 FY2024 的 32.0% 升至 TTM 的 42.7%，方向正面。
- 營業利益口徑不一致：季度 Operating Income 加總為 USD 687M（15.3%），但 as-reported Total Operating Income 加總僅 USD 80M（1.8%）；FY2025 兩者亦分別為 USD 16M 與 USD -90M。本報告不採用單一數字定論，以「營業獲利仍薄，且口徑分歧」描述。
- 淨利：FY2025 淨虧損 USD -219M；TTM 淨虧損 USD -254M（與 info.netIncomeToCommon -254M 一致）。Q3'26 單季淨利 USD 138M（淨利率 9.1%），Q2'26 為 USD -92M。

**ROE / ROIC**
- ROE（info.returnOnEquity）：-16.5%（TTM）；以 TTM NI / 平均權益 (1,580 與 1,093 平均) 手算約 -19.0%，口徑略有差異。
- ROA（info）：0.88%。
- ROIC（估算，非工具直接提供）：以 TTM 營業利益 USD 687M 或 EBIT 列 USD 347M，乘以 (1 − 25%) 稅率，除以平均 invested capital（Q3'26 11,149 與 FY2025 7,904 平均 ≈ 9,527）得約 2.7%–5.4%。以 beta 1.58 推估權益成本偏高，ROIC 仍低於資金成本估計，屬價值毀損或接近損益平衡的區間。

## Cashflow & balance sheet

**現金流（USD M）**

| 期間 | OCF | Capex | FCF (OCF + Capex) | FCF margin | FCF / NI |
|---|---|---|---|---|---|
| FY2021 | -291 | -250 | -541 | n/m | n/m |
| FY2022 | 187 | -312 | -125 | -5.2% | n/m |
| FY2024 | 256 | -189 | 67 | 3.2% | n/m（NI 含資產處分利益） |
| FY2025 | 704 | -206 | 498 | 19.0% | n/m（NI 為負） |
| TTM (Q4'25–Q3'26) | 770 | -489 | 281 | 6.3% | n/m（TTM NI 為負） |

- FCF / NI 比率在 NI 為負時無意義（n/m）。以 FCF 口徑看，FY2025 健康度改善，但 2026 年季度 FCF 波動大（Q2'26 OCF 為 USD -434M，Q3'26 OCF 回升至 USD 463M），不宜只看單季。
- 注意：info.freeCashflow 為 USD 941.6M，與季度 FCF 加總 USD 281M 不一致，本報告採後者（可回算）。
- SBC 品質：FY2025 Stock Based Compensation 為 USD 526M（約佔營收 20%），其中 Q4'25 單季 USD 484M。若扣除 SBC，FCF 幾乎歸零，獲利品質需留意。

**資產負債表（USD B，以 2026-09-30 為準）**
- Cash and equivalents：USD 0.335B（季末）；restricted cash USD 0.014B。info.totalCash 為 USD 0.339B。
- Total debt：USD 9.569B（Long-term debt USD 9.540B + current debt USD 0.029B）。FY2024 為 USD 3.004B，FY2025 為 USD 6.811B，2026 前三季持續增加。
- Net debt：USD 9.234B（季末），較 Q3'25 的 USD 2.489B 大幅擴張。
- Stockholders equity：USD 1.580B；Total assets USD 15.087B；Total liabilities USD 13.484B。
- 槓桿：Debt/Equity 約 5.97x（info 597%，以含少數股權權益 USD 1.603B 計）；Net debt / TTM EBITDA：13.7x（以 info.ebitda USD 674M），或 11.5x（以 EBITDA 季度加總 USD 802M）。
- 流動性：Current ratio 0.89（流動資產 USD 1.152B / 流動負債 USD 1.290B）；Quick ratio（info）0.50；Working capital USD -138M。
- 利息保障：TTM 利息費用 USD 580M（季度 148/214/119/99 加總），EBIT 列 USD 347M → 0.6x；營業利益 USD 687M → 1.2x。屬利息保障極薄。
- 股東權益結構：Retained earnings 由 FY2024 USD -326M 惡化至 Q3'26 USD -947M。

**EBITDA 口徑**
- info.ebitda：USD 674M（與 info.enterpriseToEbitda 36.9x 相符）。
- 季度 EBITDA 加總：USD 802M（reported）；Normalized EBITDA 加總：USD 1,345M。三者差距大，本報告 EV/EBITDA 同時列出多種口徑。

## Capital allocation & insider signal

**資本配置**
- Capex（USD M）：FY2022 312、FY2024 189、FY2025 206；2026 前三季 449（Q1 69、Q2 178、Q3 202），年化步調約為 FY2025 的 2 倍以上，TTM capex / 營收 約 10.9%。FY2025 capex / D&A ≈ 0.74x（D&A USD 279M）。
- 併購：FY2025 Purchase of Business USD 3.793B（Q4'25 單季），為負債大幅增加的主因之一。
- 買回：FY2024 Repurchase of Capital Stock USD 1.958B；FY2025 USD 0.103B；2026 前三季 USD 0.502B（Q1 0.100、Q2 0.198、Q3 0.204）。在淨負債擴張的同時持續買回，資本配置取向需留意。
- 股利：無（info.dividendYield 0.0、payoutRatio 0.0），股利覆蓋率 n/a。
- 股本：季末 Ordinary Shares 約 47M（季度 BS），info.sharesOutstanding 為 43.5M，兩者不一致（見 Red flags）。

**內部人交易（近 6 個月，2026-06-01 至 2026-11-30）**

以 Start Date 篩選 open-market 交易（Text 註明 Sale/Purchase）：

| 日期 | 內部人 | 職務 | 股數 | 金額 (USD M) | 類型 |
|---|---|---|---|---|---|
| 2026-06-15 | ABBAS GIZMAN I. | Director | 2,600 | 0.988 | Sale @ 380.00 |
| 2026-11-11 | CASULLI EDWARD T. | Officer | 3,303 | 1.264 | Sale @ 382.74 |
| 2026-11-17 | CASULLI EDWARD T. | Officer | 3,602 | 1.277 | Sale @ 354.52 |
| 2026-11-17 | BERRYMAN BRAD | Chief Operating Officer | 56,091 | 19.828 | Sale @ 345.44–364.56 |
| 2026-11-23 | PLAGENS ANTHONY J. | Officer | 1,874 | 0.686 | Sale @ 366.02 |

- 合計 open-market 賣出：67,470 股，約 USD 24.0M；佔市值 USD 16.18B 約 0.15%。
- 公開市場買進：0 筆（期間內）。
- 非市場性紀錄（不計入淨買賣）：Stock Gift（CASULLI 300 股 2026-11-11；MULLER COLE 7,445 股 2026-11-23，金額 0）；2026-05-22 多名高層與董事之無金額紀錄（多為獎勵股/歸屬，feed 未標註類型）；2026-07-15 NUTT TERRY L 8,312 股，類型未標註。
- 歷史參考：2025-03-06 HORTON 董事買進 1,000 股（USD 0.19M）；2024-12 與 2025-06 RUBRIC CAPITAL（10% 以上大股東）分別賣出 USD 1.0B 與 USD 114M，皆超出 6 個月窗口。
- 持股：insidersPercentHeld 1.34%；institutional holder 人數 809；institutionsPercentHeld 113.9%（超過 100%，資料口徑有誤，不採用）。
- 空方部位：sharesShort 4.76M（較前月 4.21M 增加），占浮動股 12.4%，short ratio 4.3 日。

## Valuation

- 現價：USD 372.00（info.regularMarketPrice，盤中；fast_info.last_price 為 USD 371.31，兩者差 0.2%，採 info 值）。
- 市值：USD 16.18B（info.marketCap）；EV：USD 24.90B（info.enterpriseValue）。
- 52 週區間：USD 279.77–449.84；現價較 52 週高點低 17.3%、較低點高 33.0%。50 日均線 USD 343.68、200 日均線 USD 349.29，現價位於兩者之上。Beta 1.579。

| 指標 | 數值 | 說明 |
|---|---|---|
| Trailing P/E | n/m | TTM EPS -5.59 為負 |
| Forward P/E | 11.6x | forward EPS USD 32.18（info.forwardPE 11.56） |
| 當年度 (FY2026E) P/E | 15.5x | epsCurrentYear USD 23.96 |
| EV/EBITDA（info，EBITDA USD 674M） | 36.9x | 以 TTM reported EBITDA USD 802M 計約 31.0x |
| EV/EBITDA（normalized，USD 1,345M） | 18.5x | 口徑最寬鬆 |
| P/S (TTM) | 3.6x | 市值 / TTM 營收 USD 4.48B |
| P/FCF (TTM，USD 281M) | 約 58x | 以 info.freeCashflow USD 942M 計約 17.2x（口徑不一致） |
| P/B | 11.1x | BVPS USD 33.39 |

- 行業中位數（估計，非工具提供）：美國 IPP／公用事業同業 Forward P/E 約 14–18x，EV/EBITDA 約 9–12x，P/S 約 1.5–3x，P/B 約 1.5–3x。以上為估計值，僅供粗略比較。TLN 在 Forward P/E 上接近或略低於行業中位數，但 EV/EBITDA、P/B 與 P/S 明顯高於中位數，反映市場對 2027 獲利與 PPA/電力需求題材給予溢價。
- 分析師共識（info）：20 位分析師，recommendationMean 1.5（Strong Buy 類）；目標價 平均 USD 452.65（+21.7%）、中位數 USD 456.5（+22.7%）、最高 USD 560（+50.5%）、最低 USD 307（-17.5%）。

## Key catalysts

- 最近一次財報：2026-11-03 公布 Q3 FY2026。調整後 EPS USD 5.89，低於分析師預估 USD 7.46（-21.1%）。注意：earnings_dates 表的 EPS 為 adjusted 口徑，與季度損益表的 GAAP 稀釋 EPS（Q3'26 USD 2.88）不同。
- 近四季 adjusted EPS 紀錄：2026-02-26 USD 4.38（beat +1.2%）、2026-05-05 USD 4.38（beat +2.9%）、2026-08-05 USD 2.37（miss -30.0%）、2026-11-03 USD 5.89（miss -21.1%）。
- 下一次財報：2027-02-25（yfinance 列示預估 EPS USD 12.48，屬 2027-02-25 前的未來事件，不影響 as-of 當日判斷）。
- 公司指引（guidance）：yfinance 未提供，DATA_UNAVAILABLE。
- 分部與裝置動向：分部營收 DATA_UNAVAILABLE；2026 年 Q1 起 Deferred revenue（非流動）增至 USD 662–769M，性質需進一步查證。
- 併購與融資：FY2025 併購 USD 3.79B 與 2026 年債務滾動（Q1 發行 USD 0.5B、Q2 償還 USD 0.7B 長期債）是後續利息負擔與槓桿的關鍵變數。
- 分析師目標價區間為 USD 307–560，評級偏多（recommendationMean 1.5）。

## Metrics table

金額單位：USD（TTM／季末為 USD M 或 USD B，表頭已標註）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| Revenue, TTM (USD M) | 4,481 | Q3'26 YoY +96.1%；FY25 YoY +26.7% | n/a（估計同業成長中位數 約 0–10%） | 成長強，但基期低 |
| Revenue CAGR FY21–FY25 | +10.3% | n/a | 約 3–6%（估計） | 中高 |
| Gross margin, TTM | 42.7% | FY25 38.1%（+6.8 pt） | 約 30–40%（估計） | 改善中 |
| Operating margin, TTM (Yahoo 口徑) | 15.3% | n/a（口徑分歧，as-reported 1.8%） | 約 10–20%（估計） | 口徑不一，待確認 |
| Net margin, TTM | -5.7% | FY25 -8.3% | 約 5–10%（估計） | 弱 |
| ROE (info) | -16.5% | n/a | 約 8–12%（估計） | 弱 |
| ROIC (估算) | 約 2.7%–5.4% | n/a | 約 5–8%（估計） | 弱 |
| OCF, TTM (USD M) | 770 | FY25 704 | n/a | 尚可 |
| FCF, TTM (USD M) | 281 | FY25 498（YoY 由 67 增至 498） | n/a | 波動大 |
| FCF margin, TTM | 6.3% | FY25 19.0% | 約 10–15%（估計） | 偏弱 |
| FCF / NI | n/m | n/m | n/a | 無法判讀（NI 為負） |
| Total debt (USD B) | 9.57 | 較 FY24 USD 3.00 增加 | 約 3–5（估計，同業槓桿） | 高 |
| Net debt (USD B) | 9.23 | 較 Q3'25 USD 2.49 增加 | n/a | 高 |
| Debt / Equity | 5.97x | n/a | 約 1.0–2.0x（估計） | 極高 |
| Current ratio | 0.89 | n/a | 約 1.0–1.5x（估計） | 偏弱 |
| Interest coverage (EBIT / 利息, TTM) | 0.6x（營業利益口徑 1.2x） | n/a | 約 3–5x（估計） | 極弱 |
| Net debt / EBITDA (info) | 13.7x | n/a | 約 3–5x（估計） | 極高 |
| Capex, TTM (USD M) | 489（營收 10.9%） | FY25 206 | n/a | 大幅擴張 |
| Buyback 2026 YTD (USD M) | 502（前三季） | FY25 103 | n/a | 與負債擴張並行，需留意 |
| Dividend | 無 | n/a | 約 2–4%（估計） | n/a |
| SBC, FY25 (USD M) | 526（約佔營收 20%） | FY24 33 | n/a | 偏高 |
| Insider net (6 mo, USD M) | -24.0（open-market 賣出，0 買進） | n/a | n/a | 偏空（小額） |
| Insider sold / market cap | 0.15% | n/a | n/a | 小 |
| Trailing P/E | n/m | n/a | 約 18–25x（估計） | n/a |
| Forward P/E | 11.6x | n/a | 約 14–18x（估計） | 略低於中位數 |
| EV/EBITDA (info) | 36.9x | n/a | 約 9–12x（估計） | 偏高（normalized 18.5x 仍偏高） |
| P/S (TTM) | 3.6x | n/a | 約 1.5–3x（估計） | 偏高 |
| P/FCF (TTM) | 約 58x（info 口徑 17.2x） | n/a | 約 10–15x（估計） | 偏高 |
| P/B | 11.1x | n/a | 約 1.5–3x（估計） | 高 |
| Beta | 1.58 | n/a | 約 0.6–1.0（估計） | 高 |
| Analyst mean target upside | +21.7%（目標 USD 452.65） | n/a | n/a | 偏多 |
| Last EPS surprise (adjusted) | -21.1%（USD 5.89 vs 7.46） | n/a | n/a | 偏弱 |

## Red flags
- 利息保障極薄：TTM 利息費用 USD 580M 對應 EBIT USD 347M（0.6x），以營業利益口徑亦僅 1.2x。
- 槓桿快速攀升：Total debt 由 FY2024 USD 3.00B 增至 Q3'26 USD 9.57B；Net debt／EBITDA 約 11.5x–13.7x。
- 股東權益薄：Equity USD 1.58B，D/E 約 6.0x，Retained earnings 持續惡化至 USD -947M。
- 流動性偏緊：Current ratio 0.89、Working capital USD -138M。
- 獲利與現金流不穩：TTM 淨虧損 USD -254M；季度 OCF 在 Q2'26 為 USD -434M，FCF 季度間波動大（Q2'26 USD -612M）。
- SBC 偏高（FY25 USD 526M，約佔營收 20%），扣除後 FCF 品質存疑。
- 資本配置矛盾：淨負債擴張同時於 2026 年持續買回股票（前三季 USD 502M）。
- 近期 Q2、Q3 EPS 兩季 miss（adjusted -30%、-21%），前瞻 EPS 2027 USD 32.18 相對 TTM 為負，高度依賴獲利大幅改善的假設。
- 內部人 6 個月 open-market 賣出 USD 24.0M（含 BERRYMAN 單筆 USD 19.8M），無買進紀錄。
- 空方部位增加：sharesShort 增至 4.76M，占浮動股 12.4%。
- 資料品質（yfinance 快取）：
  - 本次 info 快取檔案 `pipeline/tools` 輸出結尾混入另一檔（GE Vernova）的 JSON 片段，cached_at 相同；本報告僅採用 TLN 主體記錄（前 277 行），忽略 displayName／shortName 等 GE Vernova 欄位。建議 orchestrator 檢查快取寫入流程。
  - info.sharesOutstanding 43.5M 與季度 BS 股數 47M 不一致，市值 USD 16.18B 可能低估約 8%（以 47M 股計約 USD 17.5B）。
  - info.freeCashflow USD 942M 與季度 FCF 加總 USD 281M 不一致。
  - EBITDA 三種口徑（674／802／1,345 百萬）與營業利益兩種口徑（687 vs 80 百萬）並存。
  - institutionsPercentHeld 113.9%（超過 100%），不採用。
  - FY2021–FY2022 每股數據異常（diluted average shares 450,000、EPS 高達 -2,864），疑為重組前資料殘留，已排除。
  - FY2023 年度欄位與 2025 年前兩季季度營收缺漏（n/a）。
  - 分析師評級分佈（ratings）工具不支援，改採 info 彙總數據。
  - 分部營收與公司指引 DATA_UNAVAILABLE。

FUNDAMENTALS REPORT COMPLETE
