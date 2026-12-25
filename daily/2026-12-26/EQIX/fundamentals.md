# Fundamentals — EQIX as of 2026-12-26

## Executive summary
EQIX 營收與獲利仍在成長（FY2025 營收 USD 9.22B，YoY +5.4%；2026 Q3 營收 USD 2.57B，YoY +11.0%，淨利 YoY +30.7%），但資本支出快速擴張使 FCF 轉為負值（FY2025 FCF USD -0.40B；TTM 依 OCF 減 capex 推導約 USD -1.66B），淨負債同比大增 34%（USD 20.3B）。以 GAAP trailing P/E 65.4x、EV/EBITDA 27.8x 計，估值明顯高於一般 REIT 水準，財務體質屬「獲利成長、現金流承壓、槓桿上升」，估值吸引力偏低。資料註記：本報告 as-of 2026-12-26，最新財報為 2026 Q3（2026-09-30 結算），價格取自 2026-12-25 的快取報價。

## Revenue & profitability
**營收趨勢（USD B）**
- FY2022 7.26 → FY2023 8.19 → FY2024 8.75 → FY2025 9.22
- 3 年 CAGR（FY2022–FY2025）：約 8.3%；yf 無 FY2021 完整資料，故僅計 3 年
- YoY：FY2023 +12.7%、FY2024 +6.8%、FY2025 +5.4%，增速呈放緩
- 季度營收（USD B）：Q4'25 2.42、Q1'26 2.44、Q2'26 2.63、Q3'26 2.57；Q3'26 YoY +11.0%（Q3'25 為 2.32）。Q1/Q2'25 季度資料於 yf 缺漏。
- 分部營收：yf 未提供分部資料，`longBusinessSummary` 僅描述數位基礎設施、資料中心與互連生態系，未列分部金額 → 分部結構 DATA_UNAVAILABLE

**獲利能力**
- 毛利率：FY2022 48.4% → FY2025 51.1%；TTM 52.0%（info）；2026 Q3 為 51.1%
- 營業利益率（yf Operating Income）：FY2022 16.9% → FY2025 21.3%；TTM 24.5%（info）；2026 Q3 EBIT 利益率 27.2%（EBIT USD 0.70B）
- 淨利率：FY2022 9.7% → FY2023 11.8% → FY2024 9.3% → FY2025 14.6%；TTM 16.2%（info）
- 淨利（USD B）：FY2025 1.35；TTM 1.65（Q4'25 0.265 + Q1'26 0.415 + Q2'26 0.479 + Q3'26 0.489）；Q3'26 YoY +30.7%
- ROE：info TTM 11.45%；FY2025 以淨利 / 股東權益（USD 14.16B）推算 9.5%
- ROIC（推算）：FY2025 EBIT USD 2.04B × (1 − 稅率 10.6%) ÷ Invested Capital USD 33.07B ≈ 5.5%；TTM（EBIT USD 2.45B）約 5.9%。REIT 折舊攤提（FY2025 USD 2.07B）大，GAAP ROIC 偏低屬結構性特徵。

## Cashflow & balance sheet
**現金流品質（USD B）**

| 年度 | OCF | Capex | FCF (OCF−Capex) | FCF 利益率 | FCF / NI |
|---|---|---|---|---|---|
| FY2022 | 2.96 | 2.28 | 0.69 | 9.4% | 0.97 |
| FY2023 | 3.22 | 2.78 | 0.44 | 5.3% | 0.45 |
| FY2024 | 3.25 | 3.07 | 0.18 | 2.1% | 0.22 |
| FY2025 | 3.91 | 4.31 | -0.40 | -4.3% | -0.30 |
| TTM（至 2026 Q3） | 4.17 | 5.83 | -1.66 | 約 -16.5%（以 TTM 營收 10.06 推算） | 約 -1.0（以 TTM NI 1.65 推算） |

- FCF / NI 長期未達 >0.9 健康門檻，FY2025 為負值；OCF / NI FY2025 為 2.9x，主因 D&A 大
- 注意：info 的 `freeCashflow` 為 USD 3.18B，與 OCF − capex 推算值（TTM USD -1.66B）方向相反，原因無法由工具輸出確認，本報告不採用 info 值，以現金流量表推算為準

**資產負債（2026-09-30，USD B）**
- 總資產 44.45；股東權益 14.54；Total debt 26.41（含資本租賃 3.76）；Long-term debt 20.98
- 現金及約當現金 2.36；現金加短期投資 3.60；Net debt 20.29（YoY +34.2%，Q3'25 為 15.12）
- Total debt YoY +25.9%（Q3'25 為 20.98）
- 負債權益比 181.7%（推算），info 為 181.5%
- 流動比率 1.29x（Q3'26 流動資產 5.76 ÷ 流動負債 4.45，推算）；info 欄位為 1.04x，兩者不一致，以推算值與 info 並列
- 營運資金 USD 1.31B，較 Q3'25 的 USD 1.90B 下降
- 淨負債 / TTM EBITDA：約 4.3x（以 info EBITDA USD 4.69B 計）
- 利息保障倍數：TTM EBIT USD 2.45B ÷ 利息費用 USD 0.60B ≈ 4.1x；利息費用 FY2025 USD 0.53B → TTM USD 0.60B
- 融資動態：2026 年 1–9 月新增借款 USD 5.40B、償還 USD 1.52B，淨增 USD 3.88B

## Capital allocation & insider signal
**股息**
- 每季股息 USD 5.16，年化 USD 20.64，殖利率 1.92%（info）
- 股息支付：FY2025 USD 1.86B；TTM USD 2.01B，約為 TTM OCF 的 48%，但為 TTM GAAP 淨利的 122%
- 股息覆蓋率以 FFO / AFFO 衡量最為恰當，yf 未提供 → DATA_UNAVAILABLE；目前僅能確認 FCF 為負，股息由債務融資支應

**資本支出**
- Capex：FY2022 USD 2.28B → FY2023 2.78（+22.1%）→ FY2024 3.07（+10.3%）→ FY2025 4.31（+40.6%）
- Capex / 營收：31% → 47%（FY2022 → FY2025）
- 2026 Q3 capex USD 1.56B，較 Q3'25 的 USD 1.14B 增加 37.1%；2026 年 1–9 月合計 USD 4.39B

**買回與增資**
- 無庫藏股買回紀錄（yf 現金流量表無 repurchase 科目）→ 買回 n/a
- 股數：FY2024 97.3M → FY2025 98.2M → Q3'26 99.0M（9 個月增加約 0.8%）
- 股權募資：FY2024 USD 1.67B（Common stock issuance），FY2025 USD 0.10B

**併購**
- 2026 年 1–9 月 purchase of business 合計 USD 1.15B，其中 Q3'26 單季 USD 0.89B；FY2025 全年 USD 0.31B

**內部人交易（2026-06-26 至 2026-12-26）**
- 賣出 9 筆，合計 5,336 股，約 USD 5.46M；無買進紀錄
- 空白金額 3 筆，共 1,056 股，交易類型未標示（可能為授予或代扣稅，未能確認）
- 主要賣方：Paisley Christopher B. 4,125 股（USD 4.22M）；Pletcher Kurt 546 股（USD 0.57M）；Paladin Michael Shane 510 股（USD 0.52M）；Abdel Raouf F 155 股（USD 0.16M）
- 規模：USD 5.46M ÷ 市值 USD 106.2B ≈ 0.005%，對市值影響極小；內部人持股合計 0.29%
- 結論：內部人淨賣出，但金額微小，訊號強度弱

**機構持股（2026-09-30 申報）**
- BlackRock 10.93%（季變 -5.5%）；Vanguard 合計約 12.7%（6.53% + 6.21%）；State Street 6.19%
- FMR 3.08%（季變 +6.1%）；Cohen & Steers 3.04%（季變 +37.3%）
- yf 的 institutionsPercentHeld 為 101.0%，超過 100%，屬資料重複計算現象，不作為判讀依據

## Valuation
**價格與技術位置**
- 最新價 USD 1,072.96（快取報價，cached 2026-12-25 13:31 UTC）；前收 USD 1,061.93
- 52 週區間 USD 755.40–1,128.68，現價位於區間高點的約 95%
- 50 日均線 USD 1,013.75（現價高於 +5.8%）；200 日均線 USD 1,036.87（現價高於 +3.5%）
- Beta 0.965

**估值倍數**
- 市值 USD 106.21B（與股數 98.99M × 價格相符）；EV USD 130.28B
- Trailing P/E 65.4x（GAAP TTM EPS USD 16.41）；以 normalized income 推算的 TTM EPS 約 USD 17.9，對應約 60x
- Forward P/E 52.7x（forward EPS USD 20.37；consensus 基準看似為 normalized，與 trailing GAAP 基準不同，比較時需留意）
- EV/EBITDA 27.8x（EBITDA USD 4.69B）；EV/Revenue 12.8x；P/S 10.5x
- P/B 7.3x（每股淨值 USD 146.86）；P/OCF 約 25.5x
- P/FCF：以推算 TTM FCF 為負，n/a；以 info FCF 計為 33.4x（不採用）
- 分析師共 32 位，平均目標價 USD 1,230.44（較現價 +14.7%），info 的 recommendationKey 為 strong_buy

**相對同業估計（sector median 為估計值，非工具輸出）**
- 一般數據中心 / 特殊型 REIT 的 P/E 與 EV/EBITDA 估計區間較寬，本報告僅提供方向性對照

## Key catalysts
- **下一次財報**：2027-02-10（yf 日期，盤後時段，屬未來排程）；EPS 一致預估 USD 4.28（normalized 基準）
- **最近四季財報**（yf earnings_dates）：
  - 2026-10-28（Q3'26）：EPS 5.22 vs 預估 3.96，超出 +31.9%
  - 2026-07-29（Q2'26）：EPS 5.10 vs 預估 4.80，超出 +6.3%
  - 2026-04-29（Q1'26）：EPS 4.17 vs 預估 4.33，低於 -3.8%
  - 2026-02-11（Q4'25）：EPS 3.37 vs 預估 3.88，低於 -13.0%
  - 近四季 2 季超出、2 季低於預估，波動較大
- **指引（guidance）**：yf 未提供 → DATA_UNAVAILABLE；本次執行未提供 WebSearch，無法補充管理層最新指引
- **分部轉變**：分部資料 DATA_UNAVAILABLE；可觀察的變化為 2026 Q3 併購支出 USD 0.89B 與大規模舉債，後續需確認這些投資的營收貢獻時點
- **資本市場事件**：2026 年新增借款 USD 5.40B，後續再融資與利率環境為觀察重點

## Metrics table
單位：金額以 USD 計（B = 十億美元，M = 百萬美元）；比率為 %，倍數為 x。

| Metric | Latest | YoY | Sector median (estimate, 非工具輸出) | Verdict |
|---|---|---|---|---|
| 營收（USD B，FY2025） | 9.22 | +5.4% | n/a | 正面：穩定成長但增速放緩 |
| 營收（USD B，2026 Q3） | 2.57 | +11.0% | n/a | 正面 |
| 3 年營收 CAGR（FY22–25） | 8.3% | n/a | 約 5–8%（估計） | 正面 |
| 毛利率（FY2025） | 51.1% | +2.2 pts | n/a | 正面 |
| 營業利益率（FY2025） | 21.3% | +2.7 pts | n/a | 正面 |
| 淨利率（FY2025） | 14.6% | +5.3 pts | n/a | 正面 |
| ROE（TTM，info） | 11.45% | n/a | 約 5–10%（估計） | 中性偏正面 |
| ROIC（FY2025，推算） | 約 5.5% | n/a | 約 5–7%（估計） | 中性 |
| FCF（FY2025，USD B） | -0.40 | 由 +0.18 轉負 | 正值（估計） | 負面 |
| FCF / NI（FY2025） | -0.30 | 下降 | >0.9 為健康（門檻） | 負面 |
| 流動比率（Q3'26，推算） | 1.29x | 不可比 | 約 1.0x（估計） | 中性 |
| 負債權益比（Q3'26） | 181.7% | 不可比 | 約 100–150%（估計） | 負面 |
| 淨負債（Q3'26，USD B） | 20.29 | +34.2% | n/a | 負面 |
| 淨負債 / EBITDA | 約 4.3x | n/a | 約 5–6x（估計） | 中性 |
| 利息保障倍數（TTM EBIT / 利息） | 約 4.1x | n/a | n/a | 中性 |
| 每股股息殖利率 | 1.92% | n/a | 約 3.5–4.5%（估計） | 負面（低於同業估計） |
| 股息 / TTM OCF | 48% | n/a | n/a | 中性 |
| 股息 / TTM GAAP NI | 122% | n/a | n/a | 負面 |
| Capex / 營收（FY2025） | 46.8% | +11.8 pts | n/a | 中性（成長性投資） |
| 內部人淨賣出（6 個月，USD M） | 5.46 | n/a | n/a | 中性（金額微小） |
| Trailing P/E（GAAP） | 65.4x | n/a | 約 30–50x（估計） | 負面 |
| Forward P/E | 52.7x | n/a | 約 20–30x（估計） | 負面 |
| EV/EBITDA | 27.8x | n/a | 約 18–22x（估計） | 負面 |
| P/S | 10.5x | n/a | 約 6–9x（估計） | 負面 |
| P/B | 7.3x | n/a | 約 2–4x（估計） | 負面 |
| 市值（USD B） | 106.21 | n/a | n/a | 中性 |

## Red flags
- FCF 為負：FY2025 FCF USD -0.40B，TTM 推算約 USD -1.66B，股息與擴張資本支出依賴舉債
- 槓桿上升：淨負債 USD 20.3B，YoY +34%；Total debt YoY +26%；2026 年新增借款 USD 5.40B
- 股息超過 GAAP 淨利：TTM 股息約為 GAAP 淨利的 122%，FFO / AFFO 缺失，無法確認覆蓋率
- 估值偏高：GAAP trailing P/E 65.4x、EV/EBITDA 27.8x、P/B 7.3x，對獲利波動的容錯空間小
- 營運資金下滑：USD 1.90B（Q3'25）→ USD 1.31B（Q3'26）
- 盈餘預估失準：近四季 2 季低於預估，Q4'25 失準 -13.0%
- 資料一致性問題：info 的 freeCashflow（USD 3.18B）與現金流量表推算值方向相反；info 流動比率 1.04x 與資產負債表推算 1.29x 不一致；institutionsPercentHeld 101%
- 資料缺漏：無 FFO / AFFO、無分部資料、無管理層指引、無 FY2021 完整資料、Q1/Q2'25 季度資料缺漏、本次未提供 WebSearch
- 內部人持續賣出（金額小，但方向一致為賣出）

FUNDAMENTALS REPORT COMPLETE
