# Sentiment — 4977.TW (眾達-KY) as of 2026-12-14

> 資料品質說明：yf 的 recommendations / rec_summary / insider 回傳空陣列（Yahoo cookie/crumb 取得失敗，代理回報 query2.finance.yahoo.com 與 guce.yahoo.com 被 403）。Reddit 與 StockTwits 依任務指示未以 WebFetch 抓取，改用 WebSearch；散戶討論僅有搜尋摘要片段，無原文與發文時間可驗證。以下標示 DATA_UNAVAILABLE 的項目不得視為零或中性。

## Analyst consensus
DATA_UNAVAILABLE：rec_summary 回傳空值，無法取得 buy / hold / sell 分布。
- 外部搜尋頁（Investing.com 摘要，報價時間不明）顯示：1 位分析師覆蓋，共識為「中立」（0 buy / 1 hold / 0 sell），平均 12 個月目標價 132 元。此數字僅源自單一分析師，且與 2026-12-11 的收盤價（120 元）相比仍有約 10% 上行空間，但來源時間不可確認，不能當作 2026-12-14 的正式共識。
- Recent moves（升降評、目標價變動）：DATA_UNAVAILABLE，recommendations 回傳空值。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：未抓取（依任務規定以 WebSearch 取代），DATA_UNAVAILABLE。
- StockTwits / X：StockTwits 未抓取；X 未找到可驗證的 2026-12 貼文。
- PTT / Dcard：搜尋未找到 2026-12 討論串，DATA_UNAVAILABLE。
- CMoney 股市爆料討論區摘要（搜尋片段，發文日期不明）：意見分歧。一方擔心跌停後仍有賣壓，另一方在股價轉強時表示看好短線、回補買盤；多數摘要強調「不要盲目跟風、以數據判斷」。
  - 代表性語句（搜尋摘要改寫，非原文）：「跌停背後仍有壓力」與「短線看好並回補」並存。
- 注意股頻率：WantGoo 注意股頁面列出 2026-11 下旬（六個營業日累積跌幅超過 30%）與 2026-12-01（當日沖銷成交比率 63.74%）等紀錄。注意股的存在本身反映高投機與波動，並非個人情緒資料。
- 討論量（相對水準）：無可量化的提及數。依注意股紀錄與價格急跌看，12 月初到中旬的交易熱度應高於一般水準，但此為推論，非實測。

Themes（重複出現的主題）：
1. CPO / 矽光子與 AI 高速傳輸需求（多數正面敘事的主軸）
2. 注意股、當沖比率過高、短線炒作風險（負面與警示）
3. 2026 年現金增資（8 月公告，稀釋疑慮）
4. 營收年增率強勁（11 月營收 2.21 億，年增 118.8%；前 11 月累計 14.64 億，年增 44.5%），但 2025-12 單月營收曾年減 38.15%，營收波動大
5. 2026 年 3 月與 5 月的急漲與跌停事件，留下高波動的記憶

## Insider activity
DATA_UNAVAILABLE：yf insider 回傳空陣列，無法計算 6 個月淨買賣金額，也無法確認 CEO / CFO 或其他董監交易。
- 不得據此推論「無內部人交易」。

Ownership snapshot（yf major_holders，無日期標示）：
- 內部人持股比例 9.83%
- 機構持股比例 1.08%（float 基礎 1.20%），機構數 5 家
- 機構持股極低，表示籌碼以散戶與內部人為主；機構趨勢無法從此快照判斷。
- 機構逐日買賣超：外部頁面資料不完整（WantGoo 最新只到 2026-07-17，且投信欄位定義不清），DATA_UNAVAILABLE。

## Net sentiment score
**Composite: bearish-leaning neutral（信心：低）**

- 分析師面：僅一位分析師、中立、目標價 132 元，來源不確定，權重低。
- 散戶面：意見分歧，搜尋摘要顯示跌停後賣壓擔憂與短線回補並存；注意股與當沖比率過高指向投機與波動，偏負面警示，但缺乏可驗證的原文樣本。
- 內部人面：DATA_UNAVAILABLE，無法計分。
- 價格面：2026-12-11 單日下跌 9.77%，收 120 元，近期動能偏弱。

信心低的原因：analyst 與 insider 資料缺失，retail 只有搜尋摘要且無發文日期，價格來源（Investing.com 與 WantGoo）時間不一致。

**Divergence flag: DATA_UNAVAILABLE**（無法判定散戶與分析師傾向是否相反；分析師資料缺失，無法比較。）

Data notes：
- 來源價格不一致：Investing.com 摘要顯示 134–138.5 元區間，WantGoo 顯示 2026-12-11 收 120 元。以 WantGoo 的 12 月日期為準，Investing.com 的報價時間不明，不採用。
- 2025-12 營收 0.624 億（NT$62.4 百萬，年減 38.15%）；2026-11 營收 2.21 億；單位為 TWD 億，未與 B 混用。

SENTIMENT REPORT COMPLETE
