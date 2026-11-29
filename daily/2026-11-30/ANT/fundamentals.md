# Fundamentals — ANT as of 2026-11-30

> 注意: 資料截至 2026-11-27 收盤 (regularMarketTime)，早於 as-of 日期，未見超出 as-of 的資料。

## Executive summary
ANT 在 yfinance 解析為 Anthropic, PBC (Nasdaq NMS，依 firstTradeDate 於 2026-11-19 上市，交易史僅約 7 個交易日)。財務體質仍屬虧損、現金流為負、負權益且負債在 2026-09-30 季末已升至 1,333 億 USD 規模，獲利能力指標多數為 n/m。估值方面，P/S 34.8x、forward P/E 179x，分析師共識 strong buy (平均目標價 136.33 USD，較現價 91.88 USD 高約 48%)，但上市時間過短、資料來源彼此不一致，判讀需保守。

## Revenue & profitability
- 營收 (年度, B USD): 2023 0.041B、2024 0.386B、2025 4.585B。2023→2025 兩年 CAGR 約 957%；3-5 年 CAGR 無法計算 (僅 3 個年度資料)。2025 YoY 約 +1,088%。
- 季度: 2026-Q3 (9/30) 營收 16.956B，對上 2025-Q3 1.382B 為 YoY +1,127%，與 info.revenueGrowth 11.269 一致。TTM 營收 35.28B (info.totalRevenue)。
- 業務組成: longBusinessSummary 列出 Claude Platform、Claude Code、Claude Cowork、Claude.ai、Claude Security、Claude Duet、Claude Tag、Claude Design、Claude Science 等產品，並提到金融服務、醫療、生命科學、法律、教育等產業，但無分產品營收占比，segment 數字 n/a。
- 毛利率: 2023 36.6%、2024 -94.8%、2025 39.5% (gross profit 1.812B / 營收 4.585B)。2026-Q3 毛利 14.524B，毛利率 85.7%，對上 2025-Q3 43.8%，單季跳升幅度大，需再確認口徑是否一致。TTM 毛利率 22.3% (info.grossMargins)。
- 營業利益: 2025 -6.560B (營業利益率 -143%)；2026-Q3 -0.567B (-3.3%)，較 2025-Q3 的 -1.589B (-115%) 大幅收斂。
- 研發費用: 2025 6.338B (占營收 138%)；2026-Q3 9.499B (占營收 56%)。SG&A 2026-Q3 5.592B (占營收 33%)。
- 淨利: 2025 -41.965B (淨利率 -915%)；2026-Q3 -23.291B，其中營業利益僅 -0.567B，差額主要是非營運項目 (yfinance 欄位 Gain On Sale Of Security -21.877B，性質需再查證)。2025 普通股東淨利 -32.132B，另有特別股股利 -9.833B。
- EPS 手算驗證: 2025 Diluted EPS -3.04 × 10.659B 股 ≈ -32.4B，與普通股淨利 -32.13B 吻合。
- ROE / ROIC: 權益為負 (2026-Q3 股東權益 -149.9B)，ROE 與 ROIC 皆 n/m。

## Cashflow & balance sheet
- 營業現金流 (年度): 2023 -1.627B、2024 -5.692B、2025 -2.637B。
- 資本支出: 2025 -0.185B (占營收約 4.0%)；2024 -0.015B。
- 自由現金流 (FCF): 2025 -2.822B (FCF margin -61.6%)；2024 -5.707B。
- FCF / NI: 兩者皆為負，比值無意義，n/m。
- info 的 TTM operatingCashflow 為 +5.956B，與年度 -2.637B 方向相反，無法對齊期間，記為資料衝突。
- 負債與淨負債:
  - 總負債 (B USD): 2024 14.168B → 2025 41.794B → 2026-09-30 133.312B (2026-06-30 為 109.645B)。
  - 季末淨負債 (quarterly_bs): 2026-09-30 为 34.94B；2025 年底 24.29B。
  - info 的 totalCash 131.8B、totalDebt 135.0B，推得淨負債約 3.1B，與 quarterly_bs 的 34.9B 不一致，見紅旗。
- 流動性: info currentRatio 12.08、quickRatio 11.97；2026-09-30 營運資金 129.3B (2025 年底 20.9B)。
- 權益與 D/E: 股東權益 2025 -50.505B、2026-09-30 -149.873B；TBV 2026-09-30 -150.5B。info debtToEquity 1,767.5% 因權益為負，僅供參考。bookValue -68.14 USD/股，P/B -1.35x (n/m)。
- 特別股: 2025 年底 preferred securities outside equity 29.77B，上市後是否已轉換 n/a。

## Capital allocation & insider signal
- 股利: 無 (dividendYield 0)。
- 回購: 2025 -0.149B，2024 無。
- 股本: 資產負債表 13.087B 股 (2024-2026 季度未變)；info impliedSharesOutstanding 13.367B (與 market cap 吻合)；info sharesOutstanding 7.730B，三者互相不一致。
- 公開流通股 floatShares 246.4M，約佔隱含股數 1.8%，上市初期流動性與籌碼集中度需留意。
- 股權結構: heldPercentInsiders 22.1%；major_holders 機構持股為 0.0%，疑為資料尚未完整揭露。
- 內部人交易: insider 工具回傳空陣列，過去 6 個月無可解析之交易紀錄，不能據此判斷淨買或淨賣，記為 n/a。
- 高管薪酬 (2025 年度): CEO Dario Amodei totalPay 4.665M USD，President Daniela Amodei 3.116M USD，CFO Krishna Rao 0.720M USD (未含股權)。
- SBC: 2025 1.158B (占營收 25.3%)，2024 0.192B。

## Valuation
以現價 91.88 USD、隱含股數 13.367B 計算 (market cap 1,228.1B USD):
- P/E: trailing n/m (EPS -10.54)；forward P/E 179.3x (forwardEps 0.512)；當年度 P/E 157.4x (epsCurrentYear 0.584)。
- P/S: 34.8x (TTM 營收 35.28B)。
- EV/EBITDA: info 的 EBITDA 為 -3.848B，EV/EBITDA 為 n/m。
- EV: info 的 enterpriseValue 為 362.7B，但與 market cap 不一致；手算 EV ≈ 1,228.1 + 135.0 − 131.8 ≈ 1,231B USD，EV/TTM 營收約 34.9x。以手算為準，info 數字待確認。
- P/FCF: TTM FCF n/a，2025 FCF 為負，n/m。
- 分析師共識 (14 家): 平均目標價 136.33、中位數 130、高 300、低 92 USD；recommendationMean 1.47 (strong buy)。相對現價，平均目標價隱含 +48%，中位數 +41%。
- 價格走勢: 日內漲 +10.4% (82.79 → 91.88)；52 週區間 73.85–115.1 USD，但上市僅約 7 個交易日，52 週與 50/200 日均線 (兩者皆 88.38，完全相同) 疑為上市前或其他來源資料，不宜採信。10 日均量 377.1M 與當日量 143.7M 數字亦待驗證。

## Key catalysts
- 下次財報日: earnings_dates 工具 403 失敗，n/a。上市後首份財報日期未取得。
- 近期指引 (guidance): 工具未提供，n/a。
- 上市事件: ipoExpectedDate 與 firstTradeDate 皆為 2026-11-19，上市事件已發生。鎖定期 (lock-up) 到期日 n/a，但 floatShares 僅 246M 相對隱含股數偏低，鎖定期解除為潛在供給變數。
- 產品與產業: 上述多項產品與產業垂直擴張，但無分項營收，無法量化 segment 變化。
- 獲利轉折: 2026-Q3 營業利益已轉為接近損益平衡 (-0.567B)，毛利率跳升至 85.7%，若後續季度延續，為獲利改善的主要觀察點。

## Metrics table
單位: 營收、利潤、現金流、負債、市值 = B USD；股數 = B 股；比率 = %/x。「Sector median (estimate)」為估計值，非工具回傳，僅供參考。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (2025 年度, B USD) | 4.585 | +1,088% | 約 10 (估計，依規模) | 高成長但規模仍小 |
| TTM 營收 (B USD) | 35.28 | n/a | n/a | 單季動能強 |
| 2026-Q3 營收 (B USD) | 16.956 | +1,127% | n/a | 成長極快，需驗證 |
| 毛利率 (2026-Q3) | 85.7% | 較 2025-Q3 43.8% 上升 | 約 70% (估計) | 高於同業，口徑待確認 |
| 營業利益率 (2026-Q3) | -3.3% | 改善 (2025-Q3 -115%) | 約 10% (估計) | 接近損益平衡 |
| 淨利率 (TTM) | 約 -343% (推算: -120.9B / 35.28B) | n/a | 約 10% (估計) | 嚴重虧損 |
| FCF (2025, B USD) | -2.822 | 2024 為 -5.707 | 正值 (估計) | 現金流為負 |
| FCF margin (2025) | -61.6% | n/a | 約 15% (估計) | 偏弱 |
| 總負債 (2026-09-30, B USD) | 133.3 | 較 2025 年底 +219% | n/a | 槓桿快速上升 |
| 淨負債 (2026-09-30, B USD) | 34.9 (quarterly_bs) / 約 3.1 (info 推算) | n/a | n/a | 資料衝突 |
| 股東權益 (2026-09-30, B USD) | -149.9 | 惡化 (2025 年底 -50.5) | 正值 (估計) | 負權益，紅旗 |
| 流動比率 | 12.08 | n/a | 約 1.5 (估計) | 短期償債無虞 |
| D/E | 1,767.5% (info) | n/a | 約 50% (估計) | n/m (權益為負) |
| ROE / ROIC | n/m | n/a | 約 15% (估計) | 不適用 |
| Trailing P/E | n/m (EPS -10.54) | n/a | 約 30x (估計) | 不適用 |
| Forward P/E | 179.3x | n/a | 約 35x (估計) | 估值極高 |
| P/S (TTM) | 34.8x | n/a | 約 6x (估計) | 估值極高 |
| EV/EBITDA | n/m (EBITDA -3.848B) | n/a | 約 25x (估計) | 不適用 |
| P/FCF | n/m | n/a | 約 30x (估計) | 不適用 |
| SBC / 營收 (2025) | 25.3% | 2024 為 4.9% | 約 5-10% (估計) | 偏高 |
| 股息 / 回購 | 無 / 2025 回購 0.149B | n/a | n/a | 資本配置以籌資為主 |
| 分析師平均目標價 (USD) | 136.33 (較現價 +48%) | n/a | n/a | 共識強烈看多 |

## Red flags
- 上市僅約 7 個交易日，交易史與 52 週、50/200 日均線資料不可靠，且 50 日與 200 日均線數值完全相同。
- 負權益 (2026-09-30 股東權益 -149.9B) 且 TBV 為負，財務緩衝薄。
- 總負債 9 個月內從 41.8B 升至 133.3B，淨負債在不同來源差距大 (3.1B 對 34.9B)。
- 年度 FCF 為負 (2025 -2.8B，2024 -5.7B)，info 的 TTM 營業現金流 +5.96B 與年度數字方向相反，需確認。
- 淨虧損遠大於營業虧損，2026-Q3 非營運項目 -21.9B，性質不明，影響獲利判讀。
- 資料衝突多: 股數 (7.73B / 13.09B / 13.37B)、EV (362.7B 對手算約 1,231B)、TTM 淨利 (-120.9B 對 2025 年度 -42.0B)、revenuePerShare 隱含股數 (約 2.0B)。
- 估值: forward P/E 179x、P/S 34.8x，高度依賴未來成長兌現。
- 內部人交易資料空白、機構持股 0%、floatShares 僅 246M，籌碼與流動性資訊不完整。
- 2026-Q3 毛利率跳升至 85.7%，單季口徑變化需確認。
- 工具資料來源: Yahoo cookie/crumb 失敗，部分資料來自 cache 與 cnyes feed，earnings_dates、guidance、lock-up 皆無資料。

FUNDAMENTALS REPORT COMPLETE
