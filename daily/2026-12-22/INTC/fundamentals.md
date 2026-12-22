# Fundamentals — INTC as of 2026-12-22

單位說明：本報告金額皆為 USD，以 B（十億美元）或 M（百萬美元）標示；未使用 億。

## Executive summary
Intel 財務體質仍處於轉型期：2025 年 GAAP 營業利益約 0、自由現金流為 -4.95B USD，但 TTM 營收回升至 59.89B USD（yfinance revenueGrowth +20.9%），且 2026 年連續四季 Reported EPS 超越分析師預期。估值上，forward P/E 約 33.0x、EV/EBITDA（TTM）約 17.1x、P/S 約 5.3x，相對半導體同業粗估中位數偏貴；股價約 58.8 USD，低於 50 日（67.49）與 200 日（88.65）均線，較 52 週高點 142.35 USD 回落約 59%，分析師平均目標價 86.81 USD。整體判讀為獲利與現金流尚未穩定、估值仰賴獲利復甦兌現；部分 TTM 數據彼此不一致（見 Red flags），下游引用時需留意。

## Revenue & profitability

**營收與利潤率（USD B，來源：yfinance annual financials / info）**

| 年度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|---|---|
| 2022 | 63.05B | — | 42.6% | 3.7% | 12.7% |
| 2023 | 54.23B | -14.0% | 40.0% | 0.1% | 3.1% |
| 2024 | 53.10B | -2.1% | 32.7% | -8.9% | -35.3% |
| 2025 | 52.85B | -0.5% | 34.8% | 0.0% | -0.5% |
| TTM（info） | 59.89B | +20.9% | 40.2% | 10.3% | -20.1%（GAAP，見 Red flags） |

- 3 年營收 CAGR（2022→2025）約 -5.7%；2025 年 YoY 約 -0.5%，營收大致持平。
- TTM 營收 59.89B 顯示 2026 年營收已明顯回升；yfinance 未提供分季營收與分部營收數字，成長來源無法量化。
- 分部：longBusinessSummary 列出三大分部 CCG（Client Computing）、DCAI（Data Center & AI）與 Intel Foundry；分部營收占比為 n/a（DATA_UNAVAILABLE）。
- 毛利率 2022 至 2024 年下滑約 10 個百分點，2025 年回升至 34.8%，TTM 為 40.2%。
- 2025 年營業利益約 -0.02B（幾乎為 0），但營業外含 Gain On Sale Of Business 5.32B USD（yfinance cashflow / income 欄位），使 2025 年 Pretax Income 轉為 1.56B USD。此為一次性收益，不應外推為常態獲利。
- 研發費用（R&D）2025 年為 13.77B USD，較 2024 年 16.55B 下降約 16.8%。

**獲利能力與回報**
- ROE：TTM -9.6%（yfinance）；2025 年以 Net Income（-0.27B）/ Stockholders Equity（114.28B）計算約 -0.2%。
- ROA：TTM 1.8%（yfinance）。
- ROIC（2025 估算）：NOPAT（營業利益 × (1 - 稅率 25.6%)）約 -0.02B，除以 Invested Capital 160.87B，約 0%；TTM ROIC 無直接欄位，標示 n/a。
- 利息覆蓋（2025）：EBIT 2.65B / Interest Expense 1.09B ≈ 2.4x，偏低。

## Cashflow & balance sheet

**現金流（USD B）**

| 年度 | 營運現金流（OCF） | 資本支出（Capex） | 自由現金流（FCF） | FCF 利潤率 | FCF / NI |
|---|---|---|---|---|---|
| 2022 | 15.43 | 24.84 | -9.41 | -14.9% | n/m（NI 為正但 FCF 為負） |
| 2023 | 11.47 | 25.75 | -14.28 | -26.3% | n/m（NI 1.69B，FCF 為負） |
| 2024 | 8.29 | 23.94 | -15.66 | -29.5% | n/m（NI 為 -18.76B） |
| 2025 | 9.70 | 14.65 | -4.95 | -9.4% | n/m（NI 為 -0.27B） |
| TTM（info） | 17.47 | n/a | 0.81 | 1.3% | n/m |

- FCF / NI 在 NI 接近 0 或為負時失去判讀意義，本報告以 FCF 絕對值與 FCF 利潤率作主要判斷。2022 至 2025 年四年 FCF 皆為負。
- Capex 占營收：2022 39.4%、2023 47.5%、2024 45.1%、2025 27.7%；2025 年 Capex 較 2024 年下降約 38.8%，為最顯著的下降。
- 2025 年 FCF 較 2024 年改善約 10.7B USD，主因 Capex 減少。TTM FCF 轉正為 0.81B USD，屬轉折訊號，但幅度仍很小。
- SBC 2025 年 2.43B USD（2024 年 3.41B）。

**資產負債表（USD B，2025-12-31 年報）**
- 現金及約當現金 14.27B；含短期投資 37.42B。
- 總債務 46.59B（長期債務 44.09B + 短期債務 2.50B）。
- 淨負債：年報口徑（yfinance Net Debt）32.32B（2024 年 41.76B）；TTM 口徑（totalDebt 50.13B - totalCash 54.00B）則為淨現金約 3.87B。兩種口徑差異大，本報告以年報口徑為準。
- 流動比率：TTM 2.21x（yfinance）；2025 年以 Current Assets 63.69B / Current Liabilities 31.58B 計算約 2.02x。Quick ratio TTM 1.75x。
- Debt / Equity：yfinance 38.1%；2025 年以總債務 / Stockholders Equity（114.28B）計算約 40.8%。
- 股東權益 114.28B；含非控制權益總權益 126.36B；Minority Interest 由 2024 年 5.76B 升至 2025 年 12.08B，增幅約 110%，來源未確認。
- 有形帳面價值（TBV）87.60B；Book value per share 21.64 USD；P/B 2.74x。
- 營運資金由 2024 年 11.66B 升至 2025 年 32.11B。

## Capital allocation & insider signal

**資本配置**
- 股利：2025 年為 0；2024 年 1.60B、2023 年 3.09B、2022 年 6.00B。目前 dividendYield 0、payoutRatio 0，股利覆蓋率 n/a。
- 買回：2022 至 2025 年無買回（2021 年 2.42B）。
- 股本稀釋：年底普通股數由 2024 年 4.330B 股增至 2025 年 4.994B 股，增幅約 15.3%；yfinance 最新 sharesOutstanding 為 5.315B 股，較 2025 年底再增約 6.4%。
- 2024 年 Issuance of Capital Stock 為 12.71B USD；2025 年現金流表中對應欄位為 null，2025 年股本增加的現金來源無法從 yfinance 確認，標示 DATA_UNAVAILABLE。

**內部人交易（最近 6 個月，yfinance insider；清單因輸出截斷僅取得前 19 筆）**

| 日期 | 人員 | 職位 | 交易 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-11-02 | TAN LIP-BU | CEO | 買入（@64.73） | 150,000 | 9.71 |
| 2026-08-11 | TAN LIP-BU | CEO | 買入（@95.00） | 105,263 | 10.00 |
| 2026-05-29 | CHANDRASEKARAN N. | CTO / COO | 賣出（@118.28） | 21,024 | 2.49 |
| 2026-05-01 | MILLER BOISE APRIL | Officer | 賣出（@99.53） | 40,256 | 4.01 |

- 可辨識之公開市場交易：買入合計 19.71M USD，賣出合計 6.49M USD，淨買入約 13.2M USD。
- 其餘多為董事與高管之授予類紀錄（Value 欄位為 null），不計入買賣判斷。
- 規模：淨買入 13.2M USD 相對市值 314.65B USD 約 0.004%，屬象徵性訊號。
- 方向：CEO 於 2026-08 與 2026-11 兩次買入，價格（95.00、64.73）皆高於目前股價（約 58.8），屬逆勢加碼訊號，但樣本小。

## Valuation

| 指標 | 數值 | 說明 |
|---|---|---|
| 股價（參考） | 約 58.8 USD | info previousClose 58.80；fast_info last_price 59.20（cnyes 快取）；info fulldayPrice 56.77 |
| 市值 | 314.65B USD | info marketCap；5.315B 股 × 58.8 ≈ 312.5B，大致吻合 |
| 企業價值 EV | 327.42B USD | info enterpriseValue |
| Trailing P/E | n/a | GAAP trailingEps -2.36，為負值 |
| Forward P/E | 33.0x | forwardEps 1.794 USD |
| EV/EBITDA（TTM） | 17.1x | EBITDA TTM 19.14B USD |
| EV/Revenue（TTM） | 5.47x | |
| P/S（TTM） | 5.25x | |
| P/B | 2.74x | |
| P/FCF（TTM） | 約 390x | FCF TTM 0.81B USD，基數極低，n/m |
| 52 週區間 | 34.95 – 142.35 USD | 現價位於區間約 22% 處，距高點約 -59% |
| 50 日 / 200 日均線 | 67.49 / 88.65 USD | 股價低於兩條均線 |
| 分析師平均目標價 | 86.81 USD | 42 位分析師，recommendationKey "buy"，相對現價約 +47.6% |
| Beta | 2.44 | |

- 同業比較：半導體產業中位數為粗估（非 yfinance 提供），以 forward P/E 約 25–30x、EV/EBITDA 約 15–20x、P/S 約 4–6x、P/B 約 3–4x 作參考。INTC forward P/E 高於估計區間，EV/EBITDA 位於區間內，P/B 低於估計，反映市場對獲利轉折仍保留懷疑。
- 估值依賴獲利復甦：forward EPS 1.79 USD 相對 2026 年四季 Reported EPS 合計 1.38 USD（0.15 + 0.29 + 0.42 + 0.52）仍需再成長約 30%。

## Key catalysts
- 下次財報：2027-01-28（yfinance 預估，EPS 估計 0.25 USD），位於 as-of 日期之後，屬預定事件。
- 近四季 Reported EPS 與預估（yfinance earnings_dates）：
  - 2026-10-29（Q3）：0.52 vs 0.40，超預期 30.3%
  - 2026-07-23（Q2）：0.42 vs 0.22，超預期 94.6%
  - 2026-04-23（Q1）：0.29 vs 0.01，超預期 2108.7%
  - 2026-01-22（Q4 2025）：0.15 vs 0.08，超預期 81.5%
  - 連續四季超預期；但 Reported EPS 口徑（GAAP 或 non-GAAP）資料未標示，需確認。
- 歷史波動大：2025-07-24 Reported EPS -0.10（預估 0.01）；2024-10-31 Reported EPS -0.46（預估 -0.03）。
- 近期事件：info 提及與 Infosys 之 AI fabric 合作，以及與 Altera 之 Edge / Physical AI 參考方案；營收貢獻無量化資料。
- 資本支出走勢：Capex 2025 年下降是否延續，為後續觀察重點。
- 資料時效：本報告未採用 as-of 日期之後的資料；insider 最新紀錄為 2026-11-02，位於 as-of 之前。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（年，USD B） | 52.85（2025） | -0.5% | n/a | 持平，偏弱 |
| 營收（TTM，USD B） | 59.89 | +20.9% | n/a | 回升中 |
| 營收 3Y CAGR（2022→2025） | -5.7% | n/a | 約 +3% 至 +8% | 偏弱 |
| 毛利率（2025 / TTM） | 34.8% / 40.2% | +2.1pt / n/a | 約 45%–55% | 偏低 |
| 營業利益率（2025 / TTM） | 0.0% / 10.3% | +8.9pt / n/a | 約 20%–30% | 偏低 |
| 淨利率（2025 / TTM GAAP） | -0.5% / -20.1% | +34.8pt / n/a | 約 15%–25% | 差 |
| ROE（TTM） | -9.6% | n/a | 約 15%–25% | 差 |
| ROIC（2025 估算） | 約 0% | n/a | 約 10%–15% | 差 |
| FCF（2025，USD B） | -4.95 | +10.7B（較 2024 之 -15.66） | 估計為正 | 差 |
| FCF 利潤率（2025 / TTM） | -9.4% / 1.3% | 改善 | 約 10%–20% | 差 |
| FCF / NI | n/m | n/a | 約 >0.9 | n/m |
| 流動比率（TTM） | 2.21x | n/a | 約 1.5x–2.5x | 合理 |
| Debt / Equity | 38.1%（yf）/ 40.8%（2025 計算） | n/a | 約 30%–50% | 中性 |
| 淨負債（年報口徑，USD B） | 32.32 | 較 2024 之 41.76 下降 | 約 0–1x EBITDA | 中性偏弱 |
| 利息覆蓋（2025，EBIT / 利息） | 2.4x | n/a | 約 >5x | 偏弱 |
| Capex / 營收（2025） | 27.7% | 較 2024 之 45.1% 下降 | 約 10%–20% | 偏高 |
| 股利 / 買回（2025） | 0 / 0 | 股利較 2024 之 1.60B 歸零 | n/a | 無回饋股東 |
| 股數 YoY（年底，B 股） | 4.994 | +15.3% | 約 0%–2% | 稀釋 |
| 內部人淨買入（6 個月，可辨識紀錄） | 約 +13.2M USD | n/a | n/a | 象徵性偏多 |
| Forward P/E | 33.0x | n/a | 約 25x–30x | 偏貴 |
| Trailing P/E | n/a（EPS 為負） | n/a | 約 30x–40x | n/a |
| EV/EBITDA（TTM） | 17.1x | n/a | 約 15x–20x | 中性 |
| P/S（TTM） | 5.25x | n/a | 約 4x–6x | 中性偏貴 |
| P/B | 2.74x | n/a | 約 3x–4x | 中性 |
| P/FCF（TTM） | 約 390x | n/a | n/a | n/m |
| 分析師平均目標價 | 86.81 USD（+47.6%） | n/a | n/a | 分析師偏多 |
| Beta | 2.44 | n/a | 約 1.2–1.5 | 波動高 |

註：Sector median 為粗估，非 yfinance 提供，僅供相對比較。

## Red flags
- 2025 年 FCF 為 -4.95B USD，仍需 14.65B 資本支出；TTM FCF 僅 0.81B，邊際極薄。
- GAAP 獲利品質低：2025 年營業利益約 0，淨利轉正依賴 5.32B USD 資產處分收益等一次性項目。
- TTM 數據彼此不一致：yfinance TTM profitMargins -20.1% 與 trailingEps -2.36（隱含 TTM GAAP 淨損約 12B USD，兩者約略一致），但與 2025 年全年淨損僅 -0.27B、以及 2026 四季 Reported EPS 合計為正（1.38 USD）三者無法同時成立。需以季報原始資料確認 2026 年 GAAP 是否有大額非現金減損或其他重大項目。
- 股本稀釋：2025 年底股數 YoY +15.3%，最新股數較年底再增約 6.4%；2025 年現金流表未標示股票發行來源。
- 無股利、無買回：股東回報完全依賴股價升值。
- 利息覆蓋約 2.4x；總債務 46.59B USD 規模仍大。
- 少數股東權益由 5.76B 升至 12.08B USD，增幅約 110%，來源未確認。
- 股價 58.8 USD 低於 50 日與 200 日均線，較 52 週高點回落約 59%，Beta 2.44，波動極高。
- 估值依賴 forward EPS 1.79 USD 的成長兌現；forward P/E 33.0x 相對粗估同業中位數偏貴。
- 資料限制：yfinance 的 Yahoo cookie / crumb 取得失敗，部分 fast_info 與 info 欄位來自 cnyes 快取（source: cache，cached_at 2026-12-22T13:51:05 UTC）；insider 清單因輸出截斷僅取得前 19 筆；分部營收、分季營收、TTM ROIC 與 sector median 無直接資料，已標示 n/a 或 DATA_UNAVAILABLE。

FUNDAMENTALS REPORT COMPLETE
