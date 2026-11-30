# Fundamentals — ARQQ as of 2026-12-01

資料基準與單位說明
- 資料來源：repo 快取 `prices/yf/ARQQ.json`（`_refreshed_at` 2026-11-30T19:00Z；`info` 價格 16.5613 USD 為 2026-11-30 盤中/收盤附近報價；`fast_info` 為 16.66，兩者差約 0.6%，以 `info` 為主）。
- 財報期間：年報 FY2025（FYE 2025-09-30）；最新資產負債表 2026-03-31；季度損益表與季度現金流為空，無法取得。
- 未使用任何 2026-12-01 之後的資料。下一次財報日 2026-12-09 為預估日（`isEarningsDateEstimate: true`），屬未來事件。
- 單位：所有金額為 USD，以 **USD M（百萬美元）** 標示。本標的無 TWD/KRW 金額。

## Executive summary
ARQQ 為營收極小（FY2025 營收 0.53 USD M）且營業虧損達 35.2 USD M 的早期量子加密軟體公司，財務健康度屬高風險；2026-03-31 帳上現金 28.86 USD M 高於有息負債 2.17 USD M（淨現金約 26.7 USD M），但以 TTM 營業現金流 −42.7 USD M 估算，現金可支撐的時間約 8–12 個月（推導值），後續仰賴持續增資稀釋。估值上 P/E、EV/EBITDA、P/FCF 皆為負值無法計算，TTM P/S 約 265x、P/B 約 9.6x，獲利面完全無法支撐現價；另 2026-07 至 10 月間高管與董事有 27 筆賣出（合計 2.68 USD M，股價由約 30 USD 跌至 16.4 USD 區間），且空單占流通股 16.2%。

## Revenue & profitability

### 營收與成長（年度，USD M）
| 項目 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| 營收 Total Revenue | 7.212 | 0.640 | 0.293 | 0.530 |
| 營收 YoY | — | −91.1% | −54.2% | +80.9% |
| 營業利益 Operating Income | −50.230 | −67.459 | −37.369 | −35.171 |
| 淨利 Net Income | 65.075 | −74.527 | −56.818 | −35.343 |
| EBITDA | 54.921 | −45.329 | −22.428 | −36.808 |

- 3 年營收 CAGR（FY2022→FY2025）：約 **−58.1%**（由 FY2022 的 7.212 USD M 萎縮至 0.530 USD M）。5 年 CAGR 無資料（快取無 FY2021 以前數據）。
- FY2025 營收較 FY2024 成長 80.9%，但基數極低，且 FY2022 的高營收（含大額 gain on sale of security 103.9 USD M 於淨利中）已不具可比性。
- `info.revenueGrowth` 為 8.299（即約 +830%），`info.totalRevenue` 為 1.086 USD M（TTM），與年報 FY2025 0.530 USD M 無法直接對帳，未採用。
- 分部資料：`longBusinessSummary` 僅描述單一產品 QuantumCloud（PaaS）與維護、專業服務，無分部營收明細，分部佔比 n/a。

### 利潤率
| 指標 | FY2023 | FY2024 | FY2025 | 說明 |
|---|---|---|---|---|
| 營業利益率 | 約 −10,540% | 約 −12,754% | 約 −6,636% | 營業利益 / 營收（推導） |
| 淨利率 | 約 −11,646% | 約 −19,394% | 約 −6,668% | 淨利 / 營收（推導） |
| 毛利率 | n/a | n/a | n/a（TTM 49.7%） | `info.grossMargins` 0.497，TTM 毛利 0.54 USD M |

- 毛利率 TTM 約 49.7%，但營業費用 FY2025 為 35.7 USD M（銷管費用 34.9 USD M，其中薪資 23.7 USD M），費用結構遠高於營收，營業槓桿為負。
- ROE（TTM）：**−220.2%**；ROA（TTM）：**−95.5%**（`info`）。
- ROIC：快取未提供。推導值：FY2025 EBIT −37.568 USD M ÷ Invested Capital 27.236 USD M ≈ **−138%**（推導，非來源數據）。
- 每股盈餘：TTM EPS −3.99；Forward EPS −1.06（`info`）。Forward P/E 為 −15.6（負值，無意義）。
- 手算校驗：TTM 淨利 −48.978 USD M ÷ TTM EPS −3.99 ≈ 12.3M 加權股數，與 2026-03-31 股數 16.58M 有合理落差（股數增加中），不矛盾。

## Cashflow & balance sheet

### 現金流（年度，USD M）
| 項目 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| 營業現金流 OCF | −26.719 | −32.825 | −34.126 | −29.553 |
| 資本支出 Capex | −24.432 | −16.123 | −3.328 | −0.549 |
| 自由現金流 FCF（OCF + Capex） | −51.151 | −48.948 | −37.454 | −30.102 |
| 股票發行 Issuance of Capital Stock | 0.0 | 45.080 | 13.076 | 37.183 |

- FY2025 FCF margin：約 **−5,680%**（−30.102 ÷ 0.530）。
- FCF / NI：FY2025 比率 0.85，但 FCF 與 NI 皆為負值，**比率不具意義（n/m）**，無法依 >0.9 健康標準判讀。
- TTM 數據（`info`）：OCF −42.745 USD M、FCF −19.703 USD M。兩者差異（約 +23 USD M）無法由小額 Capex 解釋，屬來源內部不一致，**本報告以 OCF 作為燒錢速度依據**。
- 股票型薪酬 SBC：FY2025 5.676 USD M、FY2023 18.252 USD M；FY2024 為 −0.67 USD M（負值異常，不採用）。

### 資產負債表（USD M）
| 項目 | 2025-09-30（FY2025 年末） | 2026-03-31（最新） |
|---|---|---|
| 現金及約當現金 | 36.978 | 28.860 |
| 有息負債 Total Debt | 0.719 | 2.172 |
| 淨現金（現金 − 有息負債） | 36.259 | 26.688 |
| 股東權益 | 27.236 | 28.505 |
| 總資產 | 42.851 | 36.236 |
| 流動資產 / 流動負債 | 40.019 / 14.900 | 32.162 / 6.591 |
| 流動比率 Current Ratio | 2.69（推導） | 4.88（與 `info` 一致） |
| 負債/權益 D/E | 0.026（推導） | 0.076（`info` 顯示 7.62，為百分比形式） |
| 營運資金 Working Capital | 25.119 | 25.571 |
| 普通股股數 | 15.292M 股 | 16.581M 股 |

- 現金在 2025-09-30 至 2026-03-31 之間減少 8.12 USD M，表示同期淨現金流出在扣除融資後仍為負。
- 資產負債表屬輕資產（Net PPE 0.72 USD M，2026-03-31 前值），商譽及無形資產 2.112 USD M。
- 資料缺口：2026-06-30 與 2026-09-30 季度資產負債表快取中無資料（`quarterly_bs` 僅到 2026-03-31）。
- **現金跑道（推導）**：以 TTM OCF −42.745 USD M 計，28.86 USD M 約可支撐 8 個月；以 FY2025 OCF −29.553 USD M 計，約 12 個月。快取未含 2026 年 H1 融資活動明細，此為粗估。

## Capital allocation & insider signal

### 資本配置
- 股利：無（現金股利 FY2022–FY2025 皆 0）。殖利率 0%。
- 買回：快取無買回紀錄（n/a）。
- 資本支出：由 FY2022 的 24.432 USD M 降至 FY2025 的 0.549 USD M，已大幅縮減，但仍是 OCF 持續為負的主因之一。
- 融資模式：完全仰賴股權融資（FY2023 45.08、FY2024 13.08、FY2025 37.18 USD M），年度股數由 2025-09-30 的 15.29M 增至 2026-03-31 的 16.58M，`info.sharesOutstanding` 為 17.40M。持續稀釋。
- 2024-09-25 有 1:25 反向股分割（`lastSplitFactor` 1:25）。

### 內部人交易（6 個月窗口：2026-06-01 至 2026-12-01）
資料來源：`insider` 快取，最後一筆紀錄 2026-10-16，2026-10-16 之後無紀錄。

| 項目 | 數值 |
|---|---|
| 公開市場賣出（Sale）筆數 / 股數 | 27 筆 / 97,790 股 |
| 公開市場賣出金額 | 約 2.684 USD M |
| 公開市場買進（Purchase） | 0 筆（淨買進 0） |
| 賣出金額占市值 | 約 0.93%（2.684 ÷ 288.2 USD M） |
| 衍生性證券轉換（Conversion）| 董事 LEFEBVRE D'OVIDIO MANFREDI 於 2026-09-22 轉換 4,600,000 股，轉換價 2.50 USD（Value 11.5 USD M），非公開市場交易 |
| 內部人持股 | 3.15%（`heldPercentInsiders`） |

- 主要賣出者：CEO ANDREW LEAVER 多次於 2026-07-02、10-02、10-05、10-06、10-13 賣出；法務長 PATRICK WILLCOCKS、營運長 BEN WILDER、PAUL FEENAN 等高管於 2026-10-02 至 10-06 同步賣出（每筆約 1–14 萬美元）。
- 最大單筆：LEFEBVRE D'OVIDIO MANFREDI 於 2026-07-01 以 30.07–30.24 USD 賣出 54,444 股（約 1.64 USD M），占 6 個月賣出金額的約 61%。
- 價格對照：2026-07 約 30 USD 附近賣出；2026-10-05/06 約 23.8–24.2 USD；2026-10-13 賣出價 16.40 USD；2026-11-30 最新報價 16.56 USD。**賣出集中發生在股價下跌段**。
- 解讀限制：公開快取中賣出多以稅務或分批計畫形式出現，但文字欄位未揭露交易計畫（10b5-1）與目的，本報告不做動機推定。
- 規模判讀：賣出金額 2.68 USD M 相對市值 288.2 USD M 僅約 0.9%，絕對金額不大，但**無任何公開市場買進**，訊號偏負面。

## Valuation

| 指標 | 數值 | 說明 |
|---|---|---|
| 股價（info） | 16.56 USD | 2026-11-30 |
| 市值 Market Cap | 288.2 USD M | `info.marketCap`，與 股數 17.40M × 16.56 ≈ 288.2 吻合 |
| 企業價值 EV（info） | 201.5 USD M | 來源值 |
| 企業價值 EV（手算） | 261.5 USD M | 市值 288.2 − 現金 28.86 + 有息負債 2.172；**與 info 之 201.5 不一致，本報告採手算值** |
| Trailing P/E | n/m | EPS −3.99，負值 |
| Forward P/E | n/m | `info.forwardPE` −15.6，負值 |
| EV/EBITDA | n/m | EBITDA TTM −49.9 USD M，負值 |
| P/FCF | n/m | FCF 為負 |
| P/S（TTM） | 265.4x | `info.priceToSalesTrailing12Months`；手算 288.2 ÷ 1.086 = 265.4 吻合 |
| P/S（FY2025 營收） | 約 544x | 推導：288.2 ÷ 0.530 |
| EV/Revenue（手算，TTM） | 約 241x | 261.5 ÷ 1.086（info 為 185.6x，基於其 EV） |
| P/B | 9.63x | 股價 16.56 ÷ 每股帳面值 1.719 |
| Beta | 3.01 | `info.beta` |

- 同業中位數：快取無同業資料，**DATA_UNAVAILABLE**。無法做出與同業相對估值比較。
- 估值結論：以營收 0.53 USD M 計，市值 288 USD M 高度依賴成長敘事而非現有獲利；P/B 約 9.6x 反映市場對未來商業化的預期。

## Key catalysts
- **下一次財報**：2026-12-09 13:00 UTC（`earnings_dates`，為預估日，`isEarningsDateEstimate: true`）。EPS 預估 n/a。因財年於 2026-09-30 結束，此次財報預期涵蓋 FY2026 年報（推測，快取未明示）。
- **財測 / 管理層指引**：快取無，**DATA_UNAVAILABLE**。
- **EPS 過往超預期紀錄**：快取僅有未來財報日一筆，無歷史 surprise，**DATA_UNAVAILABLE**。
- **分析師評級**：`recommendations`、`rec_summary`、`ratings` 皆為空，**DATA_UNAVAILABLE**；`info.recommendationKey` 為 "none"。
- **股東結構**：Penserra Capital Management LLC 持股 32.46%（5.08M 股，2026-06-30，來源 pctChange 欄位為 2.4987，單位未明）；Defiance ETFs 持股 32.21%（5.04M 股，2026-09-30）。兩大股東合計約 64.7%，集中度高。機構持股 82.9%，機構數 98。
- **空頭**：短期空單 2.058M 股，占流通股 16.19%，回補天數（short ratio）6.98 日；較上月 2.281M 股減少約 9.8%。流通股（float）僅 5.85M 股。
- **股價波動**：52 週高/低 31.75 / 8.91 USD；52 週漲跌 −47.9%；2026-11-30 單日 +20.2%（前收 13.765，盤中區間 15.32–18.67）；50 日均線 17.28、200 日均線 17.41，現價分別低 4.2%、4.9%。
- **名稱變更**：`info` 顯示 prevName 為 Centricus Acquisition Corp.，nameChangeDate 2026-11-30，來源未說明細節，未核實。

## Metrics table
單位：金額 USD M；比率 %/x。Sector median 無資料來源，全部標 DATA_UNAVAILABLE。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Revenue（USD M，FY2025） | 0.530 | +80.9% | DATA_UNAVAILABLE | 基數極小，成長不具代表性 |
| 營收 3Y CAGR（FY22–FY25） | −58.1% | n/a | DATA_UNAVAILABLE | 負向 |
| 營業利益率（FY2025，推導） | 約 −6,636% | 改善（FY24 約 −12,754%） | DATA_UNAVAILABLE | 極差 |
| 毛利率（TTM，info） | 49.7% | n/a | DATA_UNAVAILABLE | 可，但營收規模不足以覆蓋費用 |
| 淨利率（FY2025，推導） | 約 −6,668% | 改善 | DATA_UNAVAILABLE | 極差 |
| ROE（TTM，info） | −220.2% | n/a | DATA_UNAVAILABLE | 負向 |
| ROIC（FY2025，推導） | 約 −138% | n/a | DATA_UNAVAILABLE | 負向 |
| 營業現金流 OCF（FY2025，USD M） | −29.553 | 改善（FY24 −34.126） | DATA_UNAVAILABLE | 持續燒錢 |
| 營業現金流 OCF（TTM，info，USD M） | −42.745 | n/a | DATA_UNAVAILABLE | 負向，高於 FY25 燒錢速度 |
| 自由現金流 FCF（FY2025，USD M） | −30.102 | 改善（FY24 −37.454） | DATA_UNAVAILABLE | 負向 |
| FCF margin（FY2025，推導） | 約 −5,680% | n/a | DATA_UNAVAILABLE | 負向 |
| FCF / NI | n/m（兩者皆負） | n/a | DATA_UNAVAILABLE | 不適用 |
| 現金 Cash（2026-03-31，USD M） | 28.860 | 2025-09-30 為 36.978（半年 −21.9%） | DATA_UNAVAILABLE | 中性偏負，燒錢中 |
| 淨現金 Net cash（2026-03-31，USD M） | 26.688 | 2025-09-30 為 36.259 | DATA_UNAVAILABLE | 中性，但持續縮減 |
| 有息負債 Total debt（2026-03-31，USD M） | 2.172 | 2025-09-30 為 0.719 | DATA_UNAVAILABLE | 低槓桿 |
| 流動比率 Current ratio（2026-03-31） | 4.88 | 2025-09-30 為 2.69 | DATA_UNAVAILABLE | 短期償債無虞 |
| D/E（2026-03-31） | 0.076x | 2025-09-30 為 0.026x | DATA_UNAVAILABLE | 低 |
| 現金跑道（推導） | 約 8–12 個月 | n/a | DATA_UNAVAILABLE | 高風險，需再融資 |
| 股利殖利率 Dividend yield | 0% | 0% | DATA_UNAVAILABLE | 不適用 |
| 股權融資（FY2025，USD M） | 37.183 | 較 FY24 的 13.076 增加 | DATA_UNAVAILABLE | 高稀釋 |
| 股數 Shares outstanding（info） | 17.40M | 2025-09-30 為 15.29M（BS） | DATA_UNAVAILABLE | 稀釋中 |
| 內部人 6M 公開市場賣出（USD M） | 2.684 | 無前期比較 | DATA_UNAVAILABLE | 負向 |
| 內部人 6M 公開市場買進 | 0 筆 | n/a | DATA_UNAVAILABLE | 無買進支撐 |
| Trailing P/E | n/m（EPS −3.99） | n/a | DATA_UNAVAILABLE | 無法評估 |
| Forward P/E | n/m（−15.6x） | n/a | DATA_UNAVAILABLE | 無法評估 |
| EV/EBITDA | n/m（EBITDA −49.9 USD M） | n/a | DATA_UNAVAILABLE | 無法評估 |
| P/S（TTM） | 265.4x | n/a | DATA_UNAVAILABLE | 極高 |
| P/B | 9.63x | n/a | DATA_UNAVAILABLE | 偏高 |
| Beta | 3.01 | n/a | DATA_UNAVAILABLE | 高波動 |
| 空單占流通股 | 16.19% | 較上月 −9.8%（股數） | DATA_UNAVAILABLE | 偏高 |

## Red flags
- **營收規模極小**：FY2025 營收 0.53 USD M，營業虧損 35.2 USD M，營收僅覆蓋約 1.5% 的營業費用；3 年 CAGR −58%。
- **現金跑道短**：2026-03-31 現金 28.86 USD M，TTM OCF −42.7 USD M，粗估 8–12 個月。快取無 2026 年 H1 融資與 2026-06-30 後的資產負債表，無法確認是否已取得新融資。
- **持續稀釋**：FY2023–FY2025 股權融資合計 95.3 USD M；股數由 FY2022 的 4.88M 增至 2026-03-31 的 16.58M（快取股數計算，含 2024 反向分割調整）。
- **內部人賣出、零買進**：2026-06 至 10 月 27 筆賣出共 2.68 USD M，涵蓋 CEO 與多位高管，且集中於股價下跌段；無任何公開市場買進。另有董事 4.6M 股衍生性證券轉換（轉換價 2.50 USD），潛在供給壓力需追蹤。
- **股東高度集中且空頭偏高**：兩大股東合計約 64.7%，流通股 5.85M 股，空單占 float 16.2%，波動極高（Beta 3.01、52 週 −47.9%）。
- **估值脫離基本面**：P/S 265x、P/B 9.6x，獲利與 FCF 皆為負，估值無基本面支撐。
- **資料內部不一致**（已在本報告標示，未採用）：
  - `info.enterpriseValue` 201.5 USD M 與手算 261.5 USD M 不符。
  - `info` TTM FCF −19.7 USD M 與 TTM OCF −42.7 USD M 之差無法由 Capex 解釋。
  - `info.revenueGrowth` 約 +830% 與年報 FY2025 +80.9% 口徑不同，無法對帳。
  - `fast_info` 價格 16.66 與 `info` 16.56 不同。
  - 快取 `info.sharesOutstanding` 17.40M 與 2026-03-31 資產負債表股數 16.58M 不同（時點差異）。
- **資料缺口（DATA_UNAVAILABLE）**：季度損益表、季度現金流、2026 年 H1 完整財報、分析師評級與目標價、管理層指引、歷史 EPS surprise、同業中位數、ROIC 來源值、FY2025 毛利。

FUNDAMENTALS REPORT COMPLETE
