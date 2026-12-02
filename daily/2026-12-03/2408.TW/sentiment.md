# Sentiment — 2408.TW (南亞科) as of 2026-12-03

> 資料時效警示：本次可取得的社群與新聞資料多半停留在 2026 年 7 月至 9 月，沒有 2026 年 11 月至 12 月的可靠內容。下列結論應視為「較舊的情緒快照」，不是當日情緒。

## Analyst consensus

Yahoo rec_summary（yf 工具，目前分布）：

| 評級 | 家數 |
|---|---|
| Strong Buy | 4 |
| Buy | 8 |
| Hold | 1 |
| Sell | 1 |
| Strong Sell | 0 |
| **合計** | **14** |

趨勢（yf 回傳三個期間）：

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| 目前 (0m) | 4 | 8 | 1 | 1 | 14 |
| 前 1 個月 (-1m) | 4 | 8 | 1 | 1 | 14 |
| 前 2 個月 (-2m) | 4 | 7 | 0 | 1 | 12 |

- 14 家中有 12 家為買進系（Strong Buy + Buy），占約 86%；賣出系 1 家，持有 1 家。
- 過去兩個月多出 1 家買進與 1 家持有，評等分布略為正向，但幅度小。
- 評等異動歷史：yf `recommendations` 回傳與 rec_summary 相同的彙總表，沒有逐筆升降評紀錄，無法確認個別券商的升降評。

Recent moves（網路新聞，非 yf 資料）：
- 6 月：大摩由「中立」上調至「優於大盤」，目標價由 278 元調至 380 元。
- 7 月法說後：瑞銀由 495 元調至 555 元（維持買進）；大摩由 550 元調至 580 元；美銀買進、目標價 660 元。
- 大和重申買進，目標價由 245 元調至 292 元；凱基維持買進，目標價由 180 元調至 300 元。
- 4 月：統一投顧、永豐投顧將評等調降至「中立」，當時法人看法分歧，目標價多在 215 至 267 元區間，本土最高 365 元。

資料衝突：
- Investing.com 共識頁顯示 12 位分析師中 11 位買進，12 個月平均目標價 548.17 元。家數（12 與 14）與 yf 不一致，頁面日期也不明，無法確認是否為當期資料。
- 上述各券商目標價發布日期不一，部分序列（例如大摩 278→380 與 550→580）的先後順序無法從來源完全確認。
- 目標價均為 NT$ 每股，不涉及 億 或 B 單位換算。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：**資料缺口**。WebFetch 無法連線 www.reddit.com，無法取得貼文數與情緒傾向。該標的為台股，美國論壇本來就不是主要討論場域，缺口影響有限。
- StockTwits：**資料缺口**。api.stocktwits.com 解析失敗（DNS / 網路白名單限制），無法取得訊息數與 bullish/bearish 標籤。
- PTT Stock 板（以搜尋結果間接判斷，非直接爬取）：
  - 7 月多方文章引用公司說明（AI 推論、客製化技術對應 HBM、泰山新廠明年投產），有網友質疑 1B 製程與 EUV 說法。
  - 討論有明顯分歧，但沒有取得完整貼文列表與推文數，無法估算聲量。
- 新聞與專家評論（媒體可見度較高，偏向「懂行者」的觀點）：
  - 8 月底股價再創波段新高，但《關我什麼事》節目 5 位專家中僅 1 人偏多、1 人中立、3 人偏空。偏空理由為股價已提前反映利多。
  - 4 月第一季 EPS 8.41 元，股價卻出現「利多不漲」，部分法人認為第一季可能是景氣循環高點。
  - 經濟日報報導南亞科一度開盤後不到 20 分鐘即漲停，市場仍看好 DRAM 漲價帶動。
- 整體聲量：無法量化。搜尋結果有多篇 PTT 與媒體報導，顯示討論熱度高於一般中型股，但缺乏與常態基準的比較。

Retail buzz volume：無法量化（定性判斷：高於一般台股中型股，但缺乏精確數字）。

Retail tilt：偏多與偏空並存，**混合**。多方重點在供需與籌碼，空方重點在景氣高點與估值。

Themes（主要重複主題）：
1. DRAM 價格與供需（DDR4、DDR5、LPDDR 漲價，DDR4 是否見頂）
2. 景氣循環高點之爭（第一季或第二季是否已見頂）
3. 製程與技術路線（1B、EUV 導入爭議，HBM 與 AI 推論客製化）
4. 籌碼集中（千張大戶持股比例高，多方視為支撐）
5. 利多不漲、股價與基本面背離

## Insider activity

Net 6mo：**資料缺口**。yf `insider` 回傳空陣列，且 Yahoo cookie/crumb 抓取失敗，無法確認內部人交易。內部人或大股東申報（公開資訊觀測站）未經本次檢索，無法確認 CEO/CFO 或其他董監事的買賣。

Notable：無可引用紀錄。

## Ownership shifts

yf `major_holders`（美國 Yahoo 口徑，對台股僅供參考）：

| 指標 | 數值 |
|---|---|
| insidersPercentHeld | 51.66% |
| institutionsPercentHeld | 15.54% |
| institutionsFloatPercentHeld | 32.15% |
| institutionsCount | 244 |

- 內部人持股比例 51.66% 的口徑可能包含大股東與關係人持股（與多方提到「千張大戶持股超過 83%」的口徑不同，需注意定義差異）。
- 機構持股變化的時間序列：本次未取得，無法判斷集中度趨勢。
- 需以 TWSE / TPEx 股東名冊與 MOPS 申報資料作為權威來源。

## Net sentiment score

**Composite：中性偏多（Neutral-to-Bullish），信心度：低。**

理由：
- 分析師面（較有依據）：14 家中 12 家買進系，近兩個月小幅增加買進與持有家數，屬偏多。
- 社群面（資料不足）：Reddit 與 StockTwits 無資料；PTT 與媒體聲量高但多空並存，無法量化。
- 專家與媒體面：近期（8 月底後）偏空評論增加，主因為景氣高點與估值疑慮。
- 信心度低的主因：(a) 社群資料多在 7 至 9 月之間，距離 12 月初約 3 個月；(b) 分析師家數與目標價在不同來源間不一致；(c) 內部人交易資料缺漏。

Divergence flag：**是（溫和）**。分析師傾向偏多，而近期媒體專家與部分論壇意見偏空或分歧，屬於「分析師偏多、散戶與專家偏謹慎」的反向訊號。但因社群資料過舊，此旗標的可靠度低，應待 12 月的新資料再驗證。

資料缺口彙整：
- Reddit：連線失敗（WebFetch 無法連 reddit.com）
- StockTwits：DNS 解析失敗（api.stocktwits.com 不在允許網域內）
- Insider：yf 回傳空值，Yahoo cookie 抓取失敗
- PTT / CMoney：僅以搜尋結果間接取得，無直接抓取
- 分析師資料時效不明（yf 與 Investing.com 家數不一致）

## Sources

- [Investing.com 南亞科共識預估](https://hk.investing.com/equities/nanya-tech-consensus-estimates)
- [Business Today 南亞科股價分析（2026/04）](https://www.businesstoday.com.tw/article/category/183008/post/202604190003/)
- [Business Today 2026/09 報導](https://www.businesstoday.com.tw/article/category/183008/post/202609010044/)
- [CTEE 南亞科報導（2026/04）](https://www.ctee.com.tw/news/20260414700723-430201)
- [UDN 南亞科分析師看法](https://udn.com/news/story/7253/9483157)
- [UDN 記憶體族群大復活 南亞科漲停（經濟日報）](https://money.udn.com/money/story/5607/9372536)
- [UDN 毛利率叩關 7 成 南亞科](https://udn.com/news/story/7253/9440595)
- [UDN 外資集體點讚 目標價上看 6 字頭](https://money.udn.com/money/story/5607/9624296)
- [UDN 大和重申買進 目標價上調](https://money.udn.com/money/story/5607/9426047)
- [UDN 大摩示警 DDR4 被低估](https://udn.com/news/story/7253/9147446)
- [Statementdog 南亞科 2408 分析](https://statementdog.com/analysis/2408)
- [PTT / disp.cc Stock 板討論串](https://disp.cc/ptt/Stock/1gO33QWg)

SENTIMENT REPORT COMPLETE
