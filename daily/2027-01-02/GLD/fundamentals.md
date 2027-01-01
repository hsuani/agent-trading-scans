# Fundamentals — GLD as of 2027-01-02

## Executive summary
GLD 為 SPDR Gold Shares 實體黃金信託（ETF，NYSEArca），本質是持有金條的工具而非營運公司，因此營收、盈利、現金流與資產負債表等企業財務指標不適用。以 2026-12-31 收盤價 326.88 USD 計，股價距 52 週高點 509.7 USD 為 -35.9%、距 52 週低點 313.96 USD 為 +4.1%，相對 NAV 溢價約 +0.5%，費用率 0.40%，財務健康度以「基金結構與淨值追蹤」角度評估，結構本身無槓桿、無負債。本次資料缺口大：持倉集中度、資金流與 AUM 歷史趨勢均為 DATA_UNAVAILABLE，估值只能以 NAV 與費用率呈現，不做估值吸引力判斷。

資料時點說明：本報告 as-of 為 DATE 2027-01-02，實際最新資料為 2026-12-31 收盤（cache 時間 2027-01-01 14:54 UTC），未包含 2027-01-02 之後的任何資料。

## Revenue & profitability
- 本標的無營收、無毛利率、營業利益率與淨利率概念，相關欄位不適用。
- yfinance `epsTrailingTwelveMonths` 為 -9.394，此值由信託會計或單位換算產生，對 ETF 無經營意義，不作為獲利能力依據。
- ROE / ROIC：不適用。
- `financials` / `quarterly_fin` 工具在本次執行中未取得有效資料（代理 403），標示 DATA_UNAVAILABLE。
- 標的性質說明（來自 `longBusinessSummary`）：信託持有金條，並不定期發行 Baskets 換取黃金存款或贖回時分配黃金，投資目標為股份反映黃金現貨價格扣除費用後的表現。因此「獲利」在此處等同於黃金價格表現與費用拖累。

## Cashflow & balance sheet
- 現金流量表（`cashflow` / `quarterly_cf`）與資產負債表（`balance_sheet` / `quarterly_bs`）本次回傳為空陣列，屬 DATA_UNAVAILABLE；且信託不以營運現金流為核心指標，FCF、FCF/NI 不適用。
- 資產規模：`netAssets` 為 121,222,177,000 USD，約 121.2B USD；`totalAssets` 數值相同。
- 負債與槓桿：本標的設計為全額實物持有，yfinance 無負債欄位，標示 n/a；未見借貸或衍生性槓桿描述於 `longBusinessSummary`。
- 資料一致性警示：`sharesOutstanding` 為 260,300,000 股，以 NAV 325.2154 USD 計約 84.7B USD，與 `netAssets` 121.2B USD 不一致（`netAssets` 反推股數約 372.7M 股）。兩者至少一個欄位可能過期或來源口徑不同，本報告以 `netAssets` 作為 AUM 參考但註記此不一致，不據此推算市值。

## Capital allocation & insider signal
- 資本配置：ETF 無股利配發（`dividendYield` 0.0，`trailingAnnualDividendRate` 0.0），無庫藏股，無資本支出；不適用。
- 內部人交易：`insider` 回傳空陣列，對實體黃金信託亦無內部人持股概念，判定為不適用，非「無賣出」或「無買入」之訊號。
- 持倉集中度：`major_holders` 與 `inst_holders` 均回傳空陣列，DATA_UNAVAILABLE。無法評估前幾大機構持有比重或被動資金集中風險。
- 資金流與 AUM 趨勢：本次工具僅提供單一時點的 `netAssets`，無歷史序列，也無申購/贖回流量資料，AUM 趨勢與資金流均為 DATA_UNAVAILABLE。
- 流動性（可替代部分資訊）：`averageVolume` 3 個月平均 9,042,425 股、10 日平均 6,530,810 股、當日成交量 6,111,745 股；10 日平均較 3 個月平均低約 28%，近期成交量萎縮。

## Valuation
- P/E（trailing）：n/a（EPS 為負且不具經營意義）。forward P/E：n/a。EV/EBITDA、P/FCF、P/S：不適用。
- `priceToBook` 1.92（`bookValue` 170.017）：此 book value 與 NAV 325.22 數量級不符，推測為信託以成本口徑入帳的會計值，不具市場估值意義，不採用。
- NAV 溢折價：市價 326.88 vs NAV 325.2154，溢價約 +0.52%（以 2026-12-31 收盤計算）。溢價幅度小，代表 ETF 市價與淨值基本貼近。
- 費用率：`netExpenseRatio` 0.40%，為年化費用拖累，長期持有成本的主要結構性因素。
- 與 sector 比較：hedge 類別無可靠 sector median 數據，標示 n/a，不估計。
- 風險參數：`beta3Year` 0.53；20 日年化波動率 24.6%（`vol_20d_annualized`）；ATR14 6.14 USD，約為價格 1.9%。

## Key catalysts
- 下次財報：不適用（`earnings_dates` 回傳錯誤，且信託無盈利報告）。
- 金價走勢：GLD 淨值完全跟隨現貨金價，對金價本身的判斷即為主要驅動；此處不引用外部新聞或宏觀數據。
- 技術面參考（`ta snapshot` as_of 2026-12-31）：
  - 價格 326.88，MA20 336.11（-2.7%）、MA50 347.27（-5.9%）、MA200 387.86（-15.7%），價格位於三條均線之下。
  - RSI14 40.75；MACD -5.98、訊號線 -5.63、柱狀體 -0.35，MACD 位於訊號線下方。
  - 布林 %B 0.21，接近下軌 319.98。
  - 支撐：313.96（2026-11-25，即 52 週低點）；壓力：352.91（2026-12-09）、380.18（2026-11-09）、429.42（2026-08-24）。
  - 3 個月報酬 -20.02%（`trailingThreeMonthReturns`），YTD 報酬 -15.51%（`ytdReturn`），52 週報酬 -17.93%。
- 其他資金流、央行購金、利率與美元走勢等催化因子：本次無資料來源，標示 DATA_UNAVAILABLE。

## Metrics table
| Metric | Latest（USD / 單位如標示） | YoY / 期間變化 | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 收盤價（2026-12-31） | 326.88 USD | 52 週 -17.93%；YTD -15.51% | n/a | 弱勢，低於 MA50 / MA200 |
| NAV | 325.2154 USD | n/a | n/a | 市價略溢價約 +0.52% |
| 淨資產（netAssets） | 121.2B USD | 無歷史序列，趨勢 DATA_UNAVAILABLE | n/a | 規模大，但與股數不一致需註記 |
| 流通股數（sharesOutstanding） | 260.3M 股 | n/a | n/a | 與 netAssets 反推股數（約 372.7M）不符 |
| 費用率（netExpenseRatio） | 0.40% | n/a | n/a | 長期持有成本偏高於指數型 ETF，屬結構性拖累 |
| 3 個月報酬 | -20.02% | n/a | n/a | 短期顯著弱勢 |
| 3 年平均報酬 | 0.1901（單位未確認，疑為百分比） | n/a | n/a | 僅供參考 |
| 5 年平均報酬 | 0.1367（單位未確認，疑為百分比） | n/a | n/a | 僅供參考 |
| Beta（3Y） | 0.53 | n/a | n/a | 與股市相關性低 |
| 20 日年化波動率 | 24.6% | n/a | n/a | 波動中等偏高 |
| RSI14 | 40.75 | n/a | n/a | 中性偏弱 |
| 52 週高 / 低 | 509.7 / 313.96 USD | 距高點 -35.9%，距低點 +4.1% | n/a | 位於區間偏低段 |
| 10 日平均成交量 | 6.53M 股 | 較 3 個月平均 9.04M 低約 28% | n/a | 近期流動性降溫 |
| 持倉集中度 | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| 申購贖回資金流 | DATA_UNAVAILABLE | n/a | n/a | 無法評估 |
| 營收 / 淨利 / FCF / 負債 | 不適用（實體黃金信託） | n/a | n/a | 不適用 |
| 內部人交易 | 不適用（無內部人概念） | n/a | n/a | 不適用 |

## Red flags
- 資料缺口大：持倉集中度（`major_holders` / `inst_holders`）、資金流、AUM 歷史、財報類工具本次皆未取得有效資料，標示 DATA_UNAVAILABLE，無法完整評估資金面。
- `netAssets`（121.2B USD）與 `sharesOutstanding`（260.3M）× NAV 之間不一致，約 43% 差距，AUM 數字需再確認來源與時點。
- `bookValue` 170.017 與 NAV 325.22 不一致，`priceToBook` 1.92 不具可靠估值意義。
- `epsTrailingTwelveMonths` -9.394 對 ETF 無經營意義，不應被讀成虧損訊號。
- 價格位於 MA20 / MA50 / MA200 之下，MACD 在訊號線下方，3 個月報酬 -20%，趨勢偏弱。
- 近期成交量較 3 個月平均降低約 28%。
- 費用率 0.40% 為持有成本拖累，相較低成本黃金 ETF 或實物持有方式，屬結構性劣勢（僅就費用率比較，未引用外部費率數據）。
- 資料來源為 cache，部分即時 API 在本次執行中被代理拒絕（403），結果以 cache 為準。

FUNDAMENTALS REPORT COMPLETE
