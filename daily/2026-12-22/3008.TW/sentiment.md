# Sentiment — 3008.TW（大立光）as of 2026-12-22

資料狀態：Reddit 與 StockTwits 無法取得（見下方），內部人交易資料為空，分析師評級資料來自快取且有時點疑慮。整體結論信心偏低，主要依賴分析師評級。

## Analyst consensus

依 `pipeline/tools/yf.py 3008.TW rec_summary` 快取資料（期間 0m）：20 家分析師，強力買進 6 / 買進 9 / 持有 3 / 賣出 2 / 強力賣出 0。買進側（強力買進+買進）合計 15 家，約 75%。

近三個月變化（與 -3m 比較）：強力買進由 4 增至 6、持有由 4 減至 3、強力賣出由 1 減至 0。整體評級結構偏向升級，但 0m 與 -1m 數字完全相同，疑似快取未更新，需在下次刷新時確認。

外部搜尋補充：
- 2026-10：高盛維持買進，12 個月目標價由 6,263 元上調至 11,000 元（NT$），理由是切入 CPO 光通訊，並預估 2030 年 FAU 營收占比超過 50%。
- 2026-10：另一家外資將評等升至「建議加碼」，目標價 9,040 元。
- 2026-07（法說會後）：伯恩斯坦「優於大盤」，目標價 5,150 元；花旗目標價上調至 5,325 元；野村由 4,310 元調升至 6,000 元。
- 同期 Investing.com 彙整：13 買進 / 3 持有 / 2 賣出，與本工具快取的 20 家分布不一致，原因可能是統計來源或日期不同。
- 同期 CLSA 為賣出，目標價 3,261 元，是少數偏空的評等。
- 目標價分散度高（約 3,261 至 11,000 元），且 2026-10 的高盛 11,000 元與另一筆 6,231 元的高盛紀錄互相矛盾，目標價數字需以券商原始報告為準。

注意：搜尋結果中沒有 2026 年 12 月的新評級變動。最新一筆硬資料是 2026-12-05 報導的 11 月營收。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：無法取得。WebFetch 回報 `Claude Code is unable to fetch from www.reddit.com`，無法評估討論量與多空傾向。
- StockTwits：無法取得。`api.stocktwits.com` 解析失敗（DNS ENOTFOUND），需在 session 網路設定中允許此網域後才能重試。
- X / 新聞網站：搜尋結果以外資報告與媒體整理為主，沒有可辨識的散戶貼文樣本。搜尋未找到 2026 年 12 月的散戶情緒報導。
- 討論量：無法量化，無法與平時基準比較。
- 多空傾向：無法判定。

Themes（僅依新聞與研報，非散戶貼文）：
1. AI 光通訊／CPO 題材：外資將大立光定位為 AI 光通訊受惠者，是目前最主要的上調理由。
2. 營收動能轉弱：2026-11 營收約 NT$49.79 億，較 10 月減少 14.8%，較去年同期減少 6.3%；1–11 月累計約 NT$557.07 億，年增 0.3%。
3. 目標價分歧大：外資之間對 2027 年之後的獲利與 CPO 營收占比看法差異很大。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。

`pipeline/tools/yf.py 3008.TW insider` 回傳空陣列 `[]`。這不代表 6 個月內沒有內部人交易。台股董監事持股申報是在 MOPS（公開資訊觀測站）揭露，yfinance 通常沒有這類資料。Notable：無法列出。

## Ownership shifts

`major_holders` 快取資料：
- 內部人持股比例：約 28.97%
- 法人持股比例：約 28.59%（占浮動股數約 40.25%）
- 法人家數：245

缺少前後期比較，無法判定集中度是上升還是下降，ownership shifts 標示為無法判定。

## Net sentiment score

Composite: **偏多（信心低）**。

依據：分析師分布偏多（15 買進 / 3 持有 / 2 賣出），近三個月評級結構改善。扣分項：近期月營收年減、評級資料可能是舊快取、散戶與內部人資料缺失，因此只給低信心。

Divergence flag: **無法判定**。散戶情緒沒有可靠資料，無法與分析師傾向比較是否背離。若日後取得 Reddit 或 StockTwits 資料，且散戶偏空而分析師偏多，才會成為背離訊號。

資料缺口與後續：
1. Reddit 與 StockTwits 需由使用者確認網域可連線後重試。
2. 內部人交易需改從 MOPS 取得董監持股申報。
3. rec_summary 的 0m 與 -1m 數字相同，需確認快取更新時間。

Sources:
- [鉅亨速報 FactSet 調查](https://news.cnyes.com/news/id/6534591)
- [udn 野村目標價 6,000 元](https://money.udn.com/money/amp/story/5607/9624311)
- [TechNews 大立光 2026-11 財報](https://finance.technews.tw/2026/12/05/largan-3008-202611-financial-report/)
- [Investing.com 3008 技術分析](https://au.investing.com/equities/largan-precisi-technical)

SENTIMENT REPORT COMPLETE
