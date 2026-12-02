# Sentiment — 2368.TW (金像電子 GCE) as of 2026-12-03

## Analyst consensus
9 buy / 0 hold / 0 sell (strongBuy 1, buy 8)。rec_summary 0m、-1m、-2m 三個期間數字完全相同, 近三個月沒有評級增減的紀錄。

近期重點 (來自 WebSearch 新聞, 非 yf 資料):
- 美系外資: 上修 2026–2028 年 EPS 至 35.1 / 52.2 / 65.3 元, 以 2027 年 22 倍本益比評價。
- 大和資本: 維持「買進」, 目標價由 1,100 元上調至 1,380 元, 理由為 PCB 產業 2026–2027 年供需失衡與 ASIC 伺服器需求。報導日期未標示, 可能早於 11 月。
- 美系外資 (2026/11/11 報導): 認為金像電有望拿下 Amazon Trainium 3 七成以上 PCB 市占, 並開始供應 TPU PCB。當天盤中股價約 1,035 元。
- 前三季每股盈餘 28.41 元。

目標價與評級的完整歷史變動, yf 的 recommendations 欄位沒有提供逐筆紀錄 (三期資料相同), 因此無法確認變動次數。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 WebFetch 皆回傳錯誤 (無法連線 www.reddit.com), 本次跳過。
- StockTwits / X: StockTwits 無法解析域名 (api.stocktwits.com), 本次跳過。需要在 session 網路設定中允許該網域。X 無直接資料。
- 台股散戶討論 (WebSearch 間接結果): CMoney 股票討論頁的留言呈現分歧, 有人對股價悲觀, 也有人在低價位續買。PTT Stock 板未找到相關討論串。樣本太少, 不足以判斷情緒強度。
- 聲量: 無法與平時基準比較, 只能判定為低可見度 (搜尋結果中沒有大量討論串)。
- 主要題材 (依新聞與留言歸納): (1) AI ASIC PCB 客戶擴張 (Trainium 3、TPU); (2) 2026 年 PCB 供需缺口與產能擴充 (泰國廠); (3) 股價創歷史新高後的估值與籌碼疑慮。
- 散戶傾向: 混合偏多。整體敘事圍繞 AI 題材, 但留言有明顯分歧。

## Insider activity
Net 6mo: 無法確認。yf insider 回傳空陣列, 可能代表期間內無申報, 也可能是資料源未涵蓋台股內部人申報。兩者無法從工具輸出區分, 因此不寫為「零交易」。內部人持股比例 (yf major_holders) 為 30.27%。

## Ownership shifts
- 機構持股 (institutionsPercentHeld): 40.18%。
- 機構持股占流通股 (institutionsFloatPercentHeld): 57.63%。
- 機構家數 (institutionsCount): 247。
- 趨勢: 工具只提供單一時點快照, 無法判斷近期增減。

## Net sentiment score
Composite: **偏多 (bullish)**, 信心度 **中低 (low-to-medium)**。
- 分析師面: 強烈偏多 (9 買進、0 持有、0 賣出), 且近期有目標價上修。
- 散戶面: 混合偏多, 資料樣本薄弱, 無 Reddit 與 StockTwits 資料。
- 內部人面: 無法判定。

Divergence flag: **否 (無法確認)**。分析師偏多, 散戶留言未見明顯偏空主導, 因此沒有可靠的反向訊號。若取得 Reddit 或 StockTwits 資料後, 需要重新檢查此項。

## Data gaps
1. Reddit (r/wallstreetbets, r/stocks): 連線失敗。
2. StockTwits: DNS 解析失敗, 需允許 api.stocktwits.com。
3. yf 的 cookie/crumb 取得失敗, 但 rec_summary、major_holders 有回傳數值。
4. insider 回傳空陣列, 無法確認。
5. 新聞報導日期不一致 (部分無日期), 目標價 1,380 元的日期無法確認。

SENTIMENT REPORT COMPLETE
