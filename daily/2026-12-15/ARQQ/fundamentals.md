# Fundamentals — ARQQ as of 2026-12-15

資料時點說明: 分析基準日 2026-12-15。價格與技術指標最新交易日為 2026-12-11 (ta as_of 2026-12-11; yf regularMarketTime 對應 2026-12-11 收盤)，yf/ta 的 quote_source 與 history_source 皆為 cache (cnyes feed)，依指示不視為錯誤。財報最新季為 2026-03-31 (mostRecentQuarter)。下次財報 2026-12-17 為基準日之後的事件，屬 post-date 資訊，僅列為催化劑。貨幣單位 USD，以 M (百萬美元) 表示；本報告未使用 TWD/KRW，故無 億 換算。

## Executive summary
ARQQ (Arqit Quantum Inc.，英國量子加密軟體公司，2026-12-13 更名，前身 Centricus Acquisition Corp. SPAC) 財務體質偏弱: TTM 營收僅 $1.086M，TTM 營業利潤約 -$50M (由 operatingMargins 與營收推算)，TTM 營運現金流 -$42.7M，現金 $28.9M 對應約 8 個月的營運現金流出，融資與稀釋風險高。估值以 trailing P/S 260x、EV/Revenue 223x 計價，遠高於軟體基礎設施同業的合理區間 (估計值)，目前基本面不支持估值。內部人近六個月為淨賣出 (開放市場賣出約 $3.6M，約占市值 1.3%)，無公開市場買入紀錄。

## Revenue & profitability

**營收與成長 (USD M)**
| 年度 (9 月結) | 營收 (Operating Revenue) | YoY |
|---|---|---|
| FY2022 | 7.212 | n/a |
| FY2023 | 0.640 | -91.1% |
| FY2024 | 0.293 | -54.2% |
| FY2025 | 0.530 | +80.9% |
| TTM (至 2026-03-31) | 1.086 (totalRevenue) | n/a |

- 3 年 CAGR (FY2022→FY2025) 約 -58%，屬於營收萎縮後的低基數反彈。yfinance info 之 revenueGrowth 回傳 8.299，依比率解讀約 +830%，基數極小，僅供參考。
- 4-5 年 CAGR: FY2021 資料未取得，n/a。
- 分部 (segment) 資料: longBusinessSummary 僅描述單一產品線 QuantumCloud (PaaS 加密金鑰)，外加維護支援與專業服務，未提供分部營收，n/a。
- 年報未提供 Total Revenue / Gross Profit 獨立列，毛利以 info TTM 值 grossProfits $0.54M 推算。

**獲利能力**
| 指標 | 數值 | 說明 |
|---|---|---|
| 毛利率 | 49.7% (TTM, grossMargins 0.497) | 毛利 $0.54M / 營收 $1.086M，同業估計約 70% (估計) |
| 營業利潤 FY2025 | -$35.2M (Operating Income -35.171) | FY2024 -$37.4M，FY2023 -$67.5M |
| 營業利益率 FY2025 | 約 -6,636% (-35.171 / 0.530) | 營收規模太小，比率失真 |
| 營業利益率 TTM | -46.17x (operatingMargins -46.17) | 即約 -4,617% |
| 淨利 FY2025 | -$35.3M | FY2024 -$56.8M，FY2023 -$74.5M，FY2022 +$65.1M (FY2022 含 $103.9M 證券處分利益) |
| 淨利 TTM | -$49.0M (netIncomeToCommon -48,978,000) | |
| 淨利率 | n/m | 營收不足以支撐比率 |
| 總營業費用 FY2025 | $35.7M (FY2024 $37.7M，YoY -5.2%) | SG&A $34.9M (YoY +2.5%) |
| ROE | -220.2% (returnOnEquity -2.2021) | |
| ROA | -95.5% (returnOnAssets -0.95514) | |
| ROIC (推算) | 約 -129% (FY2025 EBIT -$37.6M 未稅 / 期末投入資本 $27.2M，見註) | 未扣稅，僅為量級判斷 |

註: ROIC 採 EBIT (yfinance EBIT -37.568M) 除以 FY2025 年末 Invested Capital 27.236M，為推算值。
獲利方向: 淨虧損自 FY2023 -$74.5M 收斂至 FY2025 -$35.3M，主因營業費用下降；但營收規模仍不足以覆蓋固定成本。
EPS: trailingEps -3.21，forwardEps -1.06 (預估)。

## Cashflow & balance sheet

**現金流 (USD M)**
- 營運現金流 TTM: -42.745 (operatingCashflow)
- 自由現金流 TTM: -19.703 (freeCashflow)
- FCF 與 OCF 差距 (+23.0) 表示 TTM 資本支出為淨流入或資料口徑不一致，屬資料矛盾，需另行核對，本報告不採信其正負號推論。
- FCF margin TTM: 約 -1,814% (-19.703 / 1.086)；OCF margin TTM: 約 -3,936%
- FCF / 淨利: 兩者皆為負，比率 n/m，不適用 >0.9 健康判準。
- 年度資本支出 (capex) 與完整年度 OCF 列未於本次回傳段落取得，annual capex: DATA_UNAVAILABLE。Gross PPE 由 $4.04M (FY2024) 降至 $3.91M (FY2025)，淨 PPE $0.72M，顯示實體資本投入極低。

**資產負債表 (USD M)**
| 項目 | 數值 | 時點 |
|---|---|---|
| 總現金 totalCash | 28.86 | 最新 (約 2026-03-31) |
| 總負債 totalDebt | 2.172 | 2026-03-31 (FY2025 末 0.719，增加約 1.45) |
| 淨現金 (現金 - 負債) | 約 26.7 | 推算 |
| 流動比率 currentRatio | 4.88 | |
| 速動比率 quickRatio | 4.61 | |
| 營運資金 Working Capital | 25.57 | 2026-03-31 |
| 股東權益 Common Stock Equity | 28.51 | 2026-03-31 (FY2025 末 27.24) |
| 有形淨值 Tangible BV | 26.46 | 2026-03-31 |
| 總資產 | 42.85 | FY2025 末 |
| 總負債 (不含少數股權) | 15.62 | FY2025 末 |
| 每股帳面價值 bookValue | 1.719 | |
| 負債權益比 debtToEquity | 7.62 | yfinance 以百分比表示，即約 7.6%；2.172 / 權益 28.5 ≈ 7.6% 相符 |
| 累積虧損 Retained Earnings | -373.8 | FY2025 末 |

- 淨現金約 $26.7M，流動性短期尚可，但以 TTM OCF -$42.7M 推算，現金僅可支撐約 8 個月營運 (28.86 / (42.745/12) ≈ 8.1 月)。
- 若無新增融資，2027 年上半年前後即為關鍵融資點 (推算，非公司揭露)。
- 負債雖小，但 2026-03 季較 FY2025 末增加約 $1.45M，方向需留意。

## Capital allocation & insider signal

**資本配置**
- 股利: 無 (dividendYield 0, payoutRatio 0)。
- 庫藏股買回: 無資料顯示，視為無。
- 股本稀釋: 普通股數 FY2023 6.54M → FY2024 11.55M → FY2025 15.29M → 2026-03-31 16.58M → 最新 sharesOutstanding 17.40M。FY2025 至 2026-03 股數增加約 8.4%，至最新約 +13.8%。FY2024 至 FY2025 增加約 32.5%。持續性稀釋為主要資本配置特徵。
- 研發/併購: 2024 年 Impairment of Capital Assets $2.0M，FY2022 商譽與無形資產 $40.3M 於 FY2023 降至 $3.4M，顯示過去曾大幅減記資產。
- 反向分割: 2024-09-25 完成 1:25 reverse split (lastSplitFactor 1:25)。allTimeHigh 1038.0 為未調整值，不具參考性。

**內部人交易 (近六個月，2026-06-14 至 2026-12-14，依 yf insider 列表，僅計 Sale 且有成交價之列，USD)**
| 內部人 (職稱) | 賣出股數 | 估計金額 | 備註 |
|---|---|---|---|
| Lefebvre D'Ovidio Manfredi (Director，間接持有 "I") | 74,746 | 約 $2.25M | 07-01 54,444 股 @30.07-30.24；12-03 20,302 股 @30.00 |
| Bers Jennifer (Officer，CRO) | 16,576 | 約 $0.42M | 06-22 與 07-01 |
| Leaver Andrew (CEO) | 20,217 | 約 $0.48M | 07-02 至 10-13 多筆 |
| Willcocks Patrick (General Counsel) | 7,709 | 約 $0.21M | 06-30 至 10-06 多筆 |
| Feenan Paul (Officer) | 3,377 | 約 $0.08M | 07-02 與 10 月多筆 |
| Wilder Ben Simon (COO) | 2,641 | 約 $0.07M | 含 12-03 1,200 股 @25.00 |
| Ritchie Garth (Director) | 805 | 約 $0.02M | 07-02 與 10 月 |
| Nilan Nicholas William (Officer) | 1,509 | 約 $0.04M | 10 月 |
| 合計 (開放市場賣出) | 約 127,600 股 | 約 $3.6M | 無 Purchase 紀錄 |

- 淨買賣方向: 淨賣出。金額 $3.6M 約占市值 $282.4M 的 1.3%；扣除 Lefebvre 間接持有部位後約 $1.3M，占比約 0.5%。
- 大股東 Lefebvre 之 $2.25M 為間接持有 (Ownership "I")，性質需確認 (基金或家族實體)，不能直接視為管理層個人行為。
- 2026-10-02 至 10-06 期間多位內部人同日以 $23.8-24.5 賣出，屬集中時段，可能為既定交易計畫或稅務相關處分，資料無法確認。
- 行權事件 (非市場交易): Lefebvre 於 2026-09-22 以 $2.50 行權 4,600,000 股 (價值 $11.5M)；Calabria Carlo 06-03 行權 120,000 股；Ritchie Garth 06-05 行權 73,562 股。行權後的股票來源與後續處分不明，不列入淨買賣計算。
- 內部人持股 heldPercentInsiders 3.14%。
- CFO 名稱資料不一致: officers 列表為 Rob Russell (CFO)，而 2026-04 交易紀錄為 Pointon Nicholas (CFO)。疑似 CFO 異動，需核對，n/a。

**機構與持股集中度**
- 機構持股 82.3% (98 家)，免費流通股 (float) 5.88M 股。
- 最大兩家持股合計約 64%: Defiance Etfs, LLC 32.2% (5.04M 股，較上季 -1.1%)；Penserra Capital Management LLC 31.7% (4.97M 股，-2.2%)。(13F 日期 2026-09-30)
- 籌碼集中度高，流通股實際可交易比例偏低，單一大戶調整即可能造成價格大幅波動。

**空單**
- 空單股數 2.04M，占流通股 16.05%、占已發行股 11.7%；shortRatio 4.42 日 (較上月 2.12M 減少約 3.7%)。

## Valuation

**估值倍數 (以 $16.23 計)**
| 指標 | 數值 | 說明 |
|---|---|---|
| 市值 marketCap | $282.4M | 驗證: 16.23 × 17.40M 股 ≈ $282.4M，吻合 |
| 企業價值 EV | $242.4M | enterpriseValue 欄位；與市值扣淨現金 (約 $255.8M) 有約 $13M 落差，數據口徑不一 |
| Trailing P/E | n/m | EPS -3.21 為負 |
| Forward P/E | n/m | forwardPE -15.3，EPS -1.06 為負 |
| EV/EBITDA | n/m | EBITDA -$49.9M 為負，enterpriseToEbitda -4.85 無經濟意義 |
| P/FCF | n/m | FCF 為負 |
| P/S (trailing) | 260.1x | 市值 / TTM 營收 1.086；驗證吻合 |
| EV/Revenue | 223.2x | |
| P/B | 9.44x | 16.23 / 1.719 |

**同業比較 (估計，非 yfinance 欄位)**
- 軟體基礎設施同業之 P/S 中位數約 5-8x (估計)，P/B 約 3-5x (估計)，毛利率約 70% (估計)。ARQQ 之 P/S 約為同業的 30-50 倍 (估計)。
- 目前估值隱含市場對量子加密商業化的遠期期望，但財務資料尚未顯示該路徑。

**技術位置 (ta snapshot，as_of 2026-12-11)**
- 價格 16.23；MA50 16.43 (-1.2%)；MA200 17.54 (-7.5%)；MA20 15.71 (+3.3%)。
- RSI14 48.8；MACD 0.84 / 訊號 0.62 / 柱 +0.23；BB %B 0.53；ATR14 3.04 (約占價格 18.7%)。
- 52 週區間 8.91-30.98，距高點 -47.6%，距低點 +82.2%；12 個月動能 -44.0%，6 個月動能 +19.3%。
- 20 日年化波動 228%；beta 2.96。
- 當日 (2026-12-11) 下跌 -5.31% (前收 17.14)。

## Key catalysts
- 下次財報: 2026-12-17 (yfinance 顯示 13:00 UTC；earningsTimestamp 13:30 UTC)，為基準日後事件。EPS 預估 n/a (eps estimate 欄位為空)，forwardEps -1.06 為參考。財報會議時間約 16:00 UTC。
- 最近指引: 本次資料未取得管理層指引，guidance: n/a。
- 公司更名: 2026-12-13 更名為 Arqit Quantum Inc. (前名 Centricus Acquisition Corp.)，ticker 維持 ARQQ；更名後首份完整財報將是重要檢視點。
- 融資風險: 現金約 8 個月營運量，若財報後未見營收加速或成本縮減，融資 (包括可轉債或增發) 與稀釋的機率提高 (推算)。
- 內部人與大股東: 高比例集中持股 (前兩大約 64%)，流通股少，財報與大戶動向為主要波動來源。
- 技術面: MA200 (17.54) 為近期壓力位，RSI 中性。

## Metrics table
單位: 營收 / 利潤 / 現金 / 市值為 USD M；倍數與比率為 x 或 %。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Revenue (FY2025, USD M) | 0.530 | +80.9% | 數十至數百 M (估計) | 極小規模，弱 |
| 營收 TTM (USD M) | 1.086 | n/a | n/a | 弱 |
| 3Y 營收 CAGR (FY22-25) | -58% | n/a | 正成長 (估計) | 弱 |
| 毛利率 TTM | 49.7% | n/a | 約 70% (估計) | 偏弱 |
| 營業利益 FY2025 (USD M) | -35.2 | 虧損收斂 (FY24 -37.4) | 正值 (估計) | 弱 |
| 淨利 FY2025 (USD M) | -35.3 | 虧損收斂 (FY24 -56.8) | 正值 (估計) | 弱 |
| ROE | -220.2% | n/a | 約 10-20% (估計) | 弱 |
| ROIC (推算, FY2025) | 約 -129% | n/a | 約 10% 以上 (估計) | 弱 |
| 營運現金流 TTM (USD M) | -42.7 | n/a | 正值 (估計) | 弱 |
| 自由現金流 TTM (USD M) | -19.7 | n/a | 正值 (估計) | 弱，需核對口徑 |
| FCF / NI | n/m | n/a | >0.9 | 不適用 |
| 現金 totalCash (USD M) | 28.86 | n/a | n/a | 中低 |
| 總負債 totalDebt (USD M) | 2.17 | +1.45 vs FY25 | 不定 | 小幅增加，需留意 |
| 淨現金 (USD M, 推算) | 約 26.7 | n/a | n/a | 支撐有限 |
| 現金可支撐月數 (推算) | 約 8 個月 | n/a | 12 個月以上 (估計) | 弱 |
| 流動比率 current ratio | 4.88 | n/a | 1.5-2.5 (估計) | 強 (短期償債) |
| 負債權益比 D/E | 7.6% (yf 7.62 百分比) | n/a | 30-60% (估計) | 低負債 |
| 股本稀釋 (普通股) | 約 +13.8% vs FY25 末 | FY25 +32.5% | 約 1-3% (估計) | 弱 |
| 股利 / 買回 | 無 | n/a | n/a | 中性 (無配息) |
| 內部人淨買賣 (6M, USD M) | 淨賣出約 3.6 (無買入) | n/a | n/a | 偏弱 |
| 內部人賣出占市值 | 約 1.3% | n/a | n/a | 中性偏弱 |
| 機構持股 | 82.3% | n/a | 約 70-85% (估計) | 中性 |
| 前兩大持股合計 | 約 64% | n/a | n/a | 集中風險高 |
| 空單占流通股 | 16.05% | 較上月 -3.7% | 約 5-10% (估計) | 偏高 |
| 市值 (USD M) | 282.4 | n/a | n/a | 小型股 |
| P/E (trailing) | n/m | n/a | 約 25-35x (估計) | 不適用 |
| P/E (forward) | n/m | n/a | 約 20-30x (估計) | 不適用 |
| EV/EBITDA | n/m (-4.85) | n/a | 約 15-25x (估計) | 不適用 |
| P/FCF | n/m | n/a | 約 20-30x (估計) | 不適用 |
| P/S (trailing) | 260.1x | n/a | 約 5-8x (估計) | 嚴重偏高 |
| EV/Revenue | 223.2x | n/a | 約 5-8x (估計) | 嚴重偏高 |
| P/B | 9.44x | n/a | 約 3-5x (估計) | 偏高 |
| Beta | 2.96 | n/a | 約 1.0-1.3 (估計) | 高波動 |
| 下次財報 | 2026-12-17 | n/a | n/a | 事件風險 |

## Red flags
- 營收規模極小 (TTM $1.086M)，營業費用 $35.7M 為營收約 67 倍，商業模式尚未規模化。
- TTM 營運現金流 -$42.7M，現金 $28.9M，約 8 個月耗盡；持續稀釋 (股數三年增加約 2.7 倍，FY2023 6.54M → 最新 17.40M)。
- 估值 P/S 260x 與基本面嚴重背離。
- 內部人近六個月淨賣出約 $3.6M，其中 Lefebvre 間接持有的 $2.25M 為最大單筆，且無公開市場買入。
- 前兩大機構持有約 64%，流通股僅 5.88M，籌碼極度集中，空單占流通股 16%。
- 2026-12-13 公司更名，與 SPAC 前身相關的歷史資料可比性下降，需留意新公司披露口徑。
- FCF (-$19.7M) 與 OCF (-$42.7M) 不一致，資本支出資料缺漏 (annual capex: DATA_UNAVAILABLE)。
- quarterly_fin 與 quarterly_cf 回傳為空陣列，無法做季度趨勢驗證；季度資料缺漏: DATA_UNAVAILABLE。
- CFO 人名在 officers 列表與內部人交易紀錄不一致，疑似高管異動，待確認。
- 股價 ATR14 占價格約 18.7%，beta 2.96，20 日年化波動 228%，單日波動極大。
- yfinance 來源為 cache (cnyes feed)，部分欄位 (如 fast_info 的 MA、market_cap、shares) 為 null，已以 info 與 ta 補足；依指示不視為錯誤。

FUNDAMENTALS REPORT COMPLETE
