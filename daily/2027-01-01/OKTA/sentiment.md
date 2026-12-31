# Sentiment — OKTA as of 2027-01-01

資料說明：本報告只使用 2027-01-01 當日可取得的來源。最新可確認的股價資料為 2026-12-24 收盤價 230.47 USD（Tickeron 引用）。Reddit 與 StockTwits 直接端點已被封鎖，未重試；散戶面向資料改以 WebSearch 轉述的二手摘要為主，缺口已標示。

## Analyst consensus

rec_summary（yf，最新月）：**34 買進**（9 Strong Buy + 25 Buy）/ **9 持有** / **0 賣出**，合計 43 家。前一個月為 33 買 / 10 持有 / 0 賣，前三個月約 34 買 / 9–10 持有 / 0 賣，評等結構基本穩定，無賣方評等。

Benzinga 彙總（2026-12-22 引用）顯示共識為 Moderate Buy / Buy，覆蓋 39 家，與 yf 的 43 家口徑不同，以 yf 為準。

近期動作（2026-12-01 第三季 FY2027 財報後，多為目標價調整，未見評等升降）：
- 調升：BTIG 維持 Buy，目標 219 → 228 USD；Baird 維持 Outperform，目標 235 → 245 USD；Citi 維持 Neutral，目標 215 → 220 USD；RBC 目標調至 235 USD（變動幅度未確認）。
- 調降：DA Davidson 維持 Buy，目標 240 → 230 USD。
- 維持：Stephens Overweight 240 USD；Needham Buy 230 USD。
- 新覆蓋：Bank of America Buy，目標 250 USD（Tickeron 引用）。
- 最高目標：Jefferies 250 USD（TheFly 彙整）。另一來源指 Jefferies 為 Hold、目標 90 USD，兩者衝突，未能確認，已列為未解決。
- 公司 FY2027 營收指引上修至 32.41–32.45 億 USD 區間（財報稿），但第四季指引低於預期，股價在 12/1 盤後下跌約 8%。

降評與升評：2026-12 至 2027-01-01 期間未找到明確升評或降評。yf `recommendations` 只回傳評等數量彙總，不含逐筆升降評歷史，因此逐筆升降評紀錄為 DATA_UNAVAILABLE。

## Retail social

- Reddit：DATA_UNAVAILABLE（直接端點被封鎖，未重試；WebSearch 亦未找到 2026-12 的 r/wallstreetbets 或 r/stocks 討論摘要）。
- StockTwits：直接端點被封鎖，未取得原始貼文。WebSearch 轉述的 2026-12-02 StockTwits 文章指散戶情緒偏看多，過去 24 小時討論量由 high 升至 extremely high，訊息量約增加 700%。文中也提到散戶對估值與財報後回檔有分歧看法。
- X / 新聞輿情：未找到可直接引用的 X 貼文。AltIndex（綜合 Reddit、StockTwits、論壇）顯示 54/100，屬中性；但同一頁的 11 月歷史值為 82，數值不一致，僅作參考。
- 討論量：相對於 2026 年 11 月與 OKTA 自身一般水準，12/1–12/3 財報前後有明顯放量，屬 spike 型態。因缺少可比較的歷史提及次數基準，無法給出量化倍數，此項為定性判斷。
- 原始貼文未逐篇閱讀，不引用貼文原文。

主要主題（依二手摘要歸納）：
1. 第四季指引偏弱 vs 營收與 cRPO 的穩健表現，市場在解讀「成長放緩」還是「短期保守」。
2. 估值偏高：分析師以 FY2028 調整後盈餘估算約 47 倍，營收倍數超過 10 倍（以 12/1 收盤約 206 USD 計）。
3. 財報後回檔與短線波動：12/3 盤中高點 244.99 USD，12/24 收盤 230.47 USD，散戶對「是否該獲利了結」有分歧。
4. 內部人賣出：散戶社群有提及，屬於偏空的對照訊號。

## Insider activity

Net 6mo（2026-07-01 至 2026-12-31，yf insider，USD M）：

| 項目 | 金額（USD M） | 筆數 |
|---|---|---|
| 公開市場買進 | 0.0 | 0 |
| 公開市場賣出 | 42.5 | 9 |
| 淨額 | -42.5 | — |

Notable（賣出，依日期由新到舊）：
- 2026-12-22 McKinnon Todd，CEO，賣出 10,338 股，約 2.3 M USD
- 2026-12-21 Kelleher Eric Robert，President，賣出 6,531 股，約 1.5 M USD
- 2026-12-18 Addison Jonathan James，Officer，賣出 6,146 股，約 1.4 M USD
- 2026-12-10 Addison Jonathan James，Officer，賣出 16,624 股，約 3.3 M USD
- 2026-09-22 McKinnon Todd，CEO，賣出 48,822 股，約 9.4 M USD
- 2026-09-02 Tighe Brett，CFO，賣出 80,000 股，約 12.9 M USD（單筆最大）
- 2026-07-08 McKinnon Todd，CEO，賣出 68,936 股，約 10.1 M USD

說明：
- 上述賣出金額依 yf 欄位計算；Dec 15（CFO）、Dec 18（董事）等列的 Value 為空，未計入，可能是稅務代扣或獎勵相關，性質未確認。
- 最近一次公開市場買進為 2026-04-16 董事 Schellhase David R 約 0.27 M USD，在 6 個月窗口之外。
- 2026-12 的賣出價格約 195–228 USD，與 9 月約 158–198 USD 的區間相比偏高，賣出集中在 CEO、CFO、President 與 Officer 等高層。

## Ownership shifts

- 機構持股比例：96.997%（流通股比例 97.5%），機構家數 1,401。
- 內部人持股比例：0.518%。
- 趨勢：只有單一時點快照，無法比較季度變化，趨勢為 DATA_UNAVAILABLE。

## Net sentiment score

Composite：**偏多（信心中低）**

依據：
- 分析師面（權重高）：34/43 買進、0 賣出，偏多，且財報後目標價多為調升或維持，僅 DA Davidson 小幅下調。
- 散戶面（權重中）：StockTwits 二手摘要偏多且討論量放大，但 Reddit 缺失、AltIndex 數值自相矛盾，樣本不足。
- 內部人面（權重中）：6 個月 42.5M USD 純賣出、無買進，偏空訊號，但高層賣出在績效與股權獎勵後常見，單看意義有限。
- 股價面：財報後由約 206 USD 反彈至 230 USD 附近，與分析師及散戶偏多一致。

信心：中低。主因是 Reddit 與 StockTwits 直接資料缺失、散戶資料依賴二手摘要、Jefferies 評等與目標價來源衝突、覆蓋家數在 39 與 43 之間不一致。

Divergence flag：**否（同向偏多）**。分析師與散戶皆偏多，但內部人明顯淨賣出，三者方向不一致，這一點值得在後續分析中追蹤，屬於需要注意的對照訊號，而非散戶與分析師背離。

資料缺口彙整：Reddit（DATA_UNAVAILABLE）、StockTwits 直接數據（DATA_UNAVAILABLE）、逐筆升降評歷史（DATA_UNAVAILABLE）、機構持股趨勢（DATA_UNAVAILABLE）、Jefferies 評等與目標（來源衝突，未解決）。

SENTIMENT REPORT COMPLETE
