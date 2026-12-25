# Sentiment — FN as of 2026-12-25

資料說明: yf 工具的 Yahoo 端點 (fc / guce / query1 / query2) 本次全數被 proxy 拒絕 (HTTP 403), 分析師與內部人資料為工具回傳的快取或降級結果, 需留意時效。Reddit 與 StockTwits 未直接抓取 (本次任務限制不對金融類站點做 WebFetch), 散戶面以 WebSearch 結果代替, 樣本極薄。

## Analyst consensus
9 位分析師: 3 strong buy / 4 buy / 2 hold / 0 sell (買進方 7、持有 2、賣出 0)。近 3 個月 (0m / -1m / -2m) 的評等分布完全相同, 工具未顯示任何升評或降評, 可能代表資料未更新, 或期間內確實無評等變動。

Recent moves:
- 評等: 次級來源 SwingTradeBot 指出 Zacks 於 2026-12-04 將 FN 升至 Strong Buy (未在 yf 資料中出現, 可信度中等)。
- 目標價: Simply Wall St 摘要提到目標價下修 (例如 $385→$364、$695→$465), 但日期不明, 且與其他來源不一致, 僅作參考, 未確認。
- Investing.com 共識顯示 Buy、平均 12 個月目標價約 $734 (快照日期為 2026-08, 已過時)。

## Retail social
- Reddit: 本次未直接抓取 r/wallstreetbets 或 r/stocks 搜尋 (限制條件)。WebSearch 找不到 2026-12 月的 FN 相關 WSB 討論串; ChartExchange 收錄的 WSB 貼文 ("Good week so far with $FN") 為較早期資料 (2025-08 前後), 不反映當前情緒, 不納入評分。
- StockTwits: 未抓取 (同上限制)。
- X / 新聞鏈: Tradestie 追蹤器 (更新於 2026-12-17) 顯示 24 小時內僅約 2 則散戶提及, 一則來自 WSB, 情緒標示偏多 (Bullish 2 / Bearish 1 之類的粗略計數, 樣本過小)。
- 其他: TIKR 專欄 (非散戶來源) 以 "due for a bounce" 與 "dead money" 兩種框架並陳。
- Buzz 量: 極低。以 24 小時 2 則提及計算, 屬於低關注度, 但缺乏同期基準值, 只能定性描述。
- Themes (由有限樣本歸納): 2026 年股價自高點回落約 58% 但營收創高; AI 光學 / co-packaged optics 題材; 估值與現金流轉換是否跟上; 是否在 $290 附近加碼。

## Insider activity
Net 6mo (2026-06-25 至 2026-12-25): **$0.00M 買入 / $0.96M 賣出** (USD)。
- 唯一落在 6 個月窗口內的公開市場賣出: Edward T. Archer (Officer), 2026-09-03, 2,500 股, 約 $0.96M (價格 $385.58–$386.34)。
- 2026-05-22 Homa Bahrami (Director) 賣出 2,500 股 $1.78M, 位於窗口外, 不計入。
- 2026-08 與 2026-12-10 的 CEO Seamus Grady、CFO Csaba Sverha、President Harpal Gill 等人為 Stock Award (授予, 0 價格), 屬於薪酬性質, 非市場買賣, 不計入淨買賣。
- 註: Quiver Quantitative 摘要提到 "過去 6 個月 20 筆內部人賣出、0 筆買入", 與 yf 工具的交易清單明顯不符。yf 清單本身有 49 筆紀錄, 窗口內僅 1 筆市場賣出。兩者口徑可能不同 (例如是否含授予或不同時間窗), 以 yf 為準但需標記為待核對。
- Notable: Grady Seamus (CEO) 在 2025-11 有一筆約 $10.0M 賣出 (窗口外), 2026 年以來未見其公開市場買賣。Harpal Gill 在 2025-06 的紀錄職稱為 CEO, 之後為 President, 職稱標示不一致。

## Ownership shifts
- 內部人持股 (insidersPercentHeld): 0.27%。
- 機構持股 (institutionsPercentHeld): 104.05%, 超過 100%, 屬資料品質問題 (可能是多重類別重複計算), 不宜直接解讀為集中度。
- 機構數量 (institutionsCount): 980。
- 趨勢: 工具僅提供單一快照, 無法判定機構持股的增減方向, 標記為 DATA_UNAVAILABLE (趨勢部分)。

## Net sentiment score
Composite: **偏多 (neutral-to-bullish)**, 信心度 **低**。
- 分析師面: 偏多 (7 買 / 2 持 / 0 賣, 近期無可見降評)。權重高, 但評等資料可能過時。
- 內部人面: 偏空至中性 (窗口內僅 1 筆約 $0.96M 市場賣出, 無買入; 多為薪酬授予)。樣本小。
- 散戶面: 中性 (樣本極少, 無可靠量化依據)。
- 價格與基本面的背景: 2026 年股價大幅回落, 但營收與指引被媒體描述為強勁; 價格數字在各來源間不一致 ($393 / $451 / $522), 無法確認, 不納入評分。

Divergence flag: **否 (資料不足, 無法確認)**。散戶面沒有可靠的偏空訊號, 因此看不出與分析師偏多方向相反的情況。若日後有足夠的 Reddit/StockTwits 樣本, 需再次評估。

SENTIMENT REPORT COMPLETE
