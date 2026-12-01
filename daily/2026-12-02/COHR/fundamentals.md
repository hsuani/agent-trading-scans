# Fundamentals — COHR as of 2026-12-02

## Executive summary
COHR (Coherent Corp.) 營收動能強勁: FY26 (6月結) 營收 7.12B USD (YoY +22.5%)，最新季 2026-09 季營收 2.37B USD (YoY +49.9%)，營業利益率 TTM 14.1% 且逐季擴張。財務健康度的主要壓力來自 AI 相關資本支出: TTM 自由現金流約 -1.84B USD (FCF margin 約 -23%)，總債務 YoY +24%，FY26 另有 1.99B USD 股權募資，淨債務 / TTM EBITDA 1.56x 仍在可控範圍。估值上 trailing P/E 50.2x、EV/EBITDA 30.5x 明顯高於同業中位數，forward P/E 15.4x 則略低於同業，但 forward EPS 15.75 USD 相對 TTM EPS 4.83 USD 需要三倍以上的獲利躍升，估值吸引力高度取決於這段盈餘上修能否兌現。

資料截止: 所有使用資料最晚為 2026-11-24 (內部人交易)，無 2026-12-02 之後資料。價格基準為 fast_info 快取價 242.64 USD (source: cache, cached_at 2026-12-01)。

## Revenue & profitability

**營收趨勢 (USD B, 6月結年度)**
| 年度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|---|---|
| FY23 | 5.16 | n/a | 31.4% | 1.6% | -5.0% |
| FY24 | 4.71 | -8.8% | 30.9% | 2.6% | -3.3% |
| FY25 | 5.81 | +23.4% | 35.2% | 9.2% | 0.9% |
| FY26 | 7.12 | +22.5% | 37.5% | 12.7% | 11.3% |

- 3 年 CAGR (FY23→FY26) 為 11.3%，2 年 CAGR (FY24→FY26) 為 23.0%；FY24 為低點，之後連續兩年擴張。
- 季度營收 (USD B): 2025-09 1.58 → 2025-12 1.69 → 2026-03 1.81 → 2026-06 2.05 → 2026-09 2.37。最新季 QoQ +15.9%，YoY +49.9%，成長在加速。
- 季度利潤率: 2026-09 季毛利率 39.1% (2025-09 季 36.6%)，營業利益率 16.3% (2025-09 季 10.9%)。TTM 毛利率 38.2%、營業利益率 14.1%、淨利率 12.2%。
- 獲利品質需注意: FY26 含 Gain On Sale Of Business 124.1M USD，FY26 稅率僅 7% (FY25 為 25.6%)；2026-09 季稅務為 -22.8M USD 利益，GAAP 淨利 384.7M USD 中有部分來自稅務。Normalized Income FY26 為 808.4M USD，與 GAAP 淨利 805.0M USD 接近。
- EPS: FY26 GAAP diluted EPS 4.12 USD (FY25 -0.52)；adjusted EPS 最近兩季 1.74 (2026-08)、2.09 (2026-11)。
- ROE 9.3% (yf info)。ROIC 為本報告粗估: TTM EBIT 1.12B USD × (1-25%) / 平均投入資本 12.23B USD ≈ 6.8%，低於高 beta 個股常見的資金成本假設 (WACC 未由資料取得，僅為參考)。
- 分部: longBusinessSummary 列出 Datacenter and Communications 與 Industrial 兩大分部，但 yfinance 未提供分部營收與利益拆分，分部組合 DATA_UNAVAILABLE。

## Cashflow & balance sheet

**現金流 (USD M)**
- FY26 營業現金流 79.5M，資本支出 1,110.1M，FCF -1,030.6M；FY25 FCF 為 +192.8M。FY26 FCF margin -14.5%，FCF / NI = -1.28 (健康標準 >0.9，明顯不達標)。
- 季度: 2026-09 季營運現金流 -92.7M、資本支出 775.5M (2025-09 季為 103.9M，年增約 646%)，FCF -868.2M。
- TTM 營運現金流: 季度加總 -59.1M (與 yf info operatingCashflow -59.1M 一致)。TTM FCF 以季度加總為 -1,840.8M，yf info freeCashflow 為 -1,684.6M，兩者差異未說明，本報告兩者並列。
- 營運資金: FY26 Change In Working Capital -1,102.2M。存貨 3.34B USD (2026-09)，較 2026-06 +29.5% QoQ、較 2025-09 +105% YoY，以 TTM 銷貨成本估算約 249 天。應收帳款 1.66B USD。

**資產負債 (USD B, 2026-09-30)**
- 總債務 4.35B USD (YoY +24.0%)，其中長期債務 3.98B USD。
- 現金及短期投資 1.75B USD (YoY +105.6%；但 2026-06 為 1.99B)。
- 淨債務 (本報告自算 = 總債務 - 現金及短期投資) 2.59B USD (YoY -2.2%)。yf info 的 Net Debt 欄位為 2.45B USD，定義不同，未調和。
- 淨債務 / TTM EBITDA (1.66B USD) = 1.56x；總債務 / EBITDA = 2.62x。
- 流動比率 2.29；速動比 0.97 (yf info quickRatio)，以 (現金+應收) / 流動負債 計約 0.99。
- 股東權益 11.33B USD，book D/E 0.38 (yf debtToEquity 37.3%)。商譽與無形資產 7.26B USD，佔股東權益約 64%；有形帳面價值 4.07B USD (2025-09 為 -1.78B USD，2025-12 起轉正)。
- 利息覆蓋: FY26 EBIT 1.04B / 利息費用 190.3M = 5.5x；TTM 營業利益 / 利息 = 6.3x。
- 不動產廠房設備 (Net PPE) 3.87B USD，YoY +99%，QoQ +29%，反映產能擴張。

## Capital allocation & insider signal

**資本配置**
- 資本支出 (USD M): FY23 436.1 → FY24 346.8 → FY25 440.8 → FY26 1,110.1 (YoY +152%)。資本支出 / 營收: FY25 7.6% → FY26 15.6%；TTM 為 22.5%。
- 股權: FY26 Issuance Of Capital Stock 1,998.6M USD。稀釋後加權平均股數 FY25 154.8M → FY26 195.4M (+26.2%)；2026-09 季 202.0M，YoY +5.9%。
- 債務: FY26 借款 1,921.3M、還款 2,399.6M，淨還款 478.3M，但 2026-09 季又增借 785.0M。
- 股利: 普通股無股利 (dividendYield 0)。Cash Dividends Paid FY26 與 FY25 各 11.4M USD，yfinance 未說明性質；Preferred Stock Dividends FY26 為 35.1M USD。
- 買回: 無 (FY23-FY26 Repurchase Of Capital Stock 皆無資料)。
- SBC: FY26 186.5M USD，佔營收 2.6%。

**內部人交易 (2026-06-02 至 2026-12-02)**
- 買入: 4 筆，合計 257,910 股，51.09M USD。其中董事 Stephen G. Pagliuca 於 2026-11-20 買 82,000 股 (15.22M USD，183.70-190.05)、2026-11-24 買 169,910 股 (34.65M USD，191.35-221.52)；CEO James R. Anderson 2026-11-09 買 5,000 股 (1.00M USD，199.48)；董事 Enrico DiGirolomo 2026-11-10 買 1,000 股 (0.22M USD)。
- 賣出: 8 筆，合計 29,636 股，8.49M USD。主要為 CTO Julie S. Eng 2026-09-01 賣 13,077 股 (3.58M USD)、董事 DiGirolomo 2026-09-11 賣 5,315 股 (1.63M USD)；CFO Sherri R. Luther 2026-07 至 2026-08 合計 4,000 股。
- 淨買入約 42.6M USD；相對市值 47.79B USD，買入占 0.11%、賣出占 0.02%，規模不大。信號方向為近期淨買入，且以董事與 CEO 為主，買進價位 183-222 USD 皆低於目前 242.64 USD，部分買入者已處於浮盈。
- 對照: 2025-11-07 Bain Capital (受益股東) 賣出 7.5M 股，約 1.08B USD，屬六個月窗口外的大型減持，已於此註記。

## Valuation

**絕對估值 (價格 242.64 USD，市值 47.79B USD，EV 50.71B USD，流通股 196.96M)**
- P/E trailing 50.2x；P/E forward 15.4x (forwardEps 15.75 USD)；P/S TTM 6.04x；P/B 4.22x。
- EV/EBITDA TTM (EBITDA 1.66B USD) 30.5x；EV/Sales 6.41x；P/FCF 為負，n/m。
- 同業中位數 (VRT, MOD, ANET, LITE, FN, AAOI, IPGP, GLW，由 yf info 自行計算，為估計值，非官方產業中位數): trailing P/E 46.4x、forward P/E 16.5x、EV/EBITDA 22.6x (排除 AAOI 負值)、P/S 5.2x。
- COHR 相對: trailing P/E、EV/EBITDA、P/S 皆高於同業中位數約 9-35%；forward P/E 低於同業約 6%。

**forward EPS 一致性檢核 (需注意)**
- 最近兩季 adjusted EPS: 1.74 (2026-08)、2.09 (2026-11)；下一季 consensus 2.40 (2027-02-03)。
- 若 forwardEps 15.75 USD 指同一個 12 個月期間，剩餘兩季需平均約 5.6 USD/季，遠高於目前季度路徑，兩者不一致，本報告無法確認 forwardEps 的期間定義，需以下游驗證。

**分析師與價格位置**
- 25 位分析師，recommendationKey buy，平均目標價 367.12 USD (+51.3%)，最高 524.96 USD，最低 228.00 USD (-6.0%)。
- 價格 242.64 USD: 低於 50 日均線 248.81 USD (-2.5%) 與 200 日均線 296.22 USD (-18.1%)；較 52 週高點 440.00 USD 下跌 44.9%，較 52 週低點 158.21 USD 上漲 53.4%。
- Beta 2.234 (同業中位數約 1.64)。

## Key catalysts
- 下次財報: 2027-02-03 (yfinance 日期，consensus EPS 2.40 USD)。
- 近期財報表現: 2026-11-04 adj EPS 2.09 vs 估計 1.97 (+6.0%)；2026-08-12 adj EPS 1.74 vs 1.62 (+7.6%)；2026-05-06 1.41 vs 1.39 (+1.1%)；2026-02-04 1.29 vs 1.21 (+6.8%)。yfinance 歷史表 (2021 起) 中僅 2023-05 一季低於預期 (-29.1%)，其餘皆為正向 surprise。
- 指引 (guidance): yfinance 未提供，DATA_UNAVAILABLE。
- 產能擴張: Net PPE 與存貨同步大增，資本支出是否在 FY27 續高，為後續現金流與稀釋的關鍵。
- 股東結構: 機構持股 88.3%，NVIDIA 持股 3.95% (7.79M 股，2026-09-30 申報)，Blackrock 8.68%、Vanguard 兩實體合計約 11.6%。
- 分部: Datacenter and Communications 與 Industrial 的營收拆分 DATA_UNAVAILABLE，無法判斷分部組合變化。

## Metrics table
數值單位: 營收與市值為 USD (B/M)，本報告未使用億。同業中位數為本報告以 8 檔同業 yf info 自行計算的估計值。

| 指標 | 最新值 | YoY | 同業中位數 (估) | 判讀 |
|---|---|---|---|---|
| 營收 TTM (USD B) | 7.91 | 季 +49.9% | 營收成長中位數 +54.6% | 成長強，略低於同業 |
| 毛利率 TTM | 38.2% | 季 39.1% vs 36.6% | 37.1% | 與同業相當 |
| 營業利益率 TTM | 14.1% | 季 16.3% vs 10.9% | 14.1% | 與同業相當，改善中 |
| 淨利率 TTM (普通股) | 12.2% | FY26 11.3% vs FY25 0.9% | n/a | 轉正，含稅務與一次性因素 |
| ROE | 9.3% | n/a | n/a | 偏低，股本擴大稀釋 |
| ROIC (本報告粗估) | 6.8% | n/a | n/a | 偏低，資本支出尚未回收 |
| FCF TTM (USD M) | -1,840.8 (季加總) / -1,684.6 (yf info) | FY26 -1,030.6 vs FY25 +192.8 | n/a | 紅旗 |
| FCF margin TTM | -23.3% | n/a | n/a | 紅旗 |
| FCF / NI (FY26) | -1.28 | n/a | >0.9 為健康 | 紅旗 |
| 資本支出 FY26 (USD M) | 1,110.1 | +152% | n/a | 擴產期，現金消耗 |
| 資本支出 / 營收 (TTM) | 22.5% | FY26 15.6% vs FY25 7.6% | n/a | 高強度投資 |
| 流動比率 | 2.29 | n/a | n/a | 健康 |
| 速動比 (現金+應收)/流動負債 | 0.99 | n/a | n/a | 邊緣，需留意 |
| 總債務 (USD B) | 4.35 | +24.0% | n/a | 負債上升 |
| 淨債務 (USD B，自算) | 2.59 | -2.2% | n/a | 可控 |
| 淨債務 / TTM EBITDA | 1.56x | n/a | n/a | 可控 |
| 總債務 / EBITDA | 2.62x | n/a | n/a | 中等 |
| D/E (book) | 0.38 | n/a | n/a | 中等 |
| 利息覆蓋 (TTM 營業利益 / 利息) | 6.3x | FY26 5.5x | n/a | 尚可 |
| 稀釋後股數 (季均, M) | 202.0 | +5.9% (FY 平均 +26.2%) | n/a | 稀釋明顯 |
| P/E trailing | 50.2x | n/a | 46.4x | 偏貴 |
| P/E forward | 15.4x | n/a | 16.5x | 略低於同業，但 EPS 需核對 |
| EV/EBITDA TTM | 30.5x | n/a | 22.6x | 偏貴 |
| P/S TTM | 6.04x | n/a | 5.2x | 略貴 |
| P/FCF | n/m (FCF 為負) | n/a | n/a | DATA 不適用 |
| 內部人 6 個月淨買入 (USD M) | +42.6 (買 51.1 / 賣 8.5) | n/a | n/a | 正向，但占市值僅 0.1% |
| 分析師平均目標價 | 367.12 USD (+51.3%) | n/a | n/a | 偏多 |
| Beta | 2.23 | n/a | 1.64 | 高波動 |
| 價格 vs 200 日均線 | -18.1% (296.22 USD) | n/a | n/a | 中期技術面偏弱 |

## Red flags
- 自由現金流持續深度為負: FY26 FCF -1.03B USD，TTM 約 -1.7B 至 -1.8B USD，2026-09 季資本支出 775.5M USD 超過營運現金流。
- 資本支出與股權稀釋同步: FY26 資本支出 +152%，同時募資 2.0B USD，稀釋後股數 FY26 平均年增 26%。
- 存貨累積: 存貨 YoY +105%、QoQ +29.5%，成長速度超過 FY26 營收成長 (+22.5%)，以 TTM 銷貨成本估算約 249 天，若需求放緩有跌價風險。
- 獲利品質: FY26 含 124.1M USD 資產出售利益，稅率 7%；2026-09 季稅務利益 22.8M USD，GAAP EPS 1.90 USD 低於 adjusted EPS 2.09 USD，非經常項目需排除。
- 商譽與無形資產佔股東權益約 64%；有形帳面價值 2025-09 為負，2025-12 起轉正，安全邊際薄。
- 速動比 0.97 至 0.99，流動性依賴存貨變現與再融資。
- 估值 forward EPS 與季度 EPS 路徑不一致 (見 Valuation)，若實際 EPS 不如預期，估值風險高。
- Beta 2.23，價格較 52 週高點下跌 44.9%，且低於 200 日均線 18.1%。
- 治理評分 (yf info): overallRisk 8、shareHolderRightsRisk 9 (數值為 yfinance 提供之風險評分，未另行驗證)。
- 資料缺口與不一致:
  - FCF TTM: 季度加總 -1,840.8M 與 yf info -1,684.6M 不一致，本報告並列。
  - 淨債務: 自算 2.59B USD 與 yf info 2.45B USD 定義不同，本報告以自算為主。
  - 價格: fast_info 快取 242.64 USD 與 info fulldayPrice 247.8 USD 不一致，本報告以 242.64 USD 為基準 (與 info marketCap 47.79B USD 一致)。
  - 分部營收、指引 (guidance): DATA_UNAVAILABLE。
  - 同業中位數為本報告估計值，非官方產業數據。

FUNDAMENTALS REPORT COMPLETE
