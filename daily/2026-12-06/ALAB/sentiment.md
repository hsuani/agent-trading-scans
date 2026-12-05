# Sentiment — ALAB as of 2026-12-06

資料時點: 內部交易與分析師快照至 2026-12-01 前後; 新聞至 2026-11-24 左右。Reddit 與 StockTwits 本次無法取得, 散戶情緒為缺口 (見下方)。

## Analyst consensus
快照 (yfinance rec_summary, 25 家): 6 Strong Buy / 12 Buy / 7 Hold / 0 Sell / 0 Strong Sell。買進側 18/25 (約 72%), 無賣出評等。
近四個月趨勢: Strong Buy 由 7 降至 6, Buy 維持 11-12, Hold 在 7-8 間波動, 變化幅度小。
Recent moves: 工具回傳的 recommendations 欄位只有期間彙總, 沒有個別升降評等紀錄, 無法列出近期 upgrade/downgrade。網路搜尋找到 Stifel 維持 Buy、目標價 $200 的報導, 但文中日期只寫 "December 3" 且內容指向 AWS/Nvidia 疑慮, 較可能是 2025 年的事件, 不採信為 2026 年動態。
目標價: Barchart 平均目標價 $205.31 (日期不明, 疑為 2025 年 11 月前後的數字, 已過時)。BNP Paribas Outperform $225、BofA Neutral $230 (日期不明)。內部交易資料顯示 12/1 有成交價 $224.53, 平均目標價低於近期成交價, 需以最新目標價重新核對。
分析師數量各來源不一: 本工具 25 家, Barchart 報導 19 家。

## Retail social
- Reddit: 無資料。WebFetch 對 reddit.com 回報無法存取 (r/wallstreetbets, r/stocks 皆失敗), 本次無法評估貼文傾向與熱度。
- StockTwits: 無資料。api.stocktwits.com 解析失敗 (DNS, 需在 session 網路設定中允許該網域)。
- X / 新聞鏈: 網路搜尋結果以新聞與機構分析為主, 未找到可量化的散戶貼文量。
- 聲量 (buzz volume) 相對基準: 無法判定。
- 主要敘事 (由新聞報導歸納, 非散戶原文): 11 月連續重挫被歸因於 AI 基礎建設估值疑慮與晶片族群同步下跌; 報導稱多數跌幅非公司專屬消息 (如 11/20 跌 14.8%、11/24 跌 13.9%, 無公告); 前一季營收 $585M, 年增 153.7%, 基本面成長仍被市場關注。
- 散戶傾向: 無法判定 (bullish / bearish / mixed 皆不下結論)。

## Insider activity
Net 6mo (2026-06-06 至 2026-12-05): 公開市場買進 $0M; 賣出 約 $202M (去除重複列後; 原始加總 $253M)。Grant 與 gift 不計入金額。
- 去重說明: CEO Jitendra Mohan 與 President Sanjay Gajendra 在 2026-08-17 及 2026-11-16 各有一筆數量與金額完全相同的賣出列 (合計約 $50.7M 疑為同一筆交易重複列報)。Tate 2025-08-07 也有重複列, 但不在本視窗。
Sellers (去重後, M USD): Manuel Alba (Director, 間接持有) 約 $132.5M, 其中 2026-07-01 約 $80M、2026-09-01 $51.3M; Jitendra Mohan (CEO) 約 $50.7M (8/17 $30.8M、11/16 $19.9M); Sanjay Gajendra (President) 約 $50.7M (同上對應列); Stefan Dyckerhoff (Director) 約 $15.6M, 按季固定 12,499 股賣出; Philip Mazzara (General Counsel) 約 $3.2M; Bethany Mayer (Director) 約 $0.3M; Germaine Cota (Officer) 忽略不計。CFO Michael Tate 本視窗無賣出 (最後一筆 2026-02-17)。
Notable: 2026-05-21 President Gajendra 賣出 $116.1M (400,000 股, 約 $289-293), 在 2026-05 至 2026-12 期間為最大單筆之一, 但未計入 6mo 內 (於 5 月份發生, 位於本視窗 6/6 之前) — 註: 5/21 在視窗外, 不計入上方 $202M。
解讀: 本視窗無任何內部人買進, 賣出集中於股價高點附近 (7-9 月 $310-468, 11 月 $201-225 亦有賣出), 其中部分可能為計畫性 (10b5-1) 出售, 但工具未標註交易計畫, 無法確認。

## Ownership shifts
- 內部人持股 10.1%, 機構持股 74.3%, 機構持有者 1,380 家 (快照)。
- 只有單一時點資料, 無法判定機構集中度趨勢。Stefan Dyckerhoff 與 Manuel Alba 為董事, 持股以間接方式列報。

## Net sentiment score
Composite: NEUTRAL (信心: 低)
- 分析師面: 偏多 (72% Buy, 0 Sell), 但目標價快照過時, 權重打折。
- 內部人面: 偏空 (6 個月淨賣出約 $202M, 無買進)。部分可能為計畫性出售, 且股價已由高點大幅回落, 解讀需保守。
- 散戶面: 無資料, 不納入評分。
- 價格面: 自 7 月高點 (約 $430-468) 回落至 11 月低點 (約 $191) 後, 12/1 有成交於 $224.53, 波動劇烈。

Divergence flag: YES (有限度) — 分析師偏多與內部人淨賣出方向相反。散戶傾向無資料, 無法判斷是否與分析師相反; 此旗標僅反映 "分析師 vs 內部人", 不代表散戶。

## Data gaps and caveats
- Reddit / StockTwits 皆不可用, 散戶情緒部分無結論。
- rec_summary 與 recommendations 回傳相同的彙總數字, 無評等變動歷史。
- 網路搜尋的部分來源 (bvwd.ca.gov, lbsim.ac.in) 內容疑為自動生成, 未採用。
- 本報告無交易建議。

Sources:
- [Trefis: What Just Happened To Astera Labs Stock (2026-11-06)](https://www.trefis.com/articles/623343/what-just-happened-to-astera-labs-stock/2026-11-06)
- [Trefis: What Pulled Astera Labs Stock Down (2026-11-25)](https://www.trefis.com/stock/alab/articles/628968/what-pulled-astera-labs-stock-down/2026-11-25)
- [Trefis: Why Is Astera Labs Stock Falling Again (2026-11-17)](https://www.trefis.com/stock/alab/articles/625789/why-is-astera-labs-stock-falling-again/2026-11-17)
- [Trefis: What Sent Astera Labs Stock Lower (2026-11-23)](https://www.trefis.com/stock/alab/articles/627706/what-sent-astera-labs-stock-lower/2026-11-23)
- [Barchart: Down 45% from its 52-week high](https://www.barchart.com/story/news/36331064/down-45-from-its-52-week-high-wall-street-still-loves-this-semiconductor-stock)
- [Finviz: Stifel reaffirms Buy on ALAB (日期待確認)](https://finviz.com/news/247545/stifel-reaffirms-buy-on-astera-labs-alab-says-nvidiaaws-concerns-are-overblown)

SENTIMENT REPORT COMPLETE
