# Fundamentals — TLT as of 2026-12-05

（本報告為 ETF，非公司；資料時點：yfinance info 快取 2026-12-04 14:44 UTC，即美東 2026-12-04 約 09:44 盤中。未見晚於 DATE 的資料。）

## Executive summary
TLT 為追蹤「剩餘年期超過 20 年之美國公債指數」的 iShares ETF，AUM 約 49.06B USD，expense ratio 0.15%，屬純利率風險工具，不適用公司財務健康度分析。盤中價 80.54 USD 位於 52 週低點（76.43）上方約 5.4%，較 200 日均線（83.81）低約 3.9%，價格與利率走勢高度反向，本身不存在「估值便宜或昂貴」的傳統指標可用。多數 ETF 專屬資料（持倉集中度、effective duration、資金流向、AUM 歷史）工具未提供，以 DATA_UNAVAILABLE 標示。

## Fund profile 與利率敏感度
- 基金: iShares 20+ Year Treasury Bond ETF（TLT），fund family iShares，類別 Long Government，交易所 NasdaqGM，成立日 2002-07-22（由 fundInceptionDate 換算）。
- 指數定義（依 longBusinessSummary）: 美國公債，剩餘年期 >20 年，面額至少 0.3B USD，排除 Fed 持有部分。基金至少 80% 資產投資於指數成分、至少 90% 資產投資於美國公債。
- 持倉集中度: DATA_UNAVAILABLE。inst_holders 回傳空陣列，major_holders 工具報錯（proxy 拒絕 finance.yahoo.com / query2 連線，HTTP 403）。以指數結構而言，單一發行人（美國政府）集中度為 100%，個別債券權重未提供。
- Effective duration: DATA_UNAVAILABLE。工具輸出未含 effective duration、modified duration 或 convexity。依指數定義（剩餘年期 >20 年）可定性為長天期、利率敏感度高，但不以數字代替。
- beta3Year: 2.28（工具原始值）。對一檔長天期公債 ETF 而言，此數值相對於一般認知偏高，且依賴計算基準（此欄位未註明基準指數），僅列為原始資料，不作為風險判斷依據。

## Revenue & profitability（ETF 不適用）
- 不適用。營收、毛利、營業利益、淨利、ROE、ROIC 對 ETF 無意義，本節無數字。
- 基金層級對應指標: trailing dividend（配息）與 yield 見「Capital allocation」段；總報酬見「Valuation / 績效」段。
- trailingEpsTTM -12.586 與 forwardPE -4027 為 NAV 會計或資料來源產生的非經濟意義數值，不採用，標示 n/a。

## Cashflow & balance sheet（ETF 不適用）
- 不適用。基金無負債融資、無自有資本結構。
- 資產端即為標的債券本身，流動性以日均量與 AUM 衡量（見下）。
- 原始欄位 bookValue 148.865、priceToBook 0.541 與 navPrice 79.848 互相不一致（bookValue 約為 NAV 的 1.86 倍），不採用，標示 n/a。

## Capital allocation & insider signal
- 配息: trailingAnnualDividendRate 2.152 USD，trailing yield 約 2.69%（2.152 ÷ 79.87）。另一欄位 yield 為 0.048（即 4.8%），與 dividendYield 4.8 一致，但與 trailing yield 不一致，應為前瞻配息率或其他定義，工具未註明，無法核實。dividendDate 為 2017-06-07，屬過期資料，不可作為近期配息日依據。
- 費用率: netExpenseRatio 0.15%。以 AUM 約 49.06B USD 推算，年化費用規模約 0.074B USD（僅為量級換算，非工具輸出）。
- 申購贖回與資金流向: DATA_UNAVAILABLE。工具未提供 fund flow、creation/redemption 或 shares outstanding 歷史。
- sharesOutstanding 欄位為 109.7M，與 AUM ÷ NAV 推算約 614M 股（49.06B ÷ 79.848）明顯不符，判定為資料錯誤或過期，不採用。
- Insider: n/a（ETF 無內部人交易概念）。

## Valuation（ETF 適用版）
- 價格與 NAV: 盤中 regularMarketPrice 80.54 USD，navPrice 79.848 USD，溢價約 0.87%。NAV 為前一交易日計算值，溢價數字需配合盤中時點解讀，不可視為確定的套利機會。
- 前一收盤: 79.87 USD（fast_info previous_close 與 last_price 皆為此值，來源為快取的 cnyes feed）。盤中漲跌 +0.67 USD（+0.84%）。
- 日內區間: 開 80.285、低 80.24、高 80.545。
- 報酬（工具提供）: YTD -2.89%；trailing 3 個月 -0.52%；1 年 -9.41%；3 年年化平均 -0.78%；5 年年化平均 -8.85%。
- 技術位置（工具提供）: 50 日均線 80.04（現價高於約 0.6%）；200 日均線 83.81（現價低於約 3.9%）；52 週區間 76.43–90.86；歷史最高 179.7（allTimeHigh）、歷史最低 76.43（與 52 週低點相同，即現價接近歷史低點區）。
- 流動性: averageVolume（3 個月與 10 日均）約 4,200 萬股；盤中 volume 448 萬股（截至快照時點）。以價格換算日均成交金額約 3.4B USD（估算，非工具輸出）。
- EV/EBITDA、P/E、P/FCF、P/S 與產業中位數比較: n/a（ETF 不適用）。
- 結論性質: 本基金不存在可比的基本面估值。價格主要由美國長天期公債殖利率決定，「便宜或昂貴」需以殖利率情境判斷，超出本報告工具範圍。

## Key catalysts
- 下一次「財報」: n/a（ETF 無財報）。earnings_dates 工具因 proxy 連線被拒（HTTP 403）未取得資料，且對本標的無意義。
- 總體事件（非工具提供，僅列為分析框架，不含數值）: 美國公債殖利率走勢、Fed 利率政策與長端殖利率、美國財政與公債發行（期限結構）、通膨數據。這些事件會直接影響 TLT 淨值。
- 指數成分調整: 指數每月再平衡，成分債券隨剩餘年期變化會進出 20 年以上門檻，屬結構性因素，工具未提供調整時點。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 價格（盤中，USD） | 80.54 | 1Y -9.41% | n/a | 位於 52 週低點上方 5.4%，低於 200DMA 約 3.9% |
| 前一收盤（USD） | 79.87 | n/a | n/a | 作為盤中漲跌基準 |
| NAV（USD） | 79.848 | n/a | n/a | 溢價約 0.87%，需以時點解讀 |
| AUM（B USD） | 49.06B USD | n/a（僅單一快照，無歷史） | n/a | 規模大，流動性佳；AUM 趨勢 DATA_UNAVAILABLE |
| Expense ratio | 0.15% | n/a | n/a（工具未提供同類中位數） | 費用率偏低 |
| Trailing yield | 2.69% | n/a | n/a | 依配息 2.152 USD 計算 |
| 另一 yield 欄位 | 4.8% | n/a | n/a | 定義不明，未採用，需核實 |
| YTD return | -2.89% | n/a | n/a | 年內表現偏弱 |
| 3Y 年化平均報酬 | -0.78% | n/a | n/a | 中期表現偏弱 |
| 5Y 年化平均報酬 | -8.85% | n/a | n/a | 長期表現明顯為負，反映利率上升環境 |
| Beta（3Y） | 2.28 | n/a | n/a | 工具原始值，基準未註明，待核實 |
| 日均成交量（股） | 約 4,200 萬 | n/a | n/a | 流動性佳 |
| Effective duration | DATA_UNAVAILABLE | n/a | n/a | 工具未提供 |
| 持倉集中度（前十大） | DATA_UNAVAILABLE | n/a | n/a | 持倉資料工具未提供 |
| Fund flows | DATA_UNAVAILABLE | n/a | n/a | 工具未提供 |
| P/E、EV/EBITDA、P/FCF、P/S | n/a | n/a | n/a | ETF 不適用 |
| 營收、毛利、淨利、ROE、ROIC | n/a | n/a | n/a | ETF 不適用 |
| Insider 交易 | n/a | n/a | n/a | ETF 不適用 |

## Red flags
- 利率風險集中: 基金為長天期美國公債組合，對殖利率上升高度敏感，5 年年化平均報酬 -8.85%，顯示長期持有者的本金損失歷史。effective duration 工具未提供，無法量化單位利率變動的價格衝擊。
- 價格仍低於 200 日均線（約 -3.9%），YTD -2.89%，1 年 -9.41%，趨勢偏弱；但價格距 52 週低點僅約 5.4%，接近歷史低點區。
- 資料一致性問題（需核實，勿直接引用）:
  - sharesOutstanding 109.7M 與 AUM ÷ NAV 推算約 614M 股不符。
  - bid 82.92 / ask 82.97 與盤中價 80.54 相差約 3%，報價不可靠，bidSize 1 / askSize 17 亦不合理。
  - 兩個 yield 欄位（2.69% 與 4.8%）定義不同且未註明。
  - dividendDate 為 2017 年，屬過期欄位。
  - fast_info 的 last_price 與 previous_close 皆為 79.87（快取 cnyes feed），與 info 的盤中價 80.54 不同步，應以 info 的時點為準並註明。
  - beta3Year 2.28 對長天期公債 ETF 偏高，基準未註明。
- 資料缺口: 持倉、duration、資金流、AUM 歷史、財報日（不適用）等工具未提供，proxy 拒絕 Yahoo 部分端點（finance.yahoo.com、query2、guce、fc），導致 major_holders、earnings_dates 與 fast_info 的完整欄位取得失敗。
- 本報告不含交易建議，僅提供基金層級事實與資料品質註記，交易判斷由 trader 負責。

FUNDAMENTALS REPORT COMPLETE
