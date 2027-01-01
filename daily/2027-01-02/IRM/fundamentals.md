# Fundamentals — IRM as of 2027-01-02

## Executive summary
Iron Mountain (IRM) 營收維持兩位數成長 (TTM 營收 USD 7.80B, 季 YoY +13.5%), 但 GAAP 獲利率薄 (TTM 淨利率 5.9%), TTM 自由現金流為負 (約 USD -0.63B), 股東權益為負 (USD -1.39B), 財務槓桿與利息覆蓋偏緊張, 財務體質判定為偏弱。估值方面, trailing P/E 73.7x、EV/EBITDA 20.6x、P/OCF 約 19.7x, 以 REIT 常用框架看屬偏貴, 市場多以 forward 2.72 元 (forward P/E 41.5x) 定價成長。本報告不提供交易建議。

資料基準: 本報告以 DATE = 2027-01-02 為 as-of。季度財報最新至 2026-09-30 (FQ3 2026), 下次財報 2027-02-11 (尚未發布)。價格與 info 快照來自 yfinance `info` 欄位 (currentPrice 112.72), `fast_info` 本次回傳失敗, 價格的確切時間戳無法確認。

## Revenue & profitability
單位: 年度與 TTM 以 USD B 表示, 季度以 USD M 表示。

**營收 (USD B)**
- 2022: 5.10 / 2023: 5.48 / 2024: 6.15 / 2025: 6.90
- 2022-2025 3 年 CAGR 約 10.6%。YoY: 2023 +7.4%、2024 +12.2%、2025 +12.2%。
- TTM (Q4'25 至 Q3'26) 營收 7.80B, 與 info `totalRevenue` 7.799B 一致。
- 季度 (USD M): Q3'25 1,754.1 → Q3'26 1,990.6, YoY +13.5%, 與 info `revenueGrowth` 0.135 一致。
- 分部營收: yfinance 未提供分部資料, longBusinessSummary 僅描述業務面向 (資訊管理、數據中心、資產生命週期管理等), 分部營收與占比 = DATA_UNAVAILABLE。

**獲利率趨勢 (以 Operating Revenue 為分母)**

| 年度 | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|
| 2022 | 57.1% | 20.5% | 10.9% |
| 2023 | 57.0% | 20.3% | 3.4% |
| 2024 | 56.2% | 19.7% | 2.9% |
| 2025 | 55.4% | 20.3% | 2.1% |
| TTM (Q4'25–Q3'26) | 53.9% | 20.8% | 5.9% |

- 毛利率自 2022 的 57.1% 連續下滑至 2025 的 55.4%, TTM 進一步降至 53.9%, 與 info `grossMargins` 0.539 一致。
- 營業利益率相對穩定在約 20%, TTM 20.8% (與 info `operatingMargins` 0.208 一致)。
- 淨利率 2022 高點 10.9% 後大幅下降, 2025 僅 2.1%。2025 年度淨利 USD 144.6M 受大額非經常性項目影響 (年度 Total Unusual Items -USD 359.5M, Special Income Charges -USD 253.9M)。TTM 淨利 USD 458.5M (季度加總), 淨利率回升至 5.9%。
- 數據核對: info `trailingEps` 1.53 × 流通股數 297.8M ≈ USD 455.6M, 與 TTM 淨利 USD 458.5M 誤差約 0.6%, 通過。
- ROE: 股東權益為負 (FY2025 USD -981.0M; Q3'26 USD -1,388.2M), ROE 無經濟意義 = n/m (info `returnOnEquity` 欄位缺失 = n/a)。
- ROIC (估計): TTM EBIT USD 1,484.9M × (1 - 27.9%, FY2025 稅率) ÷ Q3'26 Invested Capital USD 16.58B ≈ 6.5%。此為模型估算值, 非工具直接輸出。
- ROA: info `returnOnAssets` 4.7%。

## Cashflow & balance sheet
**現金流 (USD B, 年度)**

| 年度 | 營運現金流 (OCF) | 資本支出 (Capex) | 自由現金流 (FCF) | 股利支付 |
|---|---|---|---|---|
| 2022 | 0.93 | -0.88 | 0.04 | -0.72 |
| 2023 | 1.11 | -1.35 | -0.23 | -0.74 |
| 2024 | 1.20 | -1.85 | -0.66 | -0.79 |
| 2025 | 1.34 | -2.35 | -1.01 | -0.92 |
| TTM (Q4'25–Q3'26) | 1.70 | -2.34 | -0.63 | -1.02 |

- FCF 定義為 OCF + Capex (與 yfinance quarterly FCF 列一致, 例如 Q4'25: 500.0 - 570.5 = -70.5 USD M)。
- FCF 利潤率: FY2025 -14.6%; TTM -8.1%。
- FCF / NI: FCF 為負, 比率 = n/m。REIT 淨利含大額折舊 (FY2025 D&A USD 1,057M), 以 OCF/NI 判讀意義有限; TTM OCF/NI 約 3.7x 僅供參考。
- 現金股利覆蓋: TTM OCF / 股利 = 1.70 / 1.02 = 1.67x; FY2025 為 1.46x。OCF 可覆蓋股利, 但無法覆蓋資本支出。
- 資本支出占營收比: 2022 17.3% → 2025 34.0%, 擴張資本支出明顯加速 (數據中心建置)。

**資產負債表 (Q3'26, 2026-09-30, USD B)**
- 總資產 22.32; 總負債 23.32; 股東權益 -1.39 (含少數股權 0.39 之總權益 -1.00)。
- 總負債 (含租賃) 20.16 = 長期負債 16.74 + 流動負債 (current debt) 1.23 + 租賃負債 2.19。
- 現金 0.19 (USD M 188.2)。
- 淨負債 (yfinance Net Debt 定義, 不含租賃) 17.78; 含租賃 19.97。
- 淨負債 / 標準化 EBITDA (info ebitda 2.64): 不含租賃約 6.7x, 含租賃約 7.6x。
- 流動比率 0.55 (current assets 2.10 / current liabilities 3.79); 速動比率 0.45 (info `quickRatio` 0.448)。營運資金 USD -1.69B, 較 FY2025 的 -0.68B 惡化。
- 負債 / 權益: 權益為負, n/m (info `debtToEquity` = n/a)。
- 有息負債趨勢: Q3'25 18.48 → FY25 19.05 → Q3'26 20.16 (USD B), 一年增約 9.1%。流動債務由 FY25 0.22 跳升至 Q3'26 1.23, 近期到期債務增加。
- 利息覆蓋: TTM EBIT 1,484.9M ÷ TTM 利息費用 (FY 利息列 Q4'25–Q3'26 加總約 897.9M) ≈ 1.65x, 偏低。
- 有形帳面價值 (Tangible Book): Q3'26 USD -7.88B。

## Capital allocation & insider signal
**資本配置**
- 股利: info `dividendRate` 3.97 USD/股, `dividendYield` 3.52%。TTM 現金股利 USD 1,022M。GAAP EPS 覆蓋: 3.97 / 1.53 ≈ 2.6x (info `payoutRatio` 2.26)。以 forward 2.72 計, 股利約為其 146%。yfinance 的 EPS 序列 (earnings_dates) 數值高於 GAAP EPS, 推測為調整後每股數字 (AFFO 類), 但工具未明示口徑, 此點標為推論。若以調整後數字計, TTM 季 EPS 加總約 2.45, 股利約為其 162%, 股利覆蓋偏緊。
- 買回: 未見買回; 股本由 FY2022 290.8M 股增至 Q3'26 297.8M 股 (年增約 0.6%–0.8%)。
- 併購: 購買業務 2022 USD -876.9M、2023 -57.7M、2024 -188.2M、2025 -144.8M。
- 資本支出 (見上表) 為最大現金用途, TTM 約 USD 2.34B, 高於 OCF。
- 股權激勵 (SBC) TTM 約 USD 138M。
- 融資缺口: FY2025 資本支出 + 股利 - OCF ≈ USD 1.93B, 由淨舉債 USD 2.38B 填補。

**內部人交易 (yfinance insider, 資料至 2026-12-01)**
- 統計期間: 2026-07-02 至 2027-01-02 (6 個月)。
- 公開市場賣出 (Sale) 合計約 USD 27.7M, 共 246,209 股。其中 CEO William Meaney 約 USD 21.5M (192,370 股, 2026-08-07 至 2026-12-01 每月一次, 含 38,474 股 @ $37.00 選擇權行使後賣出); Officer Mark Kidd 約 USD 2.5M (22,000 股); Greg McIntosh 約 USD 3.8M (31,839 股)。
- 若將 2026-07-01 (邊界日) 一筆 CEO 與 Kidd 交易計入, 合計約 USD 33.2M。
- 相對市值: 約 0.08%–0.10% (USD 27.7M–33.2M ÷ 市值 USD 33.57B)。相對流通股數 0.08%。
- 買進: 6 個月內無公開市場買進。最近一筆買進為 2025-11-19 董事 Christie Barton Kelly 買入 33 股 (約 USD 3.0K)。
- 形式判讀: CEO 交易呈每月固定股數、搭配選擇權行使, 形式上與預定交易計畫一致, 但資料無法確認是否為 10b5-1 計畫。規模相對市值很小, 但方向為淨賣出, 是中性偏負的信號。
- 脈絡 (窗口外): 2026-03-02 至 03-05 CEO 大額賣出合計約 USD 46.6M, 2026-03-19 Mithu Bhargava 賣出約 USD 6.2M。
- 持股: 內部人持股 0.87%; 機構持股 88.1% (1,591 家)。

## Valuation
以 USD 計, 價格 112.72 (info), 市值 USD 33.57B, EV USD 54.26B, 流通股 297.8M。

- Trailing P/E: 73.7x (GAAP TTM EPS 1.53)。REIT 因折舊大, GAAP P/E 失真, 僅供參考。
- Forward P/E: 41.5x (forward EPS 2.72)。口徑與 earnings_dates 序列可能不同, 未確認。
- EV/EBITDA: 20.6x (info enterpriseToEbitda)。EV/Revenue: 6.96x。
- P/S (TTM): 約 4.3x (市值 33.57B ÷ TTM 營收 7.80B)。
- P/OCF (TTM): 約 19.7x (市值 ÷ TTM OCF 1.70B)。
- P/FCF: TTM FCF 為負, n/m。
- P/B: 權益為負, n/m (info priceToBook -24.2 不具經濟意義)。
- 股利殖利率: 3.52%。
- 分析師目標價 (平均): USD 137.83, 12 位分析師, 相對現價 +22.3%。info `recommendationKey` = none (n/a)。
- 價格位置: 52 週區間 USD 81.74–134.68; 現價較 52 週高點低約 16.3%, 較 52 週低點高約 37.9%。50 日均線 110.32, 200 日均線 116.91 (現價低於 200 日均線約 3.6%)。
- Beta: 1.224。空頭占流通股比 3.6%。
- 同業中位數: 無工具來源, 以下為模型估計 (標示 estimate), 非由資料推得:
  - Forward P/E (P/AFFO 口徑) 約 18–22x。
  - EV/EBITDA 約 18–22x。
  - P/S 約 5–7x。
  - 股利殖利率約 4%。
  - 淨負債 / EBITDA 約 5–6x。
  - 利息覆蓋 (EBIT/利息) 約 3x。
- 相對判讀: 以上估計下, IRM 的 EV/EBITDA 與 P/S 落在同業估計區間上緣或以上, 其槓桿與利息覆蓋則明顯劣於估計中位數, 估值溢價缺乏財務體質支持 (此為基本面判讀, 非交易建議)。

## Key catalysts
- 下次財報: 2027-02-11 (yfinance 顯示 13:00 UTC), 屬 DATE 之後, 尚未發布。
- EPS 共識: 2027-02-11 (FQ4 2026) 季報 EPS 估計 0.69, 較 FQ3 2026 實際 0.64 高 7.8%; 較 FQ4 2025 實際 0.61 (2026-02-12 公布) 高約 13%。
- 近期財報表現 (earnings_dates): 最近 11 季中 7 季 EPS 優於估計, 最近 5 季全數優於估計。2026-04-30 季報超標 +15.76%。口徑同前, 為 yfinance 的 EPS 序列。
- 營運指引 (guidance) 文字: DATA_UNAVAILABLE (工具不提供)。
- 分部結構變化: DATA_UNAVAILABLE。
- 資本支出進度: TTM 資本支出 USD 2.34B, 數據中心建置為主要資金去向, 後續現金流與負債變化是關鍵觀察點。
- 債務再融資: 流動債務 Q3'26 升至 USD 1.23B, 短期到期與再融資條件值得追蹤。
- 內部人交易: CEO 每月賣出若持續, 對市場情緒有影響, 規模相對市值小。

## Metrics table
單位: 市值、營收、現金流、負債以 USD B 或 USD M 表示; 比率以 % 或 x 表示。Sector median 欄位全部為模型估計 (estimate), 非工具資料。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 7.80 | +13.5% (季 YoY) | 不適用 (estimate 無 sector 營收值) | 良好 |
| 營收 3 年 CAGR (2022–2025) | 10.6% | FY25 YoY +12.2% | 約 5%–8% (estimate) | 優於估計 |
| 毛利率 TTM | 53.9% | 2025 55.4%, 2022 57.1% | 不適用 | 偏弱, 連續下滑 |
| 營業利益率 TTM | 20.8% | 2025 20.3% | 約 25%–35% (estimate, EBITDA 口徑) | 中性偏弱 |
| 淨利率 TTM | 5.9% | 2022 10.9% | 約 10%–15% (estimate) | 偏弱 |
| ROE | n/m (權益為負) | n/a | 約 5%–10% (estimate) | 不適用 |
| ROIC (估計) | 約 6.5% | n/a | 約 5%–7% (estimate) | 中性 |
| OCF TTM (USD B) | 1.70 | FY25 +12.0% | 不適用 | 良好 |
| FCF TTM (USD B) | -0.63 | FY25 -1.01 (vs FY24 -0.66) | 約 0 至正值 (estimate) | 弱 |
| FCF 利潤率 TTM | -8.1% | FY25 -14.6% | 約 0%–10% (estimate) | 弱 |
| FCF / NI | n/m (FCF 為負) | n/a | 約 0.9 以上為健康 (任務基準) | 弱 |
| 股利 / OCF 覆蓋 (TTM) | 1.67x | FY25 1.46x | 約 1.2x–1.5x (estimate) | 可接受 |
| 股利 / GAAP EPS 覆蓋 | 約 0.39x (EPS 1.53) | n/a | 約 0.8x–1.0x (estimate, AFFO 口徑) | 偏弱 (GAAP 口徑) |
| 淨負債 (不含租賃, USD B) | 17.78 | +9.3% (vs FY25 16.27) | 不適用 | 偏高 |
| 淨負債 / EBITDA (不含租賃) | 約 6.7x | n/a | 約 5x–6x (estimate) | 偏高 |
| 利息覆蓋 (EBIT / 利息) TTM | 約 1.65x | n/a | 約 3x (estimate) | 弱 |
| 流動比率 | 0.55 | FY25 0.74 | 約 1.0x (estimate) | 弱 |
| 負債 / 權益 | n/m (權益為負) | n/a | 約 1x–2x (estimate) | 弱 |
| 股東權益 (USD B) | -1.39 | Q3'25 -0.88 | 不適用 | 弱 |
| 資本支出 / 營收 | 約 34.0% (FY25) | FY24 30.1% | 約 10%–20% (estimate) | 偏高, 擴張中 |
| 股本增加 (股數) | 297.8M | Q3'25 295.5M (+0.8%) | 約 1%–2% (estimate) | 中性 |
| 內部人淨買賣 (6 個月) | 約 USD -27.7M 賣出 | n/a | 不適用 | 中性偏負 |
| P/E (Trailing, GAAP) | 73.7x | n/a | 不適用 (REIT 失真) | 偏貴 |
| P/E (Forward) | 41.5x | n/a | 約 18x–22x (estimate, P/AFFO) | 偏貴 |
| EV/EBITDA | 20.6x | n/a | 約 18x–22x (estimate) | 中性偏貴 |
| P/S (TTM) | 約 4.3x | n/a | 約 5x–7x (estimate) | 未偏貴 (相對營收) |
| P/OCF (TTM) | 約 19.7x | n/a | 不適用 | 中性 |
| P/FCF | n/m (FCF 為負) | n/a | 不適用 | 不適用 |
| 股利殖利率 | 3.52% | n/a | 約 4% (estimate) | 中性 |
| 分析師目標價 (平均) | USD 137.83 (+22.3%) | n/a | 不適用 | 正面 (樣本 12 家) |

## Red flags
- 股東權益為負: Q3'26 USD -1.39B, 且較 Q3'25 的 -0.88B 惡化。有形帳面價值 USD -7.88B。
- TTM 自由現金流為負 (USD -0.63B), 資本支出 (USD 2.34B) 超過營運現金流 (USD 1.70B), 擴張需靠舉債。
- 有息負債 Q3'26 USD 20.16B (含租賃), 一年增約 9%; 淨負債 / EBITDA 約 6.7x (不含租賃)。
- 利息覆蓋 (EBIT / 利息) 約 1.65x, 利率上升或 EBIT 下滑時緩衝薄。
- 流動比率 0.55, 營運資金 USD -1.69B; 流動債務由 FY25 USD 0.22B 升至 Q3'26 USD 1.23B。
- 淨利率由 2022 的 10.9% 降至 TTM 5.9%; 毛利率連續 4 年下滑 (57.1% → 53.9%)。
- GAAP 股利覆蓋不足 (股利 / EPS 約 2.6x, yfinance payoutRatio 2.26); 若以調整後 EPS 序列估算亦超過 100%。
- 內部人 6 個月淨賣出約 USD 27.7M (CEO 為主, 每月固定規模), 方向為賣出, 規模相對市值小。
- 估值 (trailing P/E 73.7x, EV/EBITDA 20.6x) 相對財務體質偏貴。
- 資料限制: `fast_info` 本次回傳失敗, 價格時間戳無法確認; 分部營收與營運指引 = DATA_UNAVAILABLE; ROE 與 D/E 工具未提供 (權益為負, 本身無意義); 同業中位數為模型估計, 非工具資料。

FUNDAMENTALS REPORT COMPLETE
