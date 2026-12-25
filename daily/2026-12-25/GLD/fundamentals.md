# Fundamentals — GLD as of 2026-12-25

## Executive summary
GLD 是 SPDR Gold Shares 實體黃金信託 ETF，沒有營收、利潤或股東權益等公司型財務指標，因此財務健康度以基金規模（net assets 約 121.2B USD）、費用率（0.40%）與淨值溢價（約 +1.0%）衡量。價格 331.31 USD 位於 50 日均線（352.54）與 200 日均線（391.30）之下，年初至今報酬 -15.51%，52 週區間 313.96–509.7 USD，估值面僅反映黃金現貨與溢價/折價，無本益比可比。本報告所有財務報表、財報日與內部人資料因 yfinance 連線被擋而缺失，結論僅依現有快取資料。

## Revenue & profitability
- 本標的為信託，無營收、毛利、營業利益或淨利概念。yfinance `financials` 回傳空陣列，`info.epsTrailingTwelveMonths` 為 -9.394，但對信託型 ETF 不具可比意義，標示為 n/a（不作獲利判斷）。
- 基金績效代理指標（yfinance info）：3 年平均年報酬 20.11%、5 年平均年報酬 14.35%；3 個月報酬 -20.02%；52 週報酬 -20.50%；年初至今 -15.51%。
- 報酬來源完全是黃金現貨價格變動減去費用，不存在獲利能力趨勢。
- 無法計算 3–5 年 CAGR（無歷史 NAV 序列），n/a。

## Cashflow & balance sheet
- 現金流量表、資產負債表（年/季）全部回傳空陣列，FCF、FCF/NI、淨負債、流動比率、D/E 均為 n/a。
- 信託無負債結構：`totalAssets` 與 `netAssets` 皆為 121.22B USD，即資產幾乎全為實體黃金，負債項目不適用。
- 收益率為 0（`yield` 0.0，`trailingAnnualDividendRate` 0.0），不配息，無股利覆蓋率可算。
- 費用率 0.40%（`netExpenseRatio`），以 net assets 估算年化費用約 0.49B USD。

## Capital allocation & insider signal
- 資本配置不適用：信託不做資本支出與買回，申購/贖回由 Authorized Participant 以實體黃金進出。
- 基金規模：`netAssets` 121.22B USD；`averageDailyVolume3Month` 9.28M 股，`averageVolume10days` 7.63M 股，最近一日成交量 5.16M 股（10 日均量的約 68%）。規模與流動性仍屬大型 ETF 等級。
- 基金淨流量（fund flows）資料：n/a（工具未提供）。
- 內部人交易：ETF 不適用，依規格跳過（insider 回傳空陣列，且連線受阻）。
- 大股東/機構持有：依規格跳過（major_holders、inst_holders 回傳空陣列）。

## Valuation
- 本益比（trailing / forward）：n/a，信託無盈餘。
- EV/EBITDA、P/FCF、P/S：n/a，不適用。
- 淨值比：市價 331.31 相對 NAV 328.05（`navPrice`）為溢價約 +0.99%，屬正常小幅溢價範圍。
- yfinance `priceToBook` 1.95 與 `bookValue` 170.017 與 NAV 不一致（內部口徑問題），不採用，以 P/NAV 1.01 為準。
- 行業中位數：n/a（工具無同類 ETF 費用率或溢價中位數資料）。
- 技術位置（由 info 欄位計算）：價格較 50 日均線 -6.0%，較 200 日均線 -15.3%，距 52 週低點 +5.5%，距 52 週高點 -35.0%。
- 波動/系統性風險：`beta3Year` 0.53（相對大盤偏低，但對黃金價格本身的敏感度不在此指標內）。

## Key catalysts
- 下次財報日：n/a（信託無財報；earnings_dates 連線失敗）。
- 基金層級催化劑為黃金現貨價格、實質利率、美元指數與避險情緒（VIX）。本次因 WebSearch 工具不可用，未取得近期新聞與利率/美元資料，此部分標示為 DATA_UNAVAILABLE。
- 基金規模與淨值的變化主要來自申購/贖回流量，若流量數據缺失，無法判斷資金面方向。
- 資料時效：`regularMarketTime` 為 2026-12-23 21:00 UTC（即 12/23 收盤價），快取時間 2026-12-24 13:45 UTC；盤前 `preMarketPrice` 333.85（2026-12-24 盤前，屬 12/25 之前的資料，時間上晚於 12/23 收盤）。以 12/23 收盤 331.31 為準，12/24 盤前價僅供參考。

## Metrics table
單位：基金規模以 B USD 表示；價格以 USD 表示。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 收盤價（12/23） | 331.31 USD | 52 週 -20.50% | n/a | 弱勢，低於兩條均線 |
| 淨值 NAV | 328.05 USD | n/a | n/a | 市價溢價 +0.99%，正常 |
| 基金規模 net assets | 121.22B USD | n/a | n/a | 大型 ETF，規模穩定 |
| 費用率 expense ratio | 0.40% | n/a | n/a | 偏高，需同類比較 |
| 年初至今報酬 | -15.51% | n/a | n/a | 負報酬 |
| 3 個月報酬 | -20.02% | n/a | n/a | 負報酬 |
| 3 年平均年報酬 | 20.11% | n/a | n/a | 中長期強勁 |
| 5 年平均年報酬 | 14.35% | n/a | n/a | 中長期強勁 |
| 收益率 yield | 0.00% | n/a | n/a | 不配息，符合預期 |
| Beta（3 年） | 0.53 | n/a | n/a | 系統性風險偏低 |
| 50 日均線乖離 | -6.0% | n/a | n/a | 短期弱勢 |
| 200 日均線乖離 | -15.3% | n/a | n/a | 長期趨勢偏弱 |
| 日成交量 vs 10 日均量 | 5.16M vs 7.63M（-32%） | n/a | n/a | 量能萎縮 |
| P/E、EV/EBITDA、P/FCF | n/a | n/a | n/a | 不適用 |
| 基金淨流量 | n/a | n/a | n/a | DATA_UNAVAILABLE |

## Red flags
- 財務報表、現金流、財報日與基金流量全數缺失（yfinance 連線被擋），無法做完整財務驗證。
- `sharesOutstanding` 260.3M 股 × 市價 331.31 ≈ 86.2B USD，與 `netAssets` 121.22B USD 不一致；`netAssets` / NAV 反推約 369.5M 股，`sharesOutstanding` 疑似過時，不採用。
- `bookValue` 170.017 與 NAV 328.05 不一致，`priceToBook` 1.95 不可靠。
- 價格位於 50 日與 200 日均線之下，且 3 個月跌幅 -20%，趨勢轉弱；成交量較 10 日均量萎縮約 32%。
- 盤前價 333.85 屬 12/24 資料，非 12/25 收盤，不宜當作當日價格。
- 費用率 0.40% 為實體黃金 ETF 的既定成本，長期持有需與同類產品比較（本次無同類數據，n/a）。

FUNDAMENTALS REPORT COMPLETE
