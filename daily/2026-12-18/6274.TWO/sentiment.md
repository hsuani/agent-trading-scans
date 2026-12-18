# Sentiment — 6274.TWO (台燿, TUC) as of 2026-12-18

資料缺口先說明: Reddit (r/wallstreetbets, r/stocks)、StockTwits、wantgoo、hao.cnyes.com 皆無法連線 (Reddit 回報無法擷取; api.stocktwits.com 與 www.wantgoo.com 與 hao.cnyes.com 的 DNS 解析失敗, 需在 session 網路設定中允許)。Yahoo 相關端點 (fc.yahoo.com, query2.finance.yahoo.com) 經 proxy 被 403 拒絕, insider 查詢回傳空陣列, 這可能是資料缺口, 不能解讀為「無內部人交易」。

## Analyst consensus
16 buy / 0 hold / 0 sell (strongBuy 5, buy 11)。與 -1m 持平; -2m 與 -3m 為 15 家 (strongBuy 5, buy 10), 近三個月內多一家 buy 評級。yfinance 只提供評級家數彙總, 沒有個別升降評等事件與目標價變動明細, 故無法列出具體 upgrade/downgrade 日期。全部評級都是買進, 沒有任何 hold 或 sell。

目標價: 唯一可得的數字來自 FactSet 調查 (經 Yahoo 財經 TW 報導, 2025 年底), 目標價約 232 元, 2026 年 EPS 中位數約 15.58 元。這份資料已超過一年, 且搜尋摘要顯示 2026-12-11 股價約 597 元 (未能直接驗證, 來自搜尋摘要)。兩者差距很大, 目標價很可能已過時, 不應直接當作現行共識目標價。

## Retail social
- Reddit: 無法取得 (擷取被拒), 無樣本討論串, 無法判斷傾向。
- StockTwits / X: StockTwits 無法連線。X 無直接資料; 僅有一次網路搜尋, 結果以交易所注意股公告與波動性為主, 沒有可引用的個別貼文。
- 搜尋摘要資訊 (未能直接驗證來源內容): 2026-12-11 單日跌約 9.95%; 公告提到當沖量占總量超過 60%, 且先前因六個營業日累計跌幅約 40% 而被列為注意股。這代表短線投機成分高, 但不等於看空情緒, 無法據此判斷散戶多空傾向。
- 基本面新聞 (同樣來自搜尋摘要, 2026-10 底的報導): 第三季毛利率 36.9%, 產能四年內近乎倍增, 價格調升與 ASIC 需求被視為兩大驅動。這是偏正面的基本面敘事。
- 聲量: 無法與歷史基準比較, 無量化提及數。
- 主要題材 (以搜尋結果可見者): 基本面與 ASIC 需求、短線高波動與當沖熱度、交易所注意股處置。

## Insider activity
資料缺口: yf insider 回傳空陣列 (Yahoo 認證失敗的情況下)。無法得知 6 個月內內部人買賣金額與身分 (CEO/CFO 或其他董監)。台股內部人申報應以 MOPS (公開資訊觀測站) 核對, 本次未能取得。
- Net 6mo: 無資料 (不以 0 計)

## Ownership shifts
- 內部人持股約 12.3%; 機構持股約 38.2% (浮動股數中約 43.6%); 機構家數 145。
- 僅有單一時點快照, 無法判斷機構集中度的變化方向。

## Net sentiment score
Composite: 偏多 (信心: 低)。
- 分析師面: 全數買進, 偏多 (信心高, 但目標價資料過時)。
- 散戶面: 無有效樣本, 無法判斷 (信心低)。搜尋摘要顯示的高波動與短線投機不等於方向性看法。
- 內部人面: 無資料, 不納入計分。

Divergence flag: 無法判定。散戶傾向資料缺失, 因此不能確認分析師與散戶是否背離。待 Reddit / StockTwits 或可用的台股論壇資料補齊後再重新評估。

## 金額單位
本報告未引用任何市值、營收或淨利金額。股價 (約 597 元) 與目標價 (約 232 元) 為每股價格, 未換算為億。

## 來源
- 分析師評級與持股: yf 工具輸出 (recommendations, rec_summary, major_holders)
- FactSet 目標價與 2026 EPS 中位數: Yahoo 財經 TW, FactSet 最新調查 台燿 6274
- 注意股與股價摘要 (未能直接開啟頁面驗證): wantgoo 6274 注意股頁面

SENTIMENT REPORT COMPLETE
