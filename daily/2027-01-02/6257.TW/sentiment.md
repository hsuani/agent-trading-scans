# Sentiment — 6257.TW (矽格) as of 2027-01-02

資料說明：本次 Yahoo 端點多數連線被 agent proxy 拒絕（fc.yahoo.com / query2.finance.yahoo.com 403），Reddit、StockTwits 依任務限制未抓取，搜尋結果多為 2026 年 1 月以前的資料。以下結論信心偏低，僅供參考。

## Analyst consensus
目前 rec_summary 僅回傳 1 位分析師（strongBuy 1 / buy 0 / hold 0 / sell 0 / strongSell 0），樣本數過小，不具統計意義。近一個月（-1m 期間）也是同樣 1 筆 strongBuy，沒有評級變動。recommendations 歷史紀錄回傳為空陣列，無法判斷近期升降評等。目標價：僅見第三方網站的單一分析師 12 個月平均目標價 328.00（資料日期不明，可能早於 2026 年中），無法確認當前目標價變動。

| 項目 | 數值 |
|---|---|
| Buy 類（strongBuy + buy） | 1 |
| Hold | 0 |
| Sell 類（sell + strongSell） | 0 |
| 近期升評 / 降評 | DATA_UNAVAILABLE（歷史紀錄為空） |
| 目標價變動 | DATA_UNAVAILABLE（僅有單一來源且日期不明） |

## Retail social
- Reddit：DATA_UNAVAILABLE（本次依任務限制不使用 WebFetch，未抓取 r/wallstreetbets、r/stocks）。
- StockTwits / X：StockTwits 未抓取（同上限制）。X 端未找到可用的 2027 年資料。
- 新聞與論壇語氣（WebSearch 結果，資料多為 2025 年底至 2026 年初）：整體偏正面。經濟日報、聯合報報導的語氣以「訂單能見度升至六個月」、「淡季不淡」、「AI、ASIC、矽光子與 HPC 動能延續」為主。
- 聲量：無法量化，搜尋結果未顯示明顯的近期討論熱度指標，標為 DATA_UNAVAILABLE。
- Themes（來自新聞摘要，非散戶貼文）：
  - AI / ASIC 測試與 CPO 測試需求，法人預期可能帶動測試單價調漲（屬預估）。
  - 2026 年 11 月營收年增約 24%，累計前 11 月年增約 7%。
  - 新竹竹東中興三廠規劃 2026 年底完工，不排除 2027 年續擴產能。
  - 矽興（蘇州）廠已損益兩平。
  - 股價波動大：2025 年 12 月 11 日單日大跌約 9.6%，近半年跌幅約 38%（Goodinfo 資料，時點為 2026 年初）。
- 散戶代表性觀點：DATA_UNAVAILABLE（無 Reddit / StockTwits 樣本可引用）。

## Insider activity
Net 6mo：DATA_UNAVAILABLE。yf insider 回傳空陣列，無法區分「沒有內部人交易」與「資料端點失敗」，不應直接解讀為零交易。Notable：無。

## Ownership shifts
- 內部人持股比例（insidersPercentHeld）：約 7.87%。
- 機構持股比例（institutionsPercentHeld）：約 19.42%；占浮動股比例約 21.08%。
- 機構家數：81。
- 趨勢：僅有單一時點快照，無法判斷集中度是增加或減少。
- 補充（新聞，2026 年 1 月前後）：外資在 1 月中下旬轉為賣超，投信轉為買超（投信買超約 2,956 張）；融資餘額增減不一。此為短期籌碼，不代表 2027 年趨勢。

## Net sentiment score
Composite：**neutral（偏正面）**，信心：**低**。
- 分析師面：僅 1 位、全數買進，偏正面，但樣本不足。
- 散戶面：無可靠資料（DATA_UNAVAILABLE）。
- 新聞語氣：偏正面，但資料時效為 2026 年初以前。
- 內部人面：無資料（DATA_UNAVAILABLE）。
- 籌碼面：外資與投信方向分歧，中性。

Divergence flag：**無法判定（no）**。因缺少散戶 Reddit / StockTwits 資料，無法確認散戶語氣是否與分析師語氣相反。目前只能說新聞語氣與單一分析師評級方向一致，未見明顯背離。

SENTIMENT REPORT COMPLETE
