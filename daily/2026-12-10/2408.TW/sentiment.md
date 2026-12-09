# Sentiment — 2408.TW 南亞科 Nanya Technology as of 2026-12-10

資料來源狀態：yf 工具的 rec_summary / recommendations 與 major_holders 有回傳（cache 值）；insider 回傳空陣列；Reddit、PTT、StockTwits、TWSE 無法直接存取，散戶面僅以 WebSearch 新聞與論壇摘要代替。

## Analyst consensus

yf rec_summary（最新期 0m）：4 strongBuy / 8 buy / 2 hold / 1 sell / 0 strongSell，共 15 家，買進系（strongBuy + buy）佔 12 家，約 80%。近三個月趨勢：hold 由 0 家到 2 家，buy 由 7 家升到 8 家，sell 維持 1 家，整體偏多且未見明顯降評潮。

| 項目 | 來源 | 數值 |
|---|---|---|
| 評級家數 | yf rec_summary 0m | 15 家（4 SB / 8 B / 2 H / 1 S） |
| 評級家數 | Investing.com（WebSearch） | 12 家，11 買 / 1 賣（頁面未標日期） |
| 評級家數 | 另一 Investing.com 頁（WebSearch） | 12 家，9 買 / 2 持有 / 1 賣（頁面未標日期） |
| 平均目標價 | Investing.com 繁中頁 | 約 548 TWD（範圍 150 至 720） |
| 平均目標價 | Investing.com 英文頁 | 654.88 TWD（範圍 447 至 850） |
| 平均目標價 | Fintel / Nasdaq | 288.29 TWD（範圍 41.41 至 420.00） |

目標價衝突說明：三組平均目標價相差超過兩倍，且最低值分別為 41、150、447 TWD，代表各來源的樣本期間、幣別換算或統計口徑不同，無法互相對齊。本報告不採用單一平均值作為結論，只確認「多數券商偏多、目標價離散度極大」。

近期個別券商動態（WebSearch，多為 2026 上半年至 12 月初）：
- 7 月法說後：瑞銀由 495 上調至 555 TWD；摩根士丹利由 550 上調至 580 TWD。
- Macquarie 買進、目標價 552 TWD；JPMorgan 買進、目標價 710 TWD（引自 Investing.com）。
- 台新投顧目標價 470 TWD（12 月前後報導）。
- 富邦投顧目標價 305 TWD（1 月報告，屬較早期）。
- 大摩 4 月曾維持「中立」、目標價 278 TWD，與 7 月的 580 TWD 之間的時序與口徑需再查證，兩則新聞對大摩的描述不一致。
- 花旗 1 月給予「賣出」、目標價 41 TWD，為最悲觀的單一樣本，屬較早期觀點。

評等變動的時間點資料：yf recommendations 工具回傳的是月度家數分布，不含逐筆升降評事件，因此「近期升降評」僅能由 WebSearch 片段拼湊，完整性不足。

## Retail social

- Reddit（r/stocks、r/wallstreetbets）：DATA_UNAVAILABLE（站台被封鎖，未重試）。
- PTT / Dcard：DATA_UNAVAILABLE（未取得可引用的原始貼文）。
- StockTwits：DATA_UNAVAILABLE。
- 新聞與媒體轉述的散戶面（WebSearch 代理）：
  - 12 月初：上週（11/30 至 12/4）股價單週大漲約 16.4%，居記憶體族群之冠，當週主要推力是 11 月營收年增 365.4%。
  - 多方論點：籌碼相對乾淨，12 月為年底作帳旺季，有反彈契機（富邦投顧、統一投顧等觀點）。
  - 保守論點：景氣循環股在獲利高峰時帳面本益比往往最低，需防「低本益比陷阱」，建議分批布局（啟發投顧分析師）。
  - 散戶社群情緒在較早期（10 月前後）偏悲觀，有報導用「基本面鬼故事」形容散戶自嘲；9 月前後則有「奇蹟之年」的樂觀說法。
  - 另有懷疑派指出外資喊高目標價恐是為散戶接盤，代表社群內部分歧明顯。
- 聲量估計：屬於記憶體族群熱門標的，WebSearch 可見多篇媒體報導，但無法量化 Reddit/PTT 提及次數，聲量只能定性為「高於一般個股」。

Retail tilt：偏多但有明顯分歧。近期（12 月初）以多方聲音為主，保守派與「低本益比陷阱」論述同時存在。

Themes（重複出現的主題）：
1. AI DRAM 景氣循環與營收爆發（11 月營收年增 365.4%）。
2. 低本益比是否為景氣高點的警訊。
3. 外資目標價離散與是否為散戶接盤。
4. 中國長鑫存儲（CXMT）競爭擔憂。
5. 年底籌碼與作帳行情。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。yf insider 工具回傳空陣列，無法判斷為零交易或資料缺漏，因此不推定為零。

Notable：無可引用的董監事或經理人買賣紀錄。

## Ownership shifts

- yf major_holders 快照：insidersPercentHeld 51.66%，institutionsPercentHeld 15.40%，institutionsFloatPercentHeld 31.86%，institutionsCount 241。
- 註：insidersPercentHeld 高達約 52%，通常反映大股東與關係人持股比重高，實際流通股比例偏低，此為一般解讀，工具本身未標註具體股東名稱。
- 趨勢：工具僅回傳單一時點快照，無歷史序列，無法判定增減趨勢。
- WebSearch（Fintel）顯示上一季持有機構數減少 16 家（約 -24.24%），但同一來源指出單一大型持有人增加該股配置約 19.61%，兩者方向不一，需以 13F 或 TWSE 公告核實。

## Net sentiment score

Composite：**偏多（bullish）**，信心度：**中低**。

判斷依據：
- 分析師面偏多（約 80% 買進系，但平均目標價來源衝突，離散度大）。
- 散戶面於 12 月初偏多，但論壇資料缺失，僅有媒體轉述，且多篇來源日期偏早。
- 內部人資料缺失，無法納入權重；機構數量變動方向不一。
- 信心度受限於：散戶社群來源全數不可得、目標價口徑不一、價格資料在多個來源間不一致（某頁顯示約 162 TWD，與其他頁面的 360 至 430 TWD 區間明顯不符，應視為過期或錯誤資料）。

Divergence flag：**否（no）**。分析師面與散戶面方向一致，皆偏多；但散戶內部存在「低本益比陷阱」與「外資目標價是否為散戶接盤」的質疑，屬於方向內部分歧，而非與分析師反向。若後續 PTT 或 StockTwits 資料取得後轉為偏空，才應重新評估是否觸發背離旗標。

## 資料缺口與待核實項目

1. 內部人交易（6 個月）：DATA_UNAVAILABLE。
2. Reddit、PTT、StockTwits：DATA_UNAVAILABLE。
3. 分析師家數與平均目標價三來源衝突，需以 TWSE 公告或券商原始報告為準。
4. 11 月營收 NT$47,328,491 千元（約 473.3 億 TWD）與年增 365.4% 之數字，目前僅見於單一或少數媒體轉述，未在 TWSE 原始公告中核對。
5. 股價在多個來源間不一致，本報告未引用任何價格作為分析依據。
6. 大摩 4 月 278 TWD（中立）與 7 月 580 TWD 的時序矛盾，需以原始研究報告確認。

## 來源

- yf 工具輸出：rec_summary、recommendations、insider（空）、major_holders（本地 cache）。
- WebSearch：Investing.com 南亞科共識頁（繁中、英文、其他地區版本）、Fintel/Nasdaq 目標價報導、Futurum 2026 AI DRAM 文章、Simply Wall St 目標價更新、中時新聞（wantrich.chinatimes.com）與自由時報相關報導（2026 年 10 月至 12 月）、經濟日報/工商時報/UDN 相關報導（2026 年 1 月至 7 月）。

SENTIMENT REPORT COMPLETE
