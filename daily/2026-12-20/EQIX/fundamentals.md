# Fundamentals — EQIX as of 2026-12-20

## Executive summary
Equinix（EQIX）營收與獲利 2022–2025 年持續成長（2025 營收 YoY +5.4%，Q3 2026 YoY +11.0%），TTM 營收約 USD 10.06B、GAAP 淨利率 16.4%，但自由現金流（OCF 減 capex）為負，Q4 2025–Q3 2026 TTM FCF 約 USD -1.66B，因資本支出快速擴張並以舉債支應，淨負債升至 USD 20.3B（ND/EBITDA 約 4.2x）。以 REIT 角度看，本次無法取得 FFO、AFFO 與 occupancy，無法做標準 REIT 估值，僅能用 GAAP 與 normalized EPS 替代；估值為 trailing P/E 約 59–63x、EV/EBITDA 約 26x、P/B 約 7.2x，明顯高於一般 REIT 估計水準，股息 TTM 亦高於盈餘覆蓋。財務體質的結論：成長與獲利動能強、現金流與槓桿壓力大、估值偏貴。

## 資料來源與限制（必讀）
- 本次執行期間代理連到 Yahoo 系列網域（query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com、finance.yahoo.com）多次回傳 403，`fast_info` 標示 `source: cache`（cached_at 2026-12-20T11:57:24+00:00）。`info`、財報與 insider 欄位仍有回傳值，但建議下游以同日快取快照理解，數字不得視為即時盤中資料。
- 資料期間：最新已揭露季度為 2026-09-30（Q3 2026）；無晚於 2026-12-20 的財報資料。下次財報日 2027-02-10 為 Yahoo 估計值（`isEarningsDateEstimate: true`），屬未來事件。
- yfinance 未提供 FFO、AFFO、occupancy、MRR、segment 拆分與管理層 guidance，相關欄位一律標 n/a。
- 工具來源數字不一致，已分別列示：TTM 營收（季度加總 10,060 vs info 10,147，差 0.9%）；TTM FCF（季度 OCF 減 capex 為 -1,657 vs info freeCashflow 3,178）；流動比率（資產負債表計算 1.29x vs info currentRatio 1.04）；trailing EPS（GAAP TTM 16.65 vs 季度 normalized EPS 加總 17.86）。本報告以季度與年度報表自行計算值為主，info 值僅作對照。

## Revenue & profitability
**營收成長**
- 營收（年度，USD M）：2022 7,263 → 2023 8,188 → 2024 8,748 → 2025 9,217。
- YoY：2023 +12.7%、2024 +6.8%、2025 +5.4%。成長率逐年放緩。
- 3 年 CAGR（2022–2025）約 8.3%。2021 年數據為 null，無法計算 4–5 年 CAGR。
- 季度趨勢較近期：Q3 2026 營收 USD 2,571M，較 Q3 2025 的 2,316M 成長 +11.0%，動能較 2025 全年回升。TTM 營收（Q4'25 至 Q3'26）合計 USD 10,060M。
- 業務組成：longBusinessSummary 僅描述 interconnection、data center、AI 相關定位，未提供 segment 營收拆分，n/a。

**獲利能力（年度，USD M）**

| 年度 | 營收 | 毛利 | 毛利率 | 營業利益 | 營業利益率 | 淨利 | 淨利率 |
|---|---|---|---|---|---|---|---|
| 2022 | 7,263 | 3,512 | 48.4% | 1,226 | 16.9% | 705 | 9.7% |
| 2023 | 8,188 | 3,960 | 48.4% | 1,451 | 17.7% | 969 | 11.8% |
| 2024 | 8,748 | 4,281 | 48.9% | 1,624 | 18.6% | 815 | 9.3% |
| 2025 | 9,217 | 4,709 | 51.1% | 1,966 | 21.3% | 1,350 | 14.6% |

- 毛利率與營業利益率 2022–2025 連續改善，2025 營業利益率較 2022 提升約 4.4pp。
- 2025 淨利 1,350 高於 2024 的 815，部分因 2024 年 unusual items 較大（total unusual items -312M）。2025 年 total unusual items 為 -117M。
- TTM（Q4'25–Q3'26）營業利益率約 23.9%，淨利 USD 1,648M，淨利率 16.4%。
- ROE：2025 約 9.8%（平均權益計算），TTM 約 11.5%（info returnOnEquity 11.45%，一致）。
- ROIC（估計）：2025 NOPAT ≈ 營業利益 1,966 × (1 - 稅率 10.6%) ≈ 1,758M，除以平均 invested capital 30,904M，約 5.7%。此為自行估算值，與資金成本的比較需下游另行設定 WACC。
- EBITDA（normalized）：2025 USD 4,218M（EBITDA 利潤率 45.8%）；TTM USD 4,788M（利潤率 47.6%）。

**REIT 指標**
- FFO / AFFO：n/a（工具未提供，且 info 內無 ffo 或 affo 欄位）。
- Occupancy / 同店營收成長 / 租約續約率：n/a。
- 替代指標：normalized EPS（earnings_dates 的 Reported EPS 欄位，TTM 合計 17.86）。此欄位定義不明，可能接近 Equinix 自身的 normalized 口徑，但不等同 AFFO，請勿直接當 AFFO 使用。

## Cashflow & balance sheet
**現金流（年度，USD M）**

| 年度 | OCF | Capex | FCF（OCF-Capex） | FCF/NI | 股息 |
|---|---|---|---|---|---|
| 2022 | 2,963 | 2,278 | 685 | 0.97 | 1,152 |
| 2023 | 3,217 | 2,781 | 436 | 0.45 | 1,375 |
| 2024 | 3,249 | 3,066 | 183 | 0.22 | 1,643 |
| 2025 | 3,911 | 4,311 | -400 | -0.30 | 1,856 |

- 2025 OCF 3,911，YoY +20.4%；但 capex 4,311 YoY +40.6%，FCF 轉負。
- TTM（季度加總）：OCF 4,171、capex 5,828、FCF -1,657（FCF 利潤率 -16.5%）、股息 2,008。
- FCF/NI：2025 為 -0.30，TTM 為 -1.01，遠低於健康門檻 0.9。
- 股息覆蓋：OCF 對股息覆蓋 2025 為 2.1x，但扣除 capex 後不覆蓋。
- 現金流品質結論：營運現金流增長，但投資現金流吃掉全部 OCF 並持續需要外部融資。

**資產負債表（USD M）**

| 項目 | 2024 年末 | 2025 年末 | Q3 2025 | Q3 2026 |
|---|---|---|---|---|
| 總負債（Total Debt） | 18,961 | 22,726 | 20,982 | 26,411 |
| 現金 | 3,081 | 1,727 | 2,077 | 2,362 |
| 淨負債（Net Debt） | 12,130 | 17,185 | 15,115 | 20,285 |
| 股東權益 | 13,528 | 14,156 | 14,157 | 14,537 |
| 總資產 | 35,085 | 40,141 | 38,060 | 44,445 |

- 淨負債 Q3 2026 較 Q3 2025 +34.2%；總負債 +25.9%（以 Q3 2025 對比 Q3 2026 計算）。
- 淨負債/TTM normalized EBITDA：約 4.2x（以 info EBITDA 4,690 計為 4.3x）。
- 總負債/權益：Q3 2026 為 181.7%，Q3 2025 為 148.2%，槓桿增加。
- 流動比率：資產負債表計算 1.29x（流動資產 5,757 / 流動負債 4,452）；info 回傳 1.04x，兩者不一致，以計算值為準但需下游核對。
- 利息保障：2025 EBITDA/利息費用 = 8.0x（2024 為 8.2x）；利息費用 2022 356 → 2025 527，+48%。
- 有形帳面價值 2025 USD 6,856M（2024 為 6,607M）。
- 每股現金 totalCashPerShare 23.86 USD；Q3 2026 流動負債中的短期債務（current debt）為 USD 1,671M。

## Capital allocation & insider signal
**資本配置**
- Capex：2022 2,278 → 2025 4,311，capex/營收由 31.4% 升至 46.8%，為成長型 data center 擴張期。
- 股息：2022 1,152 → 2025 1,856，CAGR 約 17.2%；年化 DPS 20.64 USD，殖利率 1.96%。股息/GAAP NI（2025）為 137%；以 normalized EPS 計的股息覆蓋率為 116%（DPS 20.64 / EPS 17.86）。
- 股息覆蓋結論：盈餘與 FCF 均不足以覆蓋股息，目前依賴舉債（2025 新增債務發行 4,311 vs 償還 1,355）與股權融資（2024 年 1,673 的股權募集，2025 年僅 99）。
- 股本：ordinary shares 2022 92.6M → 2025 98.2M（CAGR 約 2.0%），稀釋持續。info 目前 sharesOutstanding 98.99M。
- 買回：現金流量表未見 repurchase 項目，判定為無有效買回（n/a 或 0）。

**內部人交易（insider，近 6 個月：2026-06-20 至 2026-12-20）**
- 公開市場賣出：9 筆，合計 USD 5.46M，共 5,336 股。
- 買進：0 筆（全部 insider 紀錄中未見 purchase）。
- 主要賣方：Paisley Christopher B.（董事，間接持有）USD 4.22M；Pletcher Kurt（主管）USD 0.57M；Paladin Michael Shane（主管）USD 0.52M；Abdel Raouf F（主管）USD 0.16M。
- 規模：佔市值 104.36B 約 0.005%，佔流通股約 0.005%，屬小額。
- 另有 3 筆無文字說明、無金額之紀錄（性質未明），不計入。
- 較長期觀察：2026-02 至 2026-06 另有 CEO Fox-Martin Adaire、CFO Taylor Keith David 等多筆賣出（不計入 6 個月窗口）。整體 insider 屬持續性賣出，無買進。
- 機構持股：heldPercentInstitutions 為 101%（超過 100%，口徑不明，不採用）；前三大持有人 BlackRock 10.9%、Vanguard 合計約 12.7%、State Street 6.2%（Q3 2026 申報）。

## Valuation
| 指標 | 數值 | 計算基礎 |
|---|---|---|
| P/E（trailing，GAAP） | 63.3x | 股價 1,054.31 / TTM EPS 16.65 |
| P/E（trailing，normalized） | 59.0x | 股價 / TTM normalized EPS 17.86 |
| P/E（forward） | 51.8x | info forwardPE（forwardEps 20.37） |
| EV/EBITDA | 26.0x（自行計算）/ 27.4x（info） | 市值 104.36B + 淨負債 20.29B = EV 124.65B；info EV 128.43B |
| P/S（TTM） | 10.4x | 市值 104.36B / TTM 營收 10.06B |
| P/FCF | n/a（TTM FCF 為負） | info freeCashflow 3.18B 對應 32.8x，與季度計算不一致，不採用 |
| P/B | 7.2x | 股價 / 每股淨值 146.86 |
| 股息殖利率 | 1.96% | DPS 20.64 / 股價 |

- 板塊中位數（估計）：REIT - Specialty / Real Estate 板塊一般估計 EV/EBITDA 約 15–20x、P/S 約 6–8x、股息殖利率約 3.5–4%，P/B 約 2–4x。以上為分析師估計，非工具資料，下游需自行驗證。
- 相對位置：EQIX 各倍數均明顯高於估計板塊中位數。以 data center 或 AI 相關溢價解釋的前提是 AFFO 成長，但本次無 AFFO 數據，溢價是否合理無法驗證。
- 技術面位置（僅供參考，不構成建議）：價格 1,054.31，50 日均線 1,010.34（高 4.4%），200 日均線 1,034.71（高 1.9%），52 週區間 751.22–1,128.68，位於區間 80% 位置，52 週漲幅 +39.1%。
- 分析師：32 位，recommendationMean 1.45（strong buy），目標價均值 1,230.44（較現價 +16.7%），最低 1,100、最高 1,380。
- Beta 0.965。

## Key catalysts
- 下次財報：2027-02-10（Yahoo 估計），季度 EPS 估計 4.28 USD（隨後以實際公告為準）。
- 近四季 EPS 表現（Reported vs Estimate）：2026-02 為 3.37 vs 3.88（-13.0%）；2026-04 為 4.17 vs 4.33（-3.8%）；2026-07 為 5.10 vs 4.80（+6.3%）；2026-10 為 5.22 vs 3.96（+31.9%）。後兩季連續超預期，前兩季不及預期。
- 股息除息：最近一次 exDividendDate 為 2026-11-18（info 欄位 1794960000 換算），lastDividendValue 5.16 USD（季度股息）；下一除息日工具未提供，n/a。
- Capex 擴張計畫、融資規模、利率與債務到期結構：工具未提供，n/a。
- 最近季度營收動能 Q3 2026 +11.0% YoY、淨利 +30.7% YoY，為正向催化。
- 管理層 guidance：工具未提供，n/a。

## Metrics table
單位說明：營收、利潤、現金流、債務以 USD M 計；市值與 EV 以 USD B 計。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM（USD M） | 10,060 | Q3 2026 +11.0% | 約 4–6%（成長率估計） | 優於 |
| 營收 2025 年（USD M） | 9,217 | +5.4% | 約 4–6%（估計） | 持平偏優 |
| 營收 3Y CAGR（2022–2025） | 8.3% | n/a | n/a | 中上 |
| 毛利率（2025） | 51.1% | +2.2pp | n/a | 改善 |
| 營業利益率（TTM） | 23.9% | 2025 為 21.3%（+2.7pp） | n/a | 改善 |
| 淨利率（TTM） | 16.4% | 2025 為 14.6%（+1.8pp） | n/a | 改善 |
| ROE（TTM） | 11.5% | 2025 為 9.8% | 約 8–12%（估計） | 中性 |
| ROIC（2025，估計） | 5.7% | n/a | n/a（需 WACC） | 偏低 |
| OCF（TTM，USD M） | 4,171 | 2025 +20.4% | n/a | 正向 |
| FCF（TTM，USD M） | -1,657 | 2025 由 183 轉為 -400 | n/a | 差 |
| FCF/NI（2025） | -0.30 | 2024 為 0.22 | 健康門檻 >0.9 | 差 |
| 淨負債（Q3 2026，USD M） | 20,285 | +34.2% | n/a | 惡化 |
| 淨負債/TTM EBITDA | 4.2x | n/a | 約 5–6x（REIT 估計） | 中性 |
| 總負債/權益 | 181.7% | Q3 2025 為 148.2% | n/a | 惡化 |
| 流動比率（計算） | 1.29x（info 1.04x） | n/a | n/a | 中性 |
| EBITDA/利息（2025） | 8.0x | 2024 為 8.2x | n/a | 中性 |
| Capex/營收（2025） | 46.8% | 2024 為 35.0% | n/a | 擴張中 |
| 股息覆蓋（normalized EPS） | 116%（payout） | n/a | 約 70–90%（REIT 估計） | 差 |
| 股息殖利率 | 1.96% | n/a | 約 3.5–4%（估計） | 偏低 |
| 股本稀釋 | 98.99M 股 | 2025 +1.0%；2022–2025 CAGR 2.0% | n/a | 負向 |
| 內部人 6 個月淨交易 | 賣出 USD 5.46M / 買進 0 | n/a | n/a | 偏負向（規模小） |
| P/E（trailing GAAP） | 63.3x | n/a | 估計 REIT 約 30–40x | 偏貴 |
| P/E（forward） | 51.8x | n/a | n/a | 偏貴 |
| EV/EBITDA | 26.0x | n/a | 約 15–20x（估計） | 偏貴 |
| P/S（TTM） | 10.4x | n/a | 約 6–8x（估計） | 偏貴 |
| P/B | 7.2x | n/a | 約 2–4x（估計） | 偏貴 |
| P/FCF | n/a（TTM FCF 為負） | n/a | n/a | 無法評估 |
| FFO / AFFO | n/a | n/a | n/a | 資料缺口 |
| Occupancy | n/a | n/a | n/a | 資料缺口 |

## Red flags
- FCF 為負：2025 FCF USD -400M，TTM USD -1,657M；FCF/NI -0.30（TTM -1.01）。
- 股息無法由 FCF 覆蓋：2025 股息 USD 1,856M 高於 FCF 缺口，TTM 股息 USD 2,008M，payout（normalized EPS）116%、GAAP 137%。
- 槓桿增加且利息成本上升：淨負債 USD 20.3B（Q3 2026，+34.2% YoY）；利息費用 2022 356 → 2025 527（+48%）；總負債/權益 181.7%。
- Capex 快速擴張：2025 capex USD 4,311M（+40.6% YoY），capex/營收 46.8%，項目回報尚未在 ROIC 上體現（ROIC 約 5.7%）。
- 估值偏高：trailing P/E 約 59–63x、EV/EBITDA 約 26x、P/B 7.2x；股價位於 52 週高檔區（80% 位置）。
- 持續股本稀釋：2022–2025 股數 CAGR 約 2.0%。
- 內部人淨賣出：6 個月 9 筆、USD 5.46M，無買進。規模小，但方向一致。
- REIT 關鍵指標缺口：無 FFO、AFFO、occupancy，無法驗證 REIT 估值之合理性，此為本報告最大限制。
- 資料一致性：TTM FCF、流動比率、TTM 營收、EPS 基礎在 info 與計算值間不一致；下游引用前需核對。
- 資料來源：本次 Yahoo 網域多次 403，fast_info 為快取值，需以盤中數據重新確認價格與市值。

FUNDAMENTALS REPORT COMPLETE
