# Fundamentals — TLT as of 2026-12-19

## Executive summary
TLT 是 iShares 20+ Year Treasury Bond ETF，本身無營運財務，核心評估重點在於長天期美國公債的利率敏感度、資產規模與淨值/市價關係，而非營收或獲利。截至最近可用收盤價 2026-12-17 為 80.58 USD，位於 52 週區間下段（52 週高 90.86、低 76.43），且低於 200 日均線 83.39，價格結構偏弱。ETF 費用率 0.15% 偏低、淨值溢價僅約 +0.03%，市價與淨值對齊良好；但持股明細、存續期間、YTM、資金流向與 AUM 歷史皆無可用資料（DATA_UNAVAILABLE），相關判斷需依其他來源補足。

資料說明：本次 yf 即時 feed 失敗，所有數據來自 repo 快取（`"source": "cache"`，info 快取時間 2026-12-18 12:32 UTC，fast_info 快取時間 2026-12-18 12:27 UTC）。最新市場數據為 2026-12-17 收盤，未見分析日 2026-12-19 之後的資料。

## Fund profile & holdings
- 基金全名：iShares 20+ Year Treasury Bond ETF（交易代號 TLT，NASDAQ / NGM），發行商 iShares，類別 Long Government，法律型態 Exchange Traded Fund。
- 成立日：2002-07-22（fundInceptionDate 1027296000 換算）。
- 指數定義（來自 info.longBusinessSummary）：追蹤美國公債指數，成分為剩餘年期超過 20 年、面額流通量 3 億 USD 以上的美國公債，並排除聯準會（Fed）持有部分；基金至少 80% 資產投入指數成分，至少 90% 投入美國公債。
- 持股組成明細（個別債券、票息/到期分布）：DATA_UNAVAILABLE（yf 工具未提供 holdings 端點）。
- 產業/信用結構：不適用（全部為美國政府公債，無信用風險分級資料）。

## Duration / maturity / yield
- 存續期間（effective duration）：DATA_UNAVAILABLE。工具未提供，本報告不自行估算數值。定性上，20 年以上公債的利率敏感度屬長存續期間等級。
- 有效到期日（effective maturity）：DATA_UNAVAILABLE。
- 殖利率到期（YTM）：DATA_UNAVAILABLE。
- info.yield / dividendYield 欄位：`yield` = 0.048（4.8%），`dividendYield` = 4.8。兩者與 trailing 配息不一致（見下），來源與計算口徑未知，不採用為 YTM。
- 配息 (trailing)：trailingAnnualDividendRate = 2.152 USD。以最新收盤 80.58 計算約 2.67%；以前收 81.64 計算約 2.64%（與 trailingAnnualDividendYield 0.02636 吻合）。
- 配息差異：trailing 配息殖利率約 2.6%–2.7%，與欄位 4.8% 明顯不符，應視為口徑不一致的資料，須以發行商文件核對。

## Expense ratio & AUM trend
- 費用率（netExpenseRatio）：0.15%。
- 淨資產規模（totalAssets / netAssets）：49,064,390,656 USD（約 49.06B USD）。
- AUM 歷史趨勢（月/季序列）：DATA_UNAVAILABLE。目前僅有單一時點快照，無法計算 YoY 或季度變化。
- 流通股數：info.sharesOutstanding 為 109,700,000，與淨資產及淨值不一致（49.06B ÷ 80.55 ≈ 609.1M 股）。推算值 ≈ 609M 股，原欄位疑似錯誤或為其他口徑，未採用。

## Fund flows (inflow / outflow)
- 近期申購/贖回淨流量：DATA_UNAVAILABLE（工具未提供 fund-flow 資料）。
- 替代觀察：近 20 日平均成交量 39,850,115 股（由 prices/TLT.csv 計算），info.averageVolume10days 37,636,190、averageVolume 41,675,388。成交量僅反映交易活躍度，不等同於資金淨流入或淨流出。

## NAV vs market price
- 最新市價（regularMarketPrice，2026-12-17 收盤）：80.58 USD。
- 淨資產價值（navPrice，快取）：80.55191 USD。
- 溢價/折價：(80.58 ÷ 80.55191 − 1) ≈ +0.03%，屬於極小溢價，市價與淨值對齊良好。注意 navPrice 來自快取，可能對應前一交易日的淨值。
- 買賣價差：info 的 bid 82.92、ask 82.97 與最新市價 80.58 相差約 2.9%，明顯不合理（應為過期或錯誤報價），不採用，買賣價差 DATA_UNAVAILABLE。

## Price performance & technicals (from prices/TLT.csv, 501 筆日線，2024-12-18 至 2026-12-17)
- 最新收盤 80.58（2026-12-17）。
- 50 日均線 80.69（與 info.fiftyDayAverage 80.6908 一致）；最新價距 50 日均 −0.14%。
- 200 日均線 83.39（與 info.twoHundredDayAverage 83.38865 一致）；最新價距 200 日均 −3.4%。
- 報酬率（收盤對收盤）：1 個月 +1.29%、3 個月 −0.82%、6 個月 −7.11%、1 年 −8.31%。info.ytdReturn = −2.89%。
- 52 週區間（info）：76.43–90.86。最新價距 52 週高 −11.3%，距 52 週低 +5.4%。（CSV 收盤區間為 77.11–90.82，與 info 的日內區間略有差異，以 info 為準。）
- 已實現波動率（年化，日報酬標準差）：20 日 13.25%；1 年 10.25%。近期波動高於長期均值。
- 風險指標：info.beta3Year = 2.28（數值為 info 欄位，基準未註明，未驗證）。
- 三年平均報酬（info.threeYearAverageReturn）= −2.24%；五年平均報酬（info.fiveYearAverageReturn）= −8.04%。

## Valuation
- P/E（trailing / forward）：不適用。ETF 無盈餘；info 的 epsTrailingTwelveMonths = −12.586 與 forwardPE = −4029 無經濟意義，不採用。
- EV/EBITDA、P/FCF、P/S：不適用。
- 價格淨值比（priceToBook = 0.54）：info.bookValue 為 148.865，與淨值 80.55 不一致，欄位無效，不採用。
- 同類比較：同類型長天期公債 ETF 的估值資料未提供，sector median 為 n/a。

## Key catalysts
- 利率與殖利率曲線：長天期美國公債價格對殖利率變動最敏感，影響主要來自通膨預期、Fed 政策路徑與公債發行/期限結構，屬於總經因子而非公司事件。
- 配息：trailing 年配息 2.152 USD。除息日與下次配息日期資料 DATA_UNAVAILABLE（info.dividendDate 為 1496793600，即 2017 年舊紀錄，不具參考性）。
- 財報/業績日：不適用（ETF 無財報）。
- 持股再平衡與指數調整：DATA_UNAVAILABLE。
- 下一個重要總經事件（如 FOMC、CPI、拍賣結果）：本工具不提供行事曆，未列出具體日期。

## Metrics table
單位：USD 以 B（十億）/ M（百萬）表示；價格以 USD 計。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 最新收盤價 (2026-12-17) | 80.58 USD | 1 年 −8.31% | n/a | 偏弱，低於 200 日均線 |
| 淨資產 (netAssets) | 49.06B USD | DATA_UNAVAILABLE | n/a | 規模大，流動性充足 |
| 流通股數 | 約 609M（推算） | DATA_UNAVAILABLE | n/a | info 欄位 109.7M 不一致，不採用 |
| 費用率 (netExpenseRatio) | 0.15% | n/a | n/a（同類資料缺） | 低費用 |
| 淨值 (navPrice) | 80.55 USD | DATA_UNAVAILABLE | n/a | 快取值，可能為前一日淨值 |
| 市價/淨值溢價 | +0.03% | n/a | n/a | 幾乎無溢價，良好 |
| 買賣價差 | DATA_UNAVAILABLE | n/a | n/a | bid/ask 報價異常，不採用 |
| trailing 配息 (年) | 2.152 USD | DATA_UNAVAILABLE | n/a | 殖利率約 2.6%–2.7% |
| 殖利率欄位 (yield) | 4.8%（口徑不明） | n/a | n/a | 與 trailing 配息不符，不採用為 YTM |
| 殖利率到期 (YTM) | DATA_UNAVAILABLE | n/a | n/a | 工具未提供 |
| 存續期間 (duration) | DATA_UNAVAILABLE | n/a | n/a | 工具未提供 |
| 有效到期日 | DATA_UNAVAILABLE | n/a | n/a | 工具未提供 |
| 持股明細 | DATA_UNAVAILABLE | n/a | n/a | 僅知指數定義（20+ 年期美國公債） |
| 資金流向（申贖淨額） | DATA_UNAVAILABLE | n/a | n/a | 工具未提供 |
| AUM 趨勢 | 單一快照 49.06B USD | DATA_UNAVAILABLE | n/a | 無歷史序列 |
| 50 日均線 / 距離 | 80.69 / −0.14% | n/a | n/a | 中性 |
| 200 日均線 / 距離 | 83.39 / −3.4% | n/a | n/a | 偏弱 |
| 52 週位置 | 距高 −11.3%，距低 +5.4% | n/a | n/a | 處於區間下段 |
| 已實現波動率 (20d / 1y) | 13.25% / 10.25% | n/a | n/a | 近期波動升高 |
| Beta (3y, info 欄位) | 2.28 | n/a | n/a | 高，基準未註明 |
| P/E、EV/EBITDA、P/FCF、P/S | 不適用 | n/a | n/a | ETF 無盈餘 |
| 近 20 日平均成交量 | 39.85M 股（CSV 計算） | n/a | n/a | 流動性高 |

## Red flags
- 利率風險：20+ 年期公債為長存續期間資產，對殖利率上升高度敏感。價格距 52 週高 −11.3%、距 200 日均 −3.4%，6 個月報酬 −7.11%、1 年 −8.31%。
- 近期波動升高：20 日已實現波動率 13.25%，高於 1 年 10.25%。
- 資料缺口大：持股明細、存續期間、YTM、資金流向、AUM 歷史皆為 DATA_UNAVAILABLE，無法完整評估。
- 快取資料欄位不一致：流通股數（109.7M vs 推算約 609M）、bid/ask（82.92/82.97 vs 市價 80.58）、bookValue（148.865 vs 淨值 80.55）、殖利率（4.8% vs trailing 約 2.6%–2.7%）、forwardPE（−4029）均有明顯矛盾，相關欄位已排除。
- 即時 feed 失敗，全部數據為快取；最新價為 2026-12-17 收盤，分析日 2026-12-19 之前的最近交易日數據未包含於本報告。

FUNDAMENTALS REPORT COMPLETE
