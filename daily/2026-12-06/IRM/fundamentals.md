# Fundamentals — IRM as of 2026-12-06

## Executive summary
IRM 財務體質偏弱: TTM 營收 7.80B USD 仍維持 Q3'26 YoY +13.5% 的成長與約 20.8% 的營業利益率，但 TTM 自由現金流為負 (約 -0.63B USD)、淨負債 17.78B USD (約 6.7x TTM EBITDA)、股東權益為負 (-1.39B USD)，股利 (TTM 約 1.02B USD) 實質由舉債支應。估值偏高，以調整後 forward P/E 38.9x 與 EV/EBITDA 19.8x 計算，與高槓桿、負 FCF 的基本面相比缺乏安全邊際；外部分析師共識為 Buy (平均目標 138.73 USD，較現價 +31%)，但此僅為外部資料，不構成本報告結論。

## Revenue & profitability
**營收成長 (USD)**
- 年度營收: FY2022 5.10B → FY2023 5.48B → FY2024 6.15B → FY2025 6.90B。
- 3 年 CAGR (FY2022→FY2025) 約 10.6% (自行計算)。yfinance 僅提供 4 年年度資料，無法計算 5 年 CAGR (FY2021 欄位為 n/a)。
- 年增率: FY23 +7.4%、FY24 +12.2%、FY25 +12.2%。
- 季度: Q3'25 1.754B → Q3'26 1.991B，YoY +13.5%。但 Q3'26 較 Q2'26 (2.029B) 環比 -1.9%，為近 5 季首次季減。
- 分部: yfinance 無分部營收資料。longBusinessSummary 列出 information management、digital transformation、data centers、asset lifecycle management 等業務，但未提供各分部營收占比，標示 n/a。

**獲利能力 (USD)**
- 毛利率: FY22 57.1%、FY23 57.0%、FY24 56.1%、FY25 55.4%，連續三年下滑；TTM 53.9% (info grossMargins)。
- 營業利益率 (Operating Income): FY22 20.5%、FY23 20.3%、FY24 19.7%、FY25 20.3%；TTM 20.8%。
- GAAP 淨利率: FY22 10.9% (含一次性收益)、FY23 3.4%、FY24 2.9%、FY25 2.1%；TTM 5.9%。FY25 淨利 145M USD 受特殊項目壓抑: Special Income Charges -254M、Total Unusual Items -360M、Restructuring 229M。
- ROE: 股東權益為負，ROE 不具意義 (n/m)。info returnOnAssets 4.7%。
- ROIC (自行估算): FY25 營業利益 1.404B × (1 - 稅率 27.9%) ÷ 投入資本 15.45B ≈ 6.5%。
- EPS 口徑需注意: 季度 GAAP 稀釋 EPS 為 Q4'25 0.30、Q1'26 0.48、Q2'26 0.34、Q3'26 0.41 (TTM 約 1.53)，而 earnings_dates 的已報 EPS (調整後，多數為 REIT Core FFO 類口徑) 為 Q4'25 0.61、Q1'26 0.60、Q2'26 0.60、Q3'26 0.64 (TTM 約 2.45)。兩者差距大，下文估值分別標示。

## Cashflow & balance sheet
**現金流 (USD)**
- 營業現金流 (OCF): FY22 0.93B → FY23 1.11B → FY24 1.20B → FY25 1.34B (FY25 +12.0%)；TTM 1.70B (info operatingCashflow 1.704B，與季度加總一致)。
- 資本支出 (Capex): FY22 0.88B → FY23 1.35B → FY24 1.85B → FY25 2.35B (FY25 +26.6%)；TTM 約 2.34B (季度加總)。FY25 Capex 占營收約 34%。
- 自由現金流 (OCF - Capex): FY22 +0.04B → FY23 -0.23B → FY24 -0.66B → FY25 -1.01B；TTM -0.63B (季度 FCF 加總)。
- FCF 口徑差異: info freeCashflow 為 -0.45B，與季度加總 -0.63B 不一致，本報告以季度加總為準並標示差異未能確認來源。
- FCF margin: FY25 -14.6%；TTM 約 -8.1%。
- FCF / NI: FY25 因 FCF 為負，比率 n/m。OCF / NI 約 9.2x (FY25)，顯示 GAAP 淨利因大額折舊 (FY25 1.06B) 與特殊項目而被低估，REIT 應以 OCF 或 FFO/AFFO 評估 (AFFO 於 yfinance 無資料)。
- 股權激勵 (SBC): FY25 0.14B，TTM 約 0.14B。

**資產負債表 (USD，Q3'26 = 2026-09-30)**
- 總債務: 20.16B (Q3'25 18.48B，YoY +9.1%)。
- 淨負債: 17.78B (Q3'25 16.00B，YoY +11.2%)。淨負債連續 4 季上升。
- 現金及約當現金: 0.19B。
- 淨負債 / TTM EBITDA: 17.78B ÷ 2.64B (info ebitda) ≈ 6.7x。若以 FY25 statement EBITDA 2.12B 計算約 8.4x，口徑不同。
- 利息保障倍數 (TTM 營業利益 1.62B ÷ TTM 利息費用 0.90B): 約 1.8x。
- 流動比率: 0.55 (Q3'26)，Q3'25 為 0.66；速動比率 0.45 (info)。流動負債 Q3'26 達 3.79B (Q2'26 2.90B)，短期負債與遞延收入結構值得追蹤。
- 負債權益比 (Debt/Equity): 股東權益 -1.39B，不具意義 (n/m)。
- 有形淨值 (Tangible Book Value): FY25 -7.54B USD。每股帳面價值 -4.66 USD (info bookValue)。
- 不動產、廠房及設備淨額 (Net PPE): 13.03B (Q3'26，YoY +12.4%)；FY23 至 FY25 房屋與改良物 (Buildings and Improvements) 由 3.82B 增至 6.46B，顯示資本支出主要投入建築物與資產擴建。

## Capital allocation & insider signal
**資本配置 (USD)**
- 股利: 2026-12 宣告季度股利 0.993 USD (年化 3.97 USD，info dividendRate)，較前一季 0.864 USD 調升約 14.9%。殖利率 3.76%，5 年平均 3.44%。除息日 2026-12-15。
- 股利支付總額: FY22 0.72B → FY23 0.74B → FY24 0.79B → FY25 0.92B；TTM 約 1.02B (季度加總)。
- 股利覆蓋:
  - 以調整後 TTM EPS 2.45 計算，payout 約 162%。
  - 以 GAAP TTM EPS 1.56 計算，info payoutRatio 為 226%。
  - OCF / 股利 (TTM): 1.70B ÷ 1.02B ≈ 1.67x，OCF 可覆蓋股利。
  - FCF (扣除資本支出後) 為負，股利與資本支出由淨舉債支應 (FY25 Net Issuance Payments Of Debt +2.38B)。
- 回購: 現金流量表無股票回購項目，FY22-FY25 皆無回購記錄。
- 稀釋: 股本由 FY22 291M 股增至 FY25 296M 股 (約 +0.6%/年)，最新 sharesOutstanding 297.8M。
- 併購: FY25 Purchase of Business 145M USD，FY22 為 877M USD。

**內部人交易 (6 個月視窗 2026-06-06 至 2026-12-06，自 insider 資料計算)**
- 公開申報賣出 (Sale) 總額約 33.2M USD，股數約 0.29M 股:
  - CEO William Meaney 約 26.2M USD (6 筆月度規律出售)。
  - EVP Mark Kidd 約 3.2M USD。
  - Greg McIntosh 約 3.8M USD。
- 買進 (Purchase): 本視窗為 0 筆。
- 賣出規模對市值比: 33.2M ÷ 市值 31.44B ≈ 0.11%。
- 多數 CEO 賣出伴隨 Conversion of Exercise of derivative security (行使價 37.00 USD，每次 38,474 股)，呈每月固定節奏。此型態推測為既定計畫性質，但 yfinance 無法確認 10b5-1 計畫，此為推論。扣除期權行使後，實際持股淨減少小於毛額。
- 過去 24 個月 (2024-12 至 2026-12) 公開申報賣出合計約 260M USD，買進僅一筆 33 股 (約 3 千 USD，2025-11)。
- 內部人持股占比 0.87%。
- 機構持股占比 87.9% (1,591 家)。前三大: BlackRock 10.9% (季增 -3.2%)、Vanguard (Portfolio Management + Capital Management 合計約 15%)、State Street 5.7% (季增 -3.1%)。
- 空頭部位: 短期空頭 7.11M 股，占流通股 3.24%，回補天數 (shortRatio) 4.46。

## Valuation
**估值倍數 (以現價 105.56 USD，市值 31.44B USD 計)**
- P/E (GAAP TTM): 67.7x (info trailingPE，trailingEps 1.56)，受 GAAP 特殊項目影響，參考價值低。
- P/E (調整後 TTM): 約 43.1x (自行計算: 105.56 ÷ 2.45)。
- Forward P/E (FY2027 調整 EPS 估計 2.716): 38.9x。
- FY2026 調整 EPS 估計 2.517 (epsCurrentYear)，對應 P/E 41.9x。
- EV/EBITDA (TTM): 19.75x (EV 52.13B ÷ EBITDA 2.64B)。
- EV/Revenue: 6.68x。
- P/S (TTM): 4.03x (市值 31.44B ÷ 營收 7.80B)。
- P/FCF: n/m (TTM FCF 為負)。
- P/B: n/m (帳面價值為負，info priceToBook -22.6x)。
- PEG: 21.4x (info pegRatio)，成長率基礎不穩，參考價值低。
- 價格位置: 現價 105.56 USD 較 50 日均線 111.43 USD 低 5.3%，較 200 日均線 116.81 USD 低 9.6%；52 週區間 77.77-134.68 USD，距高點 -21.6%、距低點 +35.7%。52 週漲幅 +25.0%，同期 S&P 500 為 +6.6%。Beta 1.22。
- 估值基準: REIT 通常以 P/FFO 或 AFFO 估值，yfinance 無此資料。EV/EBITDA 與 P/S 之產業中位數為估計值，詳見下方指標表。

**分析師共識 (11 位)**
- recommendationMean 1.67 (Buy)。
- 目標價: 平均 138.73 USD、中位數 137.0 USD、最高 155.0 USD、最低 124.0 USD。平均目標相對現價 +31.4%。

## Key catalysts
- **下次財報**: 2027-02-11 (yfinance earnings_dates，isEarningsDateEstimate = false)，FY2026 Q4 調整 EPS 估計 0.69 USD。
- **最近一次財報**: 2026-11-05，Q3'26 調整 EPS 0.64 USD，優於估計 0.61 USD (+4.6%)。過去 24 季財報中 17 季優於 EPS 估計、7 季不及預期。
- **公司指引 (Guidance)**: yfinance 無資料，標示 n/a。
- **股利事件**: 2026-12-15 除息，每股 0.993 USD，股利較前一季調升約 15%。
- **分部與營運轉變**: yfinance 無分部資料。FY23-FY25 不動產資產大幅擴張 (Net PPE 9.01B → 12.01B)，與 longBusinessSummary 中數據中心 (data centers) 業務描述相符，但 Q3'26 營收環比下滑，擴張的獲利回收時程不明 (推論)。
- **利率與再融資**: 總債務 20.16B USD、TTM 利息費用 0.90B USD，利率走向會直接影響利息保障倍數 (目前 1.8x)。yfinance 無債務到期結構資料，標示 n/a。

## Metrics table
指標金額單位: USD (B = 十億美元，M = 百萬美元)。「Sector median (estimate)」為本報告依 REIT 產業一般水準之估計值，非 yfinance 資料，僅供參考。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 7.80 | Q3'26 +13.5% | 約 +5% (成長率估計) | 偏強 |
| 年營收 FY25 (USD B) | 6.90 | +12.2% | n/a | 偏強 |
| 毛利率 TTM | 53.9% | FY25 55.4%，較 FY24 -0.8pp | n/a | 中性偏弱 |
| 營業利益率 TTM | 20.8% | FY25 20.3%，較 FY24 +0.6pp | n/a | 中性 |
| GAAP 淨利率 TTM | 5.9% | FY25 2.1% (FY24 2.9%) | n/a | 偏弱 |
| ROE | n/m (股東權益為負) | n/a | n/a | 弱 |
| ROIC (FY25 自行估算) | 約 6.5% | n/a | 約 5-7% (估計) | 中性 |
| 營業現金流 TTM (USD B) | 1.70 | FY25 +12.0% | n/a | 偏強 |
| 自由現金流 TTM (USD B) | -0.63 | FY25 -1.01 (FY24 -0.66) | 正值 (估計) | 弱 |
| FCF margin TTM | -8.1% | FY25 -14.6% | 正值 (估計) | 弱 |
| FCF / NI | n/m | n/m | n/a | n/a |
| 資本支出 FY25 (USD B) | 2.35 | +26.6% | n/a | 高投入 |
| 淨負債 Q3'26 (USD B) | 17.78 | +11.2% | n/a | 偏弱 |
| 淨負債 / EBITDA (x) | 6.7 | n/a | 約 5-6x (估計) | 偏弱 |
| 利息保障倍數 (x) | 1.8 | n/a | 約 3x (估計) | 偏弱 |
| 流動比率 Q3'26 | 0.55 | Q3'25 0.66 | 約 1.0 (估計) | 偏弱 (REIT 結構性因素待確認) |
| 負債權益比 | n/m (股東權益 -1.39B) | n/a | 約 1-2x (估計) | 弱 |
| 股東權益 Q3'26 (USD B) | -1.39 | Q3'25 -0.88 | 正值 (估計) | 弱 |
| 股利殖利率 | 3.76% | 5 年平均 3.44% | 約 4% (估計) | 中性 |
| 股利 / 調整 EPS (payout) | 約 162% | n/a | n/a | 弱 |
| OCF / 股利 TTM | 1.67x | n/a | n/a | 中性 |
| 內部人 6 個月賣出 (USD M，毛額) | 33.2 | 買進 0 筆 | n/a | 偏弱 |
| P/E 調整後 TTM | 約 43.1x | n/a | n/a (REIT 常用 P/FFO) | 偏貴 |
| Forward P/E 調整後 | 38.9x | FY26 估計 41.9x | n/a | 偏貴 |
| P/E GAAP TTM | 67.7x | n/a | n/a | 參考價值低 |
| EV/EBITDA TTM | 19.8x | n/a | 約 18x (估計) | 偏貴 |
| P/S TTM | 4.0x | n/a | 約 7x (估計) | 相對估計中位偏低 |
| P/FCF | n/m | n/a | n/a | n/a |
| 分析師平均目標價 (USD) | 138.73 | 相對現價 +31.4% | n/a | 外部共識偏多 |

## Red flags
- **自由現金流連續 4 年為負**: FY22 +0.04B → FY23 -0.23B → FY24 -0.66B → FY25 -1.01B，TTM -0.63B。股利 (TTM 1.02B) 與資本支出 (TTM 約 2.34B) 缺口由淨舉債支應。
- **槓桿偏高且持續上升**: 淨負債 YoY +11.2%，淨負債 / EBITDA 約 6.7x，利息保障倍數約 1.8x，流動比率 0.55。
- **股東權益為負**: Q3'26 -1.39B USD，有形淨值 FY25 -7.54B USD，帳面價值相關指標失去參考意義。
- **股利覆蓋不足，且近期調升**: 調整後 payout 約 162%、GAAP payout 226%；股利於最近一季調升約 15%，在 FCF 為負的情況下增加現金支出 (推論)。
- **內部人持續賣出、零買進**: 6 個月毛額賣出 33.2M USD，24 個月約 260M USD，無實質買進。多數為期權行使後賣出，計畫性質待確認。
- **估值與基本面不匹配**: Forward P/E 38.9x、EV/EBITDA 19.8x，對應的是高負債、負 FCF 的資產結構。
- **獲利與營收動能轉弱跡象**: 毛利率連續三年下滑 (FY22 57.1% → FY25 55.4%)；Q3'26 營收環比 -1.9%。
- **資料一致性與缺口**:
  - FCF 口徑: info freeCashflow -0.45B vs 季度加總 -0.63B，差異來源未確認。
  - EPS 口徑: GAAP TTM 約 1.53-1.56 vs 調整後 TTM 約 2.45，yf trailingPE 採 GAAP 口徑會放大估值。
  - 缺漏: 無 FFO/AFFO、無分部營收、無公司指引、無債務到期結構、無 P/FFO。
  - fast_info 之 50/200 日均線與市值為 null，本報告改採 info 欄位；yfinance 認證 (cookie/crumb) 失敗，資料來自 cache (cached_at 2026-12-06T02:50 UTC)。
- **資料時效**: 最新財報為 Q3'26 (期末 2026-09-30，公布 2026-11-05)；最新內部人交易為 2026-12-01；報價為延遲報價，時間戳約 2026-12-05。所有資料均不晚於 DATE 2026-12-06，無超出分析日期之資料。

FUNDAMENTALS REPORT COMPLETE
