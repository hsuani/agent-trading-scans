# Fundamentals — GLW as of 2026-12-23

## 資料來源與時間點聲明
- 即時 Yahoo 連線於本次執行被代理政策拒絕 (403, `query2.finance.yahoo.com` / `fc.yahoo.com` 等)，`pipeline/tools/yf` 已自動改用 repo 快取 `prices/yf/GLW.json`（`_refreshed_at` 2026-12-22T13:54:39 UTC）。此為預期中的快取 fallback，數值以快取為準。
- 股價 110.73 USD 為快取快照（cache 2026-12-22 13:51 UTC），非 2026-12-23 盤中或收盤價。
- 季度資料最新至 2026-09-30 (Q3 FY2026)；快取內所有日期皆不晚於 2026-12-23，未發現超出分析日期的資料。下一次財報 2027-01-27 尚未發生。
- 幣別全部為 USD。表格以 B USD（十億美元）或 M USD（百萬美元）標示。本報告不含 TWD/KRW。

## Executive summary
GLW 的基本面在 2026 年明顯改善：Q3 FY2026 營收 4.86B USD 年增 +18.4%，營業利益率由 14.4% 升至 18.8%，TTM 營業現金流 4.19B USD、以季度加總計算的 TTM FCF 約 2.46B USD（FCF/NI 1.14），淨負債降至 5.66B USD（淨負債/EBITDA 1.27x），財務體質屬於健康。估值在 trailing 基礎上偏貴（P/E 45.0x、EV/EBITDA 23.0x、P/FCF 約 38.8x），前瞻 P/E 24.3x 則依賴 consensus EPS 約翻倍的兌現；股價距 52 週高點已回落 59.3%，且 6 個月內內部人為淨賣出（約 8.96M USD，規模相對市值極小）。

## Revenue & profitability

**營收與成長**
- FY2025 營收 15.63B USD，年增 +19.1%（FY2024 13.12B USD）。
- 近 3 年 CAGR (FY2022→FY2025)：約 3.3%（FY2022 14.19B USD）；FY2021 資料為 null，無法計算 3-5 年 CAGR。2 年 CAGR (FY2023→FY2025)：約 11.4%。
- 季度趨勢：Q3 FY2026 營收 4.86B USD（Q3 FY2025 4.10B USD，+18.4%）；Q4 FY2025 4.22B USD；Q1 FY2026 4.14B USD；Q2 FY2026 4.51B USD。TTM 營收 17.72B USD，與 info.totalRevenue 17.72B USD 吻合。
- 分部營收：yfinance 未提供分部營收資料。依 `longBusinessSummary`，業務涵蓋 optical communications、display、specialty materials、automotive、life sciences。各分部營收占比 DATA_UNAVAILABLE。

**獲利能力**

| 年度 | 毛利率 | 營業利益率 | 淨利率 (NI 1596 / 506 / 581 / 1316 M USD) |
|---|---|---|---|
| FY2022 | 31.8% | 10.1% | 9.3% |
| FY2023 | 31.2% | 7.1% | 4.6% |
| FY2024 | 32.6% | 8.7% | 3.9% |
| FY2025 | 36.0% | 14.6% | 10.2% |
| TTM (至 Q3 FY2026) | 36.5% | 16.5% | 12.1% |

- 毛利率與營業利益率自 FY2023 低點連續回升，FY2025 營業利益率較 FY2024 提升約 5.9pp。
- Q3 FY2026 淨利 680M USD（Q3 FY2025 430M USD，+58%），淨利率 14.0%（Q3 FY2025 10.5%）。
- FY2025 淨利含 Total Unusual Items 150M USD（Yahoo 口徑）。正常化淨利 (Normalized Income) FY2025 為 1.47B USD，正常化淨利率約 9.4%。
- ROE：info.returnOnEquity 17.9%（TTM）。以 FY2025 淨利 / 平均股東權益 (11.81B 與 10.69B USD) 自行計算約 14.2%。
- ROIC（估計）：TTM 營業利益 2.92B USD × (1 − 有效稅率 16.8%) ≈ NOPAT 2.43B USD，除以 Yahoo 口徑 invested capital 21.87B USD（Q3 FY2026），約 11.1%。FY2025 約 9.6%。此為自行估算，非 yfinance 直接提供。

## Cashflow & balance sheet

**現金流品質**

| 期間 | 營業現金流 (OCF) | 資本支出 (Capex) | FCF | FCF/NI | FCF margin |
|---|---|---|---|---|---|
| FY2025 | 2.70B USD | 1.28B USD | 1.41B USD | 0.89 | 9.0% |
| TTM (Q4 FY2025–Q3 FY2026) | 4.19B USD | 1.73B USD | 2.46B USD | 1.14 | 13.9% |

- FY2025 FCF/NI 為 0.89，略低於 0.9 健康門檻；TTM 因 Q2 FY2026 OCF 1.72B USD 大幅改善而達 1.14。
- 季度 FCF：Q3 FY2026 516M、Q2 FY2026 1.30B、Q1 FY2026 30M、Q4 FY2025 620M USD。Q1 FY2026 FCF 極低，顯示現金流季節性或營運資金波動大。
- 營運資金：FY2025 應收帳款變動 −749M USD、應付帳款變動 +584M USD，應收帳款增幅明顯高於營收增幅，為需持續追蹤的品質指標。
- **資料衝突（重要）**：info.freeCashflow 為 870M USD，但季度 OCF 加總 4.19B 減季度 Capex 加總 1.73B 得 2.46B USD，兩者差距約 1.6B USD。原因未在資料中說明（可能為 Yahoo TTM 定義差異）。本報告以季度可核對的 2.46B USD 為主，但若採 870M USD，則 P/FCF 約 109.6x、股利覆蓋倍數約 0.86x，結論會明顯不同。Yahoo 口徑的計算說明 DATA_UNAVAILABLE。

**資產負債表（Q3 FY2026，2026-09-30）**
- 現金 2.54B USD（FY2025 年底 1.53B USD）。
- 總負債 (Total Debt) 9.17B USD（FY2025 年底 9.38B USD，FY2022 為 7.82B USD）。
- 淨負債 5.66B USD（FY2025 年底 6.91B USD，Q3 FY2025 6.57B USD）。淨負債/EBITDA (TTM EBITDA 4.46B USD) 約 1.27x。
- 流動比率 1.72x（FY2025 年底 1.59x）。流動資產 11.34B USD / 流動負債 6.59B USD。
- 負債/權益：Yahoo 口徑 64.2%（總負債 / 含少數股權權益 14.29B USD）；FY2025 年底為 76.2%。
- 利息保障倍數：TTM 營業利益 2.92B USD / TTM 利息費用 366M USD ≈ 8.0x。
- 有形帳面價值 (Tangible Book Value) 10.60B USD，較 FY2025 年底 8.66B USD 增加。
- 股東權益 13.67B USD（含少數股權 14.29B USD）。少數股權 617M USD。

## Capital allocation & insider signal

**資本配置**
- 資本支出：FY2022 1.60B → FY2023 1.39B → FY2024 0.97B → FY2025 1.28B USD，TTM 1.73B USD。Q3 FY2026 Capex 545M USD，較 Q3 FY2025 334M USD 增加 +63%。資本支出占營收 TTM 約 9.8%（FY2025 為 8.2%）。擴產方向在資料中未說明，依財報結構判斷為產能擴張階段（推論）。
- 股利：每股年化股利 1.12 USD（每季 0.28 USD），殖利率 1.0%，payout ratio (Yahoo) 45.3%。股利現金支出 FY2025 999M USD，TTM 約 1.01B USD。
- 股利覆蓋：FY2025 FCF 覆蓋股利 1.41x；TTM 季度口徑 FCF 覆蓋股利約 2.43x（若採 info 870M USD，則僅約 0.86x）。
- 回購：FY2022 728M → FY2023 507M → FY2024 165M → FY2025 163M USD。2026 年前三季季度回購資料為 null。
- 股數：普通股流通股數 FY2022 823M → FY2025 857M（+4.2%）→ Q3 FY2026 861M。近年回購規模不足以抵銷股本增長，淨稀釋存在。

**內部人交易（6 個月窗口：2026-06-23 至 2026-12-23）**
- 公開市場賣出 4 筆，合計約 8.96M USD；買入 0 筆。另有 1 筆 Stock Gift（VERKLEEREN RONALD L，2026-12-18，0 USD）。
  - 2026-08-28 STEVERSON LEWIS A 賣出 13,100 股，1.98M USD（@151.29）
  - 2026-09-04 GULLO MICHELLE L 賣出 9,874 股，1.50M USD（@152.29）
  - 2026-12-15 AMIN JAYMIN（CTO）賣出 27,806 股，2.80M USD（@100.66）
  - 2026-12-17 VERKLEEREN RONALD L 賣出 24,060 股，2.68M USD（@111.33）
- 規模：8.96M USD / 市值 95.38B USD ≈ 0.009%，相對市值極小。但賣出價格區間 100–152 USD，已低於 2026 年 5 月部分賣出價（186–207 USD）。
- 窗口外背景：2026-06-09 CEO WEEKS WENDELL P. 行使選擇權 100,000 股後賣出 100,000 股，賣出金額 18.65M USD（@186.46）；2026-05 亦有多位高階主管賣出。
- 內部人持股比例 8.1%。
- 注意：Option exercise（Conversion）類交易不等同對股價的看法，需與公開市場賣出分開解讀。

**機構持股**
- 機構持股比例 73.0%（機構數 3,011）。
- 前十大：BlackRock 7.31%（季度減持 −4.3%）、Vanguard Capital Management 5.96%、State Street 4.72%、Capital Research Global Investors 4.10%（季度增持 +42.8%）、JPMorgan 3.33%。
- 空頭：short % of float 2.55%，short ratio 1.89 日。

## Valuation

以股價 110.73 USD、市值 95.38B USD、EV 102.63B USD 計算（EV = 市值 + 總負債 9.17B − 現金 2.54B + 少數股權 0.62B，與 info.enterpriseValue 吻合）。

| 指標 | 數值 | 計算基礎 |
|---|---|---|
| Trailing P/E | 45.0x | 110.73 / TTM EPS 2.46 USD |
| Forward P/E | 24.3x | 110.73 / forwardEps 4.55 USD |
| EV/EBITDA (TTM) | 23.0x | EV 102.63B / EBITDA 4.46B USD |
| EV/Revenue (TTM) | 5.79x | info.enterpriseToRevenue |
| P/S (TTM) | 5.38x | 市值 95.38B / TTM 營收 17.72B |
| P/FCF (TTM, 季度口徑) | 38.8x | 市值 95.38B / FCF 2.46B |
| P/FCF (TTM, info 口徑) | 109.6x | 市值 95.38B / FCF 0.87B（資料衝突，僅供參照） |
| P/B | 7.3x | info.priceToBook（Q3 FY2026 股東權益 13.67B 計算約 7.0x） |

- EPS 校核：TTM 淨利 2.15B USD / 流通股 861M ≈ 2.50 USD，與 trailingEps 2.46 USD 相符。
- Forward EPS 注意：季度 EPS 資料顯示 FY2026 Q1–Q3 實際 0.70 / 0.78 / 0.91 USD，加上 Q4 估計 0.98 USD，FY2026E 約 3.37 USD，對應 P/E 約 32.9x。forwardEps 4.55 USD 較可能對應 FY2027 共識（推論，yfinance 未明示），相對 TTM 隱含 EPS 成長約 +85%。
- 季度 EPS 為 Yahoo 的 Reported EPS；Q3 FY2026 0.91 USD 與 GAAP 淨利 680M / 約 861M 股 ≈ 0.79 USD 有差距，推測為非 GAAP 口徑（推論，需以公司財報確認）。
- Sell-side 共識：18 位分析師，recommendationMean 1.47（averageAnalystRating: 1.5 Strong Buy）；近 4 個月中 strongBuy/buy/hold/sell 分布為 1/14/4/0（0m），3 個月前為 0/13/5/0。目標價均值 169.94 USD（較現價 +53.5%），最高 220 USD（+98.7%），最低 120 USD（+8.4%）。
- 股價技術位置（僅作基本面背景）：現價低於 50 日均線 116.61 USD（−5.0%）與 200 日均線 153.34 USD（−27.8%）；52 週區間 83.95–271.78 USD，現價距高點 −59.3%。快取內無說明下跌原因之資料，需由新聞或 catalyst 報告補充。

**與產業中位數比較**
- 產業中位數為估計值（非 yfinance 資料），僅供粗略參考：Electronic Components 產業估計 trailing P/E 約 25x、forward P/E 約 20x、EV/EBITDA 約 15x、P/S 約 2.5x、P/FCF 約 25x、P/B 約 3x。GLW 在 trailing 指標上明顯溢價，在 forward P/E 上溢價幅度較小。

## Key catalysts
- 下一次財報：2027-01-27（Yahoo earningsTimestamp，isEarningsDateEstimate = False），即 FY2026 Q4 與全年結果。consensus Q4 EPS 估計 0.98 USD。
- 最近四季 EPS 皆小幅超出估計：2026-01-28 +2.08%、2026-04-28 +1.21%、2026-07-28 +3.48%、2026-10-27 +3.41%（Q3 FY2026 實際 0.91 vs 估計 0.88）。
- 最近一次除息日（exDividendDate）2026-11-13，股利 0.28 USD/季。下一次除息日未在資料中。
- 營收動能：Q3 FY2026 年增 +18.4%，Q3 營業利益率 18.8% 為近兩年高點。
- 分部轉變與管理層指引：yfinance 未提供分部營收或公司正式 guidance 文字，DATA_UNAVAILABLE。
- 股價面：52 週高點 271.78 USD 至現價 110.73 USD 的回落原因未在基本面資料中說明，需由新聞報告確認是否與產業需求、估值重定價或公司事件有關。

## Red flags
- **估值偏貴**：trailing P/E 45.0x、EV/EBITDA 23.0x、P/FCF 約 38.8x（季度口徑）或 109.6x（info 口徑），P/S 5.38x。前瞻估值依賴 EPS 約翻倍的共識兌現。
- **FCF 資料衝突**：info.freeCashflow 870M USD 與季度加總 2.46B USD 差距約 1.6B USD，未有官方說明。FCF 相關結論需在 trader 決策前確認。
- **FY2025 FCF/NI 0.89**：低於 0.9 健康門檻；TTM 雖改善，但 Q1 FY2026 FCF 僅 30M USD，現金流季度波動大。
- **應收帳款增幅**：FY2025 應收帳款變動 −749M USD，高於營收成長，為營運品質需追蹤的指標。
- **內部人淨賣出**：6 個月內 4 筆公開市場賣出共 8.96M USD，0 筆買入；CEO 於 2026-06-09 賣出 18.65M USD（窗口外）。金額相對市值極小，但方向一致偏負面。
- **股價大幅回落**：現價距 52 週高點 −59.3%，低於 50 日與 200 日均線，原因未在基本面資料中說明。
- **負債規模仍高**：總負債 9.17B USD，較 FY2022 增加約 17%；負債/權益 64.2%（FY2025 年底 76.2%）。淨負債雖降，但絕對負債高於 FY2022。
- **股本持續稀釋**：FY2022 至 FY2025 流通股數增加 4.2%，近年回購規模（163M USD）遠低於股利（999M USD）。
- **治理風險評分**：Yahoo governance overallRisk 7（1–10 量表，高者風險較高），其中 boardRisk 8、compensationRisk 8。
- **資料缺口**：分部營收、正式 guidance、債務到期結構、Q1–Q2 FY2025 季度資料（null）、產業中位數（僅估計）皆 DATA_UNAVAILABLE。

## Metrics table

單位：營收/FCF/淨負債/資本支出 為 B USD；股利、回購、內部人交易 為 M USD；比率為 %、x。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (B USD) | 17.72 | FY2025 +19.1% (15.63 B USD) | n/a | 成長動能恢復 |
| 營收成長 (Q3 FY2026 YoY) | +18.4% | — | ~5% | 優於 |
| 毛利率 TTM | 36.5% | FY2025 36.0% vs FY2024 32.6% (+3.4pp) | ~30% | 優於 |
| 營業利益率 TTM | 16.5% | Q3 FY2026 18.8% vs Q3 FY2025 14.4% | ~12% | 優於 |
| 淨利率 TTM | 12.1% | Q3 FY2026 14.0% vs Q3 FY2025 10.5% | ~8% | 優於 |
| ROE (info, TTM) | 17.9% | FY2025 約 14.2%（自算） | ~12% | 優於 |
| ROIC (自算估計) | 約 11.1% | FY2025 約 9.6% | ~10% | 中性偏優 |
| FCF TTM (季度口徑, B USD) | 2.46 | FY2025 1.41 | n/a | 偏健康，但與 info 口徑衝突 |
| FCF TTM (info 口徑, B USD) | 0.87 | — | n/a | 資料衝突，待確認 |
| FCF / NI (TTM) | 1.14 | FY2025 0.89 | ~1.0 | 中性 |
| FCF margin (TTM) | 13.9% | FY2025 9.0% | ~10% | 優於 |
| 淨負債 (Q3 FY2026, B USD) | 5.66 | YE2025 6.91 (−18%) | n/a | 改善 |
| 淨負債 / EBITDA | 1.27x | — | ~1.5x | 優於 |
| 流動比率 | 1.72x | YE2025 1.59x | ~1.8x | 中性 |
| 負債 / 權益 (Yahoo 口徑) | 64.2% | YE2025 76.2% | ~50% | 中性偏高 |
| 利息保障倍數 (TTM 營業利益/利息) | 8.0x | — | ~6x | 健康 |
| 現金 (Q3 FY2026, B USD) | 2.54 | YE2025 1.53 | n/a | 改善 |
| 資本支出 TTM (B USD) | 1.73 | FY2025 1.28；Q3 YoY +63% | n/a | 擴張中 |
| 股利覆蓋 (TTM 季度 FCF / 股利) | 2.43x | FY2025 1.41x | ~2x | 健康（info 口徑 0.86x） |
| 股利殖利率 | 1.0% | 每股 1.12 USD | ~1.5% | 偏低 |
| 股票回購 (M USD) | n/a (2026 季度為 null) | FY2025 163 vs FY2024 165 (−1%) | n/a | 偏低 |
| 流通股數變化 | 861M | FY2022→FY2025 +4.2% | n/a | 淨稀釋 |
| 內部人淨交易 6M (M USD) | −8.96（0 筆買入） | 窗口外 CEO 賣出 18.65 | n/a | 偏負面（規模小） |
| 本益比 trailing | 45.0x | — | ~25x | 偏貴 |
| 前瞻本益比 | 24.3x | FY2026E 約 32.9x（季度估計推算） | ~20x | 略貴 |
| EV/EBITDA (TTM) | 23.0x | — | ~15x | 偏貴 |
| P/FCF (TTM 季度口徑) | 38.8x | — | ~25x | 偏貴 |
| P/S (TTM) | 5.38x | — | ~2.5x | 偏貴 |
| P/B | 7.3x | — | ~3x | 偏貴 |
| 分析師目標價均值 | 169.94 USD (+53.5%) | 最高 220 / 最低 120 USD | n/a | 共識偏多 |
| 股價 vs 52 週高點 | −59.3%（現價 110.73 vs 271.78） | vs 200 日均線 −27.8% | n/a | 大幅回檔，原因待查 |

FUNDAMENTALS REPORT COMPLETE
