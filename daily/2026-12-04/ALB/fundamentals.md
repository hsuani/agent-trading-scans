# Fundamentals — ALB as of 2026-12-04

> 資料說明: 本環境之 Yahoo 即時介面遭代理拒絕 (curl CONNECT 403)，所有數據取自 repo 快取 (cached_at 2026-12-03T06:58 UTC)，屬預期 fallback。最新價 USD 83.71 為最近一次常規交易 (約 2026-12-02 收盤，依 regularMarketTime 推算)，2026-12-03 與 12-04 價格未取得。最新財報季為 2026-09-30 (Q3'26)。公司以 USD 計價，本報告以 USD M (百萬) 與 USD B (十億) 標示，不使用億。

## Executive summary
ALB 的 TTM 營收為 USD 6.15B (Yahoo 成長率 +18.8%)、TTM 自由現金流為 USD 1.44B，Q3'26 淨負債僅 USD 35M，2024 至 2025 年的虧損與高槓桿已明顯修復，財務健康度屬「修復中、中性偏正面」。獲利品質仍是主要疑慮: TTM 稅前利潤約 91% 來自權益法投資收益，Q3'26 毛利率由 Q2 的 33.9% 降至 19.4%，且 FY22 至 FY25 營收 3 年 CAGR 為 -11.1%。估值上 TTM P/E 19.8x 不便宜，但前瞻 P/E 10.9x、P/FCF 6.8x、EV/EBITDA 7.4x 偏低，市場明顯對獲利可持續性打折 (本報告不提供交易建議)。

## Revenue & profitability

### 營收趨勢
- FY22 至 FY25 營收 3 年 CAGR 為 -11.1% (FY21 為 null，無法計算 5 年 CAGR)。
- 營收於 FY23 達 USD 9,617.2M 高點後連兩年下滑 (FY24 YoY -44.1%，FY25 YoY -4.4%)。
- 2026 年回升: TTM 營收 USD 6,153.1M (Yahoo revenueGrowth +18.8%)；Q3'26 營收 USD 1,553.1M，YoY +18.7%，QoQ -10.9%。
- 分部組成: info.longBusinessSummary 僅列三大分部 (Energy Storage、Specialties、Ketjen) 之定性描述，工具未提供分部營收數字，分部營收占比為 DATA_UNAVAILABLE。

**年度損益 (USD M)**

| 年度 | 營收 | 營收 YoY | 毛利率 | 營業利益率 | 歸屬普通股淨利 | 稀釋 EPS (GAAP) |
|---|---|---|---|---|---|---|
| FY2022 | 7,320.1 | n/a (FY21 為 null) | 42.0% | 33.9% | 2,689.8 | 22.84 |
| FY2023 | 9,617.2 | +31.4% | 12.3% | 2.0% | 1,573.5 | 13.36 |
| FY2024 | 5,377.5 | -44.1% | 1.2% | -11.9% | -1,316.1 | -11.20 |
| FY2025 | 5,142.7 | -4.4% | 13.0% | 1.3% | -677.4 | -5.76 |

**近五季損益 (USD M)**

| 季度 (期末) | 營收 | 毛利率 | 營業利益 | 營業利益率 | 歸屬普通股淨利 | 稀釋 EPS (GAAP) | 財報公布 EPS / 預估 (earnings_dates) |
|---|---|---|---|---|---|---|---|
| Q3'25 (2025-09-30) | 1,307.8 | 9.0% | -33.6 | -2.6% | -202.4 | -1.72 | -0.19 / -0.88 |
| Q4'25 (2025-12-31) | 1,428.0 | 13.9% | 30.3 | 2.1% | -455.9 | -3.87 | -0.53 / -0.49 |
| Q1'26 (2026-03-31) | 1,428.7 | 35.1% | 354.4 | 24.8% | 277.4 | 2.34 | 2.95 / 1.31 |
| Q2'26 (2026-06-30) | 1,743.3 | 33.9% | 460.3 | 26.4% | 438.3 | 3.72 | 3.75 / 3.24 |
| Q3'26 (2026-09-30) | 1,553.1 | 19.4% | 156.2 | 10.1% | 255.1 | 2.15 | 2.58 / 2.53 |

註: earnings_dates 之 Reported EPS 與 GAAP 稀釋 EPS 並不一致 (如 Q3'26 2.58 vs 2.15)，推測前者為調整後 EPS，repo 內無法確認定義，本報告兩者並列不混用。

### 獲利能力
- 毛利率: FY22 42.0% 下滑至 FY25 13.0%；TTM 26.2% (Yahoo grossMargins)。Q3'26 毛利率 19.4%，較 Q2'26 的 33.9% 大幅下滑 14.5 個百分點，但較 Q3'25 的 9.0% 仍改善 10.4 個百分點。
- 營業利益: Q2'26 460.3M 至 Q3'26 156.2M，QoQ -66%。TTM 營業利益 (四季加總) USD 1,001.1M，TTM 營業利益率約 16.3%；Yahoo operatingMargins 為 17.1%。
- 歸屬普通股淨利 TTM USD 514.9M (四季加總，與 Yahoo netIncomeToCommon 吻合)，TTM 淨利率 8.4%。Yahoo profitMargins 為 11.1%，兩者定義不同。
- ROE 7.0%、ROA 4.0% (Yahoo)。ROIC 估算約 7.3% (TTM 營業利益 1,001.1M × (1 - 25.57% FY25 稅率) ÷ Q3'26 invested capital USD 10,187.8M)，屬本報告估算值。
- 獲利結構: TTM 稅前利潤 USD 544.1M，其中權益法投資收益 USD 493.8M，占 91%。FY25 權益法收益為 USD 243.7M，FY24 為 USD 715.4M，逐年下降但仍為核心獲利來源。
- 非經常項目: FY25 認列資產減損 USD 426.7M (Q3'25 181.1M、Q4'25 245.6M)。Q1'26 現金流量表列有業務處分相關 USD 95.0M 與投資證券相關 USD 42.3M 之調整項目，方向於 Yahoo 欄位中不一致，需以原始財報核對。

## Cashflow & balance sheet

### 現金流量 (USD M)

| 期間 | 營業現金流 OCF | 資本支出 CapEx | 自由現金流 FCF | FCF 利潤率 (FCF / 營收) | FCF / 淨利 (含 NCI) |
|---|---|---|---|---|---|
| FY2022 | 1,907.8 | 1,261.6 | 646.2 | 8.8% | 0.24x |
| FY2023 | 1,326.6 | 2,154.5 | -828.0 | -8.6% | n/m (淨利為正但 FCF 為負) |
| FY2024 | 687.9 | 1,680.5 | -992.7 | -18.5% | n/m (淨損) |
| FY2025 | 1,282.3 | 589.8 | 692.5 | 13.5% | n/m (淨損) |
| TTM (Q4'25 至 Q3'26) | 1,850.5 | 406.2 | 1,444.4 | 23.5% | 1.94x |

- TTM FCF 由四季 OCF 減 CapEx 計算，與 Yahoo operatingCashflow 1,850.5M 吻合；Yahoo freeCashflow 為 1,250.1M，與本計算差約 USD 194M，定義差異未明，本報告以 1,444.4M 為準並揭示差異。
- FCF / 淨利 以 TTM 淨利 (含 NCI) USD 743.1M 計，1.94x，高於 0.9 健康門檻。但淨利含非現金權益法收益，OCF 中 JV 股息 (Dividend Received CFO) TTM 合計 USD 373.1M，占 TTM OCF 約 20%，且逐季波動大 (Q1'26 為 0，Q3'26 為 236.7M)。
- Q3'26 單季 OCF USD 405.8M，YoY +14.1%；FCF USD 325.4M，YoY +45.6%。

### 資產負債表 (USD M)

| 項目 | Q3'26 (2026-09-30) | Q3'25 (2025-09-30) | YoY |
|---|---|---|---|
| 現金及約當現金 | 1,846.0 | 1,931.8 | -4.4% |
| 總債務 (BS) | 1,881.4 | 3,735.0 | -49.6% |
| 淨負債 (BS 基礎) | 35.4 | 1,694.6 | -97.9% |
| 特別股 (Preferred Stock Equity) | 2,235.1 | 2,235.1 | 持平 |
| 普通股權益 (Common Stock Equity) | 8,306.5 | 7,761.0 | +7.0% |
| 含少數股權總權益 | 10,820.0 | 10,269.1 | +5.4% |
| 流動資產 | 4,232.8 | 4,554.9 | -7.1% |
| 流動負債 | 1,806.1 | 2,004.0 | -9.9% |
| 流動比率 | 2.34x | 2.27x | +0.07x |
| 存貨 | 1,392.6 | 1,532.6 | -9.1% |
| 應收帳款 | 606.4 | 733.5 | -17.3% |
| 商譽與無形資產 | 1,683.8 | 1,720.8 | -2.2% |
| 有形帳面價值 (TBV) | 6,622.6 | 6,040.2 | +9.6% |

- 負債結構: Q1'26 償還債務 USD 1,307.8M (Q1'26 總債務由 Q4'25 的 3,296.7M 降至 1,881.8M)，同期有業務處分現金流入 USD 525.2M (Sale Of Business)，YE25 的待出售資產 USD 371.8M 已於 Q1'26 清空。
- 槓桿: 淨負債 / TTM EBITDA (Yahoo 1,696.2M) = 0.02x。若將特別股視為債務性質併入，(淨負債 35.4 + 特別股 2,235.1) ÷ EBITDA = 約 1.34x，此為較保守的槓桿口徑。
- 負債 / 權益 (BS 基礎，總債務 ÷ 含少數股權總權益) 0.17x，Yahoo debtToEquity 為 18.5% (採用總債務 1,998.2M，含租賃等口徑差異)。
- 利息保障倍數: TTM 營業利益 1,001.1M ÷ TTM 利息費用 149.6M = 6.7x；FY25 利息費用 207.7M，TTM 利息已較 FY25 下降約 28%。
- 流動性: 流動比率 2.34x，速動比率 1.44x (Yahoo quickRatio)，現金 USD 1.85B，短期償債壓力低。
- 有形資產: Q3'26 淨 PPE USD 8,384.0M，較 Q3'25 的 9,222.2M 下降 9.1%，為 FY23 至 FY25 大規模擴產後的折舊與減損結果。

## Capital allocation & insider signal

### 資本配置
- 資本支出: FY22 USD 1,261.6M → FY23 USD 2,154.5M (峰值) → FY24 USD 1,680.5M → FY25 USD 589.8M → TTM USD 406.2M。Q3'26 單季 USD 80.4M，YoY -39.2%。
- 資本支出 / D&A: TTM 406.2 ÷ 645.7 = 0.63x，低於 1.0。若非既有專案完工期，維持性投資可能不足，需追蹤後續季度。FY24 此比率為 2.86x。
- 股息: 每季 USD 0.41，年化 USD 1.64，殖利率 1.96% (5 年平均 1.02%)，Yahoo payoutRatio 39.2%。已公告 ex-date 2026-12-18 (corporateActions)。
- 股利覆蓋: TTM 總股利支付 USD 357.5M (普通股 190.8M + 特別股 166.7M)，TTM FCF ÷ 總股利 = 4.0x；FY25 為 1.9x。僅計普通股覆蓋約 7.6x。
- 特別股: 季股息 USD 41.7M，年化約 USD 166.8M，優先於普通股支付，為主要非普通股的現金固定支出。
- 買回: 現金流量表未列示庫藏股買回項目。流通股數 FY24 年底 117.56M → FY25 年底 117.72M → Q3'26 118.01M，呈小幅稀釋 (約 +0.3%/年)。
- 併購與處分: Q1'26 業務處分現金流入 USD 525.2M；FY25 資本支出高峰後已轉向去槓桿與股東回報。

### 內部人交易 (6 個月窗口: 2026-06-04 至 2026-12-03)
- 公開市場買進: 0 股。公開市場賣出: 0 股。窗口內無市場交易。
- 窗口內授予 (Stock Award，價格 0): 合計約 31,450 股，包含董事 2026-07-01 (6,429 股)、Desalles 2026-07-21 (1,375 股)、Hood 2026-09-01 (1,476 股)、Mummert / Gagarinas / Norris 2026-09-14 (22,170 股)。以 USD 83.71 估算約 USD 2.6M，占市值約 0.03%。此為薪酬授予，非市場買賣。
- 窗口外參考 (2026-02 至 2026-05，共四筆公開市場賣出): CEO Masters 2026-03-10 賣出 11,783 股 (USD 2.01M，價 170.26 至 171.82)、2026-05-15 賣出 16,393 股 (USD 3.01M，價 183.12 至 184.52)；Anderson 2026-02-13 賣出 8,454 股 (USD 1.38M)；Norris 2026-02-20 賣出 5,692 股 (USD 0.94M)。四筆合計 USD 7.35M，占市值約 0.07%。CEO 另於 2026-03-12 贈與 30,716 股 (gift，USD 5.0M)。
- 賣出價約為現價 USD 83.71 的 2.0 至 2.2 倍，賣出時點與現價落差大，訊號解讀需保留。
- 內部人持股比例 0.20% (heldPercentInsiders)，利益綁定程度偏低。
- 結論: 6 個月內無內部人公開市場買進，窗口外 2026 年初至 5 月有數筆賣出，整體內部人訊號偏中性至偏負面。

## Valuation

| 指標 | 數值 | 計算或來源 |
|---|---|---|
| 股價 | USD 83.71 | 最近常規交易 |
| 市值 | USD 9.88B | 83.71 × 118.01M 股 = 9,878.6M (已驗算) |
| 企業價值 EV | USD 12.54B | Yahoo enterpriseValue，含特別股 2,235.1M 與少數股權 278.5M |
| 本益比 TTM | 19.8x | 83.71 ÷ TTM EPS 4.22 |
| 前瞻 P/E | 10.9x | 83.71 ÷ forwardEps 7.66 (Yahoo 未明示年度，推定為 FY27) |
| FY26 預估 P/E | 8.0x | 83.71 ÷ epsCurrentYear 10.43 |
| EV/EBITDA TTM | 7.4x | Yahoo enterpriseToEbitda (EBITDA 1,696.2M) |
| EV/Revenue TTM | 2.04x | Yahoo enterpriseToRevenue |
| P/S TTM | 1.61x | Yahoo priceToSalesTrailing12Months |
| P/FCF TTM | 6.8x | 市值 9,878.6M ÷ TTM FCF 1,444.4M (Yahoo freeCashflow 口徑為 7.9x) |
| P/B | 1.19x | 83.71 ÷ 每股帳面價值 70.39 (普通股) |
| PEG | 1.17 | Yahoo pegRatio |

- 估值判讀: TTM P/E 偏高，因 TTM EPS 受權益法收益與非經常項目影響。前瞻 P/E、P/FCF、EV/EBITDA、P/B 皆偏低，顯示市場對 FY26 後獲利下滑 (分析師 FY27 EPS 7.66 較 FY26 的 10.43 下降約 26.5%) 已有折價。
- 同業中位數: 工具未提供，依規定標示為 DATA_UNAVAILABLE，本報告僅以絕對值與時間序列比較。
- 分析師共識 (21 位): recommendationMean 1.82 (Buy)；目標價平均 USD 139.8、中位數 USD 135、區間 USD 86 至 211。平均目標價相對現價 +67.0%。目標價最低值 USD 86 仍高於現價，顯示部分目標價可能落後於近期股價下跌。

## Key catalysts
- 2026-11-04: Q3'26 財報已公布，調整後 EPS 2.58，較預估 2.53 高 2.0%；Q2'26 (2026-08-05) 較預估高 15.7%，Q1'26 (2026-05-06) 較預估高 124.6%。
- 2026-12-18: 已公告現金股息 USD 0.41 之 ex-date (corporateActions)，派息日約為 2027-01 初 (Yahoo dividendDate)。
- 2027-02-10 (Yahoo 估計，isEarningsDateEstimate = true): Q4'26 / FY26 財報，EPS 預估 USD 1.24。FY26 EPS 預估 10.43；Q4 預估與 Q1 至 Q3 調整後 EPS 合計 (9.28) 合計約 10.5，與 Yahoo 數值大致吻合。
- 分部與指引: 工具未提供管理層 guidance 與分部營收，相關數據為 DATA_UNAVAILABLE。
- 機構持股變化 (2026-09-30): Franklin Templeton 持股 3.38M 股，季增 pctChange +602%；FMR 持股 4.61M 股，季增 +71.6%；State Street 持股 6.32M 股，季增 +15.0%；Capital World 季減 2.5%；BlackRock 季增 5.6%。

## Metrics table

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD M) | 6,153.1 | +18.8% (Yahoo revenueGrowth) | DATA_UNAVAILABLE | 2026 回升，但 FY22 至 FY25 CAGR -11.1% |
| 營收 Q3'26 (USD M) | 1,553.1 | +18.7% | DATA_UNAVAILABLE | 同比成長，QoQ -10.9% |
| 毛利率 TTM | 26.2% | FY25 13.0% (FY24 1.2%) | DATA_UNAVAILABLE | 年度回升，波動大 |
| 毛利率 Q3'26 | 19.4% | +10.4 pp (Q3'25 9.0%)；QoQ -14.5 pp | DATA_UNAVAILABLE | 偏弱，動能降溫 |
| 營業利益率 TTM | 17.1% (Yahoo) | n/a | DATA_UNAVAILABLE | 中性 |
| 淨利率 TTM (歸屬普通股) | 8.4% | n/a | DATA_UNAVAILABLE | 中性，受權益法收益支撐 |
| ROE | 7.0% | n/a | DATA_UNAVAILABLE | 偏弱 |
| ROIC (估算) | 7.3% | n/a | DATA_UNAVAILABLE | 偏弱，需與資金成本比較 |
| FCF TTM (USD M) | 1,444.4 | Q3'26 YoY +45.6% | DATA_UNAVAILABLE | 健康 |
| FCF 利潤率 TTM | 23.5% | FY25 13.5% | DATA_UNAVAILABLE | 健康 |
| FCF / 淨利 TTM | 1.94x | n/m (FY25 淨損) | DATA_UNAVAILABLE | 健康，但 OCF 有約 20% 來自 JV 股息 |
| 流動比率 | 2.34x | Q3'25 2.27x (+0.07x) | DATA_UNAVAILABLE | 健康 |
| 速動比率 | 1.44x (Yahoo) | n/a | DATA_UNAVAILABLE | 健康 |
| 淨負債 (USD M) | 35.4 | Q3'25 1,694.6 (-97.9%) | DATA_UNAVAILABLE | 極低 |
| 淨負債 / EBITDA | 0.02x (含特別股 1.34x) | n/a | DATA_UNAVAILABLE | 健康，特別股口徑需留意 |
| 負債 / 權益 (BS) | 0.17x | Q3'25 0.36x | DATA_UNAVAILABLE | 健康 |
| 利息保障倍數 (營業利益 / 利息) | 6.7x | FY25 利息 207.7M，TTM 149.6M | DATA_UNAVAILABLE | 健康 |
| 現金及約當現金 (USD M) | 1,846.0 | -4.4% | DATA_UNAVAILABLE | 充裕 |
| 資本支出 TTM (USD M) | 406.2 | Q3'26 YoY -39.2% | DATA_UNAVAILABLE | 支出收縮 |
| 資本支出 / D&A TTM | 0.63x | FY24 2.86x | DATA_UNAVAILABLE | 偏低，需追蹤 |
| 股息殖利率 | 1.96% | 5 年平均 1.02% | DATA_UNAVAILABLE | 中性 |
| 股利覆蓋 (TTM FCF / 總股利) | 4.0x | FY25 1.9x | DATA_UNAVAILABLE | 健康 |
| 內部人 6 個月公開市場淨買賣 | 0 股 | n/a | DATA_UNAVAILABLE | 無訊號 |
| 內部人 6 個月授予股數 | 約 31,450 股 (約 USD 2.6M) | n/a | DATA_UNAVAILABLE | 薪酬性質，非市場行為 |
| 內部人持股比例 | 0.20% | n/a | DATA_UNAVAILABLE | 偏低 |
| 本益比 TTM | 19.8x | n/a | DATA_UNAVAILABLE | 偏高 |
| 前瞻 P/E | 10.9x | n/a | DATA_UNAVAILABLE | 偏低 |
| EV/EBITDA TTM | 7.4x | n/a | DATA_UNAVAILABLE | 中性偏低 |
| P/FCF TTM | 6.8x | n/a | DATA_UNAVAILABLE | 偏低 |
| P/S TTM | 1.61x | n/a | DATA_UNAVAILABLE | 中性 |
| P/B | 1.19x | n/a | DATA_UNAVAILABLE | 偏低 |
| 分析師平均目標價相對現價 | +67.0% (目標 USD 139.8) | n/a | DATA_UNAVAILABLE | 分析師偏樂觀，目標價可能落後 |

## Red flags
- 獲利集中於權益法投資收益: TTM 稅前利潤 91% 來自權益法收益，TTM OCF 約 20% 來自 JV 股息，現金流入具週期性與非核心性。
- 毛利率與營業利益快速降溫: Q3'26 毛利率 19.4% (Q2 為 33.9%)，營業利益 QoQ -66%，盈餘動能在 Q3 明顯轉弱。
- 景氣波動劇烈: FY22 至 FY25 營收 3 年 CAGR -11.1%，FY24 營業虧損 USD -642.2M，FY25 歸屬普通股淨損 USD -677.4M (EPS -5.76)。
- 特別股為優先索償: 特別股 USD 2,235.1M，年化股息 USD 166.8M。若併入債務性質計算，槓桿約 1.34x。Q2'26 稀釋股數 136.2M 與基本股數 118.0M 差距極大，需核對可轉換特別股之稀釋計算，此項會影響 EPS 可比性。
- 資本支出低於折舊: TTM CapEx / D&A = 0.63x。若為非專案完工期之常態，未來產能與成本競爭力可能受影響。
- 資產減損: FY25 認列 USD 426.7M 減損，Q4'25 單季 USD 245.6M，資產品質仍有減損風險。
- 內部人訊號偏弱: 6 個月內無公開市場買進，2026 年初至 5 月 CEO 與其他高階主管有多筆賣出，持股比例僅 0.20%。
- 股價動能弱: 52 週漲跌幅 -34.3%，現價 USD 83.71 低於 50 日均線 USD 95.95 (-12.8%) 與 200 日均線 USD 141.10 (-40.7%)，距 52 週高點 USD 221.0 下跌 62.1%，接近 52 週低點 USD 76.34。
- 資料瑕疵: Yahoo heldPercentInstitutions 為 103.0% (超過 100%，明顯為資料瑕疵)，不應據此判斷機構集中度。以 top 10 機構 pctHeld 加總約 48.3%。

## 資料缺口與數據一致性
- 即時 Yahoo 介面 403 失敗，本報告全數取自 repo 快取 (2026-12-03 06:58 UTC)。
- 分部營收、管理層 guidance、同業中位數、庫藏股買回明細: DATA_UNAVAILABLE。
- FCF 口徑差異: 季度現金流計算 1,444.4M vs Yahoo freeCashflow 1,250.1M。
- 總債務口徑差異: BS 1,881.4M vs Yahoo totalDebt 1,998.2M (推測含租賃)。
- EPS 口徑差異: earnings_dates Reported EPS 與 GAAP 稀釋 EPS 不同，TTM EPS 4.22 (Yahoo) 與四季 GAAP 稀釋 EPS 加總約 4.34 亦不同。
- Q2'26 稀釋股數 136.2M 與基本股數 118.0M 差距大，Q2 稀釋 EPS 3.72 與 NI / 稀釋股數 (約 3.22) 不吻合，需以原始財報核對。
- 5 年 CAGR 無法計算 (FY21 數據為 null)。Q1'25、Q2'25 季度數據為 null。
- 日期檢查: 所有實際觀測數據日期均不晚於 2026-12-03 (快取時點)；2026-11-04 財報已發布，屬 as-of 之前；2026-12-18 ex-date、2027-01 派息、2027-02-10 財報日為排程或估計日期，未視為已實現數據。

## 驗算
- 市值: 83.71 × 118.01M 股 = USD 9,878.6M，與 Yahoo marketCap 一致。
- EPS × 股數: Q3'26 稀釋 EPS 2.15 × 稀釋股數 118.54M = USD 254.9M，與歸屬普通股淨利 255.1M 吻合。

FUNDAMENTALS REPORT COMPLETE
