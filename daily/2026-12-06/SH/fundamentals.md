# Fundamentals — SH as of 2026-12-06

## Executive summary
SH 是 ProShares Short S&P500（-1x 反向 ETF），不是公司，因此不適用營收、獲利、現金流、資產負債表與本益比分析；本報告改以基金規模（totalAssets $924.7M）、費用率（netExpenseRatio 0.88%）、折溢價（價格 34.07 對 NAV 34.062，溢價約 0.02%）與價格結構評估。基金流向與持倉/Swap 明細在可用工具中取不到（n/a），內部人交易不適用。結論：以 ETF 結構與流動性來看，交易與追蹤運作正常；「估值吸引力」在此不適用，唯一可量化的成本是 0.88% 年費率與每日重設造成的長期偏離風險。

## Revenue & profitability
不適用。SH 為基金，無營收、毛利、營業利益或淨利。yfinance 的 financials / quarterly_fin 工具未針對此類標的呼叫（會回傳公司財報），故未執行。
- 基金目標：longBusinessSummary 載明「inverse exposure to at least 80% of its total assets in components of the index or in instruments with similar economic characteristics」，即以反向報酬為目標的每日重設結構，指數為 S&P 500。
- 績效參考（info 欄位，為基金價格報酬而非營運指標）：ytdReturn -3.93%；trailingThreeMonthReturns +5.21%；threeYearAverageReturn -10.57%/年；fiveYearAverageReturn -6.68%/年；beta3Year -0.92。
- 因為 SH 追蹤的是「每日」-1x 報酬，多期間累積報酬會偏離指數累積報酬的 -1 倍，尤其在高波動區間。本報告未取得指數同期報酬資料，無法量化偏離幅度，標為 n/a。

## Cashflow & balance sheet
不適用於公司財務分析。基金層面對應項目：
- 基金淨資產（totalAssets / netAssets）：924,654,784 / 924,654,780 USD，即約 $924.7M。
- 費用率：netExpenseRatio 0.88%（年化，每年從基金資產內扣除）。
- 現價與 NAV：regularMarketPrice 34.07、navPrice 34.062，溢價約 +0.02%，折溢價極小。
- 收益率欄位：yield 0.0376 / dividendYield 3.76。此數值對反向 ETF 偏高且與基金性質不符，疑為資料源異常，需以官方分配紀錄核對，本報告不採用此值作判斷。
- 槓桿與 Swap/期貨持倉明細：工具未提供，n/a。

## Capital allocation & insider signal
- 內部人交易（insider）：工具回傳空陣列 []，ETF 無內部人概念，不適用。
- 機構持倉（inst_holders）與大股東（major_holders）：回傳空陣列 []，n/a。
- 基金流向（creation / redemption、每週淨申購贖回）：工具未提供，n/a。可用的代理指標為成交量：regularMarketVolume 14,719,213 股，相較 averageDailyVolume3Month 10,537,026 股約 1.40 倍，10 日平均 11,344,360 股，顯示近期交易活躍度高於 3 個月平均。
- 價差：bid 34.07 / ask 34.20，價差約 0.13（約 0.38%），相對 ETF 流動性屬一般水準。

## Valuation
ETF 不適用 P/E、EV/EBITDA、P/FCF、P/S 等公司估值指標（info 中 trailingPE、forwardPE 等欄位皆未提供）。改以價格結構與成本評估：
- 現價 34.07，前收 33.55，當日漲跌 +0.52（+1.55%）（常規盤，2026-12-04 收盤時間戳）。
- 50 日均線 32.90（現價高於約 +3.6%）；200 日均線 33.82（現價高於約 +0.7%）。現價位於兩條均線之上。
- 52 週區間 31.64 – 39.20，現價距低點 +7.7%，距高點 -13.1%。
- 基金規模小於 $1B，但日均量充足，交易層面無明顯流動性疑慮。
- 注意：info.allTimeHigh = 843.52 與 52 週高點 39.20 明顯不一致，疑為未還原分割的歷史資料，不採用。
- 同類別比較（Trading--Inverse Equity）之同業中位數：n/a（工具未提供）。

## Key catalysts
- 下次財報：不適用（基金無財報）。earnings_dates 工具回傳 ConnectionError（CONNECT tunnel 403），此欄位 n/a。
- 基金層面可能影響的事件：S&P 500 波動度與方向（SH 為反向，指數下跌為正向受益），以及聯準會/總經數據等宏觀事件。這些屬市場因子，本報告未取得事件日曆資料，僅列為定性觀察。
- 基金公告事件（分配、基金結構調整、費用率變動）：工具未提供，n/a。

## Metrics table
（金額單位：USD，M = 百萬美元；價格單位：USD/股；比率單位：%。）

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 現價 (USD/股) | 34.07 | n/a（ytdReturn -3.93%） | n/a | 中性 |
| 基金淨資產 totalAssets (USD M) | 924.7 | n/a | n/a | 規模中小，可交易 |
| NAV (USD/股) | 34.062 | n/a | n/a | 與市價接近 |
| 折溢價 (%) | +0.02 | n/a | n/a | 正常 |
| 費用率 netExpenseRatio (%) | 0.88 | n/a | n/a（同類別未取得） | 偏高（反向/槓桿類常見，需與同業比較） |
| 年度平均報酬 3Y (%/年) | -10.57 | n/a | n/a | 反向基金長期為負，符合 -1x 結構 |
| 年度平均報酬 5Y (%/年) | -6.68 | n/a | n/a | 同上 |
| 三個月報酬 (%) | +5.21 | n/a | n/a | 近期反向受益 |
| YTD 報酬 (%) | -3.93 | n/a | n/a | 年內略為負 |
| Beta 3Y | -0.92 | n/a | n/a | 與 S&P 500 負相關，符合設計 |
| 距 50 日均線 (%) | +3.6 | n/a | n/a | 站上短期均線 |
| 距 200 日均線 (%) | +0.7 | n/a | n/a | 站上長期均線 |
| 52 週區間位置 | 31.64 – 39.20，現價偏低段 | n/a | n/a | 中性 |
| 成交量 vs 3M 均量 (倍) | 1.40 | n/a | n/a | 交易活躍 |
| 買賣價差 (%) | 約 0.38 | n/a | n/a | 一般 |
| 收益率 yield (%) | 3.76（資料可疑） | n/a | n/a | 未採用，待核對 |
| 基金流向 / 持倉 / Swap 明細 | n/a | n/a | n/a | 工具未提供 |
| P/E、EV/EBITDA、P/FCF、P/S | n/a | n/a | n/a | 不適用於 ETF |
| 內部人交易 | 無資料（空陣列） | n/a | n/a | 不適用 |

## Red flags
- 每日重設的 -1x 結構：長期持有的累積報酬會偏離指數反向報酬，波動大的期間偏離更明顯；本報告無指數同期資料可量化。
- 費用率 0.88% 年化，長期持有成本明顯。
- 資料一致性問題：allTimeHigh 843.52 與 52 週高點 39.20 不一致；yield 3.76% 對反向 ETF 偏高；fast_info 的 market_cap、shares、50/200 日均線為 null，本報告以 info 欄位為準。
- 工具層面缺口：earnings_dates 與 quoteType 相關的部分請求因 Yahoo CONNECT 403 失敗；基金流向、持倉、Swap 明細無可用工具來源。
- 資料時效：價格為 2026-12-04 常規盤收盤（regularMarketTime 2026-12-04 21:00 UTC），盤後報價 34.4249 出現於 2026-12-05 00:56 UTC（post-market，+1.04%），快取時間 2026-12-06 02:51 UTC。分析基準日 2026-12-06 為週日，最新可得價格為 12/04 收盤。
- 反向 ETF 與大盤的負相關特性，使其在持有期間與多頭部位形成對沖，但也會在 S&P 500 上漲段持續虧損（YTD -3.93%，3Y 年化 -10.57%）。

FUNDAMENTALS REPORT COMPLETE
