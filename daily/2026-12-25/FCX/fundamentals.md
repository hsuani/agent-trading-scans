# Fundamentals — FCX as of 2026-12-25

> 資料來源：`pipeline/tools/yf`（快取，quote_source/history_source 為 cache，屬預期情況）。報價快取時間 2026-12-24 13:45 UTC；`regularMarketTime` 經 epoch 換算約為 2026-12-23 前後。財報最新一季為 2026-09-30（Q3'26）。未使用任何晚於 2026-12-25 的實際數據；2027-01-15 除息與 2027-01-21 財報為排程/估計事件。
> 單位：美元（USD）。B = 十億美元，M = 百萬美元。FCX 為美股上市，無 TWD/KRW 億換算需求。
> 注意：`fast_info` 在本次快取中部分欄位為 null（50/200 日均線、市值、股數），已改用 `info` 內同名欄位（fiftyDayAverage、twoHundredDayAverage、marketCap）。

## Executive summary

FCX 財務體質「獲利回升、槓桿可控、現金流偏弱」：TTM 營收 26.44B、歸屬母公司淨利 3.45B（淨利率 13.0%），Q3'26 毛利率已回升至 33.8%，但 FY2025 FCF 僅 1.12B（FCF/NI 0.51，低於 0.9 健康線），主因資本支出約為折舊的 2 倍，且 FY2025 約 47% 的合併淨利歸屬少數股東（NCI）。估值上，trailing P/E 21.7x、P/FCF 約 37x 偏高，forward P/E 12.7x 則建立在 forward EPS 較 TTM 成長約 71% 的假設上；股價 51.53 低於 50 日（57.23）與 200 日（63.50）均線，52 週高點 80.24 仍有 36% 落差，分析師平均目標 73.68（22 位，recommendationKey: buy）。

## Revenue & profitability

**營收與成長**
- 營收（USD B）：FY2022 22.780 → FY2023 22.855 → FY2024 25.455 → FY2025 25.915。
- 3 年 CAGR（FY2022–FY2025）≈ 4.4%；2 年 CAGR（FY2023–FY2025）≈ 6.5%。FY2021 資料為 null，無法計算 4-5 年 CAGR。
- FY2025 YoY +1.8%；季度加速：Q4'25 5.633 → Q1'26 6.234 → Q2'26 7.029 → Q3'26 7.546（Q3'26 YoY 為 +8.2%，對照 Q3'25 6.972）。
- TTM 營收 26.442B，與 `info.totalRevenue` 一致（我以季度加總驗證）。
- 分部營收（segment mix）：DATA_UNAVAILABLE。`longBusinessSummary` 僅列出資產地理分布（Grasberg／印尼、Morenci 等亞利桑那礦區、Cerro Verde 秘魯、El Abra 智利），未提供各部門營收占比。

**利潤率趨勢**

| 年度 | 毛利率 | 營業利益率 | 歸屬母公司淨利率 |
|---|---|---|---|
| FY2022 | 33.8% | 30.9% | 15.2% |
| FY2023 | 31.3% | 27.2% | 8.1% |
| FY2024 | 30.1% | 27.0% | 7.4% |
| FY2025 | 28.2% | 25.1% | 8.5% |
| TTM（至 Q3'26） | 28.0% | 24.9% | 13.0% |

- 毛利率自 FY2022 的 33.8% 一路下滑至 FY2025 的 28.2%；但季度毛利率自 Q4'25 的 18.1% 逐季回升至 Q3'26 的 33.8%，近期趨勢改善。
- 淨利率 TTM 13.0% 高於 FY2025 的 8.5%，主因 Q1'26 之後季度獲利明顯放大（Q3'26 歸屬淨利 1.174B）。
- Q1'26 含 699M 的特殊項目（`Special Income Charges` / `Total Unusual Items`），工具未揭露具體性質，需於後續研究追查。

**ROE / ROIC（以工具數據推算）**
- ROE（歸屬母公司淨利 / 期末母公司權益）：FY2025 ≈ 11.7%（2.204 / 18.899）；TTM ≈ 16.4%（3.445 / 20.981）。`info.returnOnEquity` = 15.7%（Yahoo 口徑）。
- ROIC（NOPAT / 期末 invested capital）：FY2025 ≈ 15.0%（營業利益 6.502 × (1 − 有效稅率 34.9%) / 28.278）；TTM ≈ 15.5%（營業利益 TTM 6.587 × (1 − TTM 有效稅率 28.6%) / 30.379）。

**少數股東權益影響（重要）**
- FY2025 合併淨利 4.152B，其中歸屬少數股東 1.948B（約 47%），歸屬母公司 2.204B。TTM 合併淨利 5.031B、歸屬母公司 3.445B（約 68.5%）。
- 因此以合併數字評估獲利能力會高估母公司股東可享有的盈餘；本報告對 EPS、P/E 均以歸屬母公司口徑為準。

## Cashflow & balance sheet

**現金流（USD B）**

| 年度 | 營業現金流 OCF | 資本支出 Capex | FCF（OCF − Capex） | FCF 利潤率 | FCF / 歸屬淨利 |
|---|---|---|---|---|---|
| FY2022 | 5.139 | 3.469 | 1.670 | 7.3% | 0.48 |
| FY2023 | 5.279 | 4.824 | 0.455 | 2.0% | 0.25 |
| FY2024 | 7.160 | 4.808 | 2.352 | 9.2% | 1.25 |
| FY2025 | 5.610 | 4.494 | 1.116 | 4.3% | 0.51 |
| TTM（至 Q3'26） | 6.217 | 4.241 | 1.976 | 7.5% | 0.57 |

- FCF / 歸屬淨利 >0.9 的健康線：僅 FY2024 達標；FY2025 與 TTM 皆低於 0.9，現金轉換偏弱。
- FY2025 OCF 年減 22%（7.160 → 5.610），主因營運資本（Change in Working Capital -1.338B，其中存貨變動 -709M、應付稅款變動 -855M）；Q4'25 OCF 僅 0.693B，單季 FCF 為 -312M。
- 季度 FCF 自 Q4'25 之後轉正並回升：Q1'26 0.522、Q2'26 0.944、Q3'26 0.822（USD B）。

**資產負債表（USD B，期末 Q3'26 為最新）**
- 現金及約當現金：4.335（Q3'26），2025-12-31 為 3.824。
- 總債務：10.356（Q3'26），FY2025 為 10.492；其中短期債務（Current Debt）由 0.383（Q3'25）升至 1.680（Q3'26）。
- 淨負債（Yahoo `Net Debt`）：5.063（Q3'26）；FY2025 為 5.555。
  - 註：總債務 10.356 − 現金 4.335 = 6.021，與 Yahoo 淨負債 5.063 有約 0.96B 差額，與 Capital Lease Obligations 0.958B 接近，推測口徑包含/排除租賃有別，此為推測，未經工具確認。
- 淨負債 / TTM 正規化 EBITDA（8.752）≈ 0.58x；Q3'26 總債務 / 總權益（含 NCI 33.613）= 0.31x（Yahoo `debtToEquity` 30.81%）；以母公司權益計算約 0.49x。
- 流動比率（Current Ratio）：2.02（Q3'26：流動資產 15.305 / 流動負債 7.589）；速動比率（Quick Ratio）0.79（Yahoo）。
- 利息保障倍數：TTM EBIT 7.427 / TTM 利息費用 0.405 ≈ 18.3x，償債壓力低。
- 存貨：8.434（Q3'26），較 Q3'25 的 6.998 增加 20.5%，高於同期 TTM 營收 YoY 成長水準，為需關注項。
- 母公司權益：20.981（Q3'26）；每股帳面價值 14.621（Yahoo）。
- 總資產：61.479（Q3'26）；Net PPE 42.327。

**股本**
- 流通股數 1.435B（sharesOutstanding 1,434,936,034）；浮動股數 1.425B。Shares short 25.3M（占浮動股 1.77%，Yahoo）。

## Capital allocation & insider signal

**資本配置**
- 資本支出：FY2022 3.469 → FY2023 4.824 → FY2024 4.808 → FY2025 4.494；Capex / D&A（FY2025 折舊攤銷 2.244）= 2.0x。季度 Capex 於 2026 年持續增加：Q4'25 1.005 → Q1'26 0.973 → Q2'26 1.104 → Q3'26 1.159（USD B），為近期需追蹤的壓力來源。
- 股利：年化 $0.60（季付 $0.15），殖利率 1.19%。現金股利實付 FY2025 0.865B、TTM 0.866B。
  - 股利覆蓋：TTM FCF / 股利 ≈ 2.28x；TTM 歸屬淨利 / 股利 ≈ 3.98x；盈餘支付率（Yahoo payoutRatio）25.2%。FY2025 FCF / 股利 ≈ 1.29x，覆蓋尚可但餘裕不寬。
  - 下次除息日 2027-01-15（corporateActions），屬未來事件。
- 買回：FY2022 1.347B；FY2023 0；FY2024 0.059B；FY2025 0.107B；TTM 約 0.305B（Q1–Q3'26 合計，Q4'25 為 0）。買回規模近年已明顯縮小。
- 債務：FY2025 淨舉債 +0.381B（發行 3.195、償還 2.814）；TTM 發行 3.934、償還 3.907，TTM 淨舉債約 +0.03B，基本上以再融資為主。
- 股份：流通股數於 FY2022（1.430B）至 Q3'26（1.435B）基本持平，未見實質稀釋或縮股。

**內部人交易（最近 6 個月：2026-06-24 至 2026-12-24）**
- 公開市場賣出（Sale）合計約 8.39M USD：
  - 2026-08-25 Currault（GC）賣出 80,000 股 @78.56，約 6.28M（同時行使 80,000 股選擇權，行使價 12.04–28.14，約 1.20M 價值）。
  - 2026-08-27 Kennard（董事）賣出 3,798 股 @79.11，約 0.30M。
  - 2026-08-05 Higgins（Officer）賣出 14,277 股 @69.50，約 0.99M；2026-07-30 再賣出 7,550 股 @63.00，約 0.48M。
  - 2026-08-05 Mikes（Officer）賣出 4,773 股 @70.00，約 0.33M。
- 公開市場買進（Buy）：0 筆。
- 其他為例行性無現金交易：董事年度股票授予（2026-06-01 每人 2,800 股、2026-07-01 與 2026-10-01 小額授予）、2026-11-27 Adkerson 贈與 2,253 股、Adkerson 2026-03-06 贈與 27,693 股（超出 6 個月窗口，僅供參考）。
- 規模判讀：6 個月賣出合計 8.39M ÷ 市值 73.94B ≈ 0.011%，規模極小，不構成顯著訊號。
- 背景參考（窗口外）：2026-02-11 Adkerson 賣出約 400,991 股（約 25.46M），2026-02-13 Robertson 賣出 48,500 股（約 2.99M）；內部人持股比例 0.72%（heldPercentInsiders）。
- 2026-06 至 2026-12 無內部人買進，整體為「偏賣出但規模低」的中性訊號。

## Valuation

**基準數據（info，USD）**
- 股價 51.53（regularMarketPrice，快取）；市值 73.94B；企業價值 EV 92.60B（Yahoo EV 含 NCI 12.632B）。
- 52 週區間 45.39–80.24；距高點 −35.8%、距低點 +13.5%。50 日均線 57.23、200 日均線 63.50，股價皆位於其下方。
- Beta 1.424；52 週漲跌 −2.8%（S&P 500 同期 +6.5%）。

**倍數（以 info 與季度 TTM 交叉驗證）**

| 指標 | 數值 | 計算說明 |
|---|---|---|
| Trailing P/E | 21.7x | 51.53 / trailingEps 2.38（與 EPS × 股數 ≈ 淨利 3.4B 吻合） |
| Forward P/E | 12.7x | 51.53 / forwardEps 4.065 |
| P/E（FY2026 當年 EPS 3.107） | 16.6x | Yahoo `priceEpsCurrentYear` |
| PEG | 17.7x | Yahoo 計算值（參考性低，依賴其成長假設） |
| EV/EBITDA | 9.3x（Yahoo） | 92.60 / EBITDA 9.959 |
| EV/EBITDA（TTM 正規化） | 10.6x | 92.60 / TTM Normalized EBITDA 8.752 |
| EV/Revenue | 3.5x | Yahoo `enterpriseToRevenue` |
| P/S（TTM） | 2.8x | 73.94 / 26.442 |
| P/FCF（TTM） | 37.4x | 73.94 / TTM FCF 1.976（Yahoo info FCF 1.867 → 39.6x） |
| P/B | 3.5x | 51.53 / 每股帳面價值 14.621 |

- 同業中位數（sector median）：DATA_UNAVAILABLE。工具未提供同業估值資料，無法做出數字化比較。
- 分析師共識（22 位）：平均目標價 73.68（+43% 相對現價）、中位數 76.00、最高 90.00、最低 33.00；recommendationMean 1.78（Buy 區間）。目標價區間寬（33–90），顯示分歧較大。
- 判讀：以 forward P/E 看偏便宜，以 trailing P/E 與 P/FCF 看偏貴。估值合理性高度取決於 forward EPS 是否兌現（隱含 EPS 成長約 71%）。

## Key catalysts

- **下次財報（估計）**：2027-01-21（`isEarningsDateEstimate: true`），對應 Q4'26；EPS 共識 0.97（Yahoo earnings_dates）。
- **近期財報紀錄**：近 9 季 EPS 全部優於共識（surprise 介於 +2.8% 至 +46.7%）。Q3'26 實際 EPS 0.88 vs 共識 0.83（+5.9%）；Q2'26 0.74 vs 0.62（+18.7%）；Q1'26 0.57 vs 0.47（+22.0%）；Q4'25 0.47 vs 0.32（+46.7%）。季度 EPS 連續走高。
- **股利**：每季 $0.15，除息日 2027-01-15（排程事件）。
- **管理層與公司指引**：公司正式營運指引（guidance）為 DATA_UNAVAILABLE，工具未提供。
- **資本支出**：Q3'26 Capex 1.159B 為季度新高，後續指引與資本支出計畫為關鍵觀察點。
- **少數股東／印尼資產**：NCI 規模大（12.632B 權益），Grasberg 相關獲利與分配需進一步研究，工具未揭露細項。
- **宏觀與商品價格**：工具未提供銅、金、鉬價格敏感度資料，DATA_UNAVAILABLE。

## Metrics table

單位：USD（B = 十億美元，M = 百萬美元）。「Latest」以 TTM 或最新季/期末為準，「YoY」為對應前一期比較。Sector median 皆為 DATA_UNAVAILABLE（工具無同業資料）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM（USD B） | 26.44 | +8.2%（Q3'26 vs Q3'25）；FY25 +1.8% | DATA_UNAVAILABLE | 營收動能回升，但 3 年 CAGR 僅約 4.4% |
| 毛利率 TTM | 28.0% | FY25 28.2%，FY22 33.8% | DATA_UNAVAILABLE | 中長期下滑，近季回升（Q3'26 33.8%） |
| 營業利益率 TTM | 24.9% | FY25 25.1%，FY22 30.9% | DATA_UNAVAILABLE | 偏弱於 FY2022 高點 |
| 淨利率（歸屬母公司）TTM | 13.0% | FY25 8.5% | DATA_UNAVAILABLE | 獲利改善明顯 |
| ROE（TTM，期末權益） | 16.4% | FY25 11.7% | DATA_UNAVAILABLE | 尚可 |
| ROIC（TTM） | 15.5% | FY25 15.0% | DATA_UNAVAILABLE | 資本效率良好 |
| 營業現金流 TTM（USD B） | 6.22 | FY25 −22%（5.61 vs 7.16） | DATA_UNAVAILABLE | 偏弱，波動大 |
| 自由現金流 TTM（USD B） | 1.98 | FY25 −53%（1.12 vs 2.35） | DATA_UNAVAILABLE | 偏弱 |
| FCF / 歸屬淨利 | 0.57（TTM） | FY25 0.51，FY24 1.25 | > 0.9 健康線 | 未達健康線 |
| FCF 利潤率 TTM | 7.5% | FY25 4.3% | DATA_UNAVAILABLE | 偏低，且 FY25 波動大 |
| Capex / D&A（FY25） | 2.0x | — | DATA_UNAVAILABLE | 高投資強度，壓縮 FCF |
| 淨負債 / TTM EBITDA | 0.58x | FY25 0.62x | DATA_UNAVAILABLE | 槓桿低 |
| 總債務 / 總權益（含 NCI） | 0.31x | Q3'25 約 0.31x（9.298 / 30.397） | DATA_UNAVAILABLE | 健康 |
| 流動比率（Q3'26） | 2.02 | — | DATA_UNAVAILABLE | 流動性充足 |
| 利息保障倍數（TTM EBIT / 利息） | 18.3x | — | DATA_UNAVAILABLE | 償債能力強 |
| 股利覆蓋（TTM FCF / 股利） | 2.28x | FY25 1.29x | DATA_UNAVAILABLE | 覆蓋尚可 |
| 6 個月內部人淨交易（USD） | 賣出 ≈ 8.39M，買進 0 | — | DATA_UNAVAILABLE | 中性，規模 ≈ 市值 0.011% |
| Trailing P/E | 21.7x | — | DATA_UNAVAILABLE | 偏高 |
| Forward P/E | 12.7x | — | DATA_UNAVAILABLE | 偏低，依賴 EPS 成長假設 |
| EV/EBITDA（TTM 正規化） | 10.6x | — | DATA_UNAVAILABLE | 中性 |
| P/FCF（TTM） | 37.4x | — | DATA_UNAVAILABLE | 偏高 |
| P/S（TTM） | 2.8x | — | DATA_UNAVAILABLE | 中性 |
| P/B | 3.5x | — | DATA_UNAVAILABLE | 偏高（ROE 15.7% 支撐） |
| 分析師平均目標價 | 73.68（+43%） | — | DATA_UNAVAILABLE | 機構看法偏多 |
| 股價相對 200 日均線 | 51.53 vs 63.50（−18.9%） | 52 週 −2.8% | DATA_UNAVAILABLE | 技術面偏弱 |

## Red flags

- **現金轉換不足**：FY2025 FCF / 歸屬淨利 0.51、TTM 0.57，皆低於 0.9 健康線；FY2025 FCF 年減 53%。
- **資本支出高壓**：Capex 為折舊 2.0 倍，且 2026 年季度 Capex 逐季上升（Q3'26 1.159B）。
- **獲利歸屬結構**：FY2025 約 47% 合併淨利屬於少數股東，母公司實際可享盈餘遠低於合併口徑。
- **毛利率長期下滑**：FY2022 33.8% → FY2025 28.2%，雖近季回升，但需確認是否可持續。
- **存貨累積**：Q3'26 存貨 8.434B，較 Q3'25 增加 20.5%，對營運資本與 FCF 形成拖累。
- **短期債務上升**：Current Debt 由 0.383B（Q3'25）升至 1.680B（Q3'26），雖與現金 4.335B 相比仍可控，但須觀察再融資條件。
- **一次性項目**：Q1'26 含 699M 特殊項目，性質未揭露，影響 TTM 獲利品質判讀。
- **估值依賴成長假設**：trailing P/FCF 37x、PEG 17.7x；forward P/E 低估的前提是 forward EPS 4.065 兌現（TTM 2.38）。
- **股價動能弱**：現價低於 50 日與 200 日均線，52 週高點 80.24 已回落 36%。
- **資料一致性問題（工具層）**：Yahoo info 的 grossProfits 10.274B、grossMargins 38.9%、EBITDA 9.959B、freeCashflow 1.867B，與季度/年度報表加總（毛利 TTM 約 7.41B、正規化 EBITDA TTM 約 8.75B、FCF TTM 1.98B）口徑不一致；本報告以報表加總為主、info 為輔，並已於表中標註。
- **治理風險指標**：Yahoo overallRisk 3、shareHolderRightsRisk 6（量表 1–10，數字越高風險越大）；工具未揭露具體治理事件，屬輔助參考。
- **內部人持股低**：內部人持股僅 0.72%，股權激勵以股票授予為主，對股價的利益一致性依賴機制設計。

## 資料缺口（DATA_UNAVAILABLE 彙整）
- 分部營收與毛利（segment mix）
- 公司正式財測／營運指引（guidance）
- 同業中位數估值（sector median）
- 銅、金、鉬價格與產量敏感度
- Grasberg 等子公司 NCI 分配細項
- `fast_info` 之 50/200 日均線、市值、股數（快取 null；已以 `info` 代替）

FUNDAMENTALS REPORT COMPLETE
