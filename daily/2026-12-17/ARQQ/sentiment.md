# Sentiment — ARQQ as of 2026-12-17

資料來源說明: yf 即時端點在沙箱代理下被阻擋 (Yahoo 相關主機回 403), 本報告的 ratings、insider、holders 數據皆取自 repo 快取 `prices/yf/ARQQ.json` (快取刷新時間 2026-12-17 12:51 UTC)。Reddit 與 StockTwits 主機被阻擋, 散戶面僅以 WebSearch 結果替代, 樣本稀少且多為舊資料, 信心偏低。

## Analyst consensus

DATA_UNAVAILABLE. 快取中 `recommendations` 與 `rec_summary` 皆為空陣列, `info` 內 `recommendationKey`、`recommendationMean`、`numberOfAnalystOpinions`、目標價欄位皆為空值, 無法從 yf 取得 buy/hold/sell 分布, 也無法確認近期升降評等與目標價變動。

次要來源 (Investing.com, 經 WebSearch 摘要) 顯示 1 位分析師建議買進、0 位持有、0 位賣出, 但該頁目標價數字被搜尋摘要判定為不可靠。樣本僅 1 人, 不足以代表共識, 此處只作為覆蓋極薄的旁證, 不納入評分。

## Retail social

- Reddit: r/wallstreetbets 與 r/stocks 的 JSON 端點被沙箱阻擋, 未直接取樣。WebSearch 找到的 ChartExchange 頁面列出一則 2025 年 8 月的 r/wallstreetbets 貼文, 呼籲買進, 情緒分數約 0.48 (偏多)。該資料屬於舊樣本, 不代表 2026 年 12 月的現況。
- StockTwits / X: StockTwits 個股頁在 WebSearch 中可見, 但未能直接讀取訊息流。一篇 2026 年 6 月的 StockTwits 新聞稿描述當時散戶情緒一度轉為 "extremely bullish", 訊息量高, ARQQ 曾進入熱門代號前十。這是 6 個月前的快照, 不能視為 12 月的情緒。
- TradingView 論壇可見質疑聲音, 例如有用戶問股價是否為 pump and dump, 並表示找不到基本面理由解釋拋物線走勢。
- 價格脈絡: 快取現價 13.97 美元, 52 週區間 8.91 至 30.98 美元, 近 10 日平均成交量約 226 萬股, 流通股空頭比例約 16%。WebSearch 另有 12 月 10 至 11 日報價約 18 美元的資料, 與快取價格不一致, 本報告以快取為準, 並標註此矛盾。
- 聲量判斷: 無法取得精確提及次數。WebSearch 結果顯示 12 月初曾出現爆量上漲 (股價高於 50 日均線逾 50%), 之後回落, 因此估計近期聲量相對 2026 年下半年的平均水準偏高, 屬定性判斷。
- 主要主題 (依 WebSearch 摘要歸納):
  1. 量子安全 / PQC 題材與板塊輪動, 是上漲時的主要驅動。
  2. 估值過高的質疑, 摘要中提到約 410 倍 FY2026 預估營收。
  3. 投資人情緒隨題材快速切換, 漲後回吐是常見敘事。
  4. 12 月 17 日為 FY2026 財報公布日 (快取 earnings_dates 顯示 13:00 UTC, EPS 預估為空), 散戶關注點集中於營收與現金消耗。
- 散戶整體傾向: 混合。短期題材情緒偏多, 但論壇與媒體對估值與基本面的質疑同樣明顯, 且股價自高點回落。

## Insider activity

以 2026-06-17 至 2026-12-17 (近 6 個月) 計算, 快取內 30 筆帶有 "Sale" 文字的交易, 合計 **約 $3.56M 賣出**, 買進為 0 筆 (無公開市場買進紀錄)。

| 內部人 | 職位 | 6 個月賣出金額 (USD M) | 筆數 | 股數 |
|---|---|---|---|---|
| LEFEBVRE D'OVIDIO MANFREDI | Director | 2.25 | 2 | 74,746 |
| LEAVER ANDREW | CEO | 0.48 | 5 | 20,217 |
| BERS JENNIFER | Officer | 0.42 | 2 | 16,576 |
| WILLCOCKS PATRICK | General Counsel | 0.21 | 5 | 7,709 |
| FEENAN PAUL | Officer | 0.08 | 4 | 3,377 |
| WILDER BEN SIMON | COO | 0.07 | 5 | 2,641 |
| NILAN NICHOLAS WILLIAM | Officer | 0.04 | 3 | 1,509 |
| RITCHIE GARTH | Director | 0.02 | 4 | 805 |

- 備註 1: 2026-09-22 Lefebvre D'Ovidio 有一筆 4,600,000 股的衍生性證券行使 (以每股 2.50 美元轉換, 名目金額約 $11.5M)。這是權證或選擇權行使, 並非公開市場賣出, 因此未計入上述賣出金額, 也不應解讀為買進訊號。
- 備註 2: 另有約 41 筆 (主要為 2026-06 至 2026-10 的小額交易) 文字欄位為空、金額為空, 性質無法從快取判斷 (可能為稅務扣繳、歸屬或贈與), 未納入計算。
- 重點: 最大金額來自董事 Lefebvre D'Ovidio, CEO Andrew Leaver 在 6 個月內有 5 筆賣出 (約 $0.48M), 其餘多位高階與董事亦有零星賣出, 無高階主管買進紀錄。內部人持股比例約 3.1%。

## Ownership shifts

- 機構持股比例約 82.2%, 機構數量 98 家 (快取 major_holders, 資料日期為 2026-09-30 季報)。
- 前兩大持股人:
  - Defiance ETFs, LLC: 持股約 32.2%, 季度變動 -1.1%
  - Penserra Capital Management LLC: 持股約 31.7%, 季度變動 -2.2%
- 其他變動: Legal & General 增持 4.2%; Mirae Asset 增持 43%; UBS 減持 49%; Marex 與 Clear Street 變動幅度為 100%, 可能是新建倉或大幅加碼 (快取未標明基期)。
- 解讀: 前兩大機構小幅減碼, 中小型機構多數為增持或新建倉, 整體方向混合偏弱。季度末資料與 12 月股價波動之間有時間差, 不能代表目前倉位。

## Net sentiment score

- 綜合判斷: **偏空至中性 (信心: 低)**
- 分項:
  - 分析師面: DATA_UNAVAILABLE, 不計分。
  - 內部人面: 偏空。6 個月約 $3.56M 公開市場賣出, 無買進, 但金額相對市值不大 (市值約 $0.24B, 快取值), 且含部分衍生性行使, 屬於中度負面訊號。
  - 機構面: 偏弱, 前兩大持股人小幅減碼。
  - 散戶面: 混合。題材期情緒偏多, 但估值質疑與回落敘事並存, 且資料多為舊樣本。
- 分歧旗標: **無法判定**。分析師資料缺失, 無法與散戶傾向做對照。若之後補得分析師資料, 可再檢查散戶偏多與分析師偏空是否分歧。
- 風險提示: 財報於 2026-12-17 當日公布, 本報告未取得財報結果, 情緒可能在盤後或次日快速改變。WebSearch 價格資料前後不一致, 使用者應以即時報價核對。

## Metrics table

| 指標 | 數值 | 說明 |
|---|---|---|
| 分析師共識 (buy / hold / sell, %) | DATA_UNAVAILABLE | yf 快取無評等資料; 次要來源僅 1 位分析師買進, 樣本不足 |
| 分析師目標價 | DATA_UNAVAILABLE | 快取無目標價欄位 |
| 機構資金流向 | 偏弱 (混合) | 前兩大持股人季度減碼 -1.1% 與 -2.2%; 中小型機構多數增持 |
| 機構持股比例 | 約 82.2% (98 家) | 2026-09-30 季報 |
| 內部人 6 個月淨額 | 約 -$3.56M (賣出 $3.56M, 買進 $0) | 不含 2026-09-22 衍生性行使 (4.6M 股, 名目 $11.5M) |
| 內部人持股比例 | 約 3.1% | 快取 major_holders |
| 散戶情緒 | 混合, 信心低 | Reddit / StockTwits 直接資料不可得, 僅 WebSearch 替代樣本 |
| 散戶聲量 | 定性偏高 | 12 月初爆量後回落, 無精確提及次數 |
| 綜合情緒 | 偏空至中性, 信心低 | 分析師面缺失, 分歧旗標: 無法判定 |

## 資料限制

- yf 的 ratings、holders 子命令在工具中不存在 (正確名稱為 recommendations / rec_summary / major_holders / inst_holders), 本次以正確名稱呼叫, 但即時端點被代理阻擋, 結果來自快取。
- 快取的 recommendations 與 rec_summary 為空, 分析師面無法量化。
- Reddit 與 StockTwits 主機依指示未重試, 散戶資料以 WebSearch 摘要替代, 來源多為 2025 至 2026 年中的舊快照。
- 股價來源衝突: 快取 13.97 美元 (12-17) 與 WebSearch 約 18 美元 (12-10 至 12-11)。

## 參考來源 (WebSearch 摘要)

- [Investing.com ARQQ 共識頁](https://za.investing.com/equities/centricus-acquisition-consensus-estimates)
- [Kalkine: ARQQ 單日大跌分析](https://kalkine.com.au/news/technology/why-are-arqit-quantum-nasdaqarqq-shares-sliding-665-today-without-a-clear-driver)
- [Tickeron: ARQQ 技術面](https://tickeron.com/blogs/why-is-arqit-quantum-inc-arqq-stock-down-15-47-today-56972/)
- [ChartExchange: ARQQ Reddit 提及趨勢](https://chartexchange.com/symbol/nasdaq-arqq/trends/reddit/)
- [StockTwits: ARQQ 2026 年 6 月新聞](https://stocktwits.com/news-articles/markets/equity/arqq-stock-on-track-for-a-four-month-high-what-s-driving-the-rally-june-17-2026/cZKKRz7R7IC?.tsrc=rss)
- [Seeking Alpha: Arqit 估值文章 (2025 年 12 月, 已過時)](https://seekingalpha.com/article/4852961-arqit-hasnt-earned-the-benefit-of-the-doubt-yet)

SENTIMENT REPORT COMPLETE
