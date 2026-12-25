# Fundamentals — EQIX as of 2026-12-25

資料說明：價格為 2026-12-23 收盤（regularMarketTime），快取寫於 2026-12-24；as-of 2026-12-25 無資料落後問題。最新已報季度為 2026-09-30 (Q3'26)。金額單位為 USD，以 B（十億美元）/ M（百萬美元）標示；本報告不使用 億。指標 TTM 由 2025-12 至 2026-09 四季 quarterly 數據加總計算，若與 info 欄位不符以註記標示。

## Executive summary
EQIX 獲利與營收仍穩定成長（TTM 營收 10.06B USD，Q3'26 YoY +11.0%，TTM 淨利率 16.4%），但擴張型資本支出使 TTM FCF 為 -1.66B USD，股息與債務攀升，財務槓桿（Net debt/EBITDA 約 4.2x）與利息覆蓋（EBIT/利息約 4.0x）明顯轉弱。估值已偏高：GAAP trailing P/E 64.7x、forward P/E 52.1x、EV/EBITDA 27.5x，市場以同業與分析師共識（32 位，平均目標價 1230.44 USD）支撐估值，財務面對高估值的安全邊際有限。

## Revenue & profitability
- 營收（年度，USD B）：2022 7.26 → 2023 8.19 → 2024 8.75 → 2025 9.22。YoY 分別 +12.7%、+6.8%、+5.4%；2022–2025 3 年 CAGR 約 8.3%。2025 年成長率放緩，但 2026 年季度營收明顯回升。
- 季度營收（USD B）：Q3'25 2.316 → Q4'25 2.420 → Q1'26 2.444 → Q2'26 2.625 → Q3'26 2.571。Q3'26 YoY +11.0%；info 的 revenueGrowth 為 +10.4%。
- 毛利率：FY25 51.1%（毛利 4.71B / 營收 9.22B），TTM 51.6%，維持穩定。
- 營業利益率：FY25 21.3%（營業利益 1.97B），TTM 23.9%（營業利益 2.41B），本期回升。
- 淨利率：FY25 14.6%（淨利 1.35B），TTM 16.4%（淨利 1.65B；info netIncomeToCommon 1.648B 一致）。
- 標準化 EBITDA：FY25 4.22B（45.8%），TTM 4.79B（47.6%）；info ebitda 4.69B（46.2%），兩者口徑不同，以 info 之 EV/EBITDA 為準。
- ROE 11.45%、ROA 3.77%（info）。ROIC 為自行估算：TTM NOPAT 約 2.15B（營業利益 2.41B × (1 − 有效稅率 10.7%)）÷ 投入資本約 38.6B（權益 14.54B + 總債務 26.41B − 現金 2.36B）≈ 5.6%，低於一般 REIT 資金成本估計（約 7%，估計值）。
- 分部：yfinance 無分部資料；longBusinessSummary 僅描述為數據中心、互連生態與 AI 基礎設施，無分部營收拆分，標記 n/a。

## Cashflow & balance sheet
現金流（USD B）：
- TTM 營業現金流 4.17B（Q4'25 1.14 / Q1'26 0.72 / Q2'26 1.07 / Q3'26 1.24），與 info operatingCashflow 4.171B 一致。
- TTM 資本支出 5.83B（Q4'25 1.44 / Q1'26 1.26 / Q2'26 1.58 / Q3'26 1.56），佔 TTM 營收約 58%。
- TTM FCF（OCF − capex）= -1.66B，FCF margin -16.5%。FY25 FCF 為 -0.40B，FY24 為 +0.18B，FY23 +0.44B，FY22 +0.69B，呈逐年惡化趨勢。
- FCF / NI = -1.01（遠低於 0.9 健康門檻）。OCF / NI = 2.53x，顯示 REIT 高折舊（FY25 D&A 2.07B）造成帳面獲利與現金流落差，但目前 capex 遠大於 OCF 扣除股息後的剩餘。
- 注意：info freeCashflow 為 +3.18B，與季度 OCF − capex 推算值（-1.66B）衝突，本報告以季度 cashflow 加總為準，info 數值不採用。

資產負債（USD B，最新為 2026-09-30）：
- 總資產 44.45；總負債 29.89；股東權益 14.54（FY22 為 11.51，權益成長主要來自股票發行與盈餘，但 retained earnings 仍為負值 -6.10 @FY25）。
- 總債務 26.41（FY25 22.73，Q3'25 20.98）：9 個月內增加 3.69B，YoY +25.9%。長期債務 20.98、流動債務約 1.3–1.6。
- 現金及約當現金 2.36（不含短期投資）；含短期投資 3.60。
- yfinance Net Debt 為 20.29（總債務 26.41 − 現金及約當現金 2.36 = 24.05，兩者差距來源未知，標記為口徑差異）。
- Net debt / EBITDA ≈ 4.2x（以 yfinance Net Debt 20.29 ÷ TTM 標準化 EBITDA 4.79 計算）。
- 利息支出 TTM 0.60B（Q3'26 單季 163M，較 Q3'25 128M +27%）；EBIT / 利息 ≈ 4.0x。
- 流動比率：自行計算 Q3'26 為 1.29（流動資產 5.76 ÷ 流動負債 4.45）；info currentRatio 為 1.04，口徑不一，以自算為準並註記。quick ratio (info) 0.82。
- D/E：info debtToEquity 181.5%，即 1.82x（總債務／權益）。
- 商譽與無形資產 7.30（FY25），佔總資產約 18%。
- 淨固定資產（Net PPE）由 FY24 20.67 增至 Q3'26 27.60，約 +34%，為資本支出的直接結果。

## Capital allocation & insider signal
資本配置：
- 股息：TTM 股息支出 2.01B（Q4'25 0.46 / Q1'26 0.52 / Q2'26 0.51 / Q3'26 0.52）。股息率 1.97%（dividendRate 20.64 USD/股）；payoutRatio 121%（以 GAAP EPS 計算）；以季度 adjusted EPS 加總 17.86 計算，payout 約 116%。
- 股息覆蓋：OCF / 股息 = 2.08x（尚可）；但 (OCF − capex − 股息) = -3.67B，剩餘缺口依賴舉債（FY25 發債 4.31B、還債 1.36B）。
- 股本：股數由 FY22 92.6M 增至 Q3'26 98.99M，CAGR 約 2.0%；SBC TTM 0.54B。
- 買回：季度現金流量表中無 repurchase 欄位，判定為 n/a（未見買回）；股票發行 FY25 0.10B，FY24 1.67B，最近四季為 0。
- 資本支出型態：2026 年單季 capex 1.26–1.58B，屬擴張型（AI 與數據中心建置），股息與 capex 同時由負債支應。

內部人交易（近 6 個月，2026-06-25 至 2026-12-25，公開市場賣出，Value 欄位加總）：
- 合計賣出約 5.46M USD（9 筆）。主要為 Paisley 董事 2026-08-03 賣出 4,000 股（4.08M USD）；其餘為 Pletcher、Paladin、Abdel 等高階主管之小額賣出。
- 佔市值 105.12B 約 0.005%，規模極小。
- 近窗口外但相鄰的 2026-06-02 至 06-08 賣出（CEO Fox-Martin 3.10M、Morandi 4.01M 等）合計約 7.1M USD，不計入上述統計。
- 近 12 個月清單中未見任何公開市場買入（Purchase）紀錄；零成本 (Value 0) 之歸屬、授予與贈與筆數不計入賣出金額。
- 解讀：內部人持續以歸屬後賣出為主，屬例行性、規模低，不構成強烈負面訊號，亦非買入訊號。

持股結構：
- 內部人持股 0.29%；機構持股比率 yfinance 為 101.0%（超過 100%，屬資料異常，標記）；機構數 1,998。
- 空單：2026-11-30 空單股數 1.97M，佔流通股 2.28%，空單回補天數 2.5 日，較上月 1.77M 增加約 11%，仍屬低水準。

## Valuation
- Trailing P/E（GAAP TTM EPS 16.41）：64.7x。
- Adjusted TTM EPS（季度 reported EPS 加總：3.37 + 4.17 + 5.10 + 5.22 = 17.86）：P/E 約 59.5x。
- Forward P/E（forwardEps 20.37）：52.1x；current-year EPS 18.74 對應 56.7x。
- P/S（TTM）10.4x；EV/Revenue 12.7x；EV/EBITDA（info ebitda 4.69B）27.5x。
- P/FCF：n/a（TTM FCF 為負，不可計算）。
- P/B：7.2x（bookValue 146.86 USD/股）。PEG 2.21。
- 股價：1061.93 USD，較 52 週高點 1128.68 低 5.9%，較 52 週低點 755.40 高 40.6%；較 50 日均線 1012.21 高 4.9%，較 200 日均線 1036.37 高 2.5%；52 週漲幅 +39.1%，同期 S&P 500 +6.5%（SandP52WeekChange）。Beta 0.965。
- 分析師：32 位，recommendationMean 1.45（strong buy）；目標價平均 1230.44、中位數 1225、高 1380、低 1100，較現價分別 +15.9%、+15.4%。
- 同業中位數（估計）：REIT - Specialty 同業 P/S 約 8x、EV/EBITDA 約 20x、P/E（GAAP）約 35x、股息率約 3%，以上為估計值，非工具輸出。EQIX 估值相對同業溢價明顯。

## Key catalysts
- 上次財報：2026-10-28（Q3'26）EPS 5.22 vs 預估 3.96，超預期 +31.9%；營收 2.571B，YoY +11.0%。
- 前次財報：2026-07-29（Q2'26）EPS 5.10 vs 4.80（+6.3%）；2026-04-29（Q1'26）EPS 4.17 vs 4.33（-3.8%）；2026-02-11（Q4'25）EPS 3.37 vs 3.88（-13.0%）。近四季超預期 2 次、不及 2 次，EPS 波動明顯。
- 下次財報：2027-02-10（isEarningsDateEstimate = true，為估計日），Q4'26 EPS 預估 4.28。
- 股息：除息日 2026-11-18（lastDividendValue 5.16 USD/季）；發放日 2026-12-16。
- 管理層與治理：CEO Adaire Fox-Martin 仍為 President & CEO；Executive Chairman 為 Charles Meyers。overallRisk 3、boardRisk 8、compensationRisk 7（yfinance 風險評分，1–10）。公司名稱於 2026-12-23 變更（prevName: Equinix, Inc. (REIT)）。
- 指引（guidance）：DATA_UNAVAILABLE（本次未取得可用的管理層指引資料，工具無新聞查詢）。
- 結構性驅動：資本支出擴張節奏、利率與再融資成本、AI 需求下的 hyperscale 租約。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (USD B, TTM) | 10.06 | +11.0% (Q3'26 單季) | 約 +6%（估計） | 成長優於同業 |
| 營收 3Y CAGR (2022–25) | 8.3% | — | 約 5–7%（估計） | 中上 |
| 毛利率 (TTM) | 51.6% | 持平 (FY25 51.1%) | 約 50%（估計） | 中性 |
| 營業利益率 (TTM) | 23.9% | FY25 21.3% → TTM 23.9% | 約 25%（估計） | 中性偏弱 |
| 淨利率 (TTM) | 16.4% | FY25 14.6% | 約 15–20%（估計） | 中性 |
| ROE | 11.45% | n/a | 約 8–10%（估計） | 中性偏強 |
| ROIC (自算) | 約 5.6% | n/a | 約 6–7%（估計） | 偏弱 |
| TTM OCF (USD B) | 4.17 | 季度 OCF 逐季波動 | n/a | 正向 |
| TTM FCF (USD B) | -1.66 | FY25 -0.40，FY24 +0.18 | 正值（估計） | 負向 |
| FCF / NI | -1.01 | n/a | > 0.9 為健康（門檻） | 不健康 |
| Net debt / EBITDA | 約 4.2x | n/a | 約 5–6x（估計） | 中性 |
| EBIT / 利息 | 約 4.0x | 利息支出 Q3'26 YoY +27% | 約 4–5x（估計） | 中性偏弱 |
| 流動比率 (自算) | 1.29 | n/a | 約 1.0–1.5（估計） | 中性 |
| D/E (總債務/權益) | 1.82x | 總債務 YoY +25.9% | 約 1.0–1.5x（估計） | 偏高 |
| 股息率 | 1.97% | n/a | 約 3%（估計） | 偏低 |
| 股息覆蓋 (OCF/股息) | 2.08x | n/a | n/a | 尚可，但 FCF 不覆蓋 |
| 股數 (M) | 98.99 | 較 FY24 +1.7% (97.3→98.99 約) | n/a | 稀釋溫和 |
| 內部人賣出 (6 個月) | 約 5.46M USD | 佔市值 0.005% | n/a | 中性，規模低 |
| 空單佔流通股 | 2.28% | 空單 +11% MoM | n/a | 低 |
| Trailing P/E (GAAP) | 64.7x | n/a | 約 35x（估計） | 偏貴 |
| Forward P/E | 52.1x | n/a | 約 30x（估計） | 偏貴 |
| EV/EBITDA | 27.5x | n/a | 約 20x（估計） | 偏貴 |
| P/S (TTM) | 10.4x | n/a | 約 8x（估計） | 偏貴 |
| P/FCF | n/a | n/a | n/a | FCF 為負，無法計算 |
| 分析師平均目標價 upside | +15.9% | n/a | n/a | 共識偏多 |

## Red flags
- TTM FCF 為 -1.66B USD，FCF / NI = -1.01，資本支出 58% 營收；擴張以舉債與股權稀釋為主要資金來源。
- 總債務 YoY +25.9%，Net debt / EBITDA 約 4.2x，利息支出 Q3'26 YoY +27%，利息覆蓋約 4.0x，槓桿與利率敏感度上升。
- 股息支出 2.01B 不由 FCF 覆蓋（FCF − 股息 = -3.67B），payout 以 adjusted EPS 計約 116%、以 GAAP 計約 121%。
- 估值溢價明顯：GAAP P/E 64.7x、EV/EBITDA 27.5x、P/B 7.2x，對成長率放緩或利率上行的敏感度高。
- 資料一致性問題（需下游注意）：info freeCashflow (+3.18B) 與季度推算 (-1.66B) 衝突；info currentRatio (1.04) 與自算 (1.29) 不符；機構持股比率 101%；info bid (1036.69) 高於 ask (977.79)，報價異常；yfinance Net Debt 與總債務減現金不一致；officer 清單 CFO 為 Leonetti，但內部人交易列 Keith Taylor 為 CFO，職稱資料不一致。
- 指引與新聞資料缺失（DATA_UNAVAILABLE），管理層對 2027 年 capex 與 AI 需求的最新說明無法納入評估。
- 季度資料缺 Q1'25 與 Q2'25 欄位，年度與季度口徑的 YoY 無法完整對照。

FUNDAMENTALS REPORT COMPLETE
