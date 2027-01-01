# Fundamentals — SH (ProShares Short S&P500) as of 2027-01-02

## Executive summary
SH 為 -1x 每日重設的反向 S&P 500 ETF，屬交易型避險工具而非一般營運公司，傳統財務報表（營收、獲利、資產負債表、現金流量表）在 yfinance 均為 DATA_UNAVAILABLE，本報告改以基金結構、費用率、淨資產規模（AUM）、價格與淨值關係及技術面數據作為評估基礎。最新可得資料為 2026-12-31 收盤（價格 33.98 USD，淨值 33.9571 USD，溢價約 +0.06%），費用率 0.88%，淨資產約 9.25 億 USD（924.65M USD），規模偏小。基金財務健全度不適用一般估值指標；其價值在於反向避險功能，而非估值吸引力，且長期持有受每日重設的波動耗損（volatility decay）影響，不適合作為長期持有標的。本報告不提供交易建議。

## Fund structure and mechanics
- 基金類型：ETF（NYSEArca，代號 SH），發行機構 ProShares，基金成立日 2006-06-19，非分散化（non-diversified）基金。
- 目標：提供標的指數（S&P 500）每日報酬的 -1 倍（inverse, daily target）。基金說明指出，正常情況下至少 80% 總資產以反向暴露的指數成分或具類似經濟特性之工具持有（多為指數期貨與交換契約等衍生性工具）。
- 每日重設（daily reset）：報酬以「單日」為基準重設，多日持有的報酬不等於指數多日報酬的 -1 倍。在指數波動大、來回震盪的盤勢中，複利效應造成 volatility decay，即使指數區間持平，SH 仍可能出現淨值損耗；反之在持續單邊下跌時，複利可放大報酬。
- beta3Year 為 -0.92（yfinance 提供），與標的指數呈反向高度相關，符合結構定位。
- 費用與成本：netExpenseRatio 0.88%（年化）。另有衍生性工具展期（roll）與交換成本，為隱含成本，yfinance 無數據，標示為 n/a。

## Revenue & profitability (不適用 / DATA_UNAVAILABLE)
- yfinance financials 回傳空陣列（[]），無營收、毛利、營業利益、淨利等損益表資料。
- 基金無營運獲利概念，本節以「淨資產規模與報酬」替代：
  - 年初至今報酬（ytdReturn）：-3.93%
  - 近三個月報酬（trailingThreeMonthReturns）：+5.21%
  - 三年平均年化報酬（threeYearAverageReturn）：-9.54%
  - 五年平均年化報酬（fiveYearAverageReturn）：-5.70%
  - 12 個月價格報酬（mom_12m，由 ta 計算）：-4.98%
- 上述長期平均負報酬反映 S&P 500 長期上漲的背景，SH 作為避險工具持續出現報酬拖累，屬預期中的結構性損耗，而非基金營運失敗。

## Cashflow & balance sheet (不適用 / DATA_UNAVAILABLE)
- yfinance balance_sheet、quarterly_bs、cashflow 均為空陣列（[]），無資產負債表與現金流量表數據。
- 基金層面無負債比、流動比率、自由現金流概念；衍生性工具部位的保證金與名目暴露（notional exposure）未於可用資料中揭露，標示為 DATA_UNAVAILABLE。
- 可得規模指標：
  - 淨資產（netAssets / totalAssets）：約 924.65M USD（即 0.92B USD）
  - 規模解讀：以單一反向 ETF 而言屬中小型規模，流動性與清算風險需留意，但須以實際申購贖回與折溢價資料確認，目前僅有單一時點快照。

## Capital allocation & insider signal
- 分配（distribution）：yfinance 回報 dividendYield 3.76%、yield 0.0376。反向指數基金通常不以股息為主要報酬來源，此數值可能為近期配息或資料來源口徑差異，未能從可用資料驗證，標示為待確認。
- 申購贖回與資金流向（fund flows）：DATA_UNAVAILABLE，無法判斷近期資金是淨流入或淨流出。
- 規模歷史趨勢（AUM trend）：DATA_UNAVAILABLE，僅有單一時點淨資產 924.65M USD，無法判斷 AUM 的方向。
- 持股機構（major_holders、inst_holders）：DATA_UNAVAILABLE（yfinance 回傳空陣列）。
- 內部人交易（insider）：不適用，ETF 無內部人交易申報，yfinance 回傳空陣列。
- 成交量訊號：
  - 最新交易日成交量 7,042,760 股，近 10 日平均 5,337,290 股，近 3 個月平均 9,578,176 股。
  - 當日量約為 10 日均量的 1.32 倍，但低於 3 個月均量，屬於中性偏平。
  - 流動性指標：bidSize 331,100 與 askSize 154,600 顯示盤中買賣報價深度不對稱，但因 bid/ask 於快照中為 0，僅供參考。

## Valuation
- P/E、EV/EBITDA、P/FCF、P/S：不適用（ETF 無獲利與營收），標示為 n/a。
- 價格與淨值關係（premium/discount）：
  - 價格 33.98 USD，淨值 navPrice 33.9571 USD，溢價約 +0.06%，折溢價幅度極小，交易價格與淨值基本一致。
- 技術估值參考（ta snapshot，as_of 2026-12-31）：
  - 收盤 33.98；MA20 34.265（價格低於 MA20 約 -0.83%）；MA50 33.701（價格高於 MA50 約 +0.83%）；MA200 33.629（價格高於 MA200 約 +1.04%）。
  - RSI14 50.17（中性）；MACD -0.092，Signal 0.060，Histogram -0.152（動能偏弱）。
  - 布林通道 %B 0.418，位於中軌與下軌之間偏中段。
  - ATR14 0.522（約為價格的 1.5%）。
  - 20 日年化波動率 21.6%。
  - 距 52 週高點 39.20 為 -13.32%；距 52 週低點 31.64 為 +7.40%。
- 資料品質注意：allTimeHigh 843.52 明顯為未調整（分割前）歷史價格，不應用於估值比較，本報告忽略。
- 同類基準（sector median）：不適用，無合理同業中位數估計，標示為 n/a。

## Key catalysts
- 下一次財報（earnings）：不適用，earnings_dates 回傳錯誤（yfinance 連線 403），標示為 DATA_UNAVAILABLE。
- 基金層面催化因子：
  - 標的 S&P 500 的波動與方向（直接決定 SH 的每日報酬方向）。
  - 衍生性工具展期成本與利率環境（影響隱含成本）。
  - 基金規模變化與申購贖回流向（目前 DATA_UNAVAILABLE）。
  - 若發行商公告費用率、配息政策或結構調整，需再行追蹤。
- 資料時點說明：本報告所有數據均為 2026-12-31 收盤快照（cached_at 2027-01-01），早於分析日 2027-01-02，未見超出分析日之資料。
- 跨資產參照（非本報告核心）：同一快照中 SPY 價格為 765.975 USD（前收 769.60），當日約 -0.47%，而 SH 快照顯示 +0.98%，兩者方向與 -1x 關係不一致，推測為不同資料源的時間戳或快照時點差異，未經驗證，不作為結論依據，建議下游以同時點價格重新核對。

## Metrics table
| Metric | Latest（2026-12-31 快照） | YoY / 期間比較 | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 價格（USD） | 33.98 | 52 週區間 31.64 – 39.20 | n/a | 中性 |
| 淨值 NAV（USD） | 33.9571 | n/a | n/a | 資料一致 |
| 溢價 / 折價 | +0.06% | n/a | n/a | 正常 |
| 費用率（net expense ratio） | 0.88% | n/a | n/a（同類反向 ETF 估計區間需另行查核） | 偏高但屬市場常態 |
| 淨資產 AUM（M USD） | 924.65 | DATA_UNAVAILABLE | n/a | 中小型規模，需留意流動性 |
| 年初至今報酬（YTD） | -3.93% | n/a | n/a | 反向基金，屬結構性表現 |
| 近 3 個月報酬 | +5.21% | n/a | n/a | 反映近期指數偏弱 |
| 3 年平均年化報酬 | -9.54% | n/a | n/a | 長期結構性損耗 |
| 5 年平均年化報酬 | -5.70% | n/a | n/a | 長期結構性損耗 |
| beta（3Y） | -0.92 | n/a | n/a | 符合反向結構 |
| 殖利率（yield） | 3.76%（待確認） | n/a | n/a | 資料待驗證 |
| RSI14 | 50.17 | n/a | n/a | 中性 |
| MACD histogram | -0.152 | n/a | n/a | 動能偏弱 |
| 價格 vs MA200 | +1.04% | n/a | n/a | 略高於長期均線 |
| 20 日年化波動率 | 21.6% | n/a | n/a | 中等 |
| 當日成交量 / 10 日均量 | 7.04M / 5.34M（約 1.32 倍） | 3 個月均量 9.58M | n/a | 中性 |
| 申購贖回 / 資金流向 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 財務報表（損益 / 資產負債 / 現金流） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 不適用於 ETF |
| 內部人交易 | 不適用 | 不適用 | n/a | 不適用 |
| 下次財報 | DATA_UNAVAILABLE | n/a | n/a | 不適用 |

## Red flags
- 每日重設結構：長期持有的報酬不等於指數報酬的 -1 倍，盤整或高波動期間存在明顯的 volatility decay，不適合作為長期部位的替代品。
- 財務報表與資金流向全面缺失（yfinance 403 連線限制），無法評估 AUM 趨勢、申購贖回與規模穩定性，僅能依單點快照判斷。
- 淨資產約 9.25 億 USD，規模偏小，在市場劇烈波動時可能面臨流動性或折溢價擴大風險（目前折溢價僅 +0.06%，屬正常）。
- 費用率 0.88% 加上衍生性工具展期成本，長期拖累顯著（3 年平均年化 -9.54%）。
- 配息殖利率 3.76% 與反向基金結構不符，資料來源可靠性未經確認。
- 快照中 SH 與 SPY 當日方向不一致，資料時間戳可能不同步，建議下游核對後再使用。
- allTimeHigh 為未調整歷史價格，若其他模組直接引用會造成估值錯誤。

FUNDAMENTALS REPORT COMPLETE
