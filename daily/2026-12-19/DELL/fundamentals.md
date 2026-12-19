# Fundamentals — DELL as of 2026-12-19

## Executive summary
Dell 的獲利在 FY26（2026-01 結束）後明顯放大：FY26 營收 113.54B USD（YoY +18.8%），淨利 5.94B USD（淨利率 5.2%），2026 年 10 月結束季（FY27 Q3）單季調整後 EPS 9.45 USD，大幅超過預估 6.59 USD。財務健康面的主要壓力來自資產負債表：股東權益為負（FY26 -2.47B USD）、流動比率僅約 0.96、FCF 高度依賴應付帳款增加，且 TTM 買回金額（約 9.1B USD）已超過 TTM FCF。估值面，以 TTM P/E 14.9x、Forward P/E 10.2x、EV/EBITDA 10.7x 看，相對硬體同業偏低，但 P/FCF 約 43x、FCF 殖利率僅約 2.3%，市場顯然不把盈餘視為現金。現價 354.25 USD 距 9/18 高點 595.51 USD 回落約 40%，期間 Silver Lake 等大股東合計出售約 0.94B USD。

## Revenue & profitability
資料單位：USD B（除非另註）。FY 為 Dell 財年（FY26 = 2026-01-31 結束）。

**營收趨勢（financials，Operating Revenue）**
- FY23 102.30B → FY24 88.43B（-13.6%）→ FY25 95.57B（+8.1%）→ FY26 113.54B（+18.8%）
- 3 年 CAGR（FY23→FY26）：約 3.5%。FY22 欄位為 null，無法算 4-5 年 CAGR。
- 季度 YoY 加速：2026-07 季（Q2 FY27）營收 46.97B，較 2025-07 季 29.78B 成長 +57.7%。
- 2026-10 季營收無直接欄位（quarterly_fin 最新只到 2026-07）。由 info.totalRevenue TTM 179.13B 反推約 54.9B，較 2025-10 季 27.01B 約 +103%，與 info.revenueGrowth 1.034 一致，屬推算值。
- 分部（info.longBusinessSummary）：ISG（Infrastructure Solutions Group，儲存、伺服器、AI 最佳化伺服器、網通）與 CSG（Client Solutions Group，筆電、桌機、工作站）。工具未提供分部營收拆分，無法量化 mix，記為 DATA_UNAVAILABLE。

**利潤率趨勢（由 financials 計算）**

| 年度 | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|
| FY23 | 22.2% | 5.6% | 2.4% |
| FY24 | 23.8% | 6.7% | 3.8% |
| FY25 | 22.2% | 7.0% | 4.8% |
| FY26 | 20.0% | 7.4% | 5.2% |

- 毛利率 FY26 降至 FY23-26 四年低點 20.0%（較 FY25 降 2.2 個百分點），營業利益率反而改善，代表營收組合與營運費用結構有變化，AI 伺服器出貨占比提高是可能原因（需以公司揭露為準，工具未提供）。
- 2026-07 季：毛利 9.83B / 營收 46.97B = 20.9%，營業利益 5.47B，營業利益率 11.6%（2025-07 季 6.4%），淨利 4.13B（淨利率 8.8%）。
- TTM（info）：毛利率 20.1%、營業利益率 11.3%、淨利率 8.7%、EBITDA 23.05B（EBITDA 利潤率約 12.9%，由 TTM 營收推算）。
- ROE：info 未提供 returnOnEquity，且股東權益為負，ROE 無意義，記 n/m。
- ROA（info）：10.9%。
- ROIC（推算）：FY26 營業利益 8.446B × (1 - 稅率 18.3%) ÷ 期末投入資本 29.03B ≈ 23.8%（以平均投入資本計約 26.5%）。投入資本來源為 balance_sheet.Invested Capital。

**EPS 與盈餘驚喜（earnings_dates）**

| 財報日 | 預估 EPS | 實際 EPS | 驚喜 |
|---|---|---|---|
| 2026-11-24 | 6.59 | 9.45 | +43.5% |
| 2026-09-01 | 4.92 | 7.04 | +43.1% |
| 2026-05-28 | 2.97 | 4.86 | +63.8% |
| 2026-02-26 | 3.51 | 3.89 | +10.7% |

- 近 4 季皆大幅超標。注意：earnings_dates 的 EPS 與 info.trailingEps（23.72）口徑不同，前者應為調整後（non-GAAP）EPS，後者為 GAAP 推算（TTM 淨利 15.50B ÷ 約 654M 股 ≈ 23.7）。兩者不宜直接比較。

## Cashflow & balance sheet

**現金流（cashflow，USD B）**

| 年度 | 營業現金流 | Capex | FCF | FCF 利潤率 | FCF / NI |
|---|---|---|---|---|---|
| FY23 | 3.57 | 3.00 | 0.56 | 0.5% | 0.23 |
| FY24 | 8.68 | 2.76 | 5.92 | 6.7% | 1.75 |
| FY25 | 4.52 | 2.65 | 1.87 | 2.0% | 0.41 |
| FY26 | 11.19 | 2.63 | 8.55 | 7.5% | 1.44 |

- FCF / NI 在 FY23、FY25 皆低於 0.9，FY24、FY26 大於 0.9；四年平均品質不穩。
- FY26 FCF 的主要來源是應付帳款增加：Change in Payables 為 +12.67B（FY25 為 +1.70B），Change in Other Working Capital 另 +1.93B。扣除營運資金後，FY26 現金流壓力仍存在，FCF 可持續性需保留判斷。
- 季度 FCF 波動大：2025-10 季 0.50B、2026-01 季 3.95B、2026-04 季 3.12B、2026-07 季 0.99B。
- TTM FCF（info.freeCashflow）5.14B，FCF 利潤率約 2.9%（以 TTM 營收 179.13B 計）。TTM OCF 為 15.44B。注意：info TTM FCF 與季度 CF 加總的口徑無法完全對齊，以 info 為準並標記。

**資產負債表（balance_sheet / quarterly_bs，USD B）**

| 項目 | FY25 (2025-01) | FY26 (2026-01) | 2026-07 季 |
|---|---|---|---|
| 現金及約當現金 | 3.63 | 11.53 | 11.57 |
| 總負債（Total Debt） | 24.57 | 31.50 | 34.47 |
| 淨負債（Net Debt） | 20.93 | 19.98 | 22.90 |
| 股東權益 | -1.48 | -2.47 | -1.43 |
| 流動資產 | 36.23 | 57.60 | 80.55 |
| 流動負債 | 46.53 | 63.27 | 83.70 |
| 流動比率 | 0.78 | 0.91 | 0.96 |
| 應付帳款（Payables） | 20.83 | 33.63 | — |
| 有形淨值（TBV） | -25.59 | -26.55 | — |

- info（最新 TTM 口徑）：totalCash 13.55B、totalDebt 38.56B、淨負債約 25.0B，淨負債 / EBITDA（23.05B）約 1.1x；currentRatio 1.049。
- 利息保障：FY26 EBIT 8.82B ÷ 利息費用 1.56B ≈ 5.7x。
- 負債 / 權益：股東權益為負，D/E 無意義（info 未提供 debtToEquity）。
- 流動性：流動比率自 0.78 升至 0.96（2026-07），但仍低於 1，營運資金為負，依賴供應商信用與客戶預付款（Current Deferred Revenue 13.33B）。
- 一般而言，負權益反映長期買回與股利使權益被壓縮，不必然代表財務危機，但需搭配獲利與現金流觀察。

## Capital allocation & insider signal

**資本配置**
- Capex：FY23 3.00B → FY26 2.63B，佔營收比由 2.9% 降至 2.3%，資本支出強度低。
- 買回：FY26 6.40B（FY25 3.17B，YoY +102%）。TTM（2025-10 至 2026-07 四季加總）約 9.11B，已超過 TTM FCF 5.14B，缺口由舉債（Issuance of debt FY26 15.0B，Repayment 8.5B）支應。2026-07 季單季買回 3.81B，為近五季最高。
- 股利：每股年股利 2.52 USD，殖利率 0.72%，FY26 股利支出 1.46B，佔 FY26 淨利 24.6%。info.payoutRatio 0.10 以 TTM 盈餘計。股利覆蓋尚可，但買回規模遠大於股利。
- 股本：balance_sheet Ordinary Shares 由 FY24 706.3M 減至 FY26 651.8M，2026-07 季 640.1M，持續縮減。
- 股本資料有不一致：balance_sheet 的 Share Issued 在 2026-04 季為 851.5M、2026-07 季為 640.1M，與 Treasury 科目跳動，判定為資料口徑問題，不作為結論依據。info.sharesOutstanding 305.6M 疑為單一股別，與市值推算股數（220.89B ÷ 354.25 ≈ 623.5M）不符，以市值推算為準。

**內部人交易（insider，近 6 個月，2026-07-06 至 2026-12-11）**
- 有金額的紀錄共 150 筆，其中賣出（Sale）約 999.3M USD、約 1.91M 股，買進為 0。
- 大宗賣方為 Silver Lake 相關實體（屬 10% 以上股東或董事關聯方）：Silver Lake Partners IV 370.4M、SL SPV-2 342.1M、Silver Lake Partners V 212.6M、Silver Lake Technology Investors IV 8.8M、Technology Investors V 3.7M，合計約 937.6M USD，佔總賣出金額約 94%。
- 高階主管賣出金額較小：Trizzino 21.1M、Kennedy（CFO）14.0M、Saavedra 13.1M、Rothberg 5.6M、Radakovich 4.6M（含選擇權行使後賣出）、Tunnell 2.8M、Sharp 0.35M。
- 最後一筆有金額紀錄為 2026-12-11（Sharp 以 301.35 USD 賣出 1,177 股）。
- 賣出價格區間約 270-590 USD；2026-10-06 至 10-09 之 Silver Lake 大宗賣出價格約 571.9-589.3 USD，當時股價約 580 USD，之後股價大幅下跌（見 Valuation）。
- 規模：999.3M ÷ 市值 220.89B ≈ 0.45%。佔市值比例低，但集中於單一大股東，時點集中於股價高點附近，屬需注意的訊號，不等同基本面惡化。
- 無內部人買進紀錄，為賣方單邊。

**機構持股（major_holders / inst_holders）**
- 機構持股 78.3%（3,064 家），內部人持股 8.0%。
- 前三大：BlackRock 8.56%（26.15M 股，報告日 2026-09-30）、Vanguard Capital Management 6.37%、State Street 4.57%。

## Valuation

**價格與技術位（fast_info / 快取）**
- 現價（2026-12-18 收盤）354.25 USD，前收 349.76 USD。
- 52 週區間 110.22 - 595.51 USD；52 週高點 2026-09-18，低點 2026-01-21。
- 距 52 週高點 -40.5%；距 2026-11-20 收盤低點 278.02 USD 約 +27.4%。
- 50 日均線 385.56 USD（info.fiftyDayAverage 385.56，與快取計算一致）；200 日均線 367.58 USD。現價位於兩條均線之下。fast_info 的均線欄位為 null，由 prices/DELL.csv 補算。
- Beta 1.509。

**估值倍數（info，TTM 口徑；市值 220.89B USD，EV 245.89B USD）**
- Trailing P/E 14.9x（EPS 23.72，GAAP 推算）
- Forward P/E 10.2x（Forward EPS 34.78）
- EV/EBITDA 10.7x（EBITDA 23.05B）
- P/S 1.23x（TTM 營收 179.13B）
- P/FCF 約 43.0x（TTM FCF 5.14B）；FCF 殖利率 2.3%
- 分析師目標價平均 474.65 USD（26 位），較現價上檔約 +34%。評等：6 位 Strong Buy、15 位 Buy、9 位 Hold、0 位 Sell（無 Sell 評等；近四個月 Buy 與 Strong Buy 合計 20-21 家，無明顯調降）。
- 同業中位數為估計值（工具未提供），見 Metrics 表。

**估值解讀**
- 盈餘端估值不貴：Forward P/E 10x 以下。
- 現金流端估值貴：P/FCF 43x、FCF 殖利率低於 3%。盈餘轉換成現金的效率與營運資金有關，若應付帳款支撐減弱，估值會被重新檢視。
- 股價在 2026-09 至 11 月間由 595 跌至 278，同期 EPS 持續超標。股價下跌原因工具無法直接確認；可能的解讀包括週期性、營運資金與毛利率（20%）的擔憂，需人工驗證，非盈餘本身的問題。
- 財報後次日（2026-11-25）收盤 297.06 USD，較前收 295.28 USD 僅 +0.6%，盤中低點 265.00 USD，之後反彈至 2026-12-03 的 376.18 USD。

## Key catalysts
- 下次財報：2027-02-25（yfinance 日期，標記為估計；EPS 預估 8.58）。
- 前次財報：2026-11-24，EPS 9.45 vs 預估 6.59；財報後股價波動大（盤中低 265.00 USD）。
- 股利除息日：epoch 1800316800，換算約 2027-01-19（依 info.exDividendDate，年股利 2.52 USD）。
- 買回：2026-07 季單季 3.81B，若持續，買回將繼續由債務支應，需觀察淨負債變化。
- 大股東出售：Silver Lake 系列賣出是否延續，為短期供給面關鍵。
- 營運資金：應付帳款與客戶預付款是否維持高位，決定 FCF 能否延續。
- 分部資訊（ISG vs CSG 營收與毛利）工具未提供，無法量化；公司揭露資料需人工補充（DATA_UNAVAILABLE）。
- 無近期正式指引（guidance）數值於工具輸出中，記 DATA_UNAVAILABLE。

## Metrics table
數字單位：USD B（除非另註）。「同業中位數」為估計值，非工具數據，僅供方向參考。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 179.13 | +103%（2026-10 季推算） | n/a | 強勁成長，但季度基期小 |
| 營收 FY26 (USD B) | 113.54 | +18.8% | n/a | 改善 |
| 3 年營收 CAGR (FY23-26) | 3.5% | n/a | 約 5% | 中性偏弱 |
| 毛利率 FY26 | 20.0% | -2.2 pp | 約 30% | 偏弱 |
| 營業利益率 FY26 | 7.4% | +0.5 pp | 約 10% | 中性 |
| 營業利益率 TTM (info) | 11.3% | n/a | 約 10% | 尚可 |
| 淨利率 FY26 | 5.2% | +0.4 pp | 約 5% | 中性 |
| ROE | n/m（股東權益為負） | n/a | 約 15% | 不適用 |
| ROIC（推算） | 約 24% | n/a | 約 12% | 優 |
| FCF 利潤率 FY26 | 7.5% | +5.5 pp | 約 5% | 改善，但依賴營運資金 |
| FCF / NI FY26 | 1.44 | 由 0.41 升至 1.44 | 約 1.0 | 達標，但單年波動大 |
| 營業現金流 FY26 (USD B) | 11.19 | +147% | n/a | 改善 |
| Capex / 營收 FY26 | 2.3% | -0.5 pp | 約 3% | 低 |
| 淨負債 / EBITDA | 約 1.1x | n/a | 約 1.5x | 可接受 |
| 流動比率（2026-07 季） | 0.96 | 由 0.78 升 | 約 1.3x | 偏弱 |
| 股東權益 (USD B，FY26) | -2.47 | 由 -1.48 降 | 正值 | 紅旗 |
| 利息保障倍數 FY26 | 5.7x | n/a | 約 8x | 中性 |
| 買回 TTM (USD B) | 9.11 | n/a | n/a | 超過 TTM FCF，需留意 |
| 股利殖利率 | 0.72% | n/a | 約 1.5% | 偏低 |
| 股利 / NI FY26 | 24.6% | n/a | n/a | 覆蓋良好 |
| 內部人淨買賣（6 個月） | 淨賣出 999.3M USD | n/a | n/a | 單邊賣出，佔市值 0.45% |
| Trailing P/E | 14.9x | n/a | 約 25x | 便宜 |
| Forward P/E | 10.2x | n/a | 約 20x | 便宜 |
| EV/EBITDA (TTM) | 10.7x | n/a | 約 15x | 便宜 |
| P/S (TTM) | 1.23x | n/a | 約 1.0x | 中性 |
| P/FCF (TTM) | 43.0x | n/a | 約 20x | 昂貴 |
| 股價 vs 52 週高點 | -40.5% | n/a | n/a | 大幅回檔 |
| 股價 vs 200 日均線 | -3.6%（354.25 vs 367.58） | n/a | n/a | 跌破長期均線 |
| 分析師目標價平均 | 474.65 USD（+34%） | n/a | n/a | 偏多 |

## Red flags
- 股東權益為負（FY26 -2.47B USD），有形淨值 -26.55B USD。
- FY26 毛利率由 22.2% 降至 20.0%，產品組合壓力需追蹤。
- FCF 依賴應付帳款增加（FY26 Change in Payables +12.67B USD），營運資金為負，流動比率低於 1。
- TTM 買回（約 9.11B USD）超過 TTM FCF（5.14B USD），且總負債由 31.5B 升至 34.5B USD，財務槓桿上升。
- 大股東（Silver Lake 系列）於 2026-10 附近 570-590 USD 大量出售約 0.94B USD，時點接近股價高點。
- 股價自 595.51 USD 高點回落約 40%，現價位於 50 日與 200 日均線之下。
- 季度 FCF 波動大（2025-10 季僅 0.50B USD）。

### 資料完整性與口徑註記
- 工具回傳含 proxy 403 警告（query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com、finance.yahoo.com），部分資料取自 repo 快取（prices/yf/DELL.json，refreshed 2026-12-19 11:54 UTC；prices/DELL.csv 最後一筆 2026-12-18；fast_info 來源為 cache，feed cnyes）。此為預期流程，不影響數值正確性，但 fast_info 的均線與市值欄位為 null，已由快取補算或改用 info。
- 資料時點：分析基準日 2026-12-19。所有財報與內部人交易皆早於或等於 2026-12-19；無 post-date 資料。2026-10 季數據（營收、EPS 9.45）由 earnings_dates 與 info TTM 反推，非直接報表。
- 獲利口徑：earnings_dates EPS 為調整後；info.trailingEps 與 Yahoo 的 TTM 淨利為 GAAP 口徑。
- info.sharesOutstanding（305.6M）與 balance_sheet 股數不一致，市值推算股數約 623.5M，以後者為準。
- info.returnOnEquity、debtToEquity、fast_info 的 year_high/low 等欄位缺漏或為 NaN/null，已標示 n/a 或 n/m。
- 報價幣別為 USD（美股 DELL），無 TWD/KRW 換算需求。

FUNDAMENTALS REPORT COMPLETE
