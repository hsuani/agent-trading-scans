# Fundamentals — HPE as of 2026-12-17

資料說明：本報告以 `pipeline/tools/yf.py` 讀取 `prices/yf/HPE.json` 快取（`source: cache`，info 快取時點 2026-12-16 17:05 UTC，fast_info 來源為 cnyes 快取）。Live Yahoo 連線被代理阻擋，屬預期情況。原任務指定的 `statements` / `ratings` / `holders` 並非 CLI 合法 kind，已對應為 `financials` + `quarterly_fin` + `balance_sheet` + `quarterly_bs` + `cashflow` + `quarterly_cf`、`recommendations` + `rec_summary`、`major_holders` + `inst_holders`。幣別為 USD，金額以 B（十億美元）或 M（百萬美元）標示。財年（FY）結束於 10 月 31 日，例如 FY26 Q3 = 2026-07-31。資料中未發現晚於 2026-12-17 的數據；唯一超出快取可取得範圍的是 FY26 Q4（2026-10-31）GAAP 財報，見「資料缺口」。

## Executive summary

HPE 的財務體質在 FY26 明顯好轉：以季報加總的 TTM 營收約 41.87B、TTM FCF 約 4.16B（FCF / NI 約 1.49x），淨負債降至 14.03B（約 2.0x TTM normalized EBITDA），但商譽 23.9B 使有形帳面價值為負（-2.94B），獲利與現金流仍受併購與非經常項目干擾。估值面，以 trailing P/E 14.2x、forward P/E 7.3x、EV/EBITDA 約 8–10x 來看，相對其自身 52 週高點（73.56）已大幅折價，分析師平均評等為 Buy（mean 1.96，24 家中 15 家 Buy 或以上），但內部人在 2026-12-10 至 12-11 期間集中以 42–47 美元出售約 21.5M 美元股票，且 6 個月內無公開市場買進。本報告不提供交易建議。

## Revenue & profitability

**營收成長**：FY 年度營收（USD B）為 FY22 28.50 → FY23 29.14 → FY24 30.13 → FY25 34.30。YoY 分別為 FY23 +2.2%、FY24 +3.4%、FY25 +13.8%，FY22–FY25 三年 CAGR 約 +6.4%。FY25 成長主要與收購相關（見現金流章節的併購現金流出 12.07B，推測為 Juniper Networks 併購，快取未明確註記收購對象）。季度趨勢更能反映成長動能：FY26 Q1 9.30B、Q2 10.68B、Q3 12.21B，FY26 Q3 對 FY25 Q3（9.14B）YoY 為 +33.7%。FY25 Q1、Q2 的季報在快取中為空值，無法計算這兩季 YoY。

**分部結構**：快取 info 的業務描述列出五大分部（Server、Hybrid Cloud、Networking、Financial Services、Corporate Investments and Other），但快取無分部營收與獲利數字，分部占比為 DATA_UNAVAILABLE。

**獲利能力**（GAAP，FY 年度）：
- Gross margin：FY22 33.4% → FY23 35.1% → FY24 32.8% → FY25 30.3%，FY25 下滑 2.5pp。
- Operating margin：FY22 7.8% → FY23 8.4% → FY24 8.3% → FY25 4.8%（FY25 營業利益 1.64B，含減值與重組）。
- Net margin：FY22 3.0% → FY23 7.0% → FY24 8.6% → FY25 0.2%（FY25 淨利 57M，Impairment of Capital Assets 1.62B、Restructuring 0.46B）。

**獲利能力**（季度，FY26 趨勢明顯改善）：FY26 Q3 gross margin 40.1%（FY25 Q3 為 29.2%，+10.9pp）；operating margin 12.0%（FY25 Q3 為 4.7%）；GAAP 淨利 1.54B（淨利率 12.6%）。但 FY26 Q3 淨利含 gain on sale of business 0.44B 等非經常項目，淨利品質需保守看待。Normalized income 為 1.21B（FY25 Q3 為 0.44B，YoY +176.5%）。

**TTM（以季報加總，FY25 Q4 至 FY26 Q3）**：營收 41.87B、gross profit 15.38B（gross margin 36.7%）、營業利益 3.28B（operating margin 7.8%）、GAAP 淨利 2.79B（net margin 6.7%）、普通股股東淨利 2.68B、normalized EBITDA 7.01B（margin 16.7%）。

**ROE / ROIC**：info 快取 ROE 為 16.9%、ROA 為 3.9%；ROIC 以 FY25 NOPAT 估算（EBIT 1.64B 扣 25.6% 稅率約 1.22B，invested capital 47.05B）約 2.6%，明顯低於 WACC 估計值，主因為 FY25 減值與併購後資本基礎擴大。ROE 16.9% 受股東權益較低與 FY26 獲利回升影響，屬季節性與基期效應，需以 FY26 全年數字確認。

## Cashflow & balance sheet

**現金流品質**：
- FY 年度：OCF FY22 4.59B → FY23 4.43B → FY24 4.34B → FY25 2.92B；FCF FY22 1.47B → FY23 1.60B → FY24 1.97B → FY25 0.63B。FY25 FCF margin 僅 1.8%。
- FCF / NI：FY22 1.69x、FY23 0.79x、FY24 0.77x；FY25 因 NI 僅 57M 失真（FCF / NI 11.0x，不具參考性）。FY23–FY24 比率低於 0.9 健康門檻。
- TTM（季報加總）：OCF 6.69B、capex 2.54B、FCF 4.16B（FCF margin 9.9%），FCF / NI 1.49x，FCF / 普通股股東淨利 1.55x，達健康門檻（>0.9）。FY26 Q3 FCF 0.90B（YoY +22.9%，FY25 Q3 為 0.73B）。

**資產負債表**（最新為 FY26 Q3，2026-07-31）：
- Total debt 20.24B（FY25 year-end 為 24.08B）；cash 6.22B；net debt 14.03B（FY25 year-end 為 16.59B，FY25 Q3 為 19.08B，YoY 約 -26.5%）。
- Net debt / TTM normalized EBITDA 約 2.0x；total debt / TTM EBITDA 約 2.9x。
- Current ratio 1.11（FY25 Q3 為 0.95）；quick ratio（info）0.46；debt / equity 76.4%（FY25 Q3 為 96.9%）。
- Goodwill 23.91B（占總資產約 29%），股東權益 26.51B，tangible book value -2.94B（FY25 Q3 為 -6.00B，逐季改善）。
- Inventory 11.82B，FY26 Q3 較 FY25 Q3 的 7.16B 增加約 65%，明顯快於營收 YoY +33.7%，為需追蹤的營運資本變化。
- 流動負債 30.44B（FY26 Q3）高於 FY25 year-end 24.64B，working capital 仍為 3.43B。

**資本支出（capex）**：FY22 3.12B → FY23 2.83B → FY24 2.37B → FY25 2.29B（capex / revenue 由 11.0% 降至 6.7%）。FY26 季度回升：Q1 0.57B、Q2 0.58B、Q3 0.75B（FY26 Q3 YoY +29%，FY25 Q3 為 0.58B）。TTM capex 2.54B（占營收 6.1%）。

**股利與買回**：
- 股利：每季 0.17 美元，年化 0.68 美元，info dividend yield 1.64%（以 43.65 美元計算為約 1.56%）。TTM 股利現金支出 855M，TTM FCF / 股利 = 4.9x，覆蓋充足。FY25 年度股利現金支出 796M 高於 FY25 FCF 627M（覆蓋 0.79x），為 FY25 的財務壓力點。
- 買回：FY25 買回 202M；TTM 買回約 547M（FY26 Q1 158M、Q2 154M、Q3 135M）。流通股數由 FY25 year-end 1,318.3M 增至 FY26 Q3 1,328.1M（+0.74%），買回未能抵銷 SBC（TTM 約 795M）造成的稀釋。

**併購**：FY25 Net business purchase and sale -12.07B（purchase of business -12.28B），FY26 Q3 出現 +1.36B 的 sale of business 現金流入，與 gain on sale of business 0.44B 相互對應。併購細節與整合進度快取未提供。

## Capital allocation & insider signal

**資本配置**：TTM FCF 4.16B 的運用順序為股利 0.86B、買回 0.55B、其餘用於降低淨負債（季度 net debt 由 19.08B 降至 14.03B）。配置方向偏向去槓桿，股利與買回規模相對於 FCF 仍屬保守。

**內部人交易**（視窗 2026-06-17 至 2026-12-17，快取 insider 資料共 29 筆，最新 2026-12-11）：
- 公開市場出售（Text 為 "Sale at price"）：13 筆，合計 1.116M 股，約 59.9M 美元，占市值（57.34B）約 0.10%。
- 公開市場買進：0 筆。
- 選擇權行使（Conversion of exercise of derivative security）：2 筆，合計約 1.16M 股（Rami Rahim 2026-07-02 為 1.12M 股，行使價 41.23），此為行使而非市場買進，已不計入買進。
- 2026-12-07 有 7 位高階主管共約 479K 股的紀錄，Value 為 0 且 Text 空白，性質（例行歸屬、稅務扣繳或其他）快取無法確認，標示為 DATA_UNAVAILABLE，未計入出售。
- 出售集中點：2026-12-10 Myers Marie（CFO）39,830 股 @46.61；2026-12-11 Russo Fidelma 212,174 股 @42.03–46.61（約 9.05M）、Macdonald Neil 165,000 股 @42.01–46.61（約 7.05M）、Culloty Maeve 36,951 股、Cox Jeremy 28,775 股、Karros Kirt 13,804 股。12 月 10–11 日合計約 21.5M 美元。
- CEO Antonio Neri 於 2026-09-11（250,000 股 @60.44，約 15.1M）及 2026-10-05（250,000 股 @68.31，約 17.1M）以間接持有（I）出售，合計約 32.2M 美元。快取未註明是否為 10b5-1 計畫，無法判斷意圖。
- 解讀：6 個月內為淨賣出，無公開市場買進；絕對規模相對市值很小（約 0.1%），但出售價格區間 42–68 美元，呈現股價由高點回落後仍在出售的模式。內部人合計持股 0.36%（major_holders）。

**機構持股**（major_holders / inst_holders，報告日 2026-09-30）：機構持股 90.1%，2,217 家機構。前十大合計約 44.5%：
- BlackRock 10.3%（135.4M 股，季增 +0.97%）
- Vanguard Capital Management 6.4%（季減 -2.5%）、Vanguard Portfolio Management 5.2%（季減 -5.5%）
- State Street 5.2%（季持平）
- Capital World Investors 4.1%（季減 -9.7%）
- JPMorgan 3.8%（季增 +25.7%）
- Geode 2.9%（季增 +2.6%）
- Bank of America 2.6%（季減 -12.4%）
- Elliott Investment Management 2.06%（27.0M 股，季減 -16.3%）
- Ameriprise 1.85%（季增 +15.6%）

主要機構方向不一：指數型與大型資產管理多數持平，Capital World、Elliott、BofA 季度減持，JPMorgan、Ameriprise 季度增持。Short interest 為 50.4M 股，占 float 4.36%。

## Valuation

以 info 快取價格 43.65 美元（regularMarketPrice，快取時點 2026-12-16）為基準，市值 57.34B、EV 70.88B，隱含流通股數約 1,313.6M，與快取 sharesOutstanding 一致。（fast_info 另一價格 43.58，來自 cnyes 快取，差異 0.16%，本報告採 info 價格。）

- **Trailing P/E 14.2x**（info，trailingEps 3.07）。注意 trailingEps 與季報 TTM GAAP 淨利不一致，以 TTM GAAP 淨利計算 P/E 為 20.5x（市值 / 2.79B）。
- **Forward P/E 7.3x**（forwardEps 5.94）。快取 forward EPS 口徑未註明，需與 non-GAAP 比較謹慎解讀。
- **EV/EBITDA**：info 快取 8.2x（EBITDA 8.63B）；以季報 TTM normalized EBITDA 7.01B 計算約 10.1x。
- **P/S**：info 1.23x（TTM 營收 46.74B）；季報 TTM 營收 41.87B 計算為 1.37x。
- **P/FCF**：季報 TTM FCF 4.16B 計算為 13.8x；info freeCashflow 3.74B 計算為 15.3x。
- **P/B** 2.08x（bookValue 20.94 美元）。
- **PEG** 3.82（info），成長預期高於 PE 水準的解讀需保守。
- **Sector median (estimate)**：Communication Equipment / AI 伺服器 OEM 同業，估計 trailing P/E 約 20x、EV/EBITDA 約 12x、P/S 約 1.0x、P/FCF 約 18x，此為粗估，非來自快取資料。以此估計，HPE 在 trailing 與 forward 基準下均低於同業中位數，但 TTM 獲利與 FY25 減損的基期影響使 trailing 數字不宜單獨採信。

**分析師評等與目標價**（recommendations、rec_summary、info）：
- 最新分布（0m）：Strong Buy 5、Buy 10、Hold 9、Sell 0、Strong Sell 0，共 24 家；info numberOfAnalystOpinions 為 21，兩者不一致，以 recommendations 為準。
- Recommendation mean 1.96（averageAnalystRating 2.0 - Buy）。
- 目標價：mean 64.39、median 65.00、high 88.00、low 50.00 美元。相對 43.65 美元分別為 +47.5%（mean）、+48.9%（median）、+14.5%（low）、+101.6%（high）。
- 評等變化：近三個月（-3m 至 0m）Strong Buy 由 4 升至 5，Hold 由 10 降至 9，屬淨上調 1 家。個別券商的升降評等紀錄快取未提供，標示為 DATA_UNAVAILABLE。

**價格位置**：現價 43.65 美元，較 52 週高點 73.56 下跌 40.7%；較 50 日均線 52.58 低 17.0%；較 200 日均線 44.41 低 1.7%。52 週漲幅 +72.6%。注意：快取的 52 週高點（73.56）與內部人在 9–10 月的出售價（60–68）顯示股價於 2026 年 Q3 前後經歷明顯高點後回落。

## Key catalysts

- **最近一次財報**：2026-11-23（FY26 Q4），快取 earnings_dates 顯示 non-GAAP EPS 實際 1.43 美元，對比預估 1.29 美元，超出 +11.0%。此為 non-GAAP 口徑，GAAP Q4 財務報表在快取中不存在（見資料缺口）。
- **下次財報**：快取 earnings_dates 顯示 2027-03-02（FY27 Q1，EPS 預估 1.36 美元）。
- **近幾季 non-GAAP EPS 歷史**（earnings_dates，日期為公告日）：2025-12-04 實際 0.62（預估 0.58，+6.6%）；2026-03-09 實際 0.65（預估 0.59，+10.8%）；2026-06-01 實際 0.79（預估 0.53，+48.0%）；2026-09-02 預估 0.93，實際值在快取為空值（DATA_UNAVAILABLE）。
- **股利**：快取 exDividendDate 為 2026-12-09（已過），每季 0.17 美元。
- **Juniper / Networking 整合**：FY25 併購現金流出與 Networking 業務描述相關，整合進度與協同效應快取無資料。
- **股東動態**：Elliott 於 FY26 Q3 季度減持 16.3%，屬需追蹤的股東行為，但單季資料不足以判斷趨勢。
- **管理層出售**：12 月集中出售是否為已排定計畫（10b5-1）無法確認；後續 Form 4 申報可觀察。
- **營運指引**：FY26 全年或 FY27 管理層 guidance 快取無資料，DATA_UNAVAILABLE。
- **分部營收與 AI 伺服器訂單 / backlog**：快取無資料，DATA_UNAVAILABLE。

## Metrics table

金額單位：USD B（十億美元）除非另註 M。Sector median 為估計值，非資料來源。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Revenue（FY25，USD B） | 34.30 | +13.8%（FY24 30.13） | 約 +5%（估計） | 成長加速，多來自併購 |
| 營收 TTM（季報加總，USD B） | 41.87 | n/a（無前期 TTM） | n/a | 基準數字 |
| 營收 FY26 Q3（USD B） | 12.21 | +33.7%（FY25 Q3 9.14） | 約 +5%（估計） | 強勁 |
| Gross margin TTM | 36.7% | n/a | 約 30%（估計） | 優於同業估計 |
| Gross margin FY25 | 30.3% | -2.5pp（FY24 32.8%） | 約 30%（估計） | 年度下滑，季度回升 |
| Gross margin FY26 Q3 | 40.1% | +10.9pp（FY25 Q3 29.2%） | 約 30%（估計） | 明顯改善 |
| Operating margin TTM | 7.8% | n/a | 約 8%（估計） | 中性 |
| Operating margin FY26 Q3 | 12.0% | +7.3pp（FY25 Q3 4.7%） | 約 8%（估計） | 改善 |
| Net margin TTM（GAAP） | 6.7% | n/a | 約 5%（估計） | 中性偏正 |
| Net margin FY25（GAAP） | 0.2% | -8.4pp（FY24 8.6%） | 約 5%（估計） | 因減值與重組轉弱 |
| Normalized EBITDA TTM（USD B） | 7.01 | n/a | n/a | 基準數字 |
| ROE（info） | 16.9% | n/a | 約 15%（估計） | 尚可，受基期影響 |
| ROIC（FY25 估算） | 約 2.6% | n/a | 約 8%（估計） | 偏弱 |
| FCF TTM（USD B） | 4.16 | n/a | n/a | 改善 |
| FCF margin TTM | 9.9% | FY25 為 1.8% | 約 6%（估計） | 優於同業估計 |
| FCF / NI（TTM） | 1.49x | FY24 0.77x | 約 1.0x（估計） | 健康（>0.9） |
| Net debt（FY26 Q3，USD B） | 14.03 | -26.5%（FY25 Q3 19.08） | n/a | 去槓桿中 |
| Net debt / TTM EBITDA | 約 2.0x | n/a | 約 2.0x（估計） | 中性 |
| Current ratio（FY26 Q3） | 1.11 | +0.16（FY25 Q3 0.95） | 約 1.3（估計） | 偏緊但改善 |
| Debt / Equity（FY26 Q3） | 76.4% | -20.5pp（FY25 Q3 96.9%） | 約 60%（估計） | 偏高但改善 |
| Tangible book value（FY26 Q3，USD B） | -2.94 | 改善（FY25 Q3 -6.00） | n/a | 負值，商譽依賴 |
| Inventory（FY26 Q3，USD B） | 11.82 | +65%（FY25 Q3 7.16） | n/a | 警示：快於營收 |
| Capex TTM（USD B） | 2.54 | FY26 Q3 +29% | 約 4%–6%（估計） | 回升中 |
| 股利 yield | 1.56%（info 1.64%） | n/a | 約 1%（估計） | 合理 |
| 股利覆蓋（TTM FCF / 股利） | 4.9x | FY25 為 0.79x | 約 2x（估計） | 覆蓋充足 |
| 流通股數（FY26 Q3，M） | 1,328.1 | +0.7%（FY25 Q3 1,318.8） | n/a | 買回未抵銷稀釋 |
| 內部人淨買賣（6 個月） | 淨賣出 約 59.9M（0 筆買進） | n/a | n/a | 負面訊號（規模小） |
| 機構持股比例 | 90.1% | n/a | 約 85%（估計） | 高度機構化 |
| Trailing P/E（info） | 14.2x | n/a | 約 20x（估計） | 低於同業估計 |
| Trailing P/E（TTM GAAP） | 20.5x | n/a | 約 20x（估計） | 中性 |
| Forward P/E（info） | 7.3x | n/a | 約 18x（估計） | 明顯低於同業估計 |
| EV/EBITDA（info） | 8.2x | n/a | 約 12x（估計） | 低於同業估計 |
| EV/EBITDA（TTM 季報） | 約 10.1x | n/a | 約 12x（估計） | 略低於同業估計 |
| P/S（TTM 季報） | 1.37x | n/a | 約 1.0x（估計） | 略高於同業估計 |
| P/FCF（TTM 季報） | 13.8x | n/a | 約 18x（估計） | 偏低 |
| P/B | 2.08x | n/a | 約 2.5x（估計） | 中性 |
| 分析師 mean rating | 1.96（Buy） | 近三月淨升 1 家 Strong Buy | n/a | 偏多 |
| 分析師 mean 目標價（USD） | 64.39（較現價 +47.5%） | n/a | n/a | 目標價明顯高於現價 |
| 股價 vs 52 週高點 | -40.7%（現價 43.65 / 高點 73.56） | 52 週漲幅 +72.6% | n/a | 高點回落 |

## Red flags

- **獲利品質**：FY26 Q3 GAAP 淨利含 gain on sale of business 0.44B；FY25 年度 GAAP 淨利僅 57M，含 impairment 1.62B 與重組 0.46B。以 GAAP 淨利看待 trailing 獲利能力需保守。
- **股利覆蓋（FY25）**：FY25 股利現金支出 796M 高於 FY25 FCF 627M，覆蓋 0.79x。TTM 已回到 4.9x，但需確認是否可持續。
- **商譽與有形資產**：goodwill 23.91B，tangible book value 為負（-2.94B），併購減值風險存在（FY25 已發生 1.62B 減值）。
- **庫存快速累積**：FY26 Q3 inventory 11.82B，YoY +65%，明顯高於營收 +33.7%，需檢視是否為去化問題或 AI 伺服器備貨。
- **內部人集中出售**：12 月 10–11 日 6 位高管合計約 21.5M 美元出售，CEO 於 9–10 月合計出售約 32.2M 美元，6 個月內無公開市場買進。快取未註明是否為 10b5-1 計畫。
- **機構減持**：Elliott（-16.3%）、Capital World（-9.7%）、BofA（-12.4%）季度減持。
- **治理風險分數（info）**：compensationRisk 9、overallRisk 6、shareHolderRightsRisk 6（Yahoo Governance 評分，以 10 為最高風險）。
- **空頭部位**：short interest 50.4M 股，占 float 4.36%。
- **股本稀釋**：SBC TTM 約 795M，買回 TTM 547M，流通股數仍增加 0.74%。
- **快取資料不一致**（需以下游人員留意）：
  - info totalRevenue 46.74B 與季報 TTM 41.87B 相差 4.87B；info EBITDA 8.63B 與季報 TTM 7.01B 相差 1.62B；info netIncomeToCommon 4.32B 與季報普通股淨利 2.68B 相差 1.64B。本報告以季報加總為主要基準，info 數字僅作對照。
  - info trailingEps 3.07 與季報 TTM 淨利 / 股數（約 2.0）不一致，口徑不同。
  - earnings_dates 的 non-GAAP EPS 與季報 GAAP 數字口徑不同，不能直接比較。
  - info 的 next earnings timestamp（2026-11-23）已過期且與 earnings_dates 的 next date（2027-03-02）不一致。
  - analyst opinions 數量：info 為 21，recommendations 為 24。

## 資料缺口

- FY26 Q4（2026-10-31）GAAP 損益表、資產負債表、現金流量表在快取中不存在（DATA_UNAVAILABLE），即使 earnings_dates 已顯示 2026-11-23 的 non-GAAP EPS 1.43 美元。
- FY26 Q3 的 non-GAAP EPS 實際值在 earnings_dates 為空（DATA_UNAVAILABLE）。
- FY25 Q1、Q2 季報在快取中為空值。
- 分部營收、分部獲利、管理層 FY26 / FY27 guidance、AI 伺服器 backlog：快取無資料（DATA_UNAVAILABLE）。
- 個別券商的評等升降紀錄：快取無資料（DATA_UNAVAILABLE）。
- 2026-12-07 內部人 7 筆零價紀錄的性質：DATA_UNAVAILABLE。
- 併購對象（Juniper Networks 推測）與收購金額明細：快取未註明，僅以現金流數字推測。

FUNDAMENTALS REPORT COMPLETE
