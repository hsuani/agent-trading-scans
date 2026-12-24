# Sentiment — S (SentinelOne) as of 2026-12-25

資料截止：2026-12-25。晚於此日期的資料一律視為未知。來源受限說明：yfinance 直連 (query1/query2/fc/guce.yahoo.com) 被代理 403，analyst 與 insider 數據取自 pipeline/tools/yf 的本地快取回傳值；Reddit 與 StockTwits 主機被網路封鎖，零售情緒改以 WebSearch 摘要替代。

## Analyst consensus

單位：家數。

| 評級 | 0m (最新) | -1m | -2m | -3m |
|---|---|---|---|---|
| Strong Buy | 3 | 3 | 3 | 3 |
| Buy | 15 | 15 | 15 | 16 |
| Hold | 15 | 16 | 15 | 15 |
| Sell | 0 | 0 | 0 | 0 |
| Strong Sell | 1 | 0 | 1 | 0 |

最新 34 家：18 買入 (53%) / 15 持有 (44%) / 1 賣出 (3%)。近四個月結構幾乎不變，無明顯評級轉向。

目標價 (WebSearch 摘要，聚合來源之間不一致)：
- Benzinga：31 家 Buy 共識，平均目標價 $28，最高 $37。
- MarketBeat：Moderate Buy，平均目標價 $29.81，16 Buy / 13 Hold。
- 兩者家數與平均價不同，屬聚合口徑差異，未能交叉驗證。

近期評級與目標價變動 (FQ3 財報 12/3-4 後):
- Canaccord Genuity：Buy，目標價 $33 上調至 $37 (12/14)。
- Needham：目標價 $31 上調至 $35。
- Rosenblatt：目標價 $28 上調至 $36。
- UBS：Neutral，目標價 $24 上調至 $32。
- Morgan Stanley：目標價上調至 $29 (12/4，Benzinga)。另有一筆 $18 Equal Weight 的目標價，日期疑似為 2025-12，未採用。
- Wells Fargo：Equal Weight。來源描述為「target cut 3.1% to $33 from $28」，但 33 高於 28，內容自相矛盾，無法確認方向，標記為 DATA_UNAVAILABLE (需原始公告核對)。
- Bank of America：12/21 首次覆蓋，評級與目標價 DATA_UNAVAILABLE。
- DA Davidson：標題為「undervalued 但維持 cautious」，日期與評級細節 DATA_UNAVAILABLE。

整體：上修多於下修，共識偏多，但分歧集中在估值與成長穩定性。

## Retail social

- Reddit：r/wallstreetbets 與 r/stocks 的 JSON 端點被封鎖 (DATA_UNAVAILABLE)。WebSearch 只找到一則 r/wallstreetbets 貼文，標題類似「$S - Priced like it's going bankrupt」，屬空頭語氣，但無留言與互動數據，樣本不足，不足以判定傾向。
- StockTwits：API 無法存取 (DATA_UNAVAILABLE)。WebSearch 找到 StockTwits 新聞稿 (2026 年 3 月)，描述財報 beat 後零售「buy the dip」，但同時分析師降評，屬報導性摘要，不是原始貼文統計。
- X：WebSearch 未回傳可辨識的 X 貼文，DATA_UNAVAILABLE。
- Benzinga sentiment 頁提及近期選擇權交易偏負面 (bearish options flow 多於 bullish)，屬二手摘要，未能取得原始 put/call 數據。
- 聲量 (mention count)：無法量化，DATA_UNAVAILABLE；以上資訊不足以判斷相對於平常的聲量高低。

零售傾向：混合偏空，證據薄弱。
- 空方主題：「Priced like it's going bankrupt」式的估值悲觀；股價從 4 月低點 $11.94 反彈逾一倍後，「time to take profits」的獲利了結論述 (247wallst, 12/4)。
- 多方主題：ARR 突破 $1B (FQ3 ARR $1,055.3M，年增 23%)、FQ3 營收 $314.68M 超過估計 $310.17M、AI/Purple AI 成長敘事。
- 反覆出現的疑慮：guidance 偏弱、CFO 於 2026-01 離職 (Barbara Larson)、企業銷售週期拉長。

## Insider activity

視窗：2026-06-25 至 2026-12-25 (6 個月)。統計口徑：只計 "Sale at price" 列，排除 Stock Award (授予，價格 0) 與 derivative conversion 行 (行權本身不算賣出)。

Net 6mo：$0.0M 買入，$29.57M 賣出。無公開市場買入紀錄，屬單邊賣出。

依人員 (賣出金額，USD M)：
- Tomer Weingarten，CEO：$21.99M
- Sonalee Parekh，CFO：$2.57M
- Keenan Michael Conder，Officer：$1.53M
- Robin Tomasello，Officer：$1.45M
- Barry L. Padgett，President：$1.07M
- Ana G. Pinczuk，Officer and Director：$0.95M

顯著交易：
- 2026-10-05，CEO Weingarten：行權 500,000 股 (行權價 $9.74)，並以 $25.26 賣出 527,368 股，約 $13.32M，為視窗內單筆最大賣出。
- 2026-12-07，CEO Weingarten 以 $32.88 賣出 39,055 股 (約 $1.28M)；同日 Tomasello、Conder 也以 $32.88 賣出。
- 2026-10-06，CFO Parekh 以 $25.33 賣出 51,703 股 (約 $1.31M)。
- 多名高管在 7 月至 12 月間幾乎每季以財報後窗口期賣出，屬例行性 (但與股價上漲同步)。

資料落差：WebSearch 摘要提到 CEO 於 12/10 以 $32.27 賣出 85,745 股，但 yf 快取資料最新只到 12/07，此筆無法核對，標記為 DATA_UNAVAILABLE。

Ownership：insidersPercentHeld 0.88%，institutionsPercentHeld 89.3%，機構數 686。yf 只回傳當期快照，無法計算趨勢，機構集中度的變化 DATA_UNAVAILABLE。

## Price context (本地快取)

prices/S.csv 最後一筆為 2026-12-23 收盤 $34.32 (日內高 $34.59、低 $33.96)。12/18 日內區間 $32.81–$34.72。股價處於近期高檔，接近分析師平均目標價 ($28–$30) 之上，但低於最高目標價 $37。

## Net sentiment score

- 分析師面：偏多 (中高信心)。53% Buy，近期目標價以上修為主，無 Sell 評級累積。
- 零售面：混合偏空 (低信心)。樣本只來自 WebSearch 摘要，Reddit/StockTwits/X 無原始數據。
- 內部人面：偏空 (中高信心)。6 個月 $29.57M 賣出、零買入，且涵蓋 CEO 與 CFO，但多屬行權後的例行賣出。
- 綜合：中性偏多 (信心：中)。分析師與股價動能偏多，內部人賣出與零售估值悲觀形成拉扯。

Divergence flag：是。零售語氣 (估值悲觀、獲利了結) 與分析師上修方向相反，但零售證據薄弱，此分歧訊號信心低。內部人單邊賣出則與分析師偏多方向相反，屬需留意的分歧。

資料缺口彙整：Reddit、StockTwits、X 原始貼文與聲量 (DATA_UNAVAILABLE)；Wells Fargo 目標價方向 (DATA_UNAVAILABLE)；BofA 評級 (DATA_UNAVAILABLE)；12/10 CEO 賣出 (DATA_UNAVAILABLE)；機構持股趨勢 (DATA_UNAVAILABLE)。

SENTIMENT REPORT COMPLETE
