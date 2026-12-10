# Fundamentals — PANW as of 2026-12-11

註：WebSearch 工具在本次任務不可用，近期指引與新聞未能驗證，已標示 DATA_UNAVAILABLE。yfinance 數據經由 cache 提供（cached_at 2026-12-10），最新價格為 2026-12-09 收盤。同業中位數為估計值。

## Executive summary
PANW 營收成長強勁（FY26 營收 11.48B USD，YoY +24.5%；TTM 12.45B），現金流也相當可觀（TTM FCF 約 4.27B USD、FCF margin 34%），資產負債表以淨現金收尾（Q1 FY27 淨現金約 0.41B USD）。然而 GAAP 獲利極薄（TTM 淨利 455M USD、淨利率 3.7%），FY26 營業利益率僅 6.1%，且 Q1 FY27 的 482M 淨利主要來自約 457M 的稅務利益（稅前僅 25M），實際獲利品質需打折看待。估值面以 forward P/E 92.6x、P/S 30.1x、P/FCF 約 88x 計算，遠高於一般軟體/資安同業（同業估計值為估計，見下表），即使營收維持高成長，股價對執行與訂單的容錯率也已相當低。

## Revenue & profitability
資料來源：yf annual `financials`（FY 結束於 7 月底）、quarterly `quarterly_fin`，TTM 為最近四季加總（Q2 FY26 至 Q1 FY27）。

**營收趨勢（單位：B USD）**

| 年度 (FY) | 營收 | YoY | 毛利 | 毛利率 | 營業利益 | 營業利益率 | 淨利 | 淨利率 |
|---|---|---|---|---|---|---|---|---|
| FY23 | 6.89B | — | 4.98B | 72.3% | 0.39B | 5.6% | 0.44B | 6.4% |
| FY24 | 8.03B | +16.5% | 5.97B | 74.3% | 0.68B | 8.5% | 2.58B | 32.1%（含大額稅務利益 -1.59B） |
| FY25 | 9.22B | +14.9% | 6.77B | 73.4% | 1.24B | 13.5% | 1.13B | 12.3% |
| FY26 | 11.48B | +24.5% | 8.08B | 70.4% | 0.70B | 6.1% | 0.31B | 2.7% |
| TTM（至 Q1 FY27） | 12.45B | — | 8.58B | 68.9% | 0.48B | 3.9% | 0.46B | 3.7% |

- 3 年 CAGR（FY23→FY26）約 18.5%。yfinance 的 FY22 欄位為 null，無法計算 5 年 CAGR。
- 成長加速：FY26 營收年增 24.5%，明顯高於 FY24、FY25 的 15–16%。TTM 營收 12.45B 與 info `totalRevenue` 12.451B 吻合。
- 季度趨勢：Q1 FY27（10/31）營收 3.445B，QoQ +1.0%，增幅趨緩。

**獲利能力**
- 毛利率自 FY25 的 73.4% 降至 FY26 的 70.4%，季度層面更低：Q2 FY26 73.6%，Q3 FY26 67.6%，Q4 FY26 67.6%，Q1 FY27 68.0%。原因未由 yfinance 欄位直接證實。
- 營業利益率大幅滑落：FY25 13.5% → FY26 6.1%。季度營業利益：Q2 FY26 +397M、Q3 FY26 −183M、Q4 FY26 +172M、Q1 FY27 +96M。
- 營業費用大增：FY26 研發 2.55B（FY25 1.98B）、銷管 4.83B（FY25 3.54B）。其中 SBC 為 1.77B（占營收 15.5%；FY25 為 1.30B，占 14.0%）。
- 淨利與營業利益的落差：FY26 pretax 536M、稅費 229M，Other income/expense 為 −533M。Q1 FY27 稅前 25M、稅務利益 −457M、淨利 482M，淨利並非由營運推動。
- ROE 2.4%、ROA 1.1%（yfinance info）。ROIC 以 FY26 EBIT 536M ×（1 − 40%）NOPAT ≈ 322M，除以 invested capital 29.27B，約 1.1%。invested capital 含收購商譽，ROIC 被壓低。

## Cashflow & balance sheet
**現金流（單位：B USD）**

| 期間 | OCF | Capex | FCF (OCF − Capex) | FCF margin | FCF / NI |
|---|---|---|---|---|---|
| FY23 | 2.78 | 0.15 | 2.63 | 38.2% | 5.98x |
| FY24 | 3.26 | 0.16 | 3.10 | 38.6% | 1.20x |
| FY25 | 3.72 | 0.25 | 3.47 | 37.6% | 3.06x |
| FY26 | 4.55 | 0.44 | 4.11 | 35.8% | 13.4x（NI 被一次性項目壓低） |
| TTM（Q2 FY26–Q1 FY27） | 4.71 | 0.44 | 4.27 | 34.3% | 9.4x |

- FCF margin 連續四年穩定在 34–39%。FCF / NI 在 GAAP 淨利極低時會失真，不能直接以「>0.9 健康」判定品質；TTM 9.4x 反映分母被壓縮。
- 扣除 SBC（FY26 1.77B）後，FY26 FCF 約 2.34B，約占營收 20.4%。
- yfinance info 的 `freeCashflow` 為 4.48B，與季度 OCF − Capex 計算的 4.27B 不同，本報告採後者。
- 遞延收入 Q1 FY27 為 7.73B（FY25 為 6.30B）。

**資產負債表（單位：B USD；Q1 FY27 = 2026-10-31 季末）**

| 項目 | FY25 (7/25) | FY26 (7/26) | Q1 FY27 (10/26) |
|---|---|---|---|
| 現金與短期投資 | 2.90 | 3.07 | 3.06 |
| 總負債（Total Debt） | 0.34 | 2.50 | 2.64 |
| 淨負債（Total Debt − Cash & STI） | −2.57 | −0.57 | −0.41 |
| 流動資產 | 7.52 | 8.64 | 7.45 |
| 流動負債 | 7.99 | 9.92 | 11.36 |
| 流動比率 | 0.94 | 0.87 | 0.66 |
| 股東權益 | 7.82 | 27.49 | 28.67 |
| Debt / Equity | 4.3% | 9.1% | 9.2% |
| 有形帳面淨值 | 2.49 | −1.54 | n/a |
| 營運資金 | −0.47 | −1.28 | n/a |

- 淨現金仍在，但總負債 FY25 的 0.34B 跳升至 FY26 的 2.50B，Q1 FY27 為 2.64B，Current Debt 為 1.93B，需留意到期與再融資。info `totalDebt` 2.712B 與季度 BS 2.641B 略有差異，本表以季度 BS 為準。
- 流動比率 0.66、營運資金為負，主因為遞延收入佔流動負債比重高，屬訂閱模式常態，但仍是結構弱點。
- 有形帳面淨值 FY26 轉為 −1.54B，反映大額商譽與無形資產。
- 現金 Q1 FY27 為 2.59B，Q2 FY26（01/26）為 4.16B，季度間波動大。

## Capital allocation & insider signal
**資本配置**
- 買回：FY26 1.00B USD（FY25 為 0，FY24 為 0.57B，FY23 為 0.27B）。占 FY26 FCF 約 24%。
- 股利：無。
- 資本支出：FY26 0.44B（占營收 3.8%），FY25 0.25B（2.7%），FY24 0.16B（2.0%），呈上升趨勢。
- 股數：流通股由 FY25 的 668M 股升至 FY26 的 815M 股（+22%），Q1 FY27 為 819M 股。買回 1.00B USD 仍不足抵銷稀釋；增股原因未由 yfinance 證實。

**內部人交易（yf insider，2026-06-10 至 2026-12-10）**
- 賣出：21 筆，合計 90.1M USD、244,009 股。
  - GOETZ JAMES JOSEPH（Director）51.4M USD
  - JENKINS WILLIAM D JR（President）19.9M USD
  - GOLECHHA DIPAK（CFO）12.2M USD
  - KEY JOHN PHILLIP（Director）3.0M USD
  - PAUL JOSHUA D.（Officer）1.9M USD
  - BAWA APARNA（Director）1.5M USD
  - THORNING SCHMIDT HELLE（Director）0.2M USD
- 買進：0 筆。
- 授予（Stock Award）：5 筆，合計 628,080 股，多為 2026-10-30 年度授予，屬例行薪酬。
- 規模：賣出 90.1M USD 占市值 374.27B USD 約 0.024%。方向偏空（零買進、賣出集中於高階主管與董事），但規模小。
- 機構持股 84.4%（4,104 家），insiders 0.64%。Short interest 23.7M 股，占流通股 2.91%，short ratio 2.86 日。
- 資料異常：BlackRock pctHeld 標示 80.27%，但 78.2M 股除以 821M 流通股僅約 9.5%，本報告不採用該欄位。

## Valuation
價格來源：yf `fast_info` / `info`（cache，2026-12-09 美股收盤 455.87 USD，前收 471.11，當日 −3.23%）。市值 374.27B USD，EV 373.93B USD。

| 估值指標 | 數值 | 計算/來源 |
|---|---|---|
| Trailing P/E（GAAP） | 828.9x | info `trailingPE`，TTM EPS 0.55 |
| Current-year P/E | 106.5x | 455.87 / EPS 4.28（info `epsCurrentYear`） |
| Forward P/E | 92.6x | 455.87 / 前瞻 EPS 4.92（info `forwardEps`） |
| EV / EBITDA | 230.1x | info `enterpriseToEbitda`，EBITDA TTM 1.625B |
| P / FCF（TTM） | 87.7x | 374.27B / 4.27B |
| P / S（TTM） | 30.1x | 374.27B / 12.45B |
| P / B | 13.0x | info `priceToBook` |
| PEG | 15.2x | info `pegRatio` |

- 同業中位數為估計值：資安/企業軟體的 forward P/E 約 35–45x、EV/EBITDA 約 30–40x、P/S 約 10–15x、P/FCF 約 30–40x。PANW 各指標皆顯著高於此區間。
- 分析師共識（52 位）：recommendationMean 1.64（buy），平均目標 418.88 USD、中位數 425、最高 525、最低 190。現價高於平均目標 8.1%。
- 股價位置：52 週區間 139.57–481.24 USD，距 52 週高點 −5.3%；高於 50 日均線（374.03）21.9%、200 日均線（295.11）54.5%。Beta 0.932。

## Key catalysts
- 下次財報：2027-02-16（yfinance 標示為估計日），當季 EPS 共識 1.03。
- 最近一次財報：2026-11-18（Q1 FY27），EPS 1.05 vs 共識 0.97，beat +8.2%。
- 歷史表現：earnings_dates 所列 12 個已公告季度全部 beat，幅度 3.6%–12.2%。
- 近期指引：yfinance 無公司正式指引文字，DATA_UNAVAILABLE。
- 當年度 EPS 共識 4.28、前瞻 4.92；估值已計入大幅成長，毛利率回升與能否維持 beat 是主要觀察點。
- 治理風險指標（info）：overallRisk 8、boardRisk 8、shareHolderRightsRisk 9，偏高。

## Metrics table
單位：USD（B / M），股價為 USD。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（FY26，B USD） | 11.48 | +24.5% | 約 +10–15%（估計） | 優於同業 |
| 營收（TTM，B USD） | 12.45 | — | — | 高成長 |
| 毛利率（FY26） | 70.4% | −3.0pp | 約 75–80%（估計） | 偏弱，且持續下滑 |
| 營業利益率（FY26） | 6.1% | −7.4pp | 約 15–25%（估計） | 明顯落後 |
| 淨利率（TTM） | 3.7% | — | 約 10–15%（估計） | 偏弱（稅務項目影響大） |
| ROE | 2.4% | — | 約 10–15%（估計） | 偏弱 |
| ROIC（估算） | ~1.1% | — | 約 8–12%（估計） | 偏弱（含收購商譽） |
| FCF margin（TTM） | 34.3% | vs FY26 −1.5pp | 約 25–30%（估計） | 優於同業 |
| FCF / NI（TTM） | 9.4x | — | 約 1.0–1.3x（估計） | 數字高但受 NI 壓縮扭曲 |
| 淨負債（Q1 FY27，B USD） | −0.41（淨現金） | — | 多數為淨現金（估計） | 健康 |
| 流動比率（Q1 FY27） | 0.66 | −0.33（vs Q1 FY26 0.99） | 約 1.5–2.0（估計） | 偏弱（遞延收入結構） |
| Debt / Equity | 9.2% | +4.9pp（vs FY25 4.3%） | 約 10–30%（估計） | 可接受 |
| 股數增幅（FY26） | +22% | — | 約 1–3%（估計） | 明顯稀釋 |
| 買回（FY26，B USD） | 1.00 | 由 0 增加 | — | 有買回但不足抵銷稀釋 |
| 資本支出占營收（FY26） | 3.8% | +1.1pp | 約 2–4%（估計） | 正常 |
| SBC 占營收（FY26） | 15.5% | +1.1pp | 約 5–10%（估計） | 偏高 |
| 內部人淨賣出（6 個月，M USD） | −90.1（賣出）/ 0 買進 | — | — | 偏空（規模小） |
| Trailing P/E | 828.9x | — | 約 30–40x（估計） | 無參考價值（GAAP 獲利低） |
| Forward P/E | 92.6x | — | 約 35–45x（估計） | 嚴重偏高 |
| EV/EBITDA | 230.1x | — | 約 30–40x（估計） | 嚴重偏高 |
| P/FCF（TTM） | 87.7x | — | 約 30–40x（估計） | 偏高 |
| P/S（TTM） | 30.1x | — | 約 10–15x（估計） | 嚴重偏高 |
| 分析師平均目標 vs 現價 | −8.1% | — | — | 現價高於共識目標 |

## Red flags
- 估值極端：forward P/E 92.6x、P/S 30.1x、P/FCF 約 88x，現價高於分析師平均目標 8.1%。
- GAAP 獲利品質低：TTM 淨利率 3.7%，Q1 FY27 淨利 482M 幾乎全由約 457M 稅務利益推動（稅前僅 25M）。
- 毛利率連續下滑：73.6%（Q2 FY26）→ 67.6%（Q3 FY26）→ 68.0%（Q1 FY27），FY26 營業利益率降至 6.1%。
- 流動比率 0.66、營運資金為負。
- 總負債 FY25 的 0.34B 增至 Q1 FY27 的 2.64B；有形帳面淨值 FY26 轉負（−1.54B）。
- 股數 FY26 增加 22%，買回 1.00B USD 不足抵銷；SBC 占營收 15.5%，扣除 SBC 後 FCF 約 2.3B。
- 內部人 6 個月賣出 90.1M USD、零買進。
- 資料品質：BlackRock 持股欄位異常；info `freeCashflow`（4.48B）與季度加總（4.27B）不符；info `totalDebt`（2.712B）與季度 BS（2.641B）不符；資料來自 cache。
- 同業中位數為估計值，指引與新聞未能驗證（DATA_UNAVAILABLE）。

FUNDAMENTALS REPORT COMPLETE
