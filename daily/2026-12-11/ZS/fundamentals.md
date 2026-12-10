# Fundamentals — ZS as of 2026-12-11

> **重要提示：ZS 目前為 CRWD 全股票收購標的**（依任務說明：固定換股比例 1.135x CRWD，2026-11-23 宣布）。本次工具輸出（yfinance cache）未能直接確認收購公告與條款，此事實來自任務說明。ZS 股價因此主要錨定 CRWD 換股價值，基本面估值的參考性下降，下游研究員需先確認交易條款（換股比例、交割條件、監管進度、break fee）。

## Executive summary
Zscaler 營收仍維持高成長（FY2026 年營收 3,352.5 M USD，YoY +25.4%，3 年 CAGR 27.5%），毛利率穩定在 76–77%，自由現金流為正（FY2026 FCF 779.1 M USD，FCF margin 23.2%），但 GAAP 仍為淨虧損（FY2026 淨損 -63.2 M USD），且股權激勵（SBC 821.9 M USD，佔營收 24.5%）已超過 FCF，扣除 SBC 後的現金流為負。估值方面，Forward P/E 48.4x、P/S 12.8x、P/FCF 約 42x，明顯偏貴，股價 275.07 USD 高於分析師平均目標價 259.09 USD；加上收購交易的錨定效應，基本面估值對短期股價的解釋力有限。

資料說明：本次 yfinance 即時來源被封鎖，全部數字來自 repo cache（info/fast_info 快取時間 2026-12-10T09:59Z、info 價格時點為 2026-12-09 收盤；損益表與資產負債表最新為 FY 結束 2026-07-31；info 的 TTM 指標至 2026-10-31 季）。資料日期均早於 DATE 2026-12-11，無 DATE 之後的資料。

## Revenue & profitability
- **營收**（USD M，來源 `financials` Operating Revenue）：FY2023 1,617.0 → FY2024 2,167.8（+34.1%）→ FY2025 2,673.1（+23.3%）→ FY2026 3,352.5（+25.4%）。3 年 CAGR（FY23→FY26）為 27.5%。FY2022 欄位為 null，無法計算 4–5 年 CAGR。
- **季度趨勢**（USD M，`quarterly_fin`）：2025-10 季 788.1、2026-01 季 815.8、2026-04 季 850.5、2026-07 季 898.2（YoY +24.9%，對比 2025-07 季 719.2）。季度營收呈穩定加速。
- **最新季（2026-10 季，FY27 Q1）**：`earnings_dates` 顯示 EPS 1.23，對比預估 1.16，超出 5.9%。info 的 TTM 營收為 3,513.7 M USD，依 TTM 推算 2026-10 季營收約 949 M USD（推算值，非工具直接輸出），YoY 約 +20%，與 info 的 revenueGrowth 20.5% 相符。
- **分部營收**：工具輸出未提供分部資料（longBusinessSummary 只列產品線：ZIA、ZPA、Zero Trust SASE、Security for AI、Data Security、Agentic SOC 等），分部營收 n/a。
- **毛利率**（Gross Profit / Operating Revenue）：FY23 77.6%、FY24 78.0%、FY25 76.9%、FY26 76.8%。毛利率微幅下滑但仍在高水準。
- **營業利益率**（Operating Income 列）：FY23 -14.5%、FY24 -5.6%、FY25 -4.8%、FY26 -3.6%，持續收斂。注意 Yahoo 另列「Total Operating Income As Reported」FY26 為 -133.3 M USD（-4.0%），兩種定義相差約 12 M USD。
- **淨利率**：FY23 -12.5%、FY24 -2.7%、FY25 -1.6%、FY26 -1.9%。FY26 淨損 -63.2 M USD，較 FY25 的 -41.5 M USD 惡化。FY26 稅費 46.0 M USD，但稅前利潤僅 -17.1 M USD，有效稅率無意義，屬紅旗。
- **ROE / ROA**（info，TTM）：ROE -3.3%、ROA -0.9%。
- **ROIC**（估計）：以 FY26 Operating Income -121.1 M USD ÷ Invested Capital 4,294.6 M USD 計，約 -2.8%（稅前，未稅後），為估計值。
- **EBITDA**：Normalized EBITDA FY26 190.6 M USD（FY25 109.4 M USD）；info TTM EBITDA 僅 61.5 M USD，EBITDA margin 1.75%。EBITDA 基數極小，EV/EBITDA 無參考意義。

## Cashflow & balance sheet
**現金流**（USD M，`cashflow`）
- 營運現金流 OCF：FY23 462.3、FY24 779.8、FY25 972.5、FY26 1,129.7（OCF margin FY26 33.7%，FY25 36.4%）。
- 資本支出 Capex：FY23 128.7、FY24 194.9、FY25 245.8、FY26 350.5（佔營收 10.5%，FY25 為 9.2%）。
- 自由現金流 FCF：FY23 333.6、FY24 585.0、FY25 726.7、FY26 779.1。FCF margin FY26 23.2%（FY25 27.2%，FY24 27.0%）。
- **FCF / NI 比率**：淨利為負，比率 n/m（不適用）。依 >0.9 標準，此指標無法判定健康度。
- **FCF 扣除 SBC**：FY26 779.1 − 821.9 = **-42.8 M USD**。SBC 佔營收 24.5%（FY25 24.7%，FY24 24.3%），是現金流品質的主要扣分項。
- 季度 FCF（`quarterly_cf`）：2026-07 季 60.8 M USD（Capex 218.5 M USD，為前一季 62.1 M 的 3.5 倍），季度資本支出明顯跳升；2025-10 季 FCF 413.3 M USD。
- info TTM FCF 1,077.3 M USD，TTM OCF 1,222.4 M USD。

**資產負債表**（USD M，`balance_sheet` 2026-07-31）
- 現金及約當現金 928.4；現金加短期投資 3,474.2（短期投資 2,545.8）。FY25 現金 2,389.0，主要資金轉入短期投資。
- 總負債（有息）Total Debt 1,855.8（長期債 1,696.4，含可轉債性質長債，流動部分 64.9）。
- **淨現金計算**（現金加短期投資 − 總債務）：+1,618.4 M USD。
- **Yahoo 列示 Net Debt 為 768.0 M USD**，與上述定義不一致（差異約 2,386 M USD），口徑未確認，下游應以 cash+STI 與 Total Debt 自行核對。
- 流動比率：流動資產 5,031.2 ÷ 流動負債 2,961.3 = **1.70x**（2026-07 計算）；info 最新 currentRatio 1.80，quick ratio 1.67。
- 負債權益比：1,855.8 ÷ 2,598.3 = 71.4%（2026-07 計算）；info debtToEquity 66.7%（較新季）。
- 流動遞延收入 2,480.5 M USD（YoY +20.7%），非流動遞延收入 445.3 M USD。遞延收入高為訂閱制營收的先行指標，為正面。
- 商譽 1,218.1 M USD（FY25 417.7 M USD，增加約 800 M USD），主因收購支出（FY26 購買企業現金流出 918.1 M USD）。
- 應收帳款 1,149.1 M USD（YoY +15.8%），但 2026-04 季 730.5 → 2026-07 季 1,149.1，單季跳升 57%，與季度 CF 的應收變動 -420.0 M USD 一致，為需追蹤項。
- 股東權益 2,598.3 M USD（YoY +44.4%），主因 APIC 增加（SBC 與發行）。有形帳面價值 1,165.8 M USD。

## Capital allocation & insider signal
**資本配置**
- **資本支出**：FY23–FY26 年增，FY26 年增 +42.6%，佔營收比由 8.0% 升至 10.5%。
- **收購**：FY24 374.7 M USD、FY25 0.8 M USD、FY26 918.1 M USD（另 2025-10 季單季 672.8 M USD）。近兩年收購支出為重大資本配置項目。
- **回購**：工具輸出未列股票回購項目，回購 n/a。
- **股息**：無（dividendYield 0.0）。
- **股權稀釋**：流通股數 FY23 147.2 M → FY24 152.5 M → FY25 158.3 M → FY26 163.1 M（FY26 YoY +3.0%，三年 CAGR 約 3.5%）；info sharesOutstanding 164.1 M。SBC 造成的稀釋為實質成本。
- **債務**：FY25 發行長債 1,725 M USD、償還短債 1,150 M USD；FY26 無債務發行或償還。利息支出僅 3.6 M USD，利息收入 136.1 M USD（淨利息收入 +124.3 M USD，支撐 GAAP 稅前損益接近打平）。
- **投資活動**：FY26 投資淨購買 -1,384 M USD（資金轉入短期投資）。

**內部人交易**（`insider`，近 6 個月 2026-06-10 至 2026-12-10，共 24 筆公開市場賣出加 2 筆選擇權行權）
- 公開市場賣出：**80,180 股，約 15.05 M USD**（Yahoo Value 加總，毛額）。
- 公開市場買入：**0 筆**。
- 選擇權行權（Conversion of Exercise）：26,041 股，約 5.35 M USD（主要為 Adam Geller）。
- 股票獎勵（Stock Award）：35,025 股，無現金價值。
- 賣出市值比：15.05 M ÷ 市值 45,147 M = 約 0.033%，對股本占比約 0.049%，規模相對市值很小。
- 主要賣出者：CFO Kevin Rubin（多次小額定期賣出，2026-11-25 最近一次，USD 114.5K）、CPO Adam Geller（2026-09-17 USD 1.96 M、2026-10-12 USD 5.65 M）、Robert Schlossman（2026-09-21 USD 1.08 M）、CEO Jagtar Chaudhry（2026-06-16 USD 0.36 M、2026-09-16 USD 0.55 M）。
- 多人於同日以同一價格賣出（如 2026-06-16 與 2026-09-16），較可能屬於 RSU 結算或稅務性賣出安排，而非主動看空訊號。但在收購待決期間仍有高階主管持續賣出，需由交易條款判讀。
- 結論：**無買入、以賣出為主，但規模相對市值極小**，訊號偏中性偏空，不足以單獨作為判斷依據。
- **機構持股**（`major_holders` / `inst_holders`）：內部人 34.5%，機構 54.8%，機構家數 1,283。前三大持有：BlackRock 5.36%（8.80 M 股，QoQ -11.0%）、Vanguard PM 3.82%（+1.3%）、AQR 3.07%（QoQ +2.7 倍）。
- **空方持倉**：短期空單 3.85 M 股，佔流通股 3.58%，較前月 5.88 M 股下降 34.6%，days-to-cover 1.08，空方壓力低。

## Valuation
以 275.07 USD（info 價格，2026-12-09 收盤）計：

| 估值指標 | 數值 | 說明 |
|---|---|---|
| 市值 | 45,146.9 M USD（≈45.1 B USD） | 股價 × 流通股 164.1 M（已交叉驗算） |
| 企業價值 EV | 43,119.8 M USD（≈43.1 B USD） | info 提供 |
| Trailing P/E | n/m | TTM EPS (GAAP) -0.51 |
| Forward P/E | 48.4x | forwardEps 5.69（consensus，非 GAAP） |
| 本年度 P/E | 55.3x | epsCurrentYear 4.97 |
| EV / Revenue（TTM） | 12.3x | EV 43.1 B ÷ TTM 營收 3.51 B |
| EV / EBITDA | 701x（TTM）／約 226x（FY26 Normalized EBITDA 190.6 M） | EBITDA 基數極小，無參考意義 |
| P / S（TTM） | 12.8x | info priceToSalesTrailing12Months |
| P / FCF（TTM） | 約 41.9x | 市值 45.1 B ÷ TTM FCF 1.08 B，FCF yield 約 2.4% |
| P / FCF（FY26） | 約 57.9x | 市值 45.1 B ÷ FY26 FCF 0.78 B |
| P / B | 16.2x | info |
| 分析師目標價 | 平均 259.09；中位數 260；高 340；低 170 | 39 位分析師，recommendationMean 2.21（Buy） |

- 股價相對分析師平均目標價 259.09 USD 高 6.2%，相對中位數 260 USD 高約 5.8%。
- **收購錨定**：依任務說明 1.135x CRWD，cache 內 CRWD 價格 246.37 USD，隱含 ZS 價值約 279.6 USD，ZS 275.07 USD 相當於折價約 1.6%。此為 cache 數據計算，兩者時點可能略有差異，且未由收購條款文件確認。
- 同業估值中位數為**估計值（非工具輸出）**：軟體基礎設施／網路安全大型股 Forward P/E 約 35–45x、EV/Revenue 約 8–10x、P/FCF 約 25–35x、P/S 約 8–10x。

## Key catalysts
- **已發生**：2026-11-23 公布 FY27 Q1（2026-10 季）EPS 1.23，超出預估 1.16（+5.9%）；同日為任務說明中的收購宣布日。
- **待發生**：下一次財報 2027-02-25（Yahoo 標註為估計值，`isEarningsDateEstimate: True`），EPS 預估 1.20。
- **收購交割相關事件**（股東投票、反壟斷審查、交割時程）：工具輸出未提供，n/a，需以公告文件確認。
- **管理層指引**：工具輸出未提供，n/a。
- **內部人持續賣出**：CFO 於 2026-11-25 仍有賣出，後續 Form 4 變動需追蹤。

## Metrics table
單位標示：金額欄以 USD M（百萬美元）或 USD B（十億美元）標示，本報告無新台幣或韓元金額，未使用 億。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Revenue（FY26，USD M） | 3,352.5 | +25.4% | 約 +15–20%（估計） | 強 |
| 營收 3y CAGR（FY23→FY26） | 27.5% | — | 約 15–20%（估計） | 強 |
| 毛利率 Gross margin（FY26） | 76.8% | -0.1pt | 約 75–80%（估計） | 持平 |
| 營業利益率 Operating margin（FY26） | -3.6% | +1.2pt | 約 5–15%（估計，GAAP 口徑偏低） | 偏弱 |
| 淨利率 Net margin（FY26，USD M 淨損 -63.2） | -1.9% | -0.3pt | 約 0–5%（估計） | 偏弱 |
| ROE（TTM，info） | -3.3% | — | 約 5–10%（估計） | 偏弱 |
| ROIC（估計，稅前） | 約 -2.8% | — | 約 5–10%（估計） | 偏弱 |
| OCF margin（FY26） | 33.7% | -2.7pt | 約 20–25%（估計） | 強 |
| FCF（FY26，USD M） | 779.1 | +7.2% | — | 正向 |
| FCF margin（FY26） | 23.2% | -4.0pt | 約 20–25%（估計） | 持平 |
| FCF / NI | n/m（NI 為負） | — | — | 不適用 |
| FCF − SBC（FY26，USD M） | -42.8 | — | — | 紅旗 |
| SBC / 營收（FY26，USD M SBC 821.9） | 24.5% | -0.2pt | 約 10–15%（估計） | 偏高 |
| Capex / 營收（FY26，USD M 350.5） | 10.5% | +1.3pt | 約 3–5%（估計） | 偏高 |
| 流動比率 Current ratio（2026-07） | 1.70x（info 1.80x） | — | 約 1.5–2.0x（估計） | 健康 |
| 負債權益比 D/E（2026-07） | 71.4%（info 66.7%） | — | 約 30–50%（估計） | 偏高 |
| 淨現金（現金加短期投資 − 總債務，USD M） | +1,618.4 | — | — | 淨現金，Yahoo Net Debt 口徑待確認 |
| 股權稀釋（流通股 YoY） | +3.0% | — | 約 1–2%（估計） | 偏高 |
| 內部人 6 個月淨買賣（USD M） | 買入 0 / 賣出 15.05 | — | — | 偏中性偏空，規模小 |
| 空單佔流通股 | 3.58% | 前月 5.88 M → 3.85 M 股 | — | 低 |
| Forward P/E | 48.4x | — | 約 35–45x（估計） | 偏貴 |
| EV / Revenue（TTM） | 12.3x | — | 約 8–10x（估計） | 偏貴 |
| P / FCF（TTM） | 約 41.9x | — | 約 25–35x（估計） | 偏貴 |
| P / S（TTM） | 12.8x | — | 約 8–10x（估計） | 偏貴 |
| 分析師平均目標價 vs 股價 | 259.09 vs 275.07（-5.8%） | — | — | 股價高於目標價 |
| 治理風險（Yahoo overallRisk） | 7（board 8、shareholder rights 8） | — | — | 偏高 |

## Red flags
- **收購待決**：ZS 股價錨定 CRWD 換股比例（1.135x），基本面估值參考性下降；交易條款、交割條件與破局風險需由交易文件確認（本工具未提供）。
- **GAAP 仍為淨虧損**：FY26 淨損 -63.2 M USD；FY26 稅費 46.0 M USD 在稅前虧損下出現，有效稅率無意義。
- **SBC 偏高**：SBC 821.9 M USD（24.5% 營收）超過 FCF 779.1 M USD，扣除 SBC 後 FCF 為 -42.8 M USD，股東實際稀釋成本高。
- **估值偏貴**：Forward P/E 48.4x、P/S 12.8x、P/FCF 約 42x；股價高於分析師平均目標價。
- **資本支出與收購加速**：FY26 Capex +42.6% YoY，2026-07 季 Capex 218.5 M USD（季度跳升）；FY26 收購 918.1 M USD，商譽由 417.7 M 增至 1,218.1 M USD。
- **應收帳款跳升**：2026-04 季 730.5 → 2026-07 季 1,149.1 M USD，單季 +57%，需確認是否為季末帳款集中或收款變慢。
- **Yahoo Net Debt 口徑不一**：Yahoo 列示 768.0 M USD，與 cash+STI − Total Debt 的 +1,618.4 M USD 不一致，下游不應直接引用 Yahoo Net Debt。
- **資料時點落差**：損益表與資產負債表最新為 FY 結束 2026-07-31，info 的 TTM 與 mostRecentQuarter 為 2026-10-31。兩者不同步，部分比率（如 D/E、流動比率）來源不一。
- **內部人持續賣出**：近 6 個月 24 筆公開市場賣出（約 15.05 M USD），零買入；CFO 於 2026-11-25 仍有賣出。
- **治理風險分數偏高**：Yahoo overallRisk 7，board risk 8，shareholder rights risk 8。
- **資料缺口**：分部營收、管理層指引、回購紀錄、收購條款與監管進度均為 n/a。同業中位數為估計值，非工具輸出。

FUNDAMENTALS REPORT COMPLETE
