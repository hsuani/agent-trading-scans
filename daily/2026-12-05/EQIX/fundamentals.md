# Fundamentals — EQIX as of 2026-12-05

資料說明：價格與 info 欄位來自 yfinance cache（cached_at 2026-12-04 14:42 UTC，價格 1,008.40 USD，為 2026-12-04 的最新可得報價，早於 as-of 日期 2026-12-05，未出現 as-of 之後的資料）。財報為年度（FY2022–FY2025）與季度（至 2026-09-30）。單位：USD 一律以 B（十億美元）或 M（百萬美元）表示；股數以 M 表示；每股數字以 USD 表示。本報告未使用台幣或韓圜，因此不涉及 億 換算。

## Executive summary
Equinix（EQIX）營收與獲利穩定成長，TTM 營收約 10.06B USD、TTM 淨利約 1.65B USD，但財務結構正在轉弱：資本支出快速擴張（FY2025 capex 4.31B USD，年增 40.6%）導致 TTM 自由現金流（OCF 減 capex）為負值約 -1.66B USD，總負債一年內增加約 25.9% 至 26.41B USD，淨負債 / EBITDA 約 4.9x。估值以 GAAP 指標看偏高（trailing P/E 60.6x、EV/EBITDA 26.6x），但以 REIT 常用的 P/FFO 代理指標計算約 25.9x，且分析師共識評等偏多（recommendationMean 1.47，32 位分析師）；本報告不給交易建議，僅陳述財務健康與估值事實。

## Revenue & profitability

**營收與成長**
- 年度營收（Total Revenue）：FY2022 7.263B、FY2023 8.188B、FY2024 8.748B、FY2025 9.217B USD。
- 3 年 CAGR（FY2022–FY2025）約 8.3%；FY2025 YoY 約 +5.4%。
- 季度營收：Q3'25 2.316B → Q3'26 2.571B，YoY 約 +11.0%。Q4'25 2.420B、Q1'26 2.444B、Q2'26 2.625B、Q3'26 2.571B，TTM 約 10.06B（yahoo info totalRevenue 為 10.147B，兩者差異約 0.9%，本報告以季度加總為準並標註）。
- yahoo info revenueGrowth 為 10.4%，與季度 YoY 趨勢（約 11%）一致，顯示成長在 2026 年加速。
- 業務組成：info 僅提供概述文字，未提供分部營收（例如 interconnection 與 colocation 的拆分）；本報告無法計算分部 mix，標註為缺口。

**獲利能力（年度，以營業收入為分母計算）**

| 年度 | 毛利率 (Gross) | 營業利益率 (Operating) | 淨利率 (Net) |
|---|---|---|---|
| FY2022 | 48.4% | 16.9% | 9.7% |
| FY2023 | 48.4% | 17.7% | 11.8% |
| FY2024 | 48.9% | 18.6% | 9.3% |
| FY2025 | 51.1% | 21.3% | 14.6% |

- FY2025 Normalized EBITDA 4.218B USD（45.8% margin）；EBITDA 4.101B USD。
- 淨利 FY2025 為 1.350B USD（FY2024 為 0.815B，因 FY2024 有 0.233B 資產減損與 0.312B 特殊項目）。特殊項目 FY2025 為 -0.117B USD，較小。
- TTM 淨利率約 16.4%（1.648B / 10.06B），yahoo profitMargins 為 16.24%。
- ROE（yahoo）11.45%。
- ROIC（本報告估算）：NOPAT ≈ EBIT 2.035B × (1 - 稅率 10.6%) ≈ 1.82B；Q4'25 invested capital 33.07B，ROIC 約 5.5%。以 REIT 資本成本估計約 6–7%（估計值）計算，ROIC 尚未明顯超過資本成本，此為本報告估計，非工具直接提供。

**FFO / AFFO（REIT 指標）**
- 工具未直接提供 FFO 或 AFFO 欄位（yahoo info 與 yfinance 財報皆無）。標註為資料缺口。
- 本報告以簡易 FFO 代理計算：TTM 淨利 1.648B + TTM 折舊攤銷 2.200B（Q4'25 至 Q3'26 之 reconciled D&A 加總）= 約 3.85B USD；除以流通股數 98.99M 股，每股約 38.9 USD。此為約略值：NAREIT 定義會排除非房地產折舊與處分利益的影響，本代理未做調整。
- AFFO 無法可靠計算（缺 recurring capex 與 straight-line rent 等調整項），標註 n/a。
- 以此 FFO 代理計算的 P/FFO 約 25.9x（1,008.40 / 38.9）。

## Cashflow & balance sheet

**現金流（年度）**

| 項目 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| 營業現金流 OCF (B USD) | 2.963 | 3.217 | 3.249 | 3.911 |
| 資本支出 capex (B USD) | 2.278 | 2.781 | 3.066 | 4.311 |
| OCF − capex (B USD) | 0.685 | 0.436 | 0.183 | -0.400 |

- FY2025 OCF 年增 20.4%，但 capex 年增 40.6%，自由現金流轉為負值。
- TTM（Q4'25–Q3'26）：OCF 4.171B、capex 5.828B、OCF − capex 約 -1.66B USD。
- FCF margin（TTM）約 -16.5%；FY2025 約 -4.3%。
- FCF / NI：TTM 約 -1.0x（以 OCF − capex 計）；以 yahoo freeCashflow 3.18B 計則為 1.93x。兩者差異極大，yahoo 定義與財報現金流表不一致，本報告以財報現金流表為準，該 0.9 門檻在本期不達標。
- OCF / NI（TTM）約 2.5x，顯示 NI 偏保守（主因 D&A 龐大）。
- SBC（FY2025）0.498B USD，約佔營收 5.4%。

**資產負債表（Q3'26，2026-09-30）**
- 總資產 44.45B USD；總負債 29.89B；股東權益 14.54B USD。
- 總負債（Total Debt，含資本租賃 3.76B）26.41B USD，較 Q3'25 的 20.98B 增加約 25.9%。
- 現金與短期投資 3.60B USD（現金及約當 2.36B + 短期投資 1.24B）。
- 淨負債：本報告計算 26.41 − 3.60 = 22.81B USD；工具 Net Debt 欄位為 20.29B USD，兩者差異約 2.5B，本報告以自算為主並標註。
- 淨負債 / EBITDA（TTM EBITDA 4.69B，yahoo ebitda）約 4.9x。
- Debt / Equity：約 181.7%（26.41 / 14.54）；yahoo 為 181.5%，一致。
- Current ratio：Q3'26 自算 1.29x（流動資產 5.76 / 流動負債 4.45）；yahoo currentRatio 為 1.04，兩者不一致，本報告以季度資產負債表為準。
- 利息保障倍數（TTM）：營業利益 2.41B / 利息支出 0.60B ≈ 4.0x。
- 商譽與無形資產 7.02B USD（佔總資產約 15.8%）；tangible book value 7.52B USD。
- 美元計價負債以長期債為主（Long Term Debt 20.98B）；短期債 1.67B。債務到期結構與利率組合 n/a（工具未提供）。

## Capital allocation & insider signal

**資本配置**
- 資本支出：FY2022–FY2025 由 2.28B 增至 4.31B USD，capex / 營收由 31.4% 升至 46.8%。TTM capex 5.83B，佔 TTM 營收約 58%。
- 併購：FY2025 purchase of business 0.311B（季度 Q3'26 達 0.889B）。
- 股息：FY2025 股息支付 1.856B USD（FY2024 1.643B，年增 13.0%）；目前 dividendRate 20.64 USD/股，殖利率 2.03%（yahoo dividendYield）。5 年平均殖利率 1.89%。
- 股息覆蓋率：淨利 / 股息 FY2025 = 0.73x；OCF / 股息 FY2025 = 2.11x；OCF − capex / 股息為負。yahoo payoutRatio 為 1.21x。REIT 常以 AFFO 衡量覆蓋率，因 AFFO 不可得，此處以 GAAP 淨利與 OCF 替代。
- 回購：無。現金流表未顯示 buyback。
- 股權發行：FY2024 發行股票 1.673B USD（約為增發），FY2025 僅 0.099B。流通股數 98.99M 股，較季度 98M 小幅增加（ESPP 與選擇權）。近期擴張主要依賴債務融資（Q3'26 發行債務 2.98B USD）。

**內部人交易（最近 6 個月，2026-06-04 至 2026-12-04）**
- 共 13 筆申報紀錄，其中 10 筆為公開市場出售（Sale），合計約 9,062 股、約 9.47M USD；另 3 筆為無價格紀錄（Stock Gift 或類似形式，無金額）。
- 買進（Purchase）：0 筆，0 股，0 USD。
- 主要出售人：Kurt Pletcher（Officer）、Michael Shane Paladin（Officer）、Christopher B. Paisley（Director，間接持有）、Brandi Galvin Morandi（Officer）、F. Abdel Raouf（Officer）。
- 出售金額占市值比例：9.47M / 99.82B ≈ 0.01%，規模小；但方向一致為淨出售，且無買進。
- 全期間（2025-02 至 2026-12）內部人 Sale 共 80 筆，合計約 74.7M USD，同樣無買進紀錄。
- 內部人持股比例（heldPercentInsiders）0.29%，持股集中度低。
- 解讀：內部人淨出售屬常見的股權激勵變現，規模不大，不構成強烈負面訊號，但也無正向加碼訊號。

**股東結構（major_holders / inst_holders，截至 2026-09-30）**
- BlackRock 10.96%（10.82M 股，季度減持 -5.5%）；Vanguard 兩個實體合計約 12.8%；State Street 6.21%；FMR 3.09%。
- 機構持股（工具欄位）為 100.9%，超過 100%，屬資料異常（可能含重複計算），以前五大持有人數據為準。
- 空單：sharesShort 1.61M 股，佔浮動股比 1.86%，short ratio 2.35 天，空方壓力低。

## Valuation

| 指標 | 數值 | 說明 |
|---|---|---|
| 價格 | 1,008.40 USD | cache 2026-12-04，較前收 -0.83% |
| 市值 | 99.82B USD | yahoo marketCap |
| 企業價值 EV | 124.72B USD | yahoo enterpriseValue |
| Trailing P/E | 60.6x | EPS TTM 16.65 USD，GAAP 口徑受 D&A 影響偏高 |
| Forward P/E | 48.7x | 共識 forward EPS 20.70 USD |
| P/FFO（代理） | 約 25.9x | 本報告自算，TTM FFO 代理約 38.9 USD/股 |
| EV/EBITDA | 26.6x | yahoo enterpriseToEbitda，EBITDA 4.69B USD |
| P/S（TTM） | 9.8x | yahoo priceToSalesTrailing12Months |
| P/FCF | n/m | OCF − capex 為負；yahoo FCF 口徑下約 31.4x |
| P/B | 6.9x | bookValue 146.86 USD/股 |
| PEG | 2.12 | yahoo pegRatio |

- 與 sector 比較：工具未提供同業中位數，以下為估計（非工具數據）：Real Estate 板塊 trailing P/E 中位數約 35–40x（估計）；data-center REIT 同業 EV/EBITDA 約 20–25x（估計）；P/FFO 約 20–25x（估計）；殖利率約 3–4%（估計）。以此估計，EQIX 在 GAAP 與 EV/EBITDA 上偏貴，在 P/FFO 上略高於同業區間，但並未極端。
- 分析師共識（工具數據）：目標價均值 1,234.88 USD、中位數 1,230 USD、最高 1,380 USD、最低 1,100 USD；32 位分析師，recommendationMean 1.47（strong_buy）。目前股價至均值目標價差距約 +22%。此為分析師共識數據，本報告不做交易建議。
- 股價位置：52 週區間 724.71–1,128.68 USD，現價距 52 週高點 -10.7%；50 日均線 1,012.34、200 日均線 1,031.48，現價略低於 200 日均線（-2.2%）。52 週漲幅 +37.1%，跑贏 S&P 500 同期 +7.8%。Beta 0.965。

## Key catalysts
- 下次財報：工具標示為估計日期 2027-02-10（EPS 估計 4.29 USD，isEarningsDateEstimate = True）。FY2026 年報將於 2027 年初公布，屆時市場會聚焦 2027 年展望與 capex 指引。
- 最近一季（2026-10-28，Q3'26）：EPS 實際 5.22 USD，較估計 3.96 USD 高 31.9%；季度淨利 0.489B USD，年增約 31%（對照 Q3'25 0.374B）。
- 近 5 季 EPS 驚喜：Oct-25 +13.2%、Feb-26 -13.0%、Apr-26 -3.8%、Jul-26 +6.3%、Oct-26 +31.9%。2026 年前三季落後與超預期交錯，盈餘波動大。
- 股息：除息日 2026-11-18，發放日約 2026-12-16（依 yahoo timestamp 換算）。
- 資本支出與融資：FY2025 capex 4.31B USD，TTM 5.83B；後續債務發行規模與利率環境將影響 FCF 轉正時點。工具未提供公司 2027 年 capex 或 AFFO 指引，僅能依季度趨勢推估。
- 分部與營運指標（如 xScale、interconnection 收入、功耗容量、AI 相關需求）工具未提供，標註為資料缺口，需由其他來源補充。

## Metrics table

所有金額以 B USD 表示（數值來自工具，部分為本報告計算）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| Revenue（FY2025，B USD） | 9.22 | +5.4% | n/a | 穩定成長 |
| Revenue TTM（B USD，季度加總） | 10.06 | 季度 Q3 YoY +11.0% | n/a | 成長加速 |
| Revenue 3Y CAGR（FY22–25） | 8.3% | — | n/a | 中高單位數成長 |
| Gross margin（FY2025） | 51.1% | +2.2 pp（vs 48.9%） | n/a（REIT 不以毛利為核心） | 改善 |
| Operating margin（FY2025） | 21.3% | +2.7 pp（vs 18.6%） | n/a | 改善 |
| Net margin（FY2025） | 14.6% | +5.3 pp（vs 9.3%） | n/a | 改善，但受特殊項目影響 |
| Net margin TTM | 16.4% | — | n/a | 良好 |
| ROE（yahoo） | 11.45% | — | 約 8–10%（估計） | 略優於同業（估計） |
| ROIC（自算，約略） | 約 5.5% | — | 約 6–7%（估計 WACC） | 尚未明顯超過資本成本 |
| FFO 代理 TTM（B USD / 每股 USD） | 3.85 / 約 38.9 | — | n/a | 工具缺 FFO，為代理值 |
| AFFO | n/a | n/a | n/a | 資料缺口 |
| OCF（FY2025，B USD） | 3.91 | +20.4% | n/a | 成長良好 |
| Capex（FY2025，B USD） | 4.31 | +40.6% | n/a | 擴張中，壓縮 FCF |
| OCF − capex（TTM，B USD） | -1.66 | — | n/a | 負值，需外部融資 |
| FCF / NI（TTM，財報口徑） | 約 -1.0x | — | 約 0.9x 以上為健康 | 不達標 |
| Total debt（Q3'26，B USD） | 26.41 | +25.9% | n/a | 快速增加 |
| Net debt（自算，B USD） | 22.81 | 約 +34%（以工具 net debt 計） | n/a | 上升 |
| Net debt / EBITDA | 約 4.9x | — | 約 5–6x（REIT 估計） | 中等偏高，尚可接受 |
| Debt / Equity | 181.7% | — | 約 150–200%（REIT 估計） | 與同業相當 |
| Current ratio（Q3'26，自算） | 1.29x | — | 約 1.0x（估計） | 流動性足夠 |
| Interest coverage（TTM） | 約 4.0x | — | n/a | 可接受 |
| Dividend（FY2025，B USD） | 1.86 | +13.0% | n/a | 增長 |
| Dividend yield | 2.03% | — | 約 3–4%（估計） | 偏低於同業（估計） |
| NI / 股息（FY2025） | 0.73x | — | n/a | 不足，需 FFO / AFFO 驗證 |
| OCF / 股息（FY2025） | 2.11x | — | n/a | 覆蓋 |
| Trailing P/E | 60.6x | — | 約 35–40x（估計） | 偏貴（GAAP 口徑） |
| Forward P/E | 48.7x | — | 約 30–35x（估計） | 偏貴 |
| P/FFO（代理） | 約 25.9x | — | 約 20–25x（估計） | 略高於同業（估計） |
| EV/EBITDA | 26.6x | — | 約 20–25x（估計） | 偏貴 |
| P/S（TTM） | 9.8x | — | 約 6x（估計） | 偏高 |
| P/FCF | n/m（yahoo 口徑約 31.4x） | — | n/a | 無法定價 |
| 內部人 6 個月淨買賣 | 淨賣 約 9.47M USD，0 筆買進 | — | — | 0.01% 市值，訊號弱，偏中性 |
| 分析師目標價均值 | 1,234.88 USD（約 +22%） | — | n/a | 共識偏多 |

## Red flags
- 自由現金流為負：TTM OCF − capex 約 -1.66B USD，FY2025 capex 年增 40.6%，擴張依賴債務；如 capex 不能轉為 FFO / AFFO 成長，財務壓力會擴大。
- 負債快速增加：總負債 YoY +25.9%（至 26.41B USD），淨負債 / EBITDA 約 4.9x，利息支出 FY2025 增至 0.527B USD（YoY +15.3%）。
- 股利覆蓋不足（以 GAAP 計）：NI / 股息 FY2025 為 0.73x，yahoo payoutRatio 1.21x；若無 AFFO 覆蓋，股息可持續性需要進一步驗證。
- 估值偏高（GAAP 口徑）：trailing P/E 60.6x、EV/EBITDA 26.6x、P/S 9.8x，對利率或成長放緩敏感。
- 內部人持續淨出售：6 個月 10 筆出售、0 筆買進（金額小，但方向一致）。
- 盈餘波動：近 5 季 EPS 驚喜在 -13% 至 +32% 之間，波動大。
- 資料一致性問題（需下游注意）：
  - yahoo freeCashflow 3.18B USD 與財報 OCF − capex 約 -1.66B USD 相差極大，本報告以財報為準。
  - yahoo Net Debt 20.29B USD 與自算 22.81B USD 不同。
  - yahoo currentRatio 1.04 與自算 1.29 不同。
  - yahoo totalRevenue TTM 10.15B USD 與季度加總 10.06B USD 不同。
  - 機構持股 100.9%（超過 100%），allTimeLow 2.0 USD（分割調整前後不一致），均屬資料異常。
  - FFO / AFFO 工具完全缺漏，P/FFO 為本報告代理計算，不可視為正式數據。
- 資料缺口：分部營收、債務到期結構、利率組合、同業中位數、公司官方 AFFO 與 capex 指引均未取得，相關結論為估計或 n/a。

FUNDAMENTALS REPORT COMPLETE
