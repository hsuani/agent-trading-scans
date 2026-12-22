# Sentiment — 6223.TWO (旺矽) as of 2026-12-22

資料狀態: 部分 DATA_UNAVAILABLE。Reddit、StockTwits 無法取得; yf 的 insider 回傳空陣列; 其餘以 yf 快取與 WebSearch 補充。

## Analyst consensus
yf rec_summary (0m): 4 strongBuy / 9 buy / 1 hold / 0 sell / 0 strongSell, 合計 14 家。
過去 3 個月 (-1m 至 -3m) 分布幾乎未變, 僅 -3m 時 hold 由 1 變 0 (即 3 個月前有 1 家持有評等, 之後轉為買進或退出樣本)。
yf recommendations 只回傳彙總分布, 沒有個別券商升降評等明細, 因此無法列出具體 upgrade / downgrade 事件。

目標價 (WebSearch, 來源日期不一, 需以個別券商報告為準):
- 高盛: 買進, 目標價由 1,420 元調升至 2,000 元 (報告日期見 udn 報導, 2026 年初至中段)。
- 外資 (美系) 首次買進, 目標價 2,800 元 (2026 年 1 月前後報導)。
- 大摩: 優於大盤, 目標價 8,000 元。
- 大和: 買進, 目標價由 8,414 元下修至 5,625 元 (本益比目標由 65 倍降至 45 倍)。
- 統一投顧: 中立。玉山投顧: 增加持股 (預估 2027 年營收 344.57 億元, 年增 58.6%)。
- Investing.com 彙總: 12 個月平均目標價約 8,135 元 (高 12,000 元 / 低 6,340 元), 另一頁面為 8,180 元。Investing.com 頁面無更新日期。

解讀: 評等端高度一致偏多 (13 買 / 1 持有), 但目標價分散極大 (5,625 元至 12,000 元), 且高盛 2,000 元與彙總平均 8,000 餘元差距明顯, 顯示部分來源是舊報告或未同步。目標價分歧本身是值得注意的訊號, 不宜只看評等數。

## Retail social
- Reddit: DATA_UNAVAILABLE。WebFetch 被拒 (無法連線 www.reddit.com)。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com DNS 無法解析, 需在 session 網路設定中允許該網域後才能重試。
- PTT / Dcard: 單次 WebSearch 未找到可引用的散戶討論串, 無法評估聲量或語氣。
- Buzz 量: 無法量化。WebSearch 顯示的相關報導以法人報告與股價新聞為主, 散戶端聲量資料缺失。
- 股價脈絡 (非社群, 作為散戶情緒的背景參考): 8 月財報後股價連日下挫, 低點 5,045 元, 自波段高點 6,815 元回落約 26%。12 月 10 日盤中報 4,420 元, 當日上漲約 9.95%, 且 12 月 3 日曾因價差被列為注意股。
- 注意: 不同來源的股價數字差距很大 (4,420 元 與 5,900 至 6,245 元), 可能跨不同時點或報導本身有誤。本報告不以任何單一股價作為結論依據, 建議交叉確認當日收盤價。
- Themes (由法人與新聞報導歸納, 非散戶原話): AI/HPC 客戶需求是否放緩; CPO 測試設備的技術進展與驗證時程; 同業競爭加劇; 2027 年營收成長預期 (部分法人預估增長約 40% 至 58%)。
- Representative 引述: 無可引用的散戶原文 (因無可用社群來源)。

## Insider activity
yf insider 回傳空陣列, 無法判定 6 個月內的內部人買賣。此項標記為 DATA_UNAVAILABLE, 不能解讀為「無內部人交易」。
ownership snapshot (yf major_holders): 內部人持股比例 12.52%, 法人持股比例 51.83%, 法人持股 (流通股口徑) 59.25%, 法人機構數 214 家。

## Ownership shifts
僅有單一時點快照, 無歷史比較資料, 無法判斷機構集中度趨勢。法人持股 51.83% 屬中高水準, 顯示機構為主要持有者。

## Net sentiment score
Composite: 分析師端偏多 (高信心, 評等分布 13/14 為買進, 但目標價分歧大, 信心中等)。散戶端無法評估 (資料缺失)。以股價脈絡觀察, 近期情緒偏謹慎, 但這是價格資訊而非社群情緒。
綜合判定: **偏多 (中等信心)**, 主要來自分析師評等。散戶情緒維度 DATA_UNAVAILABLE, 不計入分數。

Divergence flag: **無法判定 (no)**。缺乏散戶語氣資料, 無法比較散戶與分析師方向是否相反。若後續補到 PTT / StockTwits 資料, 應再檢查是否出現「分析師偏多、散戶偏空」的背離。

## Data gaps and next steps
1. 允許 api.stocktwits.com 網域後重試 StockTwits。
2. Reddit 公開 JSON 無法連線, 需確認網路設定或改用其他來源。
3. yf insider 空陣列需重新確認是否為真實無交易, 或為連線失敗造成的空回傳。
4. 目標價需以各券商原始報告日期重新核對, 特別是高盛 2,000 元與 Investing.com 彙總 8,000 餘元的差異。

SENTIMENT REPORT COMPLETE
