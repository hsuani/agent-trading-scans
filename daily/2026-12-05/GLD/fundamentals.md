# Fundamentals — GLD as of 2026-12-05

資料基準: yfinance info 快取時點 2026-12-04 14:43 UTC (美東 09:43, 盤中); fast_info 快取時點 2026-12-04 14:40 UTC。沒有 2026-12-05 的收盤資料, 本報告未使用分析基準日之後的資料。金額單位統一為 USD B (美元十億); 本報告未使用 億。

## 執行摘要
GLD 是 SPDR Gold Shares 實物黃金信託 ETF, 不具公司層級的營收、獲利、內部人交易與估值概念, 因此本報告改以基金規模 (AUM)、費用率、折溢價、流動性與價格趨勢評估。截至 2026-12-04 盤中, AUM 約 121.22B USD、費用率 0.40%、折價 -0.86%, 結構性指標 (規模、價差、流動性) 正常。股價 341.96 較 52 週高點 509.70 低 32.9%, YTD -15.51%, 且位於 50 日與 200 日均線之下, 價格趨勢偏弱; holdings 與資金流向資料工具無法提供, 資金面無法評估。

## 基金概況 (取代營收與獲利)
- 性質: 信託持有金條, 目標為股價反映金價扣除費用後的表現 (longBusinessSummary)。營收、毛利率、營業利益率、淨利率、ROE、ROIC 等概念不適用。
- 欄位品質: info 回傳 epsTrailingTwelveMonths = -9.394 與 bookValue = 170.017。ETF 沒有盈餘概念, 且 bookValue 與 navPrice 344.92 差距過大, 兩者皆不採用。priceToBook 2.01 同樣不採用。
- 收益: yield 0.0, trailingAnnualDividendRate 0.0, 無配息。
- 長期報酬: threeYearAverageReturn 20.43%, fiveYearAverageReturn 15.21%。工具未註明計算基準, 僅作參考。
- 風險: beta3Year = 0.53。

## 持倉與資產結構 (取代 holdings 集中度)
- 持倉為實物黃金 (金條), 單一資產類別、單一發行人 (fundFamily: State Street Investment Management)。對金價的曝險幾乎完全來自黃金本身, 沒有股票型基金的行業分散問題。
- major_holders 與 inst_holders 皆回傳空陣列 []: DATA_UNAVAILABLE, 無法計算法人持有集中度。
- 持有盎司數、金庫保管機構分布、金條純度: DATA_UNAVAILABLE (工具未提供, 需查閱 Trust 公開申報文件)。
- 現貨金價序列未在工具輸出中: DATA_UNAVAILABLE, 無法計算 GLD 每股對應的黃金含量或追蹤誤差。

## AUM 與資金流向 (取代 insider 與資本配置)
- 最新 AUM: netAssets = 121,222,177,000 USD, 即 121.22B USD; totalAssets 同值。
- AUM 歷史趨勢: DATA_UNAVAILABLE, 工具只提供單點數字, 無法計算 YoY 或 CAGR。
- 申購 (creation) / 贖回 (redemption) 與淨資金流: DATA_UNAVAILABLE。工具沒有提供此類資料。
- 流通股數: sharesOutstanding = 260.3M, 但 netAssets / navPrice = 121.22B / 344.92 ≈ 351.4M 股, 兩者差約 35%。此欄位與 NAV 互相矛盾, 無法確認, 因此不用於計算每股資產或市值。
- 成交量: 最新量 1.517M 為 09:43 快照的盤中量, 不可與全日量比較。10 日均量 12.14M, 3 個月均量 9.34M。10 日均量較 3 個月均量高約 30%, 短期交易活躍度上升。

## 費用與折溢價 (取代估值中的費用面)
- 費用率 netExpenseRatio = 0.40%。以 AUM 121.22B USD 估算, 年化費用約 0.48B USD (估算值, 非工具直接提供)。
- 折溢價: 最新價 341.96 相對 navPrice 344.92 為 -0.86% (折價)。navPrice 的時點不明, 此數字只是粗估。
- 買賣價差: bid 340.68 / ask 340.77, 價差 0.09 USD, 約 0.03%, 流動性良好。
- 同類費用率中位數: n/a (工具未提供 category 比較資料)。

## 價格與流動性 (取代估值)
- P/E、EV/EBITDA、P/FCF、P/S: 不適用 (ETF 無營收、盈餘與現金流)。
- 最新價: regularMarketPrice 341.96, 日變動 -0.74 (-0.22%); fast_info 的 last_price 為 342.82 (cnyes 來源, 時點不同, 相差 0.86 USD)。
- 52 週區間: 313.96 至 509.70; 距高點 -32.9%, 距低點 +8.9%。allTimeHigh 與 52 週高點同為 509.70。
- 均線: 50 日均 364.73 (價格低 6.2%); 200 日均 400.77 (價格低 14.7%)。價格位於兩條均線之下。
- 報酬: YTD -15.51%, 3 個月 -20.02%, 52 週 -11.29%。

## 催化因子
- 財報: 不適用 (earnings_dates 對 GLD 無意義, earnings 欄位為 n/a)。
- corporateActions 為空陣列, 無公告事件。
- 金價驅動因子 (實質利率、美元、央行買盤、地緣風險等) 不在工具輸出內, 本報告不做估計。
- 下一次資料更新與 AUM 或持倉變化: DATA_UNAVAILABLE。

## 指標表
單位: 價格為 USD/股, AUM 為 USD B, 其餘為百分比或倍數。

| 指標 | 最新值 | 區間變化 | 同類中位數 (估計) | 判讀 |
|---|---|---|---|---|
| AUM (USD B) | 121.22 | 趨勢 DATA_UNAVAILABLE | n/a | 規模大, 流動性基礎佳 |
| 費用率 | 0.40% | 無歷史資料 | n/a | 需與同類比較, 工具無資料 |
| 股價 (USD) | 341.96 | 日 -0.22% | n/a | 盤中快照 |
| YTD 報酬 | -15.51% | 年初至今 | n/a | 偏弱 |
| 1 年報酬 | -11.29% | 52 週 | n/a | 偏弱 |
| 距 52 週高點 | -32.9% | 高點 509.70 | n/a | 大幅回落 |
| 相對 50 日均線 | -6.2% | 均線 364.73 | n/a | 短期偏弱 |
| 相對 200 日均線 | -14.7% | 均線 400.77 | n/a | 中長期偏弱 |
| 折溢價 (對 navPrice) | -0.86% | 單點 | n/a | 小幅折價, 時點不明 |
| 買賣價差 | 約 0.03% | 單點 | n/a | 流動性佳 |
| 10 日均量 / 3 個月均量 | 1.30x | 10D 12.14M / 3M 9.34M | n/a | 交易活躍度上升 |
| 3 年平均報酬 | 20.43% | 3Y | n/a | 工具未註明基準 |
| 5 年平均報酬 | 15.21% | 5Y | n/a | 工具未註明基準 |
| Beta (3Y) | 0.53 | 3Y | n/a | 與市場相關性中低 |
| 配息殖利率 | 0.0% | 無配息 | n/a | 不適用 |
| sharesOutstanding | 260.3M | 與 NAV 推算 351.4M 不符 | n/a | 資料不可靠, 不採用 |
| EPS / P/E | n/a | 不適用 | n/a | 不適用 |
| 申購 / 贖回淨流量 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 資金面無法評估 |
| 持倉盎司數 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 需查 Trust 申報 |

## 紅旗
1. 價格趨勢偏弱: 股價低於 50 日與 200 日均線, 距 52 週高點 -32.9%, YTD -15.51%。
2. 股數資料矛盾: sharesOutstanding 260.3M 與 AUM / NAV 推算的約 351.4M 不一致, 此欄位無法採用。
3. 資金面資料缺口: 持倉盎司數、保管安排、申贖資金流、AUM 歷史皆不可得, 這是本報告最大的分析限制。
4. 快照時點不一致: info (341.96) 與 fast_info (342.82) 價格不同, navPrice 時點不明, 折溢價只能粗估。
5. 不適用欄位容易誤用: EPS -9.394 與 bookValue 170.017 若被下游當成公司財務指標, 會產生錯誤判斷。
6. 成交量為 09:43 盤中快照, 不可與全日量或 10 日均量直接比較。

## 資料缺口彙整
- DATA_UNAVAILABLE: 持倉盎司數、金庫保管、金條純度、holders 集中度、AUM 歷史、申購 / 贖回淨流量、現貨金價序列、同類費用率與報酬中位數。
- 不適用 (ETF 無此概念): 營收、毛利、營業利益、淨利、ROE、ROIC、FCF、負債與現金、內部人交易、資本支出、回購、股利覆蓋、P/E、EV/EBITDA、P/FCF、P/S、財報日。

FUNDAMENTALS REPORT COMPLETE
