# Fundamentals — GLD as of 2026-12-06

> 標的性質：SPDR Gold Shares（NYSE Arca，`quoteType`=ETF，`legalType`=Exchange Traded Fund，發行人 State Street Investment Management）。本信託持有實體金條，不是一般公司，因此不分析營收、利潤率、盈餘或內部人交易，改以費用率、規模（AUM）、NAV 溢價折價、價格結構與資金流代理指標評估。
>
> 資料時點說明：`info` 與 `fast_info` 皆取自快取（info `cached_at` 2026-12-06T02:50 UTC；fast_info `cached_at` 2026-12-06T02:47 UTC）。`regularMarketTime` 換算為 2026-12-04 21:00 UTC（即 12/4 收盤），早於分析基準日 2026-12-06，無資料超出 as-of 日期。`postMarketTime` 為 2026-12-05 00:59 UTC，亦早於基準日。
>
> 資料缺口：本次執行時 Yahoo Finance 端點經代理被拒（HTTP 403），`earnings_dates`、`major_holders`、`inst_holders`、`insider`、`financials`、`balance_sheet`、`cashflow` 及 `ta` 皆回傳空值或錯誤，`fast_info` 也僅由 cnyes 來源補上部分欄位。下列所有數字均來自快取的 `info` 與 `fast_info`，無法做歷史 AUM 序列與資金流的完整驗證。

## Executive summary
GLD 為實體黃金現貨信託，費用率 0.40%（`netExpenseRatio`），不配息，本身沒有財務報表型的健康度問題，主要風險在於金價本身。截至 12/4 收盤，股價 346.91 USD，較 52 週高點 509.7 USD 低 31.9%，較 200 日均線 400.21 USD 低 13.3%，YTD 報酬 -15.51%，而當日溢價約 +1.64%（相對 NAV 341.30 USD）。估值面以 NAV 溢價為主要參考，溢價偏低且接近中性，但價格結構偏弱，資金流與持有人結構因資料缺口無法驗證。

## Revenue & profitability（規模與費用）
ETF 無營收與獲利率。以下為可用的規模與成本指標：

- **總資產 / 淨資產（AUM）**：`totalAssets` = 1,212.22 億 USD（約 121.22 B USD）；`netAssets` = 121.22 B USD，兩者一致。換算單位：121.22 B USD = 1,212.2 億美元（以 USD 表示，不混用億）。
- **AUM 趨勢**：資料源僅提供單一時點快照，無歷史 AUM 序列，故 AUM 的 YoY 與 CAGR 為 **n/a**。可用的替代指標是價格報酬：52 週 -9.99%（`fiftyTwoWeekChangePercent`），三個月 -20.02%（`trailingThreeMonthReturns`），YTD -15.51%（`ytdReturn`）。
- **歷史報酬**：3 年平均年化報酬 +22.69%（`threeYearAverageReturn`），5 年平均年化 +15.80%（`fiveYearAverageReturn`）。近期大幅回落，與長期區間相比屬於明顯落後。
- **費用率**：`netExpenseRatio` = 0.40%。以 AUM 估算，年化費用約 4.85 億 USD（121.22 B × 0.4%，約 485 M USD），此為發行人收取之規模化成本，會持續侵蝕持有人的實際報酬。
- **成本基礎與 NAV 會計**：`epsTrailingTwelveMonths` = -9.394 USD，屬信託會計（費用支出後的淨虧損），並非企業盈餘，不應與 P/E 概念混用。

## Cashflow & balance sheet（信託資產結構與流動性）
- **現金流**：GLD 不配息（`trailingAnnualDividendRate` = 0.0，`yield` = 0.0），無股息覆蓋率問題。信託不負債、不做槓桿，財務報表型指標（FCF、current ratio、net debt）均不適用，標記為 n/a。
- **資產組成**：信託資產主要為實體金條，依 `info.longBusinessSummary`，信託以金條形式持有，為追蹤金價的 "cost-effective" 持有工具。實際保管機構與金條持有量於本次快取資料中未提供，標記為 n/a。
- **NAV 與市價**：`navPrice` = 341.30328 USD；收盤價 346.91 USD（`regularMarketPrice`），溢價 = 346.91 / 341.30 − 1 ≈ **+1.64%**。溢價為正，表示市場報價略高於每股淨值，常見於買盤強勁或申贖機制暫時受限的時段，但幅度不大。
- **盤中與流動性**：當日成交量 12,868,755 股，10 日平均 12,344,990 股，3 個月平均 9,404,531 股。當日量較 3 個月平均高約 36.8%，屬放量。當日價格區間 340.01–347.185，當日漲幅 +1.19%（`regularMarketChangePercent`）。
- **Bid / Ask**：347.00 / 347.08，價差約 0.08 USD（約 0.02%），流動性充足。

## Capital allocation & insider signal（資金流與持有人結構）
- **申贖與資金流**：本次無法取得官方 creation/redemption 或每日資金流資料。`sharesOutstanding` 欄位為 260.3M 股，但與 `netAssets` ÷ `navPrice` 推算出的約 355.2M 股不一致（見紅旗），因此無法從股數變化推論資金流方向。資金流標記為 **n/a**。
- **持有人集中度**：`major_holders` 與 `inst_holders` 皆回傳空陣列，無法評估機構持股比重與前幾大持有人的集中度，標記為 **n/a**。
- **內部人交易**：ETF 無內部人（`companyOfficers` 與 `executiveTeam` 皆為空），`insider` 亦無資料，內部人信號不適用。
- **資本配置**：信託不回購、不配息、不再投資，故無 capex、buyback 項目。發行人費用為唯一的持續性「資本流出」。

## Valuation（估值參考）
ETF 不適用 P/E、EV/EBITDA、P/FCF、P/S 等公司估值指標，以下替代指標：

- **NAV 溢價 / 折價**：+1.64%（見上）。在 ETF 中屬小幅溢價，無明顯折價或過度溢價信號。
- **P/B（`priceToBook`）**：2.04，但 `bookValue` = 170.017 USD 與 NAV 341.30 USD 明顯不一致。原因推測為信託以金條成本或較低者計價的會計基準（屬會計慣例，非市場估值），因此 P/B 不具可比性，不採用。
- **Beta（3 年）**：0.53（`beta3Year`），相對大盤的系統性波動偏低，與金價和實質利率的相關性較高，此為對 GLD 價格風險的參考，而非估值指標。
- **價格結構**：
  - 距 52 週高點 -31.94%（高點 509.7 USD，為 `allTimeHigh`，即歷史高點）
  - 距 52 週低點 +10.49%（低點 313.96 USD）
  - 距 50 日均線 -4.65%（均線 363.84 USD）
  - 距 200 日均線 -13.32%（均線 400.21 USD）
  - 股價位於 50 日與 200 日均線之下，且 50 日均線位於 200 日之下，屬空頭排列的中期弱勢結構。
- **同類比較**：黃金現貨 ETF 的費用率中位數估計約 0.2%–0.4%（估計值，非來自工具），GLD 的 0.40% 位於同類偏高端。

## Key catalysts
- **財報 / 盈餘事件**：不適用。`earnings_dates` 因代理 403 無法取得，且 ETF 無盈餘公告。
- **費用與規模**：發行人費用率 0.40% 為固定成本，不具催化性；AUM 變動主要受金價與資金流影響。
- **價格驅動因素（外部，非本次工具輸出）**：金價走勢、美元與實質利率、央行黃金購買、地緣政治避險需求，這些為黃金 ETF 的主要驅動，但本次分析未取得對應的量化資料，僅列為框架性提醒。
- **近期價格事件**：12/4 收盤放量上漲 +1.19%，溢價由折轉正，短期盤中動能偏向反彈，但仍位於 50 與 200 日均線下方，需與技術面與宏觀報告交叉比對。

## Metrics table
單位：AUM 與市值為 USD，以 B（十億美元）表示；價格為 USD；成交量為股數（M = 百萬股）。

| Metric | Latest（USD / 股數） | YoY / 區間 | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 總資產 AUM（B USD） | 121.22 | n/a（無歷史序列） | n/a | 規模大，流動性充足 |
| 淨資產 netAssets（B USD） | 121.22 | n/a | n/a | 與 totalAssets 一致 |
| 費用率 netExpenseRatio | 0.40% | 不適用 | 約 0.2%–0.4%（估計） | 偏高端，成本侵蝕明顯 |
| 年化費用（B USD，估算） | 約 0.485 | n/a | n/a | 由 AUM × 費用率推算 |
| 股價 regularMarketPrice（USD） | 346.91 | 52 週 -9.99%；YTD -15.51% | n/a | 弱勢 |
| NAV navPrice（USD） | 341.30 | n/a | n/a | 與市價接近 |
| NAV 溢價 / 折價 | +1.64% | n/a | 約 0%（估計） | 小幅溢價，中性 |
| 距 52 週高點 | -31.94%（高 509.70） | n/a | n/a | 大幅回落 |
| 距 52 週低點 | +10.49%（低 313.96） | n/a | n/a | 接近年內低點區 |
| 距 50 日均線 | -4.65%（均線 363.84） | n/a | n/a | 短期偏弱 |
| 距 200 日均線 | -13.32%（均線 400.21） | n/a | n/a | 中期空頭結構 |
| 3 個月報酬 | -20.02% | n/a | n/a | 近期明顯弱勢 |
| 3 年平均年化報酬 | +22.69% | n/a | n/a | 長期報酬強 |
| 5 年平均年化報酬 | +15.80% | n/a | n/a | 長期報酬強 |
| Beta（3 年） | 0.53 | n/a | 約 0.5–1.0（估計，黃金 ETF 常見區間） | 相對大盤波動低 |
| 當日成交量（M 股） | 12.87 | 較 3 個月均量 +36.8%（均量 9.40） | n/a | 放量 |
| 10 日均量（M 股） | 12.34 | n/a | n/a | 近期交投活絡 |
| Bid–Ask 價差 | 0.08 USD（約 0.02%） | n/a | n/a | 流動性佳 |
| 股利 / 殖利率 | 0.0% | n/a | 0%（同類黃金 ETF 不配息） | 符合預期 |
| 持有人集中度 / 機構持股 | n/a | n/a | n/a | 資料缺口 |
| 內部人交易 | n/a（ETF 無內部人） | n/a | n/a | 不適用 |
| 申贖 / 資金流 | n/a | n/a | n/a | 資料缺口 |
| 財報 / 下次盈餘日 | n/a | n/a | n/a | 不適用 |

## Red flags
- **資料缺口**：Yahoo Finance 端點被代理拒絕（403），持有人、機構持股、資金流、歷史 AUM、盈餘日期與技術指標均無法取得。本報告對這些項目皆標記為 n/a，不做推論。
- **股數與 NAV 不一致**：`sharesOutstanding` = 260.3M 股，乘以 `navPrice` 得約 88.84 B USD，但 `netAssets` = 121.22 B USD，兩者差距約 32 B USD。若以 `netAssets` ÷ `navPrice` 反推則約 355.2M 股。`sharesOutstanding` 可能為過期欄位，需以發行人官方數據或其他來源核對，在確認前不應用股數推論資金流。
- **P/B 與 NAV 不一致**：`bookValue` 170.017 USD 遠低於 NAV 341.30 USD，priceToBook 的 2.04 倍不具市場估值意義，勿將其解讀為溢價過高。
- **EPS 為信託會計數字**：`epsTrailingTwelveMonths` = -9.394 USD 不代表經營虧損，不可與公司 EPS 比較。
- **價格結構偏弱**：股價低於 50 日（-4.65%）與 200 日（-13.32%）均線，3 個月報酬 -20.02%，距歷史高點 509.7 USD 回落 31.94%。
- **費用率偏高**：0.40% 在黃金 ETF 中屬偏高，長期持有成本明顯。
- **單日放量**：當日量較 3 個月均量高約 36.8%，短期波動風險提高，但單日資料不足以判定趨勢。
- **未驗證的催化因素**：金價與宏觀變數的量化資料未納入本次工具輸出，相關判斷需由其他分析師補充。

FUNDAMENTALS REPORT COMPLETE
