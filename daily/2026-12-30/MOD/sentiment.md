# Sentiment — MOD as of 2026-12-30

## Analyst consensus
目前 (yf rec_summary, 當月列) 9 家: 0 strong buy / 1 buy / 8 hold / 0 sell / 0 strong sell。前一個月列為 1 strong buy / 9 buy / 0 hold，即 10 家全部偏多。

| 指標 | 前一月 (-1m) | 當月 (0m) |
|---|---|---|
| Strong Buy | 1 | 0 |
| Buy | 9 | 1 |
| Hold | 0 | 8 |
| Sell / Strong Sell | 0 / 0 | 0 / 0 |

Recent moves (WebSearch, 單一來源、待確認):
- 2026-12-10: UBS 由 Buy 調降至 Neutral (來源: Arincen 評等表)。
- 2026-12-09: 另一家券商由 Overweight 調降至 Sector Weight，券商名稱未能確認。
- 2026-11-23: D.A. Davidson 目標價 250.00 (同一來源)。
- 2026-09-02: KeyBanc 維持 Overweight，目標價 280 (Benzinga)。
- 2026-07-30: B. Riley 目標價由 340 降至 305 (Benzinga)。
- 約 2026-11-12: Simply Wall St 報導平均目標價被下修 27% 至 211 (日期與口徑未完全確認)。

目標價口徑不一: Benzinga 共識目標約 265，Investing.com 澳洲版平均約 315.86 (無日期)，其他站點數字更低。各來源差異大，不宜單看一個數字。

判讀: 評等分布由「幾乎全買」轉為「以持有為主」，且 12 月有兩筆降評，方向偏弱。資料僅 yf 當月與 WebSearch 兩處，12 月降評只有單一來源支持，需後續核實。

## Retail social
- Reddit: DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 search.json 均被擋 (無法抓取)，未取得任何貼文樣本。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 無法解析 (DNS 失敗)，依規則未重試。
- X / 新聞鏈: 本次 WebSearch 僅抓到法人評等與目標價新聞，未找到可靠的散戶意見文或 2026-12 月內的社群情緒來源。
- 聲量: DATA_UNAVAILABLE (無法與典型水準比較)。
- 散戶傾向: DATA_UNAVAILABLE，無法判斷 bullish / bearish / mixed。
- Themes: 本次無社群主題資料。可觀察的主題僅來自新聞: 評等調降、目標價下修、以及「估值空間仍高於現價」的分析師說法 (來源之一指約 64% 上行空間，但口徑未確認)。

## Insider activity
6 個月窗口: 2026-06-30 至 2026-12-30。

- 公開市場買入: 無 (窗口內)。最近一次公開市場買入為 Wulfsohn William A. (Director)，2025-03-03，約 0.20M USD，窗口外。
- 公開市場賣出: 1 筆，約 0.78M USD。
  - AGEN BRIAN JON (Officer)，2026-09-10，4,306 股 @ 180.30，約 0.78M USD (4,306 × 180.30 = 776,372，已核對)。
- 衍生性證券行權 (非市場交易，金額為行權成本):
  - BRINKER NEIL DAVID (CEO)，2026-12-18，38,652 股 @ 16.73，約 0.65M USD (38,652 × 16.73 = 646,648，已核對)。此為期權行權，本資料未顯示是否同日賣出股份，需以 Form 4 補充確認。
  - AGEN BRIAN JON，2026-09-10，行權成本約 0.06M USD。
- 授予股份 (Stock Award, 價格 0): CEO、CFO、GC 及多位董事於 2026-05 與 2026-08 獲配，屬薪酬性質，不計入買賣淨額。
- 窗口外的大額賣出 (僅作背景): AGEN 2026-06-18 賣出 38,282 股，約 11.30M USD，價位 284.80–300.04；MCGINNIS 2026-06-01 賣出約 10.86M USD；ASHLEMAN 2026-06-16 賣出約 4.33M USD。

Net 6mo: 公開市場買入 0.00M USD，公開市場賣出約 0.78M USD，淨額約 −0.78M USD (僅一筆)。若計入 CEO 行權成本 (0.65M USD)，行權與賣出同時存在時需以 Form 4 判斷實際現金流向。

Notable: BRINKER NEIL DAVID (CEO)，行權 38,652 股，2026-12-18，為期權到期或行權型交易，不是市場買進。窗口內唯一公開市場賣出者為 AGEN BRIAN JON (Officer)。CFO LUCARELI MICHAEL B 在窗口內無公開市場交易 (其 2026-02 大額賣出在窗口外)。

解讀: 窗口內內部人以賣出與行權為主，無公開市場買入。2026-06 前後有集中賣出，但已在窗口之外。

## Ownership shifts
- insidersPercentHeld: 2.02%。
- institutionsPercentHeld: 100.71% (數值超過 100%，屬資料口徑問題，例如 float 與持股統計重複計算，不宜直接採用)。
- institutionsFloatPercentHeld: 102.79%，同上。
- institutionsCount: 750。
- 趨勢: DATA_UNAVAILABLE (僅有單一時點快照，無法判斷機構持股增減)。

## Net sentiment score
Composite: 偏弱 / 中性偏空 (信心: 低)。

理由:
- 分析師面 (主要有效訊號): 評等由全數偏多轉為以 Hold 為主，12 月有至少一筆降評 (UBS) 且目標價有下修跡象。方向偏空，但降評僅單一來源確認。
- 內部人面: 窗口內無公開市場買入，只有一筆 0.78M USD 賣出，偏中性偏空，但金額相對市值不大，訊號弱。
- 散戶面: DATA_UNAVAILABLE，未納入評分。
- 因散戶資料缺失，綜合分數只能反映法人與內部人兩個面向，信心低。

Divergence flag: DATA_UNAVAILABLE — 無法判斷散戶與分析師方向是否相反。若後續取得 Reddit 或 StockTwits 資料，需重新評估。

資料缺口與待核實事項:
1. Reddit 與 StockTwits 均被擋，散戶面完全缺席。
2. 2026-12-09 降評的券商未確認；UBS 降評僅單一來源。
3. yf 當月與前月評等分布差異大 (10 家偏多 → 9 家以 Hold 為主)，建議以 Benzinga 或 MarketBeat 現行評等頁核對。
4. 目標價各家口徑差距大 (約 211 至 316)，共識數字需以同一來源與同一日期比較。
5. 機構持股百分比超過 100%，屬資料口徑問題，未採用。
6. CEO 2026-12-18 行權是否同日賣出，需以 SEC Form 4 核實。

SENTIMENT REPORT COMPLETE
