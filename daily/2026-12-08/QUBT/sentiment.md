# Sentiment — QUBT as of 2026-12-08

Reddit 與 StockTwits 皆無法取得, 散戶情緒部分為缺口。

## Analyst consensus
目前 4 buy / 2 hold / 0 sell (strongBuy 0, strongSell 0), 共 6 家。三個期間 (0m, -1m, -2m) 數字完全相同, 代表工具回傳的可能是同一份快照, 並非真正的歷史評等變化, 時間新鮮度低。

- 近期評等動作: 工具未提供 upgrade/downgrade 明細, 無法判定近期升降評。
- 新聞可見的分析師動作 (皆為 2025 年 12 月, 已過時約一年): Ascendiant Capital 維持 Buy; Wedbush 首次給予 Neutral。當時平均 12 個月目標價約 $20.40 (2025-12-21 數據)。
- 目標價變化: 2026 年資料無法確認。一則標題提及 "price target increased" 但無日期, 不採信。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 無法取得 (WebFetch 遭拒), 無法判斷樣本與語氣。
- StockTwits: 無法取得 (api.stocktwits.com 無法解析, 需在 session 網路設定允許該網域後才能重試)。
- X / 新聞: 2026-12-03 Finviz 報導指 QUBT 當日上漲, 歸因於分析師情緒偏正面、NSA 後量子密碼學建議, 以及同業 Riverlane 募資 $140M (報導明示此為產業消息, 非 QUBT 直接投資)。
- Benzinga 選擇權頁面 (無日期) 顯示近期選擇權交易偏負面 (負面多於正面), 僅供參考。
- 聲量: 無法量化 (缺少 Reddit/StockTwits 計數), 僅能定性判斷為低可見度資料。
- Themes (來自新聞與 2025 年末評論, 非當期散戶): 量子產業炒作與估值波動、Motley Fool 與 Seeking Alpha 認為投機性過高、短線動能易反轉。

## Insider activity
6 個月窗口 (2026-06-08 至 2026-12-08): 公開市場買入 $0, 賣出 $0。
- 唯一事件為 CEO HUANG YUPING 於 2026-08-20 的股票授予與衍生性證券轉換, 約 584,897 股, 工具回報價值約 $4.8M–$5.2M (授予價 $8.95, 轉換價 $8.14)。性質為薪酬/授予, 非市場買入。
- 2026-05-28 另有 CEO 與其他高管 (DIANAT POUYA, BEGLIARBEKOV MILAN) 的 $0 授予, 在窗口外。

窗口外的前期紀錄 (僅供脈絡, 不計入 6 個月淨額):
- 2026-03-11 General Counsel ROBERTS CHRISTOPHER BRUCE 賣出 78,262 股, 約 $0.61M (@7.85); 同日轉換 400,000 股 (@6.85, 約 $2.74M)。
- 2026-01-07 COO BEGLIARBEKOV MILAN 賣出 2,860 股, 約 $0.03M (@11.85)。
- 2025 年下半至 2025 年中有多筆大額賣出 (CEO HUANG 2025-09 賣出 100 萬股, 約 $14.4M; CFO BOEHMLER 2025-06 合計約 $6M 賣出), 但已超過一年。

解讀: 6 個月內內部人無公開市場買賣, 也無大額買入信號; 過去一年的賣出以高管與董事為主, 且多數發生在 2025 年。

## Ownership shifts
- 內部人持股 12.13%, 機構持股 48.80% (佔流通股約 55.53%), 機構家數 439。
- 工具僅提供目前快照, 無法計算季度變化, 機構集中度趨勢無法確認。

## Net sentiment score
Composite: **neutral (偏中性, 信心低)**。
- 分析師面: 偏多 (4 Buy / 2 Hold / 0 Sell), 但快照可能過時且 2025 年評論已一年以上, 權重打折。
- 內部人面: 中性 (6 個月無公開市場交易)。
- 散戶面: 無資料 (Reddit/StockTwits 缺失), 僅有 12-03 正面新聞與無日期的負面選擇權傾向。
- 整體信心: 低, 主要因散戶資料缺失與分析師資料時效性不足。

Divergence flag: **無法判定 (no)**。缺乏可靠的散戶語氣資料, 無法確認散戶與分析師是否背離。

## Data gaps / 後續
1. 允許 api.stocktwits.com 網域後重試 StockTwits。
2. Reddit JSON 端點被拒, 需替代來源或網路設定調整。
3. 分析師評等快照需以 2026 年實際升降評記錄核實 (目前數字可能過時)。

SENTIMENT REPORT COMPLETE
