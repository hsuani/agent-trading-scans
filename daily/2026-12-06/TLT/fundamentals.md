# Fundamentals — TLT as of 2026-12-06

## Executive summary
TLT 為 iShares 20+ Year Treasury Bond ETF，追蹤剩餘年期超過 20 年的美國公債指數，屬於基金而非公司，因此不適用營收、獲利、盈餘與內部人交易等個股財務框架。基金規模約 49.06B USD（totalAssets 49,064,390,656 USD），費用率 0.15%，最新收盤價 80.51 與 NAV 80.46 相比溢價約 0.06%，價格結構上接近淨值。本報告未能取得持股集中度、持有人結構與基金資金流向資料（yfinance 回傳空陣列或工具不提供），因此「資金流向」與「持股久期」兩項僅能標記為 n/a。基金本身信用風險極低（標的為美國公債），主要風險來自利率與存續期間，估值面以殖利率與淨值折溢價取代傳統估值倍數。

## Data as-of note
- 最新價格與 regularMarketTime 對應 2026-12-04 收盤（UTC 21:00，即美東 16:00）。2026-12-05（週六）與 2026-12-06（週日）皆非交易日，因此本報告所用價格並無明顯的分析日後資料。
- info 與 fast_info 的快取時間為 2026-12-06 UTC 02:51 / 02:47，屬 as-of 日當日快取。
- 盤後報價 postMarketPrice 80.54 出現於 2026-12-05 UTC 00:48，屬 Dec 4 收盤後的延伸交易，未納入主要比較。
- 多個欄位資料品質存疑（見下方「資料品質警示」），已在對應段落明確標示，未採用。

## Revenue & profitability
本節不適用於 ETF。TLT 無營收、毛利、營業利益或淨利，yfinance 的 financials / quarterly_fin 亦未在本次分析範圍內。替代指標如下：
- 基金規模（totalAssets / netAssets）：約 49.06B USD。本次工具僅提供單一時點快照，無法建立 3–5 年 AUM 趨勢，AUM 趨勢標為 n/a。
- 績效（yfinance 欄位，未經獨立驗證）：
  - 年初至今報酬 ytdReturn：-2.89%
  - 近 52 週報酬 fiftyTwoWeekChangePercent：-8.39%
  - 近 3 個月報酬 trailingThreeMonthReturns：-0.52%
  - 3 年平均報酬 threeYearAverageReturn：-0.35%
  - 5 年平均報酬 fiveYearAverageReturn：-8.90%
- 價格區間：52 週低點 76.43、高點 90.86，現價位於區間內偏低段（距低點 +5.3%、距高點 -11.4%）。歷史最高 allTimeHigh 為 179.7（欄位未附日期），目前距歷史高點約 -55%，反映長天期公債在過去數年利率上行環境下的大幅回檔。
- 基金規模所對應之股數：totalAssets 49.06B ÷ navPrice 80.46412 ≈ 609.8M 股。yfinance 的 sharesOutstanding 欄位為 109,700,000（109.7M 股），與 AUM / NAV 推算不一致（見資料品質警示）。

## Cashflow & balance sheet
本節不適用於 ETF 的現金流與資產負債表分析。替代觀察：
- 信用品質：標的為美國國庫券（US Treasury），信用風險理論上接近零，不需評估違約風險。
- 流動性：averageVolume 約 4,195 萬股/日（3 個月平均 41,946,350；10 日平均 41,765,490），以單日成交金額估算約 3.38B USD（41.9M × 80.5 ≈ 3.38B USD），流動性充足，買賣價差與規模不構成問題。
- 槓桿與負債：基金本身無公司式負債，但 ETF 內部可能使用的衍生性或附買回交易資訊 n/a。
- 久期 / 存續期間（duration）：本次工具未提供 effective duration 欄位，標為 n/a。依基金描述，其標的為剩餘年期超過 20 年的美國公債，久期屬長天期範疇，對殖利率變動的敏感度高。具體數值需待外部來源（如 iShares 官方基金資料）補充，本報告不自行推估。
- 持股構成：標的為美國公債，個別證券集中度 n/a（inst_holders / major_holders 工具回傳空陣列）。發行人層面（US Treasury）集中度為 100%，但此為指數結構，不構成額外風險，屬利率風險而非信用風險。

## Capital allocation & insider signal
- 分配（distribution）：trailingAnnualDividendRate 為 2.152 USD，依現價 80.51 換算 trailing 殖利率約 2.67%；yfinance 的 trailingAnnualDividendYield 為 0.02694（2.69%）、dividendYield 4.8、yield 0.048 三者互相衝突，本報告以 2.152 / 80.51 自行換算之 2.67% 為準，其餘未採用。dividendDate 欄位為 1496793600（2017 年），屬過期資料，不用於判斷近期配息。
- 費用率：netExpenseRatio 0.15%，即每年約 0.15% 的成本拖累，以 49.06B USD 規模估算每年管理費約 73.6M USD（0.15% × 49.06B ≈ 73.6M USD）。
- 資金流向（fund flow / creation-redemption）：本次工具無此資料，標為 n/a。
- 內部人交易（insider）：不適用於 ETF，未呼叫 insider 工具。
- 機構持有：inst_holders 與 major_holders 皆回傳空陣列，n/a。

## Valuation
傳統估值倍數對 ETF 不適用，以下為替代判斷：
- 折溢價（premium / discount）：現價 80.51 vs NAV 80.46412，溢價約 +0.06%，屬於極小範圍，符合流動性充足的大型 ETF 特徵。
- 報價異常：bid 82.92 / ask 82.97 中位數約 82.95，較現價高約 3%，與收盤價與 NAV 明顯不符，判定為陳舊或錯誤報價，不納入估值判斷。
- 本基金的 trailingPE、forwardPE（-4025.5）、epsTrailingTwelveMonths（-12.586）、epsForward（-0.02）、priceToBook（0.54）、bookValue（148.865）、P/S、EV/EBITDA、P/FCF 均不適用或數值異常，全部標為 n/a。特別是 bookValue 148.865 與 NAV 80.46 不一致，priceToBook 0.54 不可信。
- 殖利率視角：trailing 殖利率 2.67%，相對於標的（長天期美國公債）即為利率水準的直接反映，估值判斷須結合長天期公債殖利率水準與利率路徑，屬總體利率議題，超出本基本面報告範圍。
- 與同類比較：category 為 Long Government。同類 ETF 費用率、規模與報酬的同業中位數 n/a（工具未提供同業資料）。以外部常識估計，長天期美國公債 ETF 的費用率多落在 0.03%–0.20% 區間，TLT 的 0.15% 屬於偏高但仍在常見範圍（此為估計，非工具數據）。
- 風險指標：beta3Year 2.28（工具提供，未說明對應基準指數；對股票市場的 beta 在債券 ETF 語境下需謹慎解讀，可能反映利率與股市的相關性結構）。

## Key catalysts
- 不適用公司式財報催化劑：earnings_dates 不適用於 ETF，未呼叫。
- 利率與總體事件（非基本面工具輸出，僅列為觀察重點）：
  - 美國公債殖利率走勢（長端殖利率）為 TLT 的主要驅動，直接影響 NAV。
  - 聯準會（Fed）貨幣政策與長期利率預期。
  - 美國財政狀況與國債發行規模（影響長端供給）。
  - 基金 NAV 與市價的折溢價變化（目前接近平價）。
- 技術面位置（僅供參考，非本報告核心）：現價 80.51 高於 50 日均線 80.06（+0.56%），低於 200 日均線 83.77（-3.9%），顯示中期仍處弱勢、短期略有回穩。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 基金規模 totalAssets（USD B） | 49.06 | n/a（無歷史資料） | n/a | 規模大、流動性充足 |
| 費用率 netExpenseRatio | 0.15% | n/a | 約 0.03%–0.20%（估計） | 中等偏高，屬常見區間 |
| 現價 regularMarketPrice（USD） | 80.51（2026-12-04 收盤） | 52 週變動 -8.39% | n/a | 接近 52 週低段 |
| NAV navPrice（USD） | 80.46 | n/a | n/a | 與現價貼近 |
| 折溢價 | +0.06% | n/a | 接近 0 為佳 | 正常 |
| 年初至今報酬 ytdReturn | -2.89% | n/a | n/a | 弱勢 |
| 近 3 個月報酬 | -0.52% | n/a | n/a | 持平偏弱 |
| 3 年平均報酬 | -0.35% | n/a | n/a | 負報酬 |
| 5 年平均報酬 | -8.90% | n/a | n/a | 長期大幅虧損 |
| trailing 殖利率（2.152 / 80.51） | 2.67% | n/a | n/a | 反映長端利率水準 |
| 50 日均線 fiftyDayAverage | 80.06 | 現價 +0.56% | n/a | 中性 |
| 200 日均線 twoHundredDayAverage | 83.77 | 現價 -3.9% | n/a | 偏弱 |
| 平均日成交量 3M（股） | 41,946,350 | n/a | n/a | 流動性佳 |
| beta3Year | 2.28 | n/a | n/a | 波動敏感，須審慎解讀 |
| 持股集中度（個股） | n/a | n/a | n/a | 工具無資料 |
| 有效存續期間 duration | n/a | n/a | n/a | 工具無資料 |
| 資金流向 fund flow | n/a | n/a | n/a | 工具無資料 |
| 內部人交易 | 不適用 | 不適用 | 不適用 | ETF 無內部人 |
| 本益比 / EV-EBITDA / P/FCF | 不適用 | 不適用 | 不適用 | ETF 無獲利基礎 |

## Red flags
- 利率風險高：標的為剩餘年期 20 年以上公債，對長端殖利率極度敏感。5 年平均報酬 -8.90%、52 週區間 76.43–90.86、距歷史高點約 -55%，顯示長期利率上行已造成重大價格損失。
- 中期趨勢偏弱：現價低於 200 日均線約 3.9%，ytdReturn -2.89%。
- 資料品質警示（yfinance 欄位互相衝突，已排除於判斷之外）：
  - sharesOutstanding 109.7M 與 AUM / NAV 推算約 609.8M 股不符。
  - bookValue 148.865 與 NAV 80.46 不符，priceToBook 0.54 不可信。
  - forwardPE -4025.5、epsTrailingTwelveMonths -12.586 對 ETF 無意義。
  - bid 82.92 / ask 82.97 與收盤價 80.51 不符，疑為陳舊報價。
  - 殖利率欄位 yield 0.048、dividendYield 4.8、trailingAnnualDividendYield 0.0269 不一致。
  - dividendDate 為 2017 年，屬過期資料。
- 資料缺口：持股集中度、有效存續期間、資金流向、AUM 歷史趨勢均未取得，無法完整評估。
- 工具連線錯誤：yfinance 多次回報 Yahoo 403 / cookie-crumb 失敗，本次數據來自快取（source: cache），部分欄位可能非即時。
- 費用拖累：0.15% 年費用率在長期持有低報酬債券 ETF 的情境下為固定成本負擔。

FUNDAMENTALS REPORT COMPLETE
