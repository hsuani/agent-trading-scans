# Fundamentals — IRM (Iron Mountain Inc.) as of 2026-12-19

> 資料說明：yfinance 即時來源失敗，全部數據為 repo cache（info cached_at 2026-12-18T12:31，fast_info cached_at 2026-12-18T12:27）。價格為 2026-12-18 快取值 111.31 USD，非 2026-12-19 收盤。最新財報為 2026-09-30 季（Q3'26，報告日 2026-11-05）。內部人交易最晚為 2026-12-01。無 2026-12-19 之後的實際數據。單位：USD，以 B（十億）與 M（百萬）標示；全文不使用其他貨幣單位。

## Executive summary

IRM 營收仍維持雙位數成長（FY25 +12.2%，Q3'26 YoY +13.5%），調整後每季 EPS 連續四季年增 18–40%，成長動能明確；但 GAAP 淨利率僅 5.9%（TTM），FY25 自由現金流為 -1.01B USD，股東權益已轉負（Q3'26 -1.39B USD），淨負債/EBITDA 約 6.7x，流動比率 0.56，在財務體質上屬於「高槓桿、以舉債支撐資本支出與股利」的結構。估值端 forward P/E 41.0x、EV/EBITDA 20.4x、trailing P/E 71.4x，明顯高於一般 REIT 估計區間，且股利殖利率 3.57% 對 GAAP 盈餘的覆蓋率不足（payout 約 221%）；本報告僅描述財務狀態與估值位置，不提供交易建議。

## Revenue & profitability

**營收與成長（USD B）**
- FY22 5.10B → FY23 5.48B → FY24 6.15B → FY25 6.90B。FY25 YoY +12.2%，FY22–FY25 CAGR 約 10.6%（3 年；FY21 資料為 null，無法計算 5 年 CAGR）。
- TTM 營收 7.80B USD（與 info.totalRevenue 7,798,994,944 核對一致，為 Q4'25–Q3'26 四季加總）。
- Q3'26 營收 1.99B USD，YoY +13.5%（Q3'25 為 1.75B）。Q2'26 為 2.03B、Q1'26 為 1.94B、Q4'25 為 1.84B。
- 分部營收拆分（records management / data centers / asset lifecycle / digital solutions）：**DATA_UNAVAILABLE**。info 只提供業務描述與 Global Operations / Data Centers & ALM 管理層職稱，未提供分部金額。data center 成長的間接證據為資本支出快速增加（見下節），但無法量化營收占比。

**毛利、營業利益、淨利率趨勢（以 yfinance 報表計算）**

| 年度 | 營收 (B) | 毛利率 | 營業利益率 (as reported) | 淨利率 |
|---|---|---|---|---|
| FY22 | 5.10 | 57.1% | 20.6% | 10.9% |
| FY23 | 5.48 | 57.0% | 16.8% | 3.4% |
| FY24 | 6.15 | 56.2% | 16.4% | 2.9% |
| FY25 | 6.90 | 55.4% | 16.9% | 2.1% |
| TTM (Q3'26) | 7.80 | 53.9% | 19.5% | 5.9% |

- 毛利率由 FY22 57.1% 逐年下滑至 FY25 55.4%，TTM 53.9%，成本端（Cost of Revenue）增速快於營收，需留意。
- 淨利率自 FY22 10.9% 大幅下滑至 FY25 2.1%，主因利息費用快速上升（FY25 利息費用 846.5M USD，FY22 為 496.3M USD）與 FY25 非營業/特殊項目（Total Unusual Items -359.5M USD）。TTM 淨利率回升至 5.9%。
- Q3'26 毛利率 53.4%，as reported 營業利益率 20.6%。

**ROE / ROIC**
- ROE：**n/a**。股東權益為負（FY25 -981.0M USD，Q3'26 -1,388.2M USD），ROE 無經濟意義。
- ROIC（粗估）：FY25 NOPAT = 營業利益 1,163.8M × (1 - 27.9% 稅率) ≈ 839M；除以 FY25 invested capital 15,451M USD，約 **5.4%**。此為本報告自行計算，非工具直接輸出。

**Non-GAAP 盈餘與 EPS 趨勢（earnings_dates 報告 EPS）**
- Q4'25 0.61（YoY +22%，對 Q4'24 0.50）；Q1'26 0.60（+40%，對 0.43）；Q2'26 0.60（+25%，對 0.48）；Q3'26 0.64（+18.5%，對 0.54）。
- 上述 EPS 口徑明顯高於 GAAP 每股盈餘（Q3'26 淨利 124.1M USD ÷ 約 297.6M 股 ≈ 0.42），推測為調整後口徑（或 FFO 類口徑），需以公司新聞稿確認。本報告以「報告 EPS」稱之。
- 報告 EPS 四季合計 2.45；Q3'26 實際超預期 +4.6%（估 0.61，實際 0.64）。

**REIT 專項指標**
- **FFO / AFFO（官方數字）：DATA_UNAVAILABLE**。yfinance 不提供 NAREIT FFO 或公司定義之 AFFO。
- FFO 粗估（僅供參考，非官方）：以 FY25 NI 144.6M + Depreciation 730.9M − 出售 PPE 利益 24.6M = 850.8M，除以期末普通股 295.8M 股，約 **2.88 USD/股**；若改用 total D&A 1,057.2M（含無形資產攤銷），約 **3.98 USD/股**。兩者為下限與上限粗估，因未扣除非不動產折舊與無形資產攤銷之拆分，無法精確對應公司定義。
- 以上粗估對應 P/FFO 約 28x（上限）至 39x（下限）。
- **Occupancy / utilization：DATA_UNAVAILABLE**。
- **Same-store growth（同店成長）：DATA_UNAVAILABLE**。
- **Leasing / storage rental 收入細項：DATA_UNAVAILABLE**。

## Cashflow & balance sheet

**現金流（USD B）**

| 項目 | FY23 | FY24 | FY25 | TTM (Q3'26) |
|---|---|---|---|---|
| 營業現金流 (OCF) | 1.11 | 1.20 | 1.34 | 1.70 |
| 資本支出 (Capex) | -1.35 | -1.85 | -2.35 | -2.34 (季度加總) |
| 自由現金流 (FCF = OCF − Capex) | -0.23 | -0.66 | -1.01 | -0.63 (季度加總，見註 1) |
| 股利支付 | -0.74 | -0.79 | -0.92 | -1.02 |

- FCF margin：FY25 -14.6%（-1.01 / 6.90），TTM 約 -8.1%。
- FCF / NI：FY25 與 TTM 均為負值，比率無意義（FCF 為負）。
- OCF 持續成長：FY25 +12.0% YoY，TTM 1.70B（與 info.operatingCashflow 1,703,632,000 核對一致）。
- 註 1：info.freeCashflow 為 -451.7M，與季度 FCF 加總（-632.3M）不一致，本報告以季度 OCF 減季度 Capex 計算之 -632.3M 為準。
- Capex 占營收 FY25 34.0%，FY23–FY25 CAGR 約 32%，FY25 YoY +26.6%。資本支出與 data center 擴張高度相關（推論，需公司揭露確認）。
- 資本支出/折舊比約 2.2x（FY25：2,347 / 1,057），表示資產基礎仍在大幅擴張。

**資產負債表（USD B）**

| 項目 | FY24 | FY25 | Q3'25 | Q3'26 |
|---|---|---|---|---|
| 現金 | 0.16 | 0.16 | 0.20 | 0.19 |
| 總負債（含租賃，Yahoo Total Debt） | 16.37 | 19.05 | 18.48 | 20.16 |
| 淨負債（Yahoo Net Debt，不含資本租賃） | 13.56 | 16.27 | 16.00 | 17.78 |
| 股東權益（Stockholders Equity） | -0.50 | -0.98 | -0.88 | -1.39 |
| 有形帳面價值（Tangible Book） | -6.86 | -7.54 | -7.41 | -7.88 |
| 流動比率 | 0.55 | 0.74 | 0.66 | 0.56 |

- **淨負債 / EBITDA**：Q3'26 淨負債 17.78B ÷ info EBITDA TTM 2.64B ≈ **6.7x**（含資本租賃之總負債 20.16B 則約 7.6x）。
- **利息保障倍數**：TTM as-reported 營業利益 1.52B ÷ TTM 利息費用 0.90B ≈ **1.7x**（FY25 約 1.4x）。
- **Debt / Equity**：n/a（股東權益為負）。
- **流動性**：流動比率 0.56（流動資產 2.10B ÷ 流動負債 3.79B），營運資金 -1.69B USD。現金僅 0.19B USD。Q3'26 短期債務由 Q2'26 的 0.22B 跳升至 **1.23B USD**，需留意再融資與到期結構。
- **債務到期時程**：**DATA_UNAVAILABLE**（需查 10-K/10-Q 附註）。
- 資本租賃負債 Q3'26 為 2.19B USD（Yahoo 將其計入 Total Debt 但不計入 Net Debt）。
- Q2'26 單季債務發行 6.96B USD、償還 6.75B USD，屬大規模再融資操作。

## Capital allocation & insider signal

**資本配置**
- **股利**：info dividendRate 3.97 USD/年（季股利 0.993），dividendYield 3.57%，5 年平均殖利率 3.43%。最近除息日 2026-12-15（早於 as-of 日期）。
- **股利覆蓋率（多種口徑）**：
  - 以 GAAP TTM EPS 1.56 計 payout 約 **221%**（info.payoutRatio 2.2588）。
  - 以報告 EPS TTM 2.45 計約 **162%**；以 forward EPS 2.72 計約 **146%**。
  - 以 TTM OCF 計，股利支付 1.02B ÷ OCF 1.70B ≈ **60%**（OCF 未扣 Capex）。
  - 以 TTM FCF 計為**負值，未覆蓋**，股利由舉債與資本市場融資支應。FY25 融資現金流 +1.27B USD，淨長期債務發行 +2.38B USD。
- **買回**：現金流量表未見 repurchase 項目，視為無或未揭露（**資料缺口**）。
- **股本稀釋**：股數由 FY22 290.8M 增至 FY25 295.8M（CAGR 約 0.6%），Q3'26 為 297.8M。
- **併購**：FY25 收購支出 144.8M USD，FY24 為 188.2M USD，規模偏小。

**內部人交易（2026-06-19 至 2026-12-18，約 6 個月）**
- 公開市場賣出（Sale）合計 **290,683 股，約 33.2M USD**，占市值 33.15B 約 **0.10%**，規模小。
- 公開市場買入：**無**（期間內）。
- 主要賣方：CEO William Meaney 於 7/1、8/7、9/1、10/1、11/6、12/1 每月各賣出 38,474 股（合計 230,844 股，約 26.2M USD），且每次伴隨 38,474 股以 37.00 USD 行使選擇權（Conversion of Exercise of derivative security）。此模式符合排程性質（疑似 10b5-1 計畫，未經公司文件確認）。
- 其他賣方：Mark Kidd（合計 28,000 股，約 3.2M USD）、Greg McIntosh（合計 31,839 股，約 3.8M USD）。Walter Rakowich 於 11/12 有 5,000 股贈與（Stock Gift，無對價）。
- 內部人持股 0.87%（heldPercentInsiders），機構持股 88.1%。
- 解讀：賣出以選擇權行使後出售為主，金額占比低；但缺乏任何公開市場買入，且 CEO 持續性出售，屬偏負面的內部人訊號。

## Valuation

- 現價 111.31 USD（2026-12-18 快取）；市值 33.15B USD；企業價值 EV 53.84B USD（EV 組成：市值 + 總負債含租賃 − 現金 + 少數股東權益約 0.39B）。
- 52 週區間 78.23–134.68 USD；50 日均線 110.15，200 日均線 116.60（現價低於 200 日均線約 4.5%）。Beta 1.22。
- 本益比：
  - Trailing P/E（GAAP-based info）**71.4x**。
  - Trailing P/E（報告 EPS TTM 2.45 口徑）**45.4x**。
  - Forward P/E **41.0x**（forward EPS 2.72）。
  - PEG 22.3（成長率口徑，參考性低）。
- EV/EBITDA（info EBITDA TTM 2.64B）：**20.4x**；EV/Revenue 6.9x。
- P/S（trailing）：**4.25x**。
- P/OCF：**19.5x**（33.15B ÷ TTM OCF 1.70B）。
- P/FCF：**n/m**（FCF 為負）。
- P/FFO（粗估，見上節）：約 28x–39x。
- P/B：n/m（股東權益為負，info priceToBook -23.9 無意義）。
- 分析師共識：目標均價 137.83 USD（12 位分析師；高 155.0 / 低 124.0），較現價 +23.8%；recommendationKey 為 buy。此為外部共識，僅供參考。
- **同業中位數**：本節無工具提供之產業中位數。以下為估計值（非工具輸出，僅供粗略對照）：特殊型 REIT EV/EBITDA 約 18–22x，P/FFO 約 15–20x，股利殖利率約 4–5%，淨負債/EBITDA 約 5–6x，利息保障 2–3x。IRM 在 EV/EBITDA 位於估計區間內偏高端，在 P/FFO 偏高，在槓桿與利息保障則落在偏弱區間。

## Key catalysts

- **下次財報**：Yahoo 估計 2027-02-11（時間為估計，`isEarningsDateEstimate` 口徑）。下一季 EPS 估計 0.69，對應 Q4'25 實際 0.61 為 YoY +13%。
- **近期財報**：2026-11-05 Q3'26 報告 EPS 0.64，超出估計 0.61（+4.6%）；營收 1.99B USD，YoY +13.5%。
- **公司指引（guidance）**：**DATA_UNAVAILABLE**（工具未提供，需取自公司新聞稿）。
- **股利**：最近除息日 2026-12-15，已於 as-of 日期前；下一次除息日未知。
- **data center 擴張**：資本支出持續放大（FY25 2.35B USD，TTM 2.34B USD），為後續營收與 AFFO 成長的主要驅動假設，但需確認 data center 在資本支出中的占比與投產時程（**DATA_UNAVAILABLE**）。
- **再融資**：Q3'26 短期債務 1.23B USD，需追蹤後續借款與到期展期情況。
- **分析師目標價**：12 位分析師目標均價 137.83 USD，後續上修或下修會影響市場預期。

## Metrics table

單位：營收與現金流為 USD B；市值與 EV 為 USD B；比率與每股數字為原單位。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 7.80 | Q3'26 +13.5% / FY25 +12.2% | 約 5–8%（估計） | 成長強於估計同業 |
| 毛利率 TTM | 53.9% | FY25 55.4% (FY24 56.2%) | n/a | 小幅下滑 |
| 營業利益率 as reported TTM | 19.5% | FY25 16.9% (FY24 16.4%) | n/a | 回升 |
| 淨利率 TTM | 5.9% | FY25 2.1% (FY24 2.9%) | n/a | 偏弱，但回升中 |
| ROE | n/a | n/a | n/a | 不適用（股東權益為負） |
| ROIC（FY25 粗估） | 5.4% | n/a | 估計 5–7% | 偏低 |
| 報告 EPS 季度 (Q3'26) | 0.64 | +18.5% | n/a | 強 |
| FFO/AFFO per share（官方） | DATA_UNAVAILABLE | n/a | n/a | 無法驗證 |
| FFO 粗估 per share (FY25) | 2.88–3.98 | n/a | n/a | 僅供參考 |
| OCF TTM (USD B) | 1.70 | FY25 +12.0% | n/a | 正向 |
| FCF TTM (USD B) | -0.63 | FY25 -1.01 (FY24 -0.66) | n/a | 負，惡化 |
| FCF / NI | n/m（FCF 為負） | n/a | 估計 ≥ 0.9 為健康 | 不健康 |
| Capex FY25 (USD B) | 2.35 | +26.6% | n/a | 高速擴張 |
| 淨負債 Q3'26 (USD B，不含租賃) | 17.78 | 較 Q3'25 +11.2% | n/a | 持續增加 |
| 淨負債 / EBITDA | 6.7x | n/a | 估計 5–6x | 偏高 |
| 利息保障 (TTM 營業利益/利息) | 1.7x | FY25 1.4x | 估計 2–3x | 偏弱 |
| 流動比率 | 0.56x | 較 Q3'25 0.66x | 估計 ≥1.0x | 偏弱 |
| Debt / Equity | n/a | n/a | n/a | 不適用（權益為負） |
| 股東權益 Q3'26 (USD B) | -1.39 | 較 Q3'25 -0.88 | n/a | 惡化 |
| 短期債務 Q3'26 (USD B) | 1.23 | 較 Q2'26 0.22 | n/a | 需留意 |
| 股利殖利率 | 3.57% | 5 年平均 3.43% | 估計 4–5% | 中性偏低 |
| 股利 payout（GAAP TTM EPS） | 221% | n/a | 估計 ≤ 80% | 覆蓋不足 |
| 股利 / TTM OCF | 60% | n/a | n/a | 可接受 |
| 股利 / FCF | 未覆蓋（FCF 為負） | n/a | n/a | 偏弱 |
| 股數 Q3'26 (M) | 297.8 | 年內 +0.7%（自 YE25） | n/a | 稀釋溫和 |
| Trailing P/E（GAAP-based） | 71.4x | n/a | n/a | 偏高 |
| Forward P/E | 41.0x | n/a | 估計 20–30x（REIT 粗估） | 偏高 |
| EV/EBITDA (TTM) | 20.4x | n/a | 估計 18–22x | 中高端 |
| P/S (TTM) | 4.25x | n/a | n/a | 偏高 |
| P/OCF (TTM) | 19.5x | n/a | n/a | 中性 |
| P/FFO 粗估 | 28x–39x | n/a | 估計 15–20x | 偏高 |
| 內部人 6 個月淨買入 | 淨賣出 290.7k 股，約 33.2M USD | n/a | n/a | 偏負面（無買入） |
| 分析師目標均價 | 137.83 USD（+23.8%） | n/a | n/a | 外部共識偏多 |
| 空單占流通股 | 3.06% | n/a | n/a | 低 |

## Red flags

- **自由現金流為負且惡化**：FY25 FCF -1.01B USD（FY24 -0.66B），TTM -0.63B USD；股利約 1.02B USD 未被 FCF 覆蓋，依賴舉債。
- **股東權益為負並持續擴大**：Q3'26 -1.39B USD（Q3'25 -0.88B）；有形帳面價值 -7.88B USD。
- **槓桿高、利息保障弱**：淨負債/EBITDA 約 6.7x，利息保障約 1.7x；利息費用 FY22–FY25 由 0.50B 升至 0.85B USD。
- **流動性偏緊**：流動比率 0.56，現金 0.19B USD，短期債務 Q3'26 跳升至 1.23B USD。
- **股利 payout 過高**：以 GAAP EPS 計 221%，以報告 EPS 計 162%，以 forward EPS 計 146%；股利殖利率雖具吸引力，但覆蓋率不足。
- **毛利率與淨利率長期下滑**：毛利率 FY22 57.1% → TTM 53.9%；淨利率 FY22 10.9% → FY25 2.1%。
- **估值偏高**：forward P/E 41.0x、EV/EBITDA 20.4x、trailing P/E 71.4x，相對 REIT 估計區間偏高。
- **內部人持續出售**：CEO 每月賣出 38,474 股（約 4M USD），6 個月內 0 筆公開市場買入。金額占市值小，但方向一致。
- **價格位於 200 日均線之下**：現價 111.31，低於 200 日 116.60（-4.5%）；52 週區間寬（78.23–134.68）。
- **資料缺口**：FFO/AFFO 官方值、occupancy、同店成長、分部營收、債務到期時程、公司指引均為 DATA_UNAVAILABLE，相關判斷僅能以粗估與間接指標替代。
- **資料內部不一致**：info.freeCashflow（-451.7M）與季度加總（-632.3M）不同；info.totalDebt（20.49B）與 Q3'26 Total Debt（20.16B）不同（時點與定義差異）。Yahoo Net Debt 不含資本租賃 2.19B USD，使用時需注意口徑。

FUNDAMENTALS REPORT COMPLETE
