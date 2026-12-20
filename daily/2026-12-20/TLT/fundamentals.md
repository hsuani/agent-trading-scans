# Fundamentals — TLT (iShares 20+ Year Treasury Bond ETF) as of 2026-12-20

## Executive summary
TLT 是追蹤「剩餘年期 20 年以上美國公債」指數的被動式 ETF，不具公司財報，因此以基金規模、費用率、價格與 NAV 關係、報酬與風險指標取代營收與獲利分析。資料顯示基金規模約 490.6 億 USD（49.06B USD）、費用率 0.15%、最新價 80.34 USD（2026-12-18 收盤），距 52 週高點 90.86 約低 11.6%，1 年報酬約 -8.0%，3 年與 5 年平均年化報酬皆為負值，顯示長天期公債近年承受明顯利率下行風險。估值面不適用 P/E 或 EV/EBITDA，改以 NAV 折溢價（約 -0.26%）判讀，目前價格與 NAV 幾乎一致；持股集中度、存續期間（duration）與資金流向等關鍵欄位在本次工具輸出中缺漏，需在下游研究中標示為資料缺口。

## Revenue & profitability（基金適用：規模與報酬取代營收獲利）
- 基金類型：ETF，類別 Long Government，發行商 iShares，成立於 2002 年（fundInceptionDate 對應 2002-07）。
- 追蹤指數：剩餘年期 > 20 年、面額 ≥ 3 億 USD 之美國公債，排除聯準會持有部分；至少 80% 資產投入指數成分、至少 90% 投入美國公債。
- 規模（totalAssets / netAssets）：49.06B USD（yfinance 原始值 49,064,390,656 USD）。
- 報酬（yfinance 欄位）：
  - 年初至今 ytdReturn：-2.89%
  - 近 3 個月 trailingThreeMonthReturns：-0.52%
  - 52 週 fiftyTwoWeekChangePercent：-8.04%
  - 3 年平均年化 threeYearAverageReturn：-2.67%
  - 5 年平均年化 fiveYearAverageReturn：-8.48%
- 價格區間：52 週 76.43 – 90.86 USD；歷史最高 allTimeHigh 179.7 USD（與目前價格相比，屬長期大幅回落）。
- 收益率：trailingAnnualDividendRate 2.152 USD，trailingAnnualDividendYield 2.68%（以 2.152 / 80.34 核算一致）。yfinance 另有 yield 欄位 4.8%，與前者不一致，本報告以 2.68% 為準，4.8% 疑為其他定義（如 SEC 30 天殖利率或前瞻值），未經確認。
- 持股集中度、存續期間（duration）、信用品質分布：工具未回傳，無法引用數字。依產品定義（20 年以上美債）一般存續期間約在 15 至 17 年區間，屬經驗性描述，非本次資料直接結論。

## Cashflow & balance sheet（基金適用：NAV 與流動性）
- 財報類 API（financials / cashflow / balance_sheet）對 ETF 回傳空值，本節不適用。
- 價格與 NAV：現價 80.34 USD，navPrice 80.55 USD，折價約 -0.26%（80.34 / 80.55 - 1）。折溢價幅度小，代表市價跟隨 NAV 正常。
- 流動性：近 3 個月平均成交量 averageDailyVolume3Month 約 4,152 萬股，10 日均量約 3,721 萬股；當日成交量 31.39M 股，低於均量。
- 報價異常：bid 82.92 / ask 82.97 與最新價 80.34 差距約 3%，明顯偏離，疑為快取或非同步報價，交易前應以即時報價核對。
- 週期內價格位置：現價低於 50 日均線 80.74 與 200 日均線 83.35，兩者皆在價格之上，中期趨勢偏弱。
- 每股淨值帳面值 bookValue 148.865 USD 與 priceToBook 0.54 對基金無實質意義（基金資產為債券，帳面值與 NAV 定義不同），不採用。
- 槓桿與負債：ETF 本身不以財報方式呈現負債；基金是否使用衍生性商品或借券屬產品細節，工具未提供。

## Capital allocation & insider signal（基金適用：分配與資金流向）
- 分配政策：trailing 12 月配息 2.152 USD。dividendDate 欄位為 2017 年舊紀錄（1496793600），屬歷史資料，不代表最新配息日。
- 資金流（creation/redemption、fund flows）：工具未提供，無法判讀淨申購或淨贖回。
- 內部人交易（insider）：ETF 不適用，工具回傳空陣列。
- 機構持有（major_holders、inst_holders）：工具回傳空陣列，無法評估持有人集中度。
- 股本欄位：sharesOutstanding 回傳 109.7M 股，但 netAssets 49.06B USD 除以 NAV 80.55 約得 6.09 億股，兩者不一致（109.7M × 80.55 ≈ 88.4 億 USD，遠低於 490.6 億）。本報告不採用 sharesOutstanding，規模以 netAssets 為準。

## Valuation（基金適用：費用率與報酬相對估值）
- P/E：trailing EPS -12.586 USD、forward EPS -0.02 USD，forwardPE -4017，屬基金分配與淨值變動混計的無意義數值，判定 n/a。
- EV/EBITDA、P/FCF、P/S：不適用於基金，判定 n/a。
- 費用率 netExpenseRatio：0.15%。依 iShares 長天期公債 ETF 同類產品常見水準屬偏低，但本次未取得同類基金 median 資料，以下「同類中位數」為估計值，僅供參考。
- Beta（beta3Year）：2.28，為 3 年 Beta。數值偏高，代表相對市場的報酬波動與方向敏感度大，但此 Beta 的參考指數定義未在工具中揭露，須謹慎解讀。
- 估值結論：以費用率與 NAV 折溢價看，交易成本與定價結構正常；但以價格位置與長期報酬看，長天期美債在近年利率環境中仍處於弱勢區間。

## Key catalysts
- 下次財報：不適用。earnings_dates 工具呼叫失敗（yfinance 連線遭代理 403 拒絕），無法取得資料，判定為資料缺口。
- 基金面催化劑：
  - 美國公債殖利率走勢，特別是 20 年以上端點（TLT 為存續期間長的債券，價格對殖利率變動高度敏感）。
  - 聯準會政策路徑與長債期限溢酬變化。
  - 財政赤字與公債發行量（供給面）相關消息。
  - 配息與指數再平衡（月配息節奏與指數成分更新）。
- 工具未提供近期指引（guidance），本節無法引用公司級資訊。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 基金規模 netAssets（B USD） | 49.06 | n/a（無歷史序列） | n/a | 規模大、流動性足，屬大型 ETF |
| 費用率 netExpenseRatio | 0.15% | n/a | 約 0.15%–0.20%（估計） | 偏低，成本合理 |
| 價格 / NAV（USD） | 80.34 / 80.55 | n/a | 折溢價 ±0.5% 內（估計） | 折價 -0.26%，正常 |
| 52 週區間（USD） | 76.43 – 90.86 | 52 週變動 -8.04% | n/a | 接近 52 週低檔附近，弱勢 |
| 年初至今 YTD 報酬 | -2.89% | n/a | n/a | 負報酬 |
| 3 年平均年化報酬 | -2.67% | n/a | n/a | 長期偏弱 |
| 5 年平均年化報酬 | -8.48% | n/a | n/a | 長期明顯承壓 |
| 趨勢位置（vs 50d / 200d MA） | 80.34 vs 80.74 / 83.35 | n/a | n/a | 價格低於兩線，偏弱 |
| 配息收益率（trailing） | 2.68%（2.152 USD） | n/a | n/a | 與 yield 欄位 4.8% 不一致，待核對 |
| 3 年 Beta | 2.28 | n/a | n/a | 波動敏感度高 |
| 平均日成交量（3 個月） | 約 4,152 萬股 | n/a | n/a | 流動性充足 |
| 存續期間 duration | n/a（工具未提供） | n/a | 長天期公債約 15–17 年（經驗估計） | 資料缺口 |
| 持股集中度 / 資金流 | n/a | n/a | n/a | 資料缺口 |
| P/E、EV/EBITDA、P/FCF | n/a | n/a | n/a | 不適用於基金 |

## Red flags
- 存續期間（duration）與持股結構工具未提供，利率風險無法量化，需由下游引用外部數據補充。
- 報價異常：bid 82.92 / ask 82.97 與 last 80.34 相差約 3%，交易前須以即時報價確認。
- 股本資料不一致：sharesOutstanding 109.7M 與 netAssets / NAV 推算的約 6.09 億股不符，規模以 netAssets 為準。
- 殖利率資料不一致：yield 4.8% 與 trailingAnnualDividendYield 2.68% 差距大，未查明來源。
- 長期報酬持續為負：3 年平均 -2.67%、5 年平均 -8.48%，價格距 ATH 179.7 USD 仍遠，長天期債券的結構性下行壓力需納入考量。
- 價格低於 50 日與 200 日均線，中期趨勢偏弱。
- Beta 2.28 偏高，對權益或總體風險情境的敏感度高。
- 資料時點：最新價為 2026-12-18 收盤（regularMarketTime 對應週五 16:00 ET），2026-12-20 為週日，市場休市；快取時間 2026-12-20 12:02 UTC，無超出 DATE 的資料。
- 工具缺口：earnings_dates、fund flows、holders、insider 等端點因代理網路限制（Yahoo 相關主機 HTTP 403）未能取得，本報告相關段落皆標示為資料缺口。

FUNDAMENTALS REPORT COMPLETE
