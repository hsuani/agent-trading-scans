# Fundamentals — ZS (Zscaler, Inc.) as of 2026-12-05

資料來源: `pipeline/tools/yf.py` 快取 (source: cache)。價格為 2026-12-04 收盤附近 (regularMarketTime 2026-12-04 21:00 UTC)，cache 時間 2026-12-05 03:12 UTC，未使用 2026-12-05 之後的資料。財務報表最新只到 FY26 Q4 (2026-07-31)，FY27 Q1 (2026-10-31) 的損益表 / 資產負債表 / 現金流量表在快取中缺漏，以 `DATA_UNAVAILABLE` 標示。單位: USD，營收與現金流以 M (百萬) 為主，市值與企業價值以 B (十億) 表示。

## Executive summary

ZS 營收維持約 25% 的高成長 (FY26 營收 3,352.5M USD，YoY +25.4%)，毛利率穩定在 76–77%，GAAP 營業利益率由 FY25 的 -4.8% 收斂到 FY26 的 -3.6%，Q4 FY26 已接近損益兩平 (-0.4%)，但 GAAP 淨利仍為虧損，且 SBC 高達營收 24.5%，扣除 SBC 後 FCF 為負。資產負債表尚可，現金及短期投資 3,474.2M 高於總負債 1,855.8M，但現金在 FY26 下降 (現金及約當現金由 2,389.0M 降至 928.4M)。估值極度昂貴: 以 forward EPS 5.63 計算 forward P/E 約 52.7x，TTM P/FCF 約 45.2x，股價已高於 39 位分析師平均目標價 256.52 約 13.6%，財務健康度尚可、估值吸引力偏低。

## Revenue & profitability

**營收趨勢 (USD M, 年度 FYE 7/31)**

| 年度 | 營收 | YoY |
|---|---|---|
| FY23 | 1,616.95 | n/a |
| FY24 | 2,167.77 | +34.1% |
| FY25 | 2,673.12 | +23.3% |
| FY26 | 3,352.52 | +25.4% |

- 3 年 CAGR (FY23→FY26): 約 27.5% (依 yfinance 年度營收推算)。
- 季度趨勢: Q4 FY25 719.2 → Q1 FY26 788.1 → Q2 FY26 815.8 → Q3 FY26 850.5 → Q4 FY26 898.2 (USD M)。Q4 FY26 YoY +24.9% (快取僅含 5 季，無法完整比對各季 YoY)。
- FY27 Q1 (2026-10-31): 快取無損益表。由 `info.totalRevenue` (TTM 3,513.7M) 反推，Q1 FY27 營收約 949.3M，YoY 約 +20.5%，與 `info.revenueGrowth` 0.205 一致，此為推算值，非財報原始數字。
- 業務組合: yfinance 未提供分部營收，`DATA_UNAVAILABLE`。依 `longBusinessSummary`，產品線包含 Zero Trust SASE、Zscaler Private Access、Zero Trust Browser、Security for AI、Data Security、Agentic Security Operations 等，重心逐步由傳統 SSE/SASE 擴展到 AI 與資料安全。

**獲利能力**

| 指標 | FY23 | FY24 | FY25 | FY26 | Q4 FY26 |
|---|---|---|---|---|---|
| 毛利率 (GAAP) | 77.6% | 78.0% | 76.9% | 76.8% | 76.7% |
| 營業利益率 (GAAP) | -14.5% | -5.6% | -4.8% | -3.6% | -0.4% |
| 淨利率 (GAAP) | -12.5% | -2.7% | -1.6% | -1.9% | -0.4% |

- 營業利益 (USD M): FY26 -121.1，FY25 -127.1。Q4 FY26 營業利益 -3.4，Q3 FY26 -29.6，Q2 FY26 -51.8，Q1 FY26 -36.4，呈現明顯收斂。
- 淨利 (USD M): FY26 -63.2 (FY25 -41.5)。FY26 淨利率較 FY25 略差 (-1.9% vs -1.6%)，原因是 FY26 稅費 46.0M 在稅前虧損 (-17.1M) 情況下發生，屬異常項目，需於 Q1 FY27 財報確認。
- 非 GAAP EPS (earnings_dates): Q4 FY26 實際 1.19 vs 預估 1.09 (+9.2%)；Q1 FY27 (2026-11-23 列) 實際 1.23 vs 預估 1.16 (+5.9%)。列表中 24 個已公布季度的 EPS surprise 皆為正值，近四季平均 surprise 約 +8.7%。
- ROE (yfinance TTM): -3.3%。以 FY26 平均股東權益估算約 -2.9%。
- ROIC (估計, FY26): 以 EBIT × (1 - 40% 稅率) 計 NOPAT = -72.7M，平均投入資本 3,897.3M，ROIC 約 -1.9%。依 yfinance 稅率 40%，為估算值。

## Cashflow & balance sheet

**現金流量 (USD M)**

| 項目 | FY24 | FY25 | FY26 | YoY (FY26) |
|---|---|---|---|---|
| 營業現金流 (OCF) | 779.8 | 972.5 | 1,129.7 | +16.2% |
| 資本支出 (Capex) | 194.9 | 245.8 | 350.5 | +42.6% |
| 自由現金流 (FCF) | 585.0 | 726.7 | 779.1 | +7.2% |
| FCF margin | 27.0% | 27.2% | 23.2% | -4.0pt |
| SBC | 527.7 | 661.4 | 821.9 | +24.3% |
| FCF − SBC | 57.3 | 65.3 | -42.8 | n/m |

- FCF / NI: 因 FY26 淨利為負 (-63.2M)，比值 n/m。以 FCF 為基礎判斷，FCF 為正但 SBC 吃掉全部 FCF。
- Q4 FY26 FCF 僅 60.8M (FCF margin 約 6.8%)，Q4 capex 218.5M 單季大幅跳升 (前三季分別為 62.1M、34.9M、35.0M)。Q1 FY26 (Oct 2025 季) 單季 FCF 為 413.3M，之後連續下滑至 169.1M、136.0M、60.8M，需追蹤 Q1 FY27 是否延續。
- TTM (info): OCF 1,222.4M、FCF 1,077.3M，TTM FCF margin 約 30.7%，包含 FY27 Q1 資料。

**資產負債表 (USD M, FY26 = 2026-07-31)**

| 項目 | FY25 | FY26 | YoY |
|---|---|---|---|
| 現金及約當現金 | 2,389.0 | 928.4 | -61.1% |
| 現金 + 短期投資 | 3,572.4 | 3,474.2 | -2.7% |
| 總負債 (Total Debt) | 1,796.6 | 1,855.8 | +3.3% |
| 淨現金 (現金+STI − 總負債) | 1,775.8 | 1,618.4 | -8.9% |
| 股東權益 | 1,799.3 | 2,598.3 | +44.4% |
| 流動比率 | 2.01 | 1.70 | 下降 |
| 負債/權益 (D/E) | 99.8% | 71.4% | 改善 |

- 淨負債口徑差異: 若以「現金及約當現金 − 總負債」計算，淨負債為 927.4M；若以「現金 + 短期投資 − 總負債」計算，為淨現金 1,618.4M。yfinance 另列 `Net Debt` 為 768.0M，其定義與上述兩者皆不一致，本報告不採用其單一數值，以上兩種口徑並列。
- 最新季 (info, 2026-10-31): totalCash 3,891.2M、totalDebt 1,864.1M、流動比率 1.80、quick ratio 1.67，顯示 FY27 Q1 現金回升。此為 info 欄位，與 FY26 年報 balance sheet 時點不同。
- 債務結構: 長期負債 1,696.4M (多為可轉換債券)，短期債務 64.9M，資本租賃 159.5M。2025 年有發行 1,725M 與償還 1,150M 的交易，FY26 無債務異動。
- 股本: 流通股數由 FY25 158.3M 增至 FY26 163.1M (+3.0%)，自 FY23 的 147.2M 起三年累計增加約 10.8%。FY26 現金流量表未見 repurchase (回購) 列，視為無回購。

## Capital allocation & insider signal

**資本配置**
- 股利: 無 (dividendYield 0.0，dividends 無資料)。
- 回購: 快取現金流量表無回購列，`DATA_UNAVAILABLE`，實務上為 SBC 造成的淨增股數。
- Capex 占營收比: 8.0% (FY23) → 9.0% (FY24) → 9.2% (FY25) → 10.5% (FY26)，capex/D&A 為 1.83x (FY26 D&A 192.0M)，代表數據中心與基礎設施擴張仍在進行。
- 併購: FY26 投資活動現金流 -2,652.7M，但 cache 無併購明細，`DATA_UNAVAILABLE` (推測多為購入短期投資)。

**內部人交易 (6 個月窗口 2026-06-05 至 2026-12-05)**
- 筆數: 29 筆，其中賣出 24 筆；買入 0 筆。
- 賣出股數 80,180 股，賣出金額合計約 15.05M USD，佔市值 48.7B 約 0.03%。
- 賣出者: CEO Jagtar Singh Chaudhry、CFO Kevin Rubin、CLO Robert Schlossman、Adam Geller、Michael Rich、Director James Beer。
- 模式: 大多數賣出集中在 2026-06-16、09-16 等歸屬日，同一天多名高管以相同價格 (如 2026-09-16 @192.76、2026-06-16 @126.43) 賣出，符合 sell-to-cover 或預定計畫性賣出的特徵，屬推測，非確定事實。Geller 於 10 月行使 25,000 股選擇權並以 225–236 USD 賣出。
- 獎勵股發放: 2026-09-15 與 2026-10-19 有 Stock Award，不計入買入。
- 訊號判讀: 無公開市場買入，6 個月淨賣出金額約 15M USD，相對市值微小，但 2026 年全年一致性賣出仍是需要留意的資訊。
- 大股東: 內部人持股 34.5%，機構持股 54.7%，機構數 1,277。前幾大機構: BlackRock 5.36% (-11.0%)、Vanguard 3.82%、AQR 3.07% (+270%)。
- 空頭: short interest 5.19M 股，佔流通股約 4.8%，short ratio 2.16 日，較上月 5.95M 股下降。

## Valuation

以 USD 計價，股價 296.94，市值 48.7B，企業價值 (EV) 46.7B，流通股 164.1M。

| 指標 | 數值 | 說明 |
|---|---|---|
| Trailing P/E | n/m | TTM EPS (GAAP) -0.39 為負 |
| Forward P/E | 52.7x | forwardEps 5.63 |
| P/E (FY27 consensus) | 59.7x | epsCurrentYear 4.97 (FY27，ends 2027-07-31) |
| P/S (TTM) | 13.9x | TTM 營收 3,513.7M |
| EV/Revenue (TTM) | 13.3x | |
| EV/EBITDA (TTM) | 759.6x | TTM EBITDA 61.5M，倍數失真，不具參考性 |
| P/FCF (TTM) | 45.2x | TTM FCF 1,077.3M |
| P/FCF (FY26) | 62.6x | FY26 FCF 779.1M |
| EV/FCF (TTM) | 43.4x | |

- 分析師: 39 位，recommendationMean 2.14 (buy)。目標價 平均 256.52、中位數 260、最低 170、最高 340。現價較平均目標價高 13.6%，較最高目標價低 12.7%。
- 評級分布 (rec_summary): 目前 strongBuy 3、buy 17、hold 22、sell 0、strongSell 1；兩個月前為 strongBuy 7、buy 29、hold 11。買進評級數量明顯下降，持有評級增加，但共識仍偏向買進，此變化需確認是否為資料結構調整。
- 技術面位置: 52 週區間 114.6–309.6，現價離 52 週高點約 4.1%；較 50 日均線 220.7 高 34.5%，較 200 日均線 169.9 高 74.7%。2026 年 6 月內部人成交價約 122–127 USD，股價半年內大幅上漲。
- 同業中位數 (估計，非工具來源): 大型資安/SaaS 公司 forward P/E 約 35–45x，P/S 約 8–12x，毛利率約 75–80%，GAAP 營業利益率約 0–10%。以上為估計值，`Sector median (estimate)` 欄位僅供參考。

## Key catalysts

- 財報日期: earnings_dates 顯示 2026-11-23 已有 Reported EPS 1.23 (預估 1.16)，視為 FY27 Q1 已公布。info 的 `earningsTimestamp` 仍為 2026-11-23 估計值，`earningsCallTimestampStart` 為 2026-12-02，與 earnings_dates 不一致。
- 下次財報: 2027-02-25 (估計，`isEarningsDateEstimate`)，EPS 預估 1.20。
- FY27 Q1 營收、毛利、指引 (guidance) 因快取缺漏，`DATA_UNAVAILABLE`，無法引用原始數字。
- 產品面: AI 安全 (Security for AI)、Agentic Security Operations、資料安全 (DSPM / DLP)、Zero Trust Branch 等為管理層強調方向 (依 longBusinessSummary)，具體營收貢獻 `DATA_UNAVAILABLE`。
- 資本市場: 可轉換債券到期與再融資時點未由工具確認，`DATA_UNAVAILABLE`。

## Metrics table

金額單位: USD M (除非另標 B)。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 FY26 (USD M) | 3,352.5 | +25.4% | 約 15–20% (估計) | 高成長，優於同業估計 |
| 營收 TTM (USD M) | 3,513.7 | 推算 Q1 FY27 +20.5% | n/a | 成長略降速 |
| 毛利率 GAAP (FY26) | 76.8% | -0.1pt | 約 75–80% (估計) | 持平，合理 |
| 營業利益率 GAAP (FY26) | -3.6% | +1.2pt | 約 0–10% (估計) | 改善中，仍虧損 |
| 營業利益率 GAAP (Q4 FY26) | -0.4% | 較 Q4 FY25 (-4.3%) 改善 | n/a | 接近損益兩平 |
| 淨利率 GAAP (FY26) | -1.9% | -0.3pt | n/a | 仍虧損 |
| ROE (TTM) | -3.3% | n/a | 約 5–15% (估計) | 偏弱 |
| ROIC (估計, FY26) | -1.9% | n/a | 約 5–10% (估計) | 偏弱 |
| FCF (FY26, USD M) | 779.1 | +7.2% | n/a | 正向 |
| FCF margin (FY26) | 23.2% | -4.0pt | 約 20–25% (估計) | 中等 |
| FCF / NI | n/m (NI 為負) | n/a | n/a | 無法判讀 |
| FCF − SBC (FY26, USD M) | -42.8 | 由 +65.3 轉負 | n/a | 紅旗 |
| SBC / 營收 (FY26) | 24.5% | -0.2pt | 約 10–20% (估計) | 偏高 |
| Capex (FY26, USD M) | 350.5 | +42.6% | n/a | 擴張中 |
| 現金 + 短期投資 (USD M) | 3,474.2 | -2.7% | n/a | 充足 |
| 總負債 (USD M) | 1,855.8 | +3.3% | n/a | 可控 |
| 淨現金 (現金+STI − 總負債, USD M) | 1,618.4 | -8.9% | n/a | 仍為淨現金 |
| 流動比率 (FY26) | 1.70 | 由 2.01 下降 | 約 1.5–2.5 (估計) | 正常 |
| D/E (FY26) | 71.4% | 由 99.8% 改善 | n/a | 可接受 |
| 股數 (FY26, M) | 163.1 | +3.0% | n/a | 稀釋中 |
| Trailing P/E | n/m | n/a | n/a | 不適用 |
| Forward P/E | 52.7x | n/a | 約 35–45x (估計) | 昂貴 |
| P/S (TTM) | 13.9x | n/a | 約 8–12x (估計) | 昂貴 |
| EV/EBITDA (TTM) | 759.6x | n/a | n/a | 失真，不採用 |
| P/FCF (TTM) | 45.2x | n/a | 約 25–35x (估計) | 昂貴 |
| 內部人 6M 淨買賣 | 淨賣出 15.05M USD，買入 0 | n/a | n/a | 偏空訊號 (無買入) |
| 分析師平均目標價 vs 現價 | 256.52 vs 296.94 (-13.6%) | n/a | n/a | 現價高於共識目標 |
| Beta | 0.80 | n/a | 約 1.0–1.3 (估計) | 波動低於大盤 |
| 空頭占流通股 | 4.8% | 較上月下降 | n/a | 中等 |

## Red flags

- SBC 佔營收 24.5%，FY26 FCF 扣除 SBC 後為 -42.8M，股東實際獲利為負，且股數 YoY 增加 3.0%。
- GAAP 淨利連續多年為負 (FY23–FY26)，FY26 稅費 46.0M 發生於稅前虧損 (-17.1M)，稅務項目需確認。
- Q4 FY26 單季 FCF 只剩 60.8M (FCF margin 約 6.8%)，Q4 capex 218.5M 異常增加，季度 FCF 自 Oct 2025 季的 413.3M 大幅下滑。
- 估值極端: forward P/E 52.7x、P/FCF 45x (TTM)，股價離 200 日均線 74.7%，且高於分析師平均目標價 13.6%。
- 分析師評級結構在兩個月內由 buy 36 家降為 20 家，hold 由 11 家升至 22 家。
- 內部人 6 個月淨賣出 15.05M USD、無公開市場買入，賣出集中於歸屬日，且 CEO、CFO 皆為賣方。
- 淨負債口徑不一致 (yfinance Net Debt 768.0M 與自行計算的 927.4M / 淨現金 1,618.4M 並存)，現金下降 61% (現金及約當現金)，需以 FY27 Q1 完整資產負債表確認。
- 財報日期資料不一致 (earnings_dates 顯示 2026-11-23 已公布，info 仍標示估計，call timestamp 為 2026-12-02)。
- 快取缺 FY27 Q1 完整三表與管理層指引，目前無法驗證 TTM 營收 3,513.7M 的組成。

FUNDAMENTALS REPORT COMPLETE
