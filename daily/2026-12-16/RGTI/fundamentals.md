# Fundamentals — RGTI as of 2026-12-16

資料說明：yfinance 即時連線在此環境被阻擋，所有數據取自 repo 快取 `prices/yf/RGTI.json`（`_refreshed_at` 2026-12-16 09:43 UTC，`_misses` 為空，屬有效快取）。最新財報季為 2026-09-30（Q3 2026）。金額單位：USD，營收/淨利以 M（百萬美元）表示，市值/企業價值以 B（十億美元）表示。本報告不含交易建議。

## Executive summary

Rigetti（RGTI）財務體質屬「現金充裕、但營運持續失血」：現金及短期投資 USD 383.3M、總債務 USD 7.2M、流動比率 5.29，但 TTM 營收僅 USD 12.8M，TTM 營業利益 USD -109.8M，TTM 營業現金流 USD -64.0M，且 FY2025 營收 USD 7.09M 較 FY2024 下滑 34.3%，毛利率由 2022 年 78.1% 降至 2025 年 29.1%。估值方面，傳統 P/E、EV/EBITDA、P/FCF 均為負值或不適用，trailing P/S 約 285.8x、P/B 6.76x，以基本面衡量估值吸引力極低；分析師平均目標價 USD 18.99 較快照價 USD 10.69 高約 78%，但此共識建立在尚未獲利的商業化假設上，需由多空研究員自行評估。

## Revenue & profitability

**營收趨勢（USD M，年度）**

| 年度 | 營收 | YoY | 毛利 | 毛利率 | 營業利益 | 淨利 |
|---|---|---|---|---|---|---|
| FY2022 | 13.10 | n/a | 10.23 | 78.1% | -103.70 | -71.52 |
| FY2023 | 12.01 | -8.3% | 9.21 | 76.7% | -71.30 | -75.11 |
| FY2024 | 10.79 | -10.1% | 5.70 | 52.8% | -68.51 | -200.99 |
| FY2025 | 7.09 | -34.3% | 2.06 | 29.1% | -84.66 | -216.21 |

- 3 年營收 CAGR（FY2022→FY2025）：**-18.5%**。營收連續三年下滑，FY2025 跌幅最深。
- 季度營收（USD M）：Q3'25 1.95、Q4'25 1.87、Q1'26 4.40、Q2'26 5.14、Q3'26 1.41。Q3'26 YoY 為 -27.7%。季度波動很大，Q2'26 單季高點不代表趨勢反轉，Q3'26 又回落到 1.41。2025 年上半年季度數據缺失（工具回傳 None），無法計算 9M 2026 對應 YoY。
- TTM 營收 USD 12.82M，與 info 的 `totalRevenue` 12.817M 吻合（由 Q4'25 至 Q3'26 四季加總驗證）。

**營收組成**：工具未提供分部或產品別營收，僅有 longBusinessSummary 描述的產品線（Novera QPU、36 量子位元 Cepheus-1-36Q、84 量子位元 Ankaa-3、QCaaS 雲端服務、Foundry 晶片代工、專業服務）。各產品線營收佔比：DATA_UNAVAILABLE。

**獲利能力**
- 毛利率：TTM 約 39.6%（info `grossMargins` 0.396 與四季加總 USD 5.08M / USD 12.82M 吻合）。季度毛利率：Q1'26 31.3%、Q2'26 42.6%、Q3'26 60.8%，波動大。
- 營業利益率：TTM -856.6%（info `operatingMargins` -8.566）。
- 淨利率：TTM 約 -319%（四季淨利加總 USD -40.8M / 營收 USD 12.82M）。info 的 `profitMargins` 為 0.0，與淨利數據不一致，不採用。
- ROE：-8.9%（info `returnOnEquity`）；ROA：-10.9%。
- ROIC：DATA_UNAVAILABLE。工具未直接提供。粗估（僅供參考）：TTM EBIT USD -109.8M / (股東權益 USD 542.0M + 總債務 USD 7.2M − 現金及短期投資 USD 383.3M) ≈ -66%。
- 費用結構：Q3'26 R&D USD 25.50M（YoY +70%）、SG&A USD 8.55M（YoY +44%）。TTM R&D USD 83.5M，FY2025 為 USD 61.3M。費用上升速度遠超營收，是營業虧損擴大的主因。
- SBC：Q3'26 USD 7.96M（YoY +85%）；TTM USD 26.4M，FY2025 為 USD 17.6M。

## Cashflow & balance sheet

**現金流量（USD M）**

| 期間 | 營業現金流 | 資本支出 | 自由現金流（工具計算） | FCF/NI |
|---|---|---|---|---|
| FY2023 | -50.6 | -9.1 | -59.6 | n/m（淨利為負） |
| FY2024 | -50.6 | -11.1 | -61.7 | n/m |
| FY2025 | -58.5 | -18.7 | -77.2 | n/m |
| TTM（Q4'25–Q3'26） | -64.0 | -47.2 | -111.1 | n/m |

- FCF margin：TTM 約 -867%。FCF 為負，FCF/NI 比率因淨利為負而 n/m，不符合「> 0.9 健康」的檢驗標準。
- 季度 FCF 持續惡化：Q1'26 -20.6、Q2'26 -27.8、Q3'26 -43.3（USD M）。Q3'26 資本支出 USD 26.19M，較 FY2025 全年 USD 18.7M 大幅增加，TTM 資本支出較 FY2025 高 152%。資本支出加速原因工具未說明。
- info 的 `freeCashflow` 為 USD -27.09M，與上表 TTM FCF USD -111.1M 相差甚遠，已列入資料品質問題。

**資產負債表（USD M）**
- 最新季 Q3'26：現金及短期投資 USD 383.3M（其中現金及約當現金 USD 45.8M、短期投資 USD 337.5M）。總債務 USD 7.2M。
- 淨現金（net cash）：約 USD 376.1M（現金及短期投資 − 總債務）。淨負債為負值，即淨現金部位。
- 流動比率：5.29（流動資產 USD 406.6M / 流動負債 USD 76.8M）。
- 負債/權益：1.3%（info `debtToEquity` 1.331，yfinance 以百分比表示）。
- 股東權益：USD 542.0M；每股淨值 USD 1.58；P/B 6.76x。
- 衍生性負債（推測為認股權證類）：2025-09 為 USD 240.7M，2025-12 降至 USD 102.6M，2026-03 起為 0。工具未說明變動原因，可能與非現金公允價值變動有關（推測），需由研究員自行查證。
- 現金跑道（推算，僅供參考）：以 TTM FCF 估算約 3.5 年；以 Q3'26 季度 FCF 年化估算約 2.2 年。現金水位隨季度 FCF 逐季下降（2025-12 USD 443.5M → 2026-09 USD 383.3M）。

## Capital allocation & insider signal

**資本配置**
- 股權融資：2025 年 Issuance of Capital Stock 為 USD 381.7M（2025 年第二季），2024 年 USD 206.3M，2023 年 USD 20.5M。融資是 FCF 缺口的主要來源。
- 股本稀釋：流通股數由 2022 年 125.3M 增至 2026-09 的 342.7M。2024-12 的 283.5M 至 2026-09 增加 20.9%；2025-12 至 2026-09 增加 3.5%。
- 股息：無（dividendYield 0.0）。回購：無（現金流量表無回購列）。
- 資本支出：FY2025 USD 18.7M，TTM USD 47.2M，Q3'26 單季 USD 26.2M，為近期資本配置中增速最快的項目。

**內部人交易（以 2026-12-16 為基準，回溯 6 個月，2026-06-16 至 2026-12-16）**
- 公開市場賣出：7 筆，合計 USD 4.32M，約 256K 股。公開市場買入：0 筆。授予（Grant）與選擇權轉換（Conversion）不計入買賣判斷。
- 賣出金額佔市值 0.12%（USD 4.32M / USD 3.66B），規模很小。
- 主要賣方：CEO Subodh Kulkarni（2026-09-09，12 萬股，USD 15.68，USD 1.88M）、董事 Ray Johnson（2026-06-22，約 8.5 萬股，USD 20.55，USD 1.75M）、CFO Jeffrey Bertelsen（合計 USD 0.47M）、CTO David Rivas（合計 USD 0.22M）。
- 近 6 個月賣出價格區間 USD 7.78 至 20.55。2026-11-20 CFO 與 COO 在 USD 7.79 / 7.78 賣出，為最新一批賣出，賣價低於目前快照價 USD 10.69 約 27%。
- 較長期背景：過去 12 個月（2025-12-16 起）賣出合計 USD 24.79M（約 110 萬股），其中 CTO Rivas 於 2026-05-29 單筆賣出 USD 12.68M（約 49.9 萬股，@ USD 25.40），為最大單筆。
- 內部人持股比例 1.7%（heldPercentInsiders），內部人持股比例低，賣出對持股的影響有限。

## Valuation

以快照價 USD 10.69 計算（市值 USD 3.66B，企業價值 USD 3.29B）：

| 指標 | 數值 | 說明 |
|---|---|---|
| Trailing P/E | n/a | 淨利為負，不適用 |
| Forward P/E | -48.8x | 預估 EPS 為負（forwardEps -0.219），不適用 |
| EV/EBITDA | -33.5x | EBITDA 為負，不適用 |
| EV/Revenue（TTM） | 256.5x | 企業價值 / TTM 營收 |
| P/S（TTM） | 285.8x | 市值 / TTM 營收 |
| P/FCF | n/m | FCF 為負 |
| P/B | 6.76x | 市值 / 股東權益 |
| 分析師平均目標價 | USD 18.99 | 較快照價高約 77.6% |
| 分析師評等 | 1 強力買進、8 買進、4 持有、1 賣出、0 強力賣出 | recommendationKey 為 none；info 顯示 13 位分析師，評等表合計 14 筆，略有出入 |

- 同業中位數（sector median）：DATA_UNAVAILABLE。工具未提供同業估值資料，不做估計。
- 股價位置：快照價 USD 10.69，較 52 週高點 USD 28.06 低 61.9%，較 52 週低點 USD 6.87 高 55.6%。低於 50 日均線 USD 11.06（-3.3%）與 200 日均線 USD 15.82（-32.4%）。
- 風險指標：beta 2.23；做空比例（short % of float）20.7%。

**估值結論**：以現有財務指標，RGTI 無法以盈餘或現金流估值。估值完全依賴市場對未來營收規模的預期。P/S 約 286x 與 TTM 營收 USD 12.8M 之間的關係，需要營收大幅成長才能收斂。

## Key catalysts

- 最近財報：2026-11-10（Q3'26），EPS 實際 -0.06，預估 -0.05，未達預期 -17.1%。
- 上一財報：2026-08-06（Q2'26），EPS 實際 -0.05，預估 -0.05 持平（工具回報驚喜 -8.11%，係原始 EPS 小數位精度所致）。
- 下一財報：2027-03-04（工具預定日，屬 as-of 日期之後的預定事件，EPS 預估 -0.05）。
- 財年結束：FY2026 於 2026-12-31 結束（nextFiscalYearEnd）。
- 公司指引（guidance）：DATA_UNAVAILABLE。工具無管理層指引資料。
- 產品/技術里程碑：工具僅提供 longBusinessSummary 的產品線描述，未提供時程或里程碑。
- 近期股價與分析師評等變動：recommendations 表僅有最新與前一月快照，無時間序列細節。

資料時效：快照價來自 cnyes 快取，`cached_at` 為 2026-12-16 09:39 UTC，早於美股開盤，`last_price` 與 `previous_close` 可能代表不同交易時段，請謹慎使用。

## Red flags

- 營收連續三年下滑，FY2025 下跌 34.3%，Q3'26 再跌 27.7%（YoY）。
- 毛利率由 2022 年 78.1% 降至 2025 年 29.1%，季度毛利率波動劇烈（31%–61%），商業化單位經濟尚未穩定。
- 營業利益率 TTM 為 -856.6%，FCF 為負且季度惡化（Q3'26 FCF USD -43.3M）。
- 資本支出快速擴張（TTM USD 47.2M，較 FY2025 高 152%），但營收未見同步成長，需關注資本效率。
- 研發與 SBC 費用快速增加（Q3'26 R&D YoY +70%，SBC YoY +85%），營業虧損擴大速度高於營收增量。
- 股權稀釋持續：2024 年底至 2026 年 9 月股數增加 20.9%，依賴股權融資彌補現金流缺口。
- 現金跑道有限：以 Q3'26 季度 FCF 估算約 2.2 年，若持續擴張資本支出將縮短。
- 內部人近期賣出（2026-11-20 CFO/COO 以 USD 7.78–7.79 賣出），雖規模小（6 個月合計 USD 4.32M），但方向一致為賣出，無公開市場買入。
- 估值極端：P/S 約 286x，目前估值依賴未來營收大幅成長的假設。
- 資料品質問題（需研究員留意）：
  1. info 的 `freeCashflow`（USD -27.1M）與四季加總 FCF（USD -111.1M）不一致。
  2. info 的 `trailingEps` -0.26，與 earnings_dates 四季 reported EPS 加總 -0.18 不一致；季度淨利 Q1'26 為 +33.1M，但該季 reported EPS 為 -0.04，兩者方向不一致，可能與非現金公允價值變動或非 GAAP 調整有關（推測）。
  3. 季度淨利 2025-09 為 USD -200.97M，與 FY2024 年度淨利 USD -200.99M 幾乎相同，疑似資料重複或錯置，未採用於計算。
  4. info 的 `profitMargins` 為 0.0，與淨利數據不符，未採用。
  5. 分析師數目 13 與評等表合計 14 筆不一致。
  6. 快照價 `last_price` 與 `previous_close` 之時間基準不明（快取時間早於美股開盤）。
- 同業估值中位數與公司指引均為 DATA_UNAVAILABLE，無法做相對估值比較。

## Metrics table

以下數值單位：營收、淨利、現金流為 USD M；市值、企業價值為 USD B；比率為倍數或百分比。Sector median 工具未提供，全部標示 DATA_UNAVAILABLE。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（FY2025，USD M） | 7.09 | -34.3% | DATA_UNAVAILABLE | 轉弱 |
| 營收（TTM，USD M） | 12.82 | n/a（TTM 對 TTM 無資料） | DATA_UNAVAILABLE | 規模極小 |
| 3 年營收 CAGR（FY22–FY25） | -18.5% | n/a | DATA_UNAVAILABLE | 轉弱 |
| Q3'26 營收（USD M） | 1.41 | -27.7% | DATA_UNAVAILABLE | 轉弱 |
| 毛利率（TTM） | 39.6% | 較 FY2022 78.1% 大幅下滑 | DATA_UNAVAILABLE | 偏弱 |
| 營業利益率（TTM） | -856.6% | n/a | DATA_UNAVAILABLE | 嚴重虧損 |
| 淨利率（TTM） | -319% | n/a | DATA_UNAVAILABLE | 嚴重虧損 |
| ROE | -8.9% | n/a | DATA_UNAVAILABLE | 負值 |
| ROIC | DATA_UNAVAILABLE（粗估約 -66%） | n/a | DATA_UNAVAILABLE | 負值 |
| 營業現金流（TTM，USD M） | -64.0 | n/a | DATA_UNAVAILABLE | 失血 |
| 自由現金流（TTM，USD M，工具計算） | -111.1 | n/a | DATA_UNAVAILABLE | 失血 |
| FCF/NI | n/m | n/a | DATA_UNAVAILABLE | 不適用 |
| 資本支出（TTM，USD M） | 47.2 | +152% vs FY2025 | DATA_UNAVAILABLE | 增速快 |
| 現金及短期投資（USD M） | 383.3 | 較 2025-12 降 13.6% | DATA_UNAVAILABLE | 充裕 |
| 總債務（USD M） | 7.2 | 較 2025-12 持平 | DATA_UNAVAILABLE | 極低 |
| 淨現金（USD M） | 376.1 | n/a | DATA_UNAVAILABLE | 正面 |
| 流動比率 | 5.29 | n/a | DATA_UNAVAILABLE | 強 |
| 負債/權益 | 1.3% | n/a | DATA_UNAVAILABLE | 低 |
| 股數（百萬股） | 342.7 | 2025-12 至 2026-09 +3.5% | DATA_UNAVAILABLE | 稀釋中 |
| 股權融資（FY2025，USD M） | 381.7 | 較 FY2024 206.3 增 85% | DATA_UNAVAILABLE | 依賴外部融資 |
| 股息 / 回購 | 無 | n/a | DATA_UNAVAILABLE | 不適用 |
| 內部人 6 個月公開市場賣出（USD M） | 4.32 | 0 筆買入 | DATA_UNAVAILABLE | 偏負面（規模小） |
| Trailing P/E | n/a | n/a | DATA_UNAVAILABLE | 不適用 |
| Forward P/E | -48.8x | n/a | DATA_UNAVAILABLE | 不適用 |
| EV/EBITDA | -33.5x | n/a | DATA_UNAVAILABLE | 不適用 |
| P/S（TTM） | 285.8x | n/a | DATA_UNAVAILABLE | 極高 |
| P/B | 6.76x | n/a | DATA_UNAVAILABLE | 偏高 |
| 市值（USD B） | 3.66 | n/a | DATA_UNAVAILABLE | 小型 |
| 企業價值（USD B） | 3.29 | n/a | DATA_UNAVAILABLE | n/a |
| 分析師平均目標價（USD） | 18.99（+77.6%） | n/a | DATA_UNAVAILABLE | 共識偏多 |
| Beta | 2.23 | n/a | DATA_UNAVAILABLE | 高波動 |
| 做空比例（% of float） | 20.7% | n/a | DATA_UNAVAILABLE | 偏高 |

FUNDAMENTALS REPORT COMPLETE
