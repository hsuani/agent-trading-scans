# Fundamentals — MOD as of 2026-12-23

資料說明：本次 yfinance 即時連線遭 proxy 403 封鎖，全部數字取自 cache（info / fast_info 之 cached_at 為 2026-12-22 13:51–13:55 UTC；財報為 cache 歷史資料）。最新財報季為 2026-09-30（Q2 FY27）。未發現晚於 2026-12-23 的資料；最新一筆內部人交易日期為 2026-12-18。金額單位：USD（B = 十億、M = 百萬）。公司 info 描述稱已於 2026-11 由 Modine Manufacturing 更名為 Modexus Solutions, Inc.，ticker 仍為 MOD，此更名資訊無法以本工具進一步驗證。

## Executive summary
MOD 營收動能強勁：FY26（截至 2026-03-31）營收 3.18B USD、年增 23.1%，TTM 營收 3.63B USD（yfinance revenueGrowth +34.6%）；但獲利品質與現金流明顯轉弱，TTM GAAP 淨利僅 129.8M USD（EPS 2.38，年變動 -32.5%），2026-09-30 單季 OCF 為 -98.5M USD、FCF 為 -140.6M USD，同期總負債由 436.3M（FY26 年底）升至 724.3M USD。財務健康度判定為「可運作但承壓」，估值判定為「偏貴」：trailing P/E 106.1x、EV/EBITDA 28.7x、P/B 10.9x，即使以 adjusted 四季 EPS 合計（5.78）計算，P/E 仍約 43.7x，遠高於估計的板塊中位數；分析師共識為 hold（均值 2.78，6 位），目標均價 264.2 USD 僅較現價 252.4 USD 高 4.7%。以上為基本面判讀，不構成交易建議。

## Revenue & profitability

**營收與成長**（金額單位：USD B）
- 年度營收（Operating Revenue）：FY23 2.30B、FY24 2.41B、FY25 2.58B、FY26 3.18B。
- 3 年 CAGR（FY23→FY26）約 11.5%；2 年 CAGR（FY24→FY26）約 14.9%；FY26 YoY +23.1%。
- 季度趨勢（USD M）：2025-09-30 738.9 → 2025-12-31 805.0 → 2026-03-31 954.4 → 2026-06-30 874.1 → 2026-09-30 994.4。最新季 YoY 約 +34.6%（994.4 / 738.9）。
- 分部營收：工具輸出無分部明細（DATA_UNAVAILABLE）。依 info.longBusinessSummary 之業務描述，業務涵蓋 data center 冷卻（chiller、CRAH、CDU、immersion 等）、powertrain / 車用與電動車電池熱管理、commercial HVAC 與 heat transfer 產品；各分部佔比無法量化。
- Data center 相關營收占比、分部毛利率：DATA_UNAVAILABLE。

**獲利能力**（FY 年度；毛利、營業利益、淨利率皆以 Operating Revenue 為分母）

| 年度 | 毛利率 | 營業利益率（as reported） | 淨利率 | ROE（NI / 期末權益） |
|---|---|---|---|---|
| FY23 | 16.9% | 6.5% | 6.7% | n/a |
| FY24 | 21.8% | 10.0% | 6.7% | n/a |
| FY25 | 24.9% | 11.0% | 7.1% | 20.2% |
| FY26 | 23.0% | 10.8% | 3.8% | 10.2% |

- 毛利率於 FY26 下降 1.9 個百分點；營業利益率幾乎持平；淨利率大幅下滑 3.3 個百分點，主因為非營業項目：FY26 Other Non Operating Income Expenses 為 -119.6M USD（FY25 為 -4.6M）；Special Income Charges -28.6M、Restructuring and M&A 20.6M、Impairment 4.1M。
- 季度毛利率轉弱：2025-09-30 22.3%、2025-12-31 23.1%、2026-03-31 22.5%、2026-06-30 20.8%、2026-09-30 20.7%，最近兩季連續下滑。
- 季度營業利益率：10.9%、12.0%、11.8%、9.0%、10.1%，約落在 9–12% 區間。
- 2025-12-31 季 GAAP 淨利為 -47.4M USD（Other Non Operating -117.0M 為主因），2026-09-30 季淨利 30.0M USD（淨利率 3.0%）。
- TTM（yfinance info）：grossMargins 21.8%、operatingMargins 11.3%、profitMargins 3.6%、returnOnEquity 11.4%、returnOnAssets 9.4%。
- ROIC（估算，NOPAT = EBIT × (1 - 稅率)，IC 取期初期末平均）：FY25 約 16.8%、FY26 約 10.0%；EBIT 取 Yahoo 定義之 218.1M（FY26）與 280.4M（FY25）。
- 利息保障倍數（EBIT / Interest Expense）：FY25 10.6x、FY26 6.9x。
- 盈餘品質提示：FY26 營業利益 371.0M（Operating Income，未扣特殊項目）與 as-reported 342.4M 之間差距，加上 FY26 非營業費用 -119.6M，使淨利明顯低於營業層級。

## Cashflow & balance sheet

**現金流量**（金額單位：USD M）

| 年度 | OCF | Capex | FCF | FCF margin | FCF / NI |
|---|---|---|---|---|---|
| FY23 | 107.5 | 50.7 | 56.8 | 2.5% | 0.37 |
| FY24 | 214.6 | 87.7 | 126.9 | 5.3% | 0.79 |
| FY25 | 213.3 | 84.0 | 129.3 | 5.0% | 0.70 |
| FY26 | 248.7 | 143.3 | 105.4 | 3.3% | 0.87 |

- FY26 OCF / NI = 2.05x，以 OCF 角度現金轉換良好，但 FCF / NI 僅 0.87，未達 0.9 健康門檻；FY26 營運資金吸收 -68.4M（Change in Working Capital）。
- TTM（四季加總）：OCF 162.5M、Capex 172.4M，TTM FCF 為 -9.9M USD。yfinance info 之 freeCashflow 為 -109M USD，與季度加總不一致，已於紅旗列出。
- 最新季（2026-09-30）：OCF -98.5M、Capex -42.1M、FCF -140.6M，為單季大幅現金流出。
- 股票型薪酬（SBC）：FY26 22.1M USD（FY25 26.4M）。

**資產負債表**（金額單位：USD M）

| 項目 | FY25 (2025-03-31) | FY26 (2026-03-31) | 2026-09-30 (最新季) |
|---|---|---|---|
| 現金及約當現金 | 71.6 | 73.5 | 150.6 |
| 總負債 (Total Debt) | 350.8 | 436.3 | 724.3 |
| 淨負債 (Net Debt) | 279.2 | 362.8 | 573.7 |
| 股東權益 | 910.2 | 1194.5 | 1230.8 |
| 流動比率 (Current Ratio) | 1.78 | 1.94 | 2.17 |
| 負債 / 權益 (Total Debt / Equity) | 38.5% | 36.5% | 58.8% |
| 總資產 | 1917.6 | 2674.6 | 3105.7 |
| 商譽 + 無形資產 | 380.6 | 489.1 | n/a |

- 淨負債 / TTM EBITDA：約 1.16x（573.7 / 493.8）；以 FY26 Normalized EBITDA 333.1M 計為 1.09x。
- 2026-09-30 季總負債較 FY26 年底增加 287.9M USD（+66%），淨負債增加 210.9M USD；其中 Other Non Current Liabilities 於 2025-12-31 為 151.1M，於 FY26 Q4（2026-01 至 03 月）跳升至 321.0M，2026-09-30 為 329.8M；此科目的跳升屬非流動負債增加的主要來源，細項需進一步核對。
- 流動比率與速動比率（quickRatio 1.21，TTM）仍在安全區，短期償付能力不構成立即問題。
- FY26 商譽由 233.9M 增至 292.1M，商譽加無形資產由 380.6M 增至 489.1M；FY26 發行債務 829.6M、償還 745.9M。此組合與併購活動一致，但工具未直接揭露併購事件，屬推論（未經確認）。
- 每股淨值（bookValue）23.14 USD，P/B 10.9x。

## Capital allocation & insider signal

**資本配置**
- Capex：FY26 143.3M USD，較 FY25 的 84.0M 增加約 70.6%，佔營收 4.5%；Capex / D&A = 1.8x，屬擴產期投資。
- 股份回購：FY23 9.0M、FY24 17.7M、FY25 30.9M、FY26 7.0M USD，FY26 明顯收縮；2026-06-30 季回購 64.6M USD（季度資料）為最大單季，最新季僅 1.1M。
- 股利：無。dividendYield 為 0，payoutRatio 為 0；fiveYearAvgDividendYield 3.03 為舊資料，不反映現況。
- 流通股數：FY25 年底 52.4M、FY26 年底 52.8M、2026-09-30 為 53.2M（ordinary shares），股本持續微幅擴張（含 SBC 與選擇權行使）。
- 資本配置整體偏向「擴張性投資 + 外部舉債」，而非股東回報。

**內部人交易**（工具輸出共 74 筆，以下依交易日 2026-06-23 至 2026-12-23 統計）
- 公開市場賣出：4,306 股、約 0.78M USD（Brian Jon Agen，2026-09-10，@180.30）。
- 選擇權行使（Conversion of Exercise）：43,921 股（Neil Brinker 38,652 股 @16.73，2026-12-18；Brian Agen 5,269 股，2026-09-10）。行使本身非市場賣出，但 Brinker 於 12-18 行使後未見同日賣出紀錄。
- 獎勵股（Stock Award）：約 7,380 股，多為董事與高階主管之年度授予，無現金成本。
- 公開市場買入：0 筆。
- 6 個月內淨賣出 0.78M USD，佔市值（13.43B USD）約 0.006%，規模極小。
- 緊鄰窗口外的 2026-06-01 至 06-18 有一波集中賣出：約 93,284 股、合計約 27.05M USD（Brian Agen 38,282 股 @284.80–300.04、Eric McGinnis 合計約 39,102 股、Eric Ashleman 15,000 股、Arthur Laszlo 900 股）。該波金額約為市值 0.20%，對 6 個月窗口判讀應列為重要背景。
- 內部人持股比例（heldPercentInsiders）1.96%，持股分散、對股價之利益綁定有限。
- 解讀：窗口內無大額內部人買入，6 月高價賣出後 9 月低價期間僅小額賣出；訊號中性偏謹慎，不構成強烈看空或看多證據。

**機構持股**（major_holders / inst_holders）
- institutionsPercentHeld 100.7%（超過 100%，為資料異常，數值僅供參考）；institutionsCount 749。
- 前幾大：BlackRock 5.31%（-1.45% 變動）、Vanguard（合計約 8.8%）、FMR 3.09%（+55.8% 增持）、Capital Research 2.89%、Paradigm 2.73%。

## Valuation

**估值倍數**（金額單位：USD B；EV 14.15B、市值 13.43B，TTM 基準除非另註）
- Trailing P/E（GAAP，EPS 2.38）：106.1x，受 FY26 非營業費用拖累，參考性低。
- 以 adjusted 四季 EPS 計算（earnings_dates 之 Reported EPS 加總：1.19 + 1.71 + 1.53 + 1.35 = 5.78）：P/E 約 43.7x。
- Forward P/E：23.8x（forwardEps 10.59）。注意：forwardEps 10.59 與季度 EPS 估計（下季 1.28、前次 1.52）換算年化約 5–6 USD 不一致，forward P/E 之可信度低，需視為待核實數字。
- 以季度一致估計年化（1.28 × 4 = 5.12）計算，P/E 約 49x。
- EV/EBITDA：28.7x（TTM EBITDA 493.8M）；以 FY26 Normalized EBITDA 333.1M 計為 42.5x。
- EV/Revenue：3.9x；P/S：3.7x（TTM 營收 3.63B）。
- P/FCF：n/m（TTM FCF 為負）。
- P/B：10.9x。
- 股價區間：52 週高 323.25、低 87.84；50 日均線 157.7、200 日均線 210.4；現價 252.4（fast_info, cached 2026-12-22）。50 日均線遠低於現價與內部人 6 月成交價（280–300），資料內部一致性存疑，需以即時行情核對。
- 乘數 cross-check：EPS 2.38 × 股數 53.2M ≈ 126.6M，與 TTM 淨利 129.8M 相差 2.5%（反映 diluted 股數與四捨五入差異），可接受。
- 分析師共識（6 位）：recommendationKey hold、recommendationMean 2.78（1 = Strong Buy、5 = Sell）；目標價均值 264.2、最高 267.35、最低 250.0，現價 252.4 位於目標區間內，上行空間有限。
- Beta 1.805，波動度高。

## Key catalysts
- 下次財報：2027-02-03（yfinance 標記為 estimate，尚未確認），該季 EPS 估計 1.28 USD。
- 最近一次財報：2026-11-03（2026-09-30 季），adjusted EPS 1.35 vs 估計 1.52，未達預期 11.4%；前一季（2026-07-29）超預期 +20.0%（1.53 vs 1.27）。近四季有三季超預期、一季未達。
- FY27 會計年度結束：2027-03-31。
- 管理層指引（guidance）：DATA_UNAVAILABLE（工具無法取得）。
- 分部營收與各分部成長：DATA_UNAVAILABLE。
- 債務與併購：總負債在 2026-09-30 季快速增加，後續若出現併購交割公告或再融資，將是影響淨負債與 ROE 的關鍵事件。
- 數據中心需求（data center 產品線）與電動車電池熱管理（powertrain / battery thermal）為主要成長敘事，但 info 無量化資料，需由 trader 與 sentiment 團隊交叉確認。

## Red flags
- 現金流惡化：2026-09-30 單季 OCF -98.5M、FCF -140.6M USD；TTM FCF 季度加總為 -9.9M USD，FCF 不足以覆蓋 Capex 擴張。
- 負債快速擴張：總負債一季內由 436.3M 增至 724.3M USD（+66%），淨負債 573.7M USD；利息費用 FY26 為 31.6M USD，且逐年上升。
- 毛利率連續兩季下滑（22.5% → 20.8% → 20.7%），若與數據中心或 powertrain 產品結構變化有關，需追蹤下一季驗證。
- 盈餘品質：FY26 淨利率 3.8%，主因為非營業費用 -119.6M USD 及特殊項目；2025-12-31 季 GAAP 淨損 -47.4M USD；adjusted EPS 與 GAAP 淨利基準差異大，需留意。
- 估值極端：P/E（GAAP）106x、P/B 10.9x、EV/EBITDA 28.7x；即使 adjusted 基準 P/E 約 43.7x，仍遠高於板塊估計值。
- Forward EPS 10.59 與季度 EPS 估計（約 1.28–1.52）不一致，forward P/E 可信度低。
- 資料不一致：info freeCashflow -109M 與季度加總 -9.9M 不符；institutionsPercentHeld 100.7% 超過 100%；50 日均線（157.7）與近期成交價（280–300）明顯不符；應於使用前以即時行情核對。
- 近期財報 miss：2026-11-03 季 EPS 1.35 vs 估計 1.52（-11.4%）。
- 內部人 6 月大額賣出（約 27.05M USD）與 12 月選擇權行使，窗口內無公開市場買入。
- 公司更名（Modexus Solutions）與併購痕跡（商譽增加 +25%、債務發行 829.6M USD）需由 trader 與 news 團隊進一步確認其影響。
- 資料全部來自 cache，即時 Yahoo 介面不可用，財報細項與分部數據有缺漏（DATA_UNAVAILABLE）。

## Metrics table

金額單位：USD B 或 USD M（同表內不混用）；板塊中位數為分析師估計值，非工具輸出。

| 指標 | 最新值 | 年增 (YoY) | 板塊中位數（估計） | 判讀 |
|---|---|---|---|---|
| 營收（FY26，USD B） | 3.18 | +23.1% | 約 +5%（年增） | 優 |
| 營收（TTM，USD B） | 3.63 | +34.6%（info） | 約 +5% | 優 |
| 毛利率（FY26） | 23.0% | -1.9pp | 約 25% | 中性 |
| 毛利率（最新季 2026-09-30） | 20.7% | 較前一季 -0.1pp，較去年同季 -1.6pp | 約 25% | 弱 |
| 營業利益率（FY26，as reported） | 10.8% | -0.2pp | 約 12% | 中性 |
| 淨利率（FY26，USD M 121.5） | 3.8% | -3.3pp | 約 6% | 弱 |
| TTM EPS（GAAP） | 2.38 USD | -32.5%（earningsGrowth） | n/a | 弱 |
| ROE（TTM，info） | 11.4% | FY25 20.2% → FY26 10.2% | 約 13% | 中性 |
| ROIC（FY26，估算） | 約 10.0% | FY25 約 16.8% | 約 10% | 中性 |
| OCF（FY26，USD M） | 248.7 | +16.6% | n/a | 良 |
| FCF（FY26，USD M） | 105.4 | -18.5% | n/a | 中性 |
| FCF margin（FY26） | 3.3% | -1.7pp | 約 6% | 弱 |
| FCF / NI（FY26） | 0.87 | 由 0.70 升至 0.87 | >0.9 健康 | 中性（未達門檻） |
| TTM FCF（季度加總，USD M） | -9.9 | n/a | 正值 | 弱（info 另載 -109M，不一致） |
| 最新季 FCF（2026-09-30，USD M） | -140.6 | n/a | 正值 | 弱 |
| Capex（FY26，USD M） | 143.3（佔營收 4.5%） | +70.6% | 約 4% | 中性（擴產） |
| 總負債（2026-09-30，USD M） | 724.3 | 較 FY26 年底 +66% | n/a | 弱 |
| 淨負債（2026-09-30，USD M） | 573.7 | 較 FY26 年底 +58% | n/a | 弱 |
| 淨負債 / TTM EBITDA | 1.16x | n/a | 約 2.0x | 良 |
| 負債 / 權益（2026-09-30） | 58.8% | FY26 36.5% | 約 60% | 中性 |
| 流動比率（2026-09-30） | 2.17 | FY25 1.78 → FY26 1.94 | 約 1.8 | 良 |
| 利息保障倍數（FY26，EBIT / 利息） | 6.9x | FY25 10.6x | 約 8x | 中性 |
| 股息殖利率 | 0% | n/a | 約 1.5% | 無股息 |
| 回購（FY26，USD M） | 7.0 | FY25 30.9（-77%） | n/a | 弱 |
| 內部人淨買賣（6 個月內，USD M） | 淨賣出 0.78（窗口內） | 窗口外 6 月賣出約 27.05 | 無基準 | 中性偏謹慎 |
| 內部人持股比例 | 1.96% | n/a | n/a | 低 |
| Trailing P/E（GAAP） | 106.1x | n/a | 約 25x | 偏貴 |
| Trailing P/E（adjusted 四季） | 約 43.7x | n/a | 約 25x | 偏貴 |
| Forward P/E | 23.8x（forwardEps 待核實） | n/a | 約 20x | 偏貴 |
| EV/EBITDA（TTM） | 28.7x | n/a | 約 15x | 偏貴 |
| EV/Revenue（TTM） | 3.9x | n/a | 約 2.0x | 偏貴 |
| P/S（TTM） | 3.7x | n/a | 約 2.0x | 偏貴 |
| P/FCF | n/m（FCF 為負） | n/a | 約 20x | n/a |
| P/B | 10.9x | n/a | 約 3x | 偏貴 |
| 分析師共識 | hold（2.78，6 位） | n/a | n/a | 中性 |
| 目標價均值 vs 現價 | 264.2 vs 252.4（+4.7%） | n/a | n/a | 上行有限 |
| Beta | 1.81 | n/a | 約 1.0 | 高波動 |
| 下次財報 | 2027-02-03（estimate） | n/a | n/a | 待確認 |

FUNDAMENTALS REPORT COMPLETE
