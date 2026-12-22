# Fundamentals — GFS (GlobalFoundries Inc., NasdaqGS) as of 2026-12-22

## Executive summary
GFS 的財務體質屬中性偏弱：TTM 營收 7.15B USD、淨利僅 197M USD（淨利率 2.8%，ROE 1.7%），但淨現金約 0.54B USD、流動比率 2.58x、負債權益比僅 0.14x，短期償債與槓桿壓力低。估值上 TTM P/E 112.9x 因獲利低谷而失真，前瞻 P/E 15.2x 完全仰賴 forward EPS 2.59（遠高於 TTM EPS 0.35 與本年度 EPS 1.99），EV/EBITDA 10.6x、P/FCF 約 51x，是否「便宜」取決於獲利能否從 TTM 低谷回升，目前尚無法從數據確認。

資料說明：本次 live feed 因 proxy 對 Yahoo 端點回 403 而失敗，所有數據皆取自 repo cache（`source: cache`，cached_at 2026-12-22T13:54 UTC），屬預期行為。所有數據日期皆不晚於 2026-12-22（最新財報 2026-11-04、最新內部人交易 2026-11-27），未發現需排除的 post-date 資料。

## Revenue & profitability
**營收趨勢**
- 年度營收（USD）：FY2022 8.11B → FY2023 7.39B → FY2024 6.75B → FY2025 6.79B。FY2022–FY2025 的 3 年 CAGR 約 -5.7%，FY2025 YoY 約 +0.6%。4 年 CAGR 因 feed 缺 FY2021 數據無法計算（n/a）。
- 季度營收：2026-09-30 季 1.90B（YoY 約 +12.5%，對 2025-09-30 季 1.69B）；2026 Q1 1.63B、Q2 1.79B、2025-12-31 季 1.83B。TTM 7.15B 相較 FY2025 的 6.79B 增約 +5.3%。
- 業務組成：info 中 `longBusinessSummary` 僅描述為主流晶圓代工，另有量子技術解決方案（與 U.S. DOE Genesis Mission、Xanadu 之合作），feed 未提供分部營收（segment mix: n/a）。

**利潤率**

| 年度 / 期間 | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|
| FY2022 | 27.6% | 15.6% | 17.9% |
| FY2023 | 28.4% | 16.2% | 13.8% |
| FY2024 | 24.5% | 10.8% | -3.9% |
| FY2025 | 24.9% | 11.7% | 13.0%（含 76M 一次性項目，且 FY2025 淨利 885M 與 TTM 差距大，需留意） |
| TTM（至 2026-09-30） | 28.5% | 11.7% | 2.8% |

- 2026-09-30 季 GAAP 淨損 -271M（淨利率約 -14.3%），但該季 EBIT 為 230M、有效稅率 feed 顯示 40%。淨損與 EBIT 之間的落差（約 -500M 以上）在 feed 中無項目明細，原因為 n/a，需查 10-Q 確認。
- 同季 earnings_dates 顯示調整後 EPS 0.53 對 estimate 0.51（+3.5%），GAAP 與調整後口徑差異明顯。

**ROE / ROIC**
- ROE（info）：1.7%；以 FY2025 淨利 885M 除以年末權益 11.93B 約 7.4%。
- ROIC（估計，非 feed 欄位）：TTM EBIT 839M × (1 - 25%) ÷ FY2025 invested capital 13.08B ≈ 4.8%。此為估計值，稅率假設 25%。

## Cashflow & balance sheet
**現金流品質**

| 指標 | FY2022 | FY2023 | FY2024 | FY2025 | TTM |
|---|---|---|---|---|---|
| 營業現金流（USD） | 2.62B | 2.13B | 1.72B | 1.73B | 1.66B |
| 資本支出（USD） | 3.06B | 1.80B | 0.63B | 0.72B | 1.23B |
| 自由現金流 FCF（USD） | -0.44B | 0.32B | 1.10B | 1.01B | 0.43B |
| FCF 利潤率 | -5.4% | 4.3% | 16.3% | 14.9% | 6.0% |
| FCF / NI | n/a | 0.31x | n/a（淨利為負） | 1.14x | 2.18x（TTM 淨利被 Q3 損失壓低，比值失真） |

- FCF/NI 在 FY2025 為 1.14x，高於 0.9 健康門檻；TTM 比值雖高，但分母淨利被單季 GAAP 損失壓低，不宜直接採信。
- FCF 利潤率從 FY2024 的 16.3% 降至 TTM 的 6.0%，主因資本支出在 2026 年回升（Q2 411M、Q3 301M）。

**資產負債表（USD）**
- 現金及短期投資：YE2025 3.10B → 2026-09-30 2.26B（9 個月減少約 0.85B）。
- 總負債（total debt）：YE2025 1.71B → 2026-09-30 1.72B。
- 淨現金：2026-09-30 約 +0.54B（total cash 2.26B 減 total debt 1.72B，以 info 欄位計算）；YE2025 約 +1.40B。
- 注意：`quarterly_bs` 的 `Net Debt` 欄位在 2026-09-30 為 139M、2026-06-30 為 35M，與 cash 減 debt 的結果不一致，判定為 feed 欄位定義差異，本報告以 cash 與 total debt 直接計算為準。
- 流動比率：2026-09-30 為 2.58x（流動資產 5.76B ÷ 流動負債 2.24B），YE2025 為 2.62x。
- 負債權益比：約 0.14x（total debt 1.72B ÷ 權益 11.93B）。info 的 debtToEquity 欄位為 14.317（百分比口徑）。
- 利息保障倍數（估計）：TTM EBIT 839M ÷ FY2025 利息費用 50M 約 17x，償債能力充足。

## Capital allocation & insider signal
**資本配置**
- 資本支出：FY2022 3.06B（營收 37.7%）→ FY2024 0.63B（9.3%）→ FY2025 0.72B（10.6%），TTM 1.23B（17.2%），2026 年呈回升趨勢，與先進製程或產能投資相關，但 feed 未提供資本支出用途說明。
- 買回：FY2024 200M、FY2025 5M；2026 YTD 為 Q1 430M、Q2 3M、Q3 91M，合計約 524M，已超過 TTM FCF 430M，買回缺口由現金減少支應。
- 股利：info 欄位顯示 dividendRate 0.48、trailingAnnualDividendRate 0.24、lastDividendValue 0.12，三者互相不一致；現金流量表中未見股利支出欄位。股利覆蓋率：n/a（資料不足且欄位矛盾）。
- 股本：流通股數由 YE2024 552.9M 增至 YE2025 555.9M，2026 年 info 的 sharesOutstanding 為 557.4M，稀釋約 +0.5%/年，SBC 每年約 0.19–0.20B（FY2025 200M）。

**內部人交易（2026-06-22 至 2026-12-22，共 29 筆）**
- 公開市場賣出：23,802 股，約 1.39M USD（AZAR SAMAK L 255.5K、RAMAN PRADHEEPA 450.3K、HOGAN MICHAEL JAMES 455.2K、DORCHAK GLENDA MARY 232.9K）。
- 公開市場買入：10,000 股，約 0.38M USD（LAZAR JACK R，董事，2026-11-06，價 38.00）。
- 淨額：約 -1.01M USD，占市值 22.02B USD 之 -0.005%，規模可忽略。
- 其他：2026-07-28 董事 RSU 授予（無現金）、HOGAN 贈與股票（不計入）。
- 內部人持股比例 0.12%（heldPercentInsiders 0.00118）。
- 空頭部位：shortPercentOfFloat 15.3%，sharesShort 7.88M，較上月 7.66M 增加；shortRatio（days to cover）1.65。流通股 157.1M，空單比例偏高。

## Valuation
以 2026-12-22 價 39.5 USD（regularMarketPrice；前收 40.12，日區間 38.89–40.00）計算。

- **市值**：22.02B USD（info marketCap；39.5 × 557.4M 股驗算一致）。企業價值 EV 21.54B USD。
- **P/E**：TTM 112.9x（EPS 0.35，獲利低谷失真）；前瞻 15.2x（forwardEps 2.59）；epsCurrentYear 1.99 對應 P/E 19.9x。前瞻 EPS 與本年度 EPS 亦有差距，需留意來源口徑。
- **EV/EBITDA**：10.6x（EBITDA TTM 2.03B，info 欄位）。
- **P/S**：TTM 3.08x（EV/Revenue 3.01x）。
- **P/FCF**：約 51x（市值 22.02B ÷ TTM FCF 0.43B）。
- **P/B**：1.85x（權益 11.93B）。
- **分析師共識**：22 位，recommendationMean 2.04（偏 buy），目標價中位數 55.0、平均 62.7、低 38.0、高 140.0。目前價位接近最低目標價；平均目標價較現價約 +59%。
- **技術位置**：現價低於 50 日均線 41.15 與 200 日均線 54.06；52 週區間 34.05–92.55，距 52 週高點約 -57%；52 週股價變動 +10.4%，同期 S&P 500 為 +6.4%。Beta 1.855。
- **與板塊中位數比較（估計，非 feed 數據）**：半導體（晶圓代工）板塊中位數約 forward P/E 25x、EV/EBITDA 14x、P/S 5x、P/FCF 30x、毛利率 40% 左右。GFS 在 forward P/E 與 EV/EBITDA 上低於板塊估計中位數，但 P/FCF 與 TTM P/E 高於板塊，估值結論取決於獲利回升假設。

## Key catalysts
- **下次財報**：feed 列為 2027-02-10（isEarningsDateEstimate = true，EPS 估計 0.59，屬估計日期）。
- **最近一季**：2026-11-04 公布，調整後 EPS 0.53 對估計 0.51（+3.5%）；近 12 季 earnings_dates 中 2024 年以後皆為 EPS beat（surprise 1.8%–34%）。
- **指引（guidance）**：feed 未提供管理層指引數字（n/a），無法評估下季營收或毛利率方向。
- **業務催化劑**：DOE Genesis Mission 合作（AI 與先進運算）、Xanadu 量子製造合作，均為 info 所述；金額與時程 n/a。
- **待確認事項**：2026-09-30 季 GAAP 淨損 -271M 的原因（一次性減損、稅務或其他）、2026 年資本支出計畫與買回持續性。

## Metrics table
金額單位：USD（B = 十億、M = 百萬）。TWD / KRW 之億換算規則不適用於本報告。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 7.15 | +5.3% vs FY2025；季度 YoY +12.5% | n/a | 中性（成長回升，但 3 年 CAGR -5.7%） |
| 營收 FY2025 (USD B) | 6.79 | +0.6% | n/a | 中性偏弱 |
| 毛利率 TTM | 28.5% | FY25 24.9%（+0.4pt vs FY24 24.5%） | 約 40% | 偏弱 |
| 營業利益率 TTM | 11.7% | FY25 11.7%（+0.9pt vs FY24 10.8%） | 約 15% | 偏弱 |
| 淨利率 TTM | 2.8% | FY25 13.0%；FY24 -3.9% | 約 10% | 弱（GAAP 獲利低谷） |
| ROE | 1.7%（TTM） | FY25 約 7.4%；FY24 約 -2.5% | 約 12% | 弱 |
| ROIC（估計） | 4.8% | n/a | 約 10% | 弱 |
| 營業現金流 TTM (USD B) | 1.66 | FY25 1.73 vs FY24 1.72（+0.5%） | n/a | 中性 |
| 資本支出 TTM (占營收) | 17.2% | FY25 10.6% vs FY24 9.3% | 約 10–15% | 中性偏弱（投資期） |
| FCF TTM (USD B) | 0.43 | FY25 1.01 vs FY24 1.10（-8%） | n/a | 偏弱 |
| FCF 利潤率 TTM | 6.0% | FY25 14.9% | 約 10–15% | 偏弱 |
| FCF / NI | 1.14x（FY25） | n/a | 約 1.0x | 健康（FY25 口徑） |
| 淨現金 (USD B) | +0.54（2026-09-30） | YE25 +1.40 | n/a | 中性（現金 9 個月減少 0.85B） |
| 流動比率 | 2.58x | YE25 2.62x | 約 2.0x | 健康 |
| 負債權益比 | 0.14x | YE25 0.14x | 約 0.5x | 健康 |
| 買回 2026 YTD (USD M) | 524 | FY25 5 | n/a | 偏弱（超過 TTM FCF） |
| P/E TTM | 112.9x | n/a | 約 35x | 失真（獲利低谷） |
| P/E forward | 15.2x | n/a | 約 25x | 偏低（依賴 EPS 2.59 可信度） |
| EV/EBITDA | 10.6x | n/a | 約 14x | 偏低 |
| P/S TTM | 3.08x | n/a | 約 5x | 偏低 |
| P/FCF | 約 51x | n/a | 約 30x | 偏高 |
| P/B | 1.85x | n/a | 約 3x | 中性 |
| 股息殖利率 | 1.19%（feed，欄位矛盾） | n/a | n/a | DATA_UNAVAILABLE（口徑不一致） |
| 內部人淨交易 6M (USD M) | -1.0（占市值 -0.005%） | n/a | n/a | 中性（規模可忽略） |
| 空頭占流通股 | 15.3% | 較上月 7.66M → 7.88M | 約 5% | 偏高（潛在逼空或放空壓力） |
| 最近季 EPS 超預期 | +3.5%（2026-11-04） | 近 12 季多數 beat | n/a | 健康 |
| 分析師平均目標價 vs 現價 | 62.7 vs 39.5（+59%） | n/a | n/a | 共識偏多，但離散度大（38–140） |
| 股價 vs 200 日均線 | 39.5 vs 54.1（-27%） | n/a | n/a | 弱勢 |

## Red flags
- **獲利與營收趨勢弱**：FY2022–FY2025 營收 CAGR -5.7%，FY2024 GAAP 淨損 -265M，TTM 淨利率僅 2.8%。
- **最近季 GAAP 淨損**：2026-09-30 季淨損 -271M，feed 未提供原因；調整後 EPS 與 GAAP 口徑差距大。
- **買回超過自由現金流**：2026 YTD 買回 524M，超過 TTM FCF 430M；現金 9 個月減少約 0.85B，需追蹤是否持續。
- **資本支出回升**：TTM 資本支出占營收 17.2%（FY2024 為 9.3%），FCF 利潤率由 16.3% 降至 6.0%。
- **前瞻 EPS 可信度**：forward EPS 2.59 相較 TTM EPS 0.35 增加約 7.4 倍，與本年度 EPS 1.99 亦有落差，估值結論高度依賴此數字。
- **空頭比例高**：15.3% 流通股空單，股價仍弱於 50 日與 200 日均線。
- **資料矛盾**：股利欄位（dividendRate 0.48 與 trailingAnnualDividendRate 0.24 與 lastDividendValue 0.12）互相矛盾且現金流無股利支出；`quarterly_bs` 之 Net Debt 與現金減負債不一致；info 的 fulldayPrice 37.72 與 regularMarketPrice 39.5 並存，本報告採 39.5。
- **數據來源**：live feed 失敗，全部數據來自 cache，且 guidance、segment mix、sector median 均缺乏 feed 數據，屬估計或 n/a。

FUNDAMENTALS REPORT COMPLETE
