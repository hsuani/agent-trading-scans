# Sentiment — SH as of 2026-12-26

> 注意: SH 為 ProShares Short S&P 500 (-1x 反向 ETF)。以下「看多 SH」等同於看空 S&P 500，判讀時請反轉方向。
> 本次僅使用 WebSearch 結果。依指示未使用 WebFetch，Reddit / StockTwits 原始頁面未直接抓取。ETF 依規定略過 insider 與 major_holders。

## Analyst consensus
DATA_UNAVAILABLE。`pipeline/tools/yf SH rec_summary` 與 `recommendations` 皆回傳空陣列，且執行時 Yahoo 相關主機遭 agent proxy 以 HTTP 403 拒絕連線，無法取得 buy / hold / sell 分布、升降評等或目標價變動。反向 ETF 通常無個別分析師覆蓋，即使資料可用，意義也有限。

## Retail social
- Reddit: DATA_UNAVAILABLE。WebSearch 未找到 SH 專屬的 r/wallstreetbets 或 r/stocks 討論串。唯一相關的 WSB 內容討論的是 SPY 選擇權，並非 SH。
- StockTwits / X: DATA_UNAVAILABLE。本次未取得 StockTwits 串流，WebSearch 也未找到 SH 相關的 X 貼文摘要。
- 聲量: 無法量化。WebSearch 結果無提及次數資料，無法與平日基準比較。
- 替代指標: WebSearch 找到一篇 2026 年 9 月的文章，稱 SH 是不開保證金帳戶時最常用的做空 S&P 500 工具之一，屬於一般性說明，不代表近期聲量。
- Themes: 無可靠的散戶主題可歸納。次要觀察是，相關內容多為技術指標與基金說明，而非散戶觀點。

## Market and flow context (非散戶情緒，僅供參考)
- 技術信號分歧: 一則 Tickeron 自動化訊息指出 Momentum Indicator 於 2026-12-01 跌破 0 軸 (偏空)。另一則指出 MACD 於 2026-12-10 轉正，且 2026-12-14 股價突破布林上軌 (偏多)。兩者方向相反，訊號強度不足以作為方向判斷依據。
- 價格: 2026-12-17 單日下跌約 3.08% 至 34.57 USD。52 週區間約 31.64 至 39.20 USD。
- 空單: 某頁面 (資料日期 2026-11-13) 顯示 SH 空單約 128 萬股，回補天數約 1.0 天。
- 資金流: TradingView 顯示 SH 近 1 年資金淨流入約 186.36M USD。
- 規模: 一篇 2026 年 5 月的文章引用淨資產約 9.81 億 USD (981M USD)。此數字已非最新，且來源為評論性文章。

## Insider activity
略過 (ETF 不適用)。

## Ownership shifts
略過 (ETF 不適用)。

## Net sentiment score
Composite: neutral (信心: 低)。
- 分析師面: DATA_UNAVAILABLE，無法計分。
- 散戶面: DATA_UNAVAILABLE，無法計分。
- 技術與資金面: 訊號互相抵消，偏中性。近 1 年資金淨流入與空單水位是可觀察的事實，但單獨不足以判定情緒方向。
- 因多數來源無資料，綜合評分僅建立在技術與資金面，信心偏低。

Divergence flag: 無法判定。因分析師與散戶資料皆缺失，無法比較兩者的傾向是否相反。

## Data gaps
1. yf 工具在本 session 遭 proxy 封鎖 (query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com 回 403)，rec_summary / recommendations 無資料。
2. Reddit 與 StockTwits 依指示未直接抓取，且 WebSearch 未涵蓋 SH 相關串流。
3. 本報告的時間基準為 2026-12-26，但執行環境日期為 2026-12-25。WebSearch 找到的最新價格日期為 2026-12-17，此後資料無法驗證。

## Sources
- [ProShares Short S&P500 NY: SH (financialcontent)](https://markets.financialcontent.com/bpas/quote?Symbol=NY%3ASH)
- [sg.finance.yahoo.com SH](https://sg.finance.yahoo.com/quote/SH/)
- [massive.com SH](https://massive.com/quote/sh)
- [TradingView AMEX-SH analysis](https://www.tradingview.com/symbols/AMEX-SH/analysis)
- [ProShares SH 基金頁](https://www.proshares.com/our-etfs/leveraged-and-inverse/SH)
- [Tickeron SH](https://tickeron.com/ticker/SH/)
- [247wallst 2026-09-22 做空 S&P 500 ETF 文章](https://247wallst.com/investing/etf/2026/09/22/no-margin-account-this-etf-is-the-most-popular-way-to-short-the-sp-500/?.tsrc=rss)
- [ETFdb SH advisor report](https://etfdb.com/advisor_reports/SH/)

SENTIMENT REPORT COMPLETE
