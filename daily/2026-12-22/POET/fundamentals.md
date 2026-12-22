# Fundamentals — POET as of 2026-12-22

## Executive summary
POET (POET Technologies Inc., 報價幣別 USD) 的財務健康以「淨現金充裕、營收極小、營業虧損持續」為主要特徵: 2026-09-30 現金及短期投資 USD 774.4M、總負債 USD 27.6M, 但 TTM 營收僅 USD 2.44M、TTM 營業虧損約 USD 52.8M, 且 2026 年前三季靠增發股票融資約 USD 544M (股數 +32% 自 2025-12-31 起算)。
估值以營收計算已達極端水準 (P/S TTM 291x), 以獲利與現金流計算 P/E、EV/EBITDA、P/FCF 皆為負值不適用; P/B 0.84x 主要反映現金資產而非營運價值。
基本面結論: 短期流動性與破產風險低, 但獲利模式尚未被財報證實, 估值對 AI 光學封裝的商業化成功依賴度極高; 基本面評級偏弱、風險高。本報告不提供交易建議。

## Data source and as-of notes
- As-of 日期: 2026-12-22。所有財務報表最新期為 2026-09-30 (Q3 FY2026), 已於 2026-11-16 公布 (earnings_dates), 在 as-of 之前, 未發現晚於 as-of 的財務數據。
- 即時 Yahoo 連線於本次執行多數回 HTTP 403 / cookie 失敗, 工具改以 repo 快取 (`prices/yf/`) 與本地回傳資料提供。依指示, `source: cache` 屬正常。
- 價格: fast_info 最新價 USD 4.08 (feed cnyes, cached_at 2026-12-22T13:51 UTC)。info 中 `fulldayPrice` 為 3.83、`previousClose` 為 4.29, 與 fast_info 不一致, 本報告以 4.08 為準 (與 info `marketCap` 710.8M = 4.08 × 174.2M 股 吻合)。
- 單位: 本報告所有金額為 USD, 採 M (百萬美元); 未混用 億 / B。

## Revenue & profitability
- 營收 (yfinance 欄位 `Operating Revenue`, 為本公司唯一營收列):
  - FY2022 USD 0.55M、FY2023 USD 0.47M、FY2024 USD 0.04M、FY2025 USD 1.07M。
  - 3 年 CAGR (FY2022→FY2025) 約 +24.8%, 但 FY2024 基數過低, 不具代表性; 5 年 CAGR 因 FY2021 資料為 null 而 n/a。
  - FY2025 YoY +2,495% (由 USD 0.04M 跳升至 USD 1.07M)。
  - 季度趨勢: Q3 FY2025 USD 0.30M → Q4 FY2025 USD 0.34M → Q1 FY2026 USD 0.50M → Q2 FY2026 USD 0.57M → Q3 FY2026 USD 1.03M。Q3 FY2026 YoY +244%, QoQ +80%。
  - TTM 營收 USD 2.44M (四季加總 0.34+0.50+0.57+1.03 = 2.44, 與 info `totalRevenue` 吻合)。
- 分部營收: longBusinessSummary 描述產品包含 photonic integrated circuits、optical engines、optical transceiver modules、light source, 應用涵蓋 data center AI、電信、LIDAR、醫療 OCT 等; 財報未提供分部營收數字, 分部佔比 n/a。
- 毛利率: `Gross Profit` 列未取得; info `grossMargins` 為 1.0 (100%), 與營收結構不符, 判定為資料缺漏, 不採用。毛利率 n/a。
- 營業費用 (FY2025): Operating Expense USD 34.9M, 其中 R&D USD 18.1M (FY2024 USD 11.3M, YoY +59.5%)。Q3 FY2026 R&D USD 7.0M (Q3 FY2025 USD 4.5M, YoY +57%)。
- 營業利益: FY2025 USD -33.9M (FY2024 USD -23.6M); Q3 FY2026 USD -14.5M, Q2 FY2026 USD -14.0M, Q1 FY2026 USD -14.6M。
  - 營業利潤率 FY2025 約 -3,150%; TTM 以季度加總約 -2,163%; info `operatingMargins` 為 -2,913%, 三者口徑不同, 以季度加總為準。
  - 營業虧損在 2026 年前三季持平 (約 USD 14-15M/季), 未見收斂。
- 淨利: FY2025 USD -63.0M (FY2024 USD -56.7M); 季度 Q3 FY2026 USD -7.6M、Q2 USD -11.3M、Q1 USD -12.3M、Q4 FY2025 USD -42.7M。TTM 淨利 USD -73.9M, 淨利率 TTM 約 -3,029%。
- 淨利改善原因: Q3 FY2026 淨虧損收斂 (USD -7.6M) 主要來自非營業項目 `Total Unusual Items` +USD 6.3M 與 `Other Income Expense` +USD 11.3M, 而非營運改善。Q4 FY2025 的非營業項目為 USD -30.9M, 波動大; 來源科目 JSON 未揭露, 需再查 10-Q / MD&A。
- ROE -16.2%、ROA -9.0% (info); ROIC 以 FY2025 營業利益 / 投入資本 (USD 189.6M) 粗估約 -17.9%。
- EPS: trailing EPS -0.63 (info); 以 TTM 淨利 -73.9M 與加權股數約 117M 回算約 -0.63, 吻合。

## Cashflow & balance sheet
- 營業現金流: FY2025 USD -31.1M (FY2024 USD -23.3M, 惡化 33.5%); TTM USD -45.3M (與 info `operatingCashflow` -45.26M 吻合)。Q3 FY2026 USD -12.6M。
- 資本支出 (Capex): FY2025 USD -2.3M (FY2024 USD -7.0M); 2026 前三季合計 USD -16.8M, 其中 Q3 單季 USD -11.3M, 為 Q2 的 3.7 倍, 顯示產能或產品建置支出明顯增加。
- 自由現金流 (FCF): FY2025 USD -33.4M (FY2024 USD -30.3M); Q3 FY2026 USD -23.8M (Q2 USD -15.3M, Q1 USD -11.2M); TTM USD -63.1M (info) — 季度加總為 USD -61.3M, 差額 USD 1.8M 未釐清。
- FCF margin: FY2025 約 -3,106%。FCF/NI: 兩者皆為負, 比率無意義, 判定 n/a (不健康, 現金流為負)。
- 資產負債表 (2026-09-30):
  - 現金及短期投資 (Cash, Cash Equivalents & STI) USD 774.4M, 其中現金及約當現金 USD 276.0M (2025-12-31 為 USD 313.4M / USD 40.0M)。
  - 總負債 USD 27.6M, 總負債中流動負債 USD 25.6M。
  - 總債務 (Total Debt) USD 8.3M (2025-12-31 為 USD 7.1M; 其中資本租賃負債 2025-12-31 為 USD 1.3M, 其餘組成 JSON 未揭露)。
  - 淨現金 (Net cash) 約 USD 766.1M (= 774.4 - 8.3)。
  - 股東權益 USD 848.3M (2025-12-31 為 USD 183.8M)。
  - 流動比率 30.6x (流動資產 USD 782.2M / 流動負債 USD 25.6M); 速動比率 30.4x (info)。
  - 負債股權比 (D/E) 約 0.98% (info `debtToEquity` 0.975, 單位為百分比)。
- 現金跑道: 以 Q3 FY2026 年化 FCF (約 USD -95M) 計算, USD 774M 約可支撐 8 年; 以 TTM FCF (USD -63M) 計算約 12 年。資金面短期無虞, 但燒錢速度在 2026 年明顯加快。
- 營運資金: USD 756.7M (2026-09-30)。

## Capital allocation & insider signal
- 股利: 無 (dividendYield 0.0)。
- 買回: 無 (cash flow 未列 repurchase)。
- 增發融資: FY2025 `Issuance Of Capital Stock` USD 293.2M (FY2024 USD 82.2M)。2026 前三季 USD 544.0M (Q1 USD 142.6M、Q2 USD 401.1M、Q3 USD 0.2M)。
- 股數: 2025-09-30 91.0M → 2025-12-31 132.0M → 2026-03-31 152.9M → 2026-06-30 173.0M → 2026-09-30 174.2M。自 2025-12-31 起 +32%, 自 2025-09-30 起 +91%。
- 融資規模相對市值: 2026 年增發總額 USD 544M 約佔目前市值 USD 710.8M 的 77%。
- 內部人交易 (6 個月窗口約 2026-06-22 至 2026-12-22, 來源 `insider`):
  - 公開市場處分 (Disposition in the public market) 合計約 USD 1.05M:
    - 2026-06-30 (3 筆): 約 USD 137K, 價格 USD 6.71。
    - 2026-07-08 Khan (Sohail A): USD 57.9K, 價格 USD 5.84。
    - 2026-08-07 ~ 08-19 (Kankipati, Mika, Riley, Barnes): 約 USD 851K, 價格 USD 8.93-9.45。
  - 公開市場買入: 0 筆。
  - 2026-08-07 另有 Venkatesan (Suresh, 執行長) 等多筆 Value 為 null 的紀錄 (疑為股份轉移或稅務扣繳, 性質未揭露, 判定 n/a)。
  - 窗口外 (2026-06 上旬至 05 月) 另有大量選擇權行權後出售, 價格 USD 10.8-14.7, 不計入本窗口。
  - 規模: 窗口內公開市場出售約佔市值 0.15%, 規模小; 但出售價格 (USD 5.8-9.5) 相對現價 USD 4.08 高出約 43%-132%, 屬於高點附近的出售, 解讀為偏空訊號。
- 機構持股 16.5%, 內部人持股 0.07% (info)。
- 做空: 做空股數 21.0M (前月 23.1M), 佔流通股 (173.7M) 約 12.1%, short ratio 2.35 天 (info)。

## Valuation
- 市值 USD 710.8M (4.08 × 174.2M 股), 企業價值 EV USD -55.3M (info; 市值 + 總債務 - 現金 = 710.8 + 8.3 - 774.4 = -55.3)。
- P/E (trailing): n/a (EPS 為負)。Forward P/E: -13.6 (info), 因 forward EPS 為負 (-0.30), 判定 n/a。
- P/S (TTM): 291.2x (info `priceToSalesTrailing12Months`, 與 710.8 / 2.44 吻合)。
- P/B: 0.84x (info `priceToBook`); book value/share USD 4.87, 現價 USD 4.08 低於每股淨值, 但淨資產主要為現金。
- EV/Revenue: -22.7x (因 EV 為負, 無意義)。
- EV/EBITDA: n/a。TTM Normalized EBITDA 以季度加總為 USD -51.3M (負值); info `enterpriseToEbitda` 0.82 與季度數據不符, 不採用。
- P/FCF: n/a (TTM FCF 為負)。
- 行業比較 (以下為估計值, 非資料源, 僅供參考): 半導體 / 科技業中位數 P/S 約 7x、P/B 約 5x、forward P/E 約 28x、EV/EBITDA 約 20x、P/FCF 約 30x。POET 在 P/S 與 P/E 等指標上顯著高於行業, 在 P/B 上則低於行業 (因現金資產佔比高)。
- 價格趨勢: 現價 USD 4.08, 低於 50 日均線 USD 4.74 與 200 日均線 USD 7.91; 52 週區間 USD 3.20-20.81, 位於區間下緣, 自 52 週高點回落約 80%。Beta 0.954。
- 分析師: 僅 1 位分析師覆蓋, 目標價均值 USD 7.55, recommendationKey 為 none, 覆蓋度極低, 參考價值有限。

## Key catalysts
- 下一次財報: 2027-03-01 (earnings_dates; EPS 預估 -0.04; 對應 FY2026 Q4 / 全年)。2026-11-16 的 Q3 FY2026 已公布, 實際 EPS -0.08 vs 預估 -0.05, 未達預期 (差距 -59.6%)。
- EPS 歷史: 近 8 季 (2025-04 至 2026-11) 有 7 季 EPS 低於預期 (虧損超出預期), 2025-08 持平。最近四季 surprise 分別為 -19.6%、-40.4%、-136.3%、-323.2% 等級, 落差大。
- 營收動能: Q3 FY2026 營收 USD 1.03M 為近期最強單季, 是否延續為下一季關鍵觀察點。
- 業務方向: 公司描述聚焦 AI 資料中心光學互連、與 Lumilens Inc. 的晶圓級光子整合合作 (longBusinessSummary), 具體合約與客戶名單財報資料未揭露, 需以公告確認。
- 資本支出: Q3 FY2026 capex USD 11.3M 大增, 若後續季度持續, 將進一步消耗現金。
- 融資與稀釋: 2026 年已募資 USD 544M, 後續是否再融資需留意股數持續增加。
- 內部人出售: 2026-08 的出售與 2026-06 至 08 的內部人動作屬於近期催化面的偏空因素。

## Metrics table
單位: 金額為 USD M (百萬美元); 股數為百萬股; 比率為 %, x。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 FY2025 (USD M) | 1.07 | +2,495% (FY2024 0.04) | 約 +10% 成長率 (估計) | 基數過小, 不具代表性 |
| 營收 TTM (USD M) | 2.44 | Q3 FY26 YoY +244% | n/a | 規模極小 |
| 營收 3Y CAGR (FY22-FY25) | +24.8% | — | 約 +10% (估計) | 基數效應, 參考性低 |
| 毛利率 | n/a (info 1.0 不可信) | n/a | 約 50%+ (估計) | DATA_UNAVAILABLE |
| 營業利益率 TTM | 約 -2,163% (季度加總); info -2,913% | 持平, 未收斂 | 約 +15% (估計) | 極弱 |
| 淨利率 TTM | 約 -3,029% | Q3 FY26 淨虧損收斂至 USD -7.6M | 約 +10% (估計) | 極弱 |
| ROE | -16.2% | — | 約 +15% (估計) | 負值, 弱 |
| ROIC (FY25 粗估) | 約 -17.9% | — | 約 +12% (估計) | 負值, 弱 |
| R&D 費用 FY2025 (USD M) | 18.1 | +59.5% | 營收 8-15% (估計) | 研發投入高於營收數倍 |
| 營業現金流 TTM (USD M) | -45.3 | FY25 較 FY24 惡化 33.5% | 正值 (估計) | 弱 |
| 自由現金流 TTM (USD M) | -63.1 (info) | Q3 FY26 -23.8 | 正值 (估計) | 弱 |
| FCF margin FY2025 | 約 -3,106% | — | 約 +15% (估計) | 弱 |
| FCF / NI | n/a (兩者皆負) | — | > 0.9 (健康門檻) | n/a, 不健康 |
| Capex 2026 前三季 (USD M) | 16.8 | FY25 全年 2.3 | 營收 3-8% (估計) | 投入加速 |
| 現金及短期投資 (2026-09-30, USD M) | 774.4 | 2025-12-31 為 313.4 | — | 強 |
| 總債務 (USD M) | 8.3 | 2025-12-31 為 7.1 | — | 低 |
| 淨現金 (USD M) | 766.1 | — | — | 強 |
| 流動比率 | 30.6x | 2025-12-31 為 2.19x | 約 1.8x (估計) | 強 |
| D/E | 0.98% | 2025-12-31 約 3.8% | 約 40% (估計) | 極低 |
| 股東權益 (USD M) | 848.3 | 2025-12-31 為 183.8 | — | 因增發大幅擴張 |
| 股數 (百萬股) | 174.2 | +32% (自 2025-12-31) | — | 稀釋嚴重 |
| 2026 前三季增發融資 (USD M) | 544.0 | FY25 全年 293.2 | — | 依賴股權融資 |
| 股利 / 買回 | 無 / 無 | — | 多數行業有 | 不適用 |
| 市值 (USD M) | 710.8 | — | — | 小型股 |
| EV (USD M) | -55.3 | — | — | 因淨現金為負 |
| P/E (TTM) | n/a (EPS -0.63) | — | 約 30x (估計) | n/a |
| Forward P/E | n/a (-13.6) | — | 約 28x (估計) | n/a |
| P/S (TTM) | 291.2x | — | 約 7x (估計) | 極度昂貴 |
| P/B | 0.84x | — | 約 5x (估計) | 低於淨值, 但資產以現金為主 |
| EV/EBITDA | n/a (EBITDA TTM USD -51.3M) | — | 約 20x (估計) | n/a |
| P/FCF | n/a (FCF 為負) | — | 約 30x (估計) | n/a |
| Beta | 0.954 | — | 約 1.2 (估計) | 中性 |
| 內部人公開市場處分 (6M, USD M) | 約 1.05 | 0 筆買入 | — | 偏空 (規模小) |
| 做空比例 (佔流通股) | 12.1% | 股數由 23.1M 降至 21.0M | 約 3-5% (估計) | 偏高 |
| 現價 vs 50日 / 200日均線 | 4.08 vs 4.74 / 7.91 | — | — | 趨勢偏弱 |
| 52 週價格位置 | 4.08 (區間 3.20-20.81) | 自高點回落約 80% | — | 弱 |
| 分析師目標價 (USD) | 7.55 (1 位分析師) | — | — | 覆蓋度極低 |

## Red flags
- 營收規模極小 (TTM USD 2.44M) 與市值 USD 710.8M 之間差距極大, P/S 291x, 估值完全依賴未來商業化預期。
- 營業虧損 2026 年前三季持平於每季約 USD 14-15M, 未見收斂; 2026 Q3 淨虧損收斂主要來自非營業項目 (USD +11.3M), 非營運改善。
- 燒錢速度加快: Q3 FY2026 FCF USD -23.8M 為 2026 年最高, capex 單季 USD 11.3M 為 Q2 的 3.7 倍。
- 股權稀釋嚴重: 股數自 2025-09-30 起 +91%, 自 2025-12-31 起 +32%; 2026 前三季增發 USD 544M。
- 內部人在 2026-07 至 08 於 USD 5.8-9.5 區間出售約 USD 1.05M, 窗口內無公開市場買入; 出售價格高於現價約 43%-132%。
- EPS 近 8 季有 7 季未達預期, 且最近 Q3 FY2026 EPS -0.08 vs 預估 -0.05。
- 股價位於 50 日與 200 日均線下方, 52 週高點至今回落約 80%; 做空比例 12.1%。
- 分析師覆蓋僅 1 位, 目標價參考性低。
- 資料品質問題: info `grossMargins` 1.0 不可信; info `enterpriseToEbitda` 0.82 與季度數據不符; info `fulldayPrice` 3.83 與 fast_info 4.08 不一致; TTM FCF (info -63.1M) 與季度加總 (-61.3M) 有差額; 非營業項目 (Total Unusual Items) 科目來源未揭露。
- 無股利、無買回, 所有資本支出與營運虧損皆由股權融資與現有現金支應。
- 本次財務資料為快取資料 (cache), 部分欄位 (如毛利、分部營收) 缺漏, 建議以 10-Q / 10-K 原始申報補充核對。

FUNDAMENTALS REPORT COMPLETE
