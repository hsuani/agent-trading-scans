# Sentiment — SMCI as of 2026-12-21

資料可得性摘要: 分析師評等與內部人交易來自 yf 快取 (Yahoo 即時連線遭代理阻擋，屬預期情況); 機構持股僅有單一快照，無趨勢; 散戶情緒 (Reddit、StockTwits) 於本次執行中無法取得當期資料，標記為 DATA_UNAVAILABLE。

## Analyst consensus

單位: 家數 (未加權)

| 評等 | 家數 | 占比 |
|---|---|---|
| BUY (含 Strong Buy) | 4 | 22% |
| HOLD | 11 | 61% |
| SELL (含 Strong Sell) | 3 | 17% |
| 合計 | 18 | 100% |

前期對照 (yf 期間標記 -2m，即約兩個月前): BUY 5 / HOLD 11 / SELL 3，合計 19 家。目前 BUY 由 5 降為 4、總家數由 19 降為 18，HOLD 持平。整體仍以 HOLD 為主，評等結構無明顯轉向。

最近評等與目標價變動 (來自 WebSearch 摘要，日期與數字彼此不一致，僅供參考):
- Raymond James: Buy，目標價由 $48 上修至 $65 (2026-11-04)
- GF Securities: 升評為 Buy，目標價 $48
- Citigroup: 目標價上修至 $45，維持 Neutral
- Mizuho: 重申 Hold，目標價 $44 (2026-06-01)
- Bank of America: Underperform，目標價 $39
- Susquehanna: 目標價 $18 (評等偏空)
- Goldman Sachs: 評等偏空 (Sell 或 Negative，來源為 TIKR，日期不明)
- 共識目標價: 24/7 Wall St. (2026-12-17) 引用 $43.60; Barchart 引用平均 $35.87 (日期不明)。兩者差距約 $7.7，無法確認何者為當期值。

注意: 另一篇 Webull 摘要稱 29 家中 20 家為 Buy 且無 Sell，與 yf 計數 (4 Buy / 3 Sell / 11 Hold) 差距極大，判定為過時或定義不同，不採用。

## Institutional flow

- 機構持股占比: 67.9% (流通股占比 77.7%)，機構家數 1,266
- 內部人持股占比: 12.6%
- 流向: DATA_UNAVAILABLE (yf 僅提供單期快照，無季度持股變化，無法判定增減方向)

## Retail social

- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE。WebFetch 對 reddit.com 回傳封鎖錯誤，本次未取得當期貼文樣本。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 在本次環境無法解析 (DNS 失敗)，需在 session 網路設定中允許該網域。
- 最近可查到的散戶情緒紀錄 (皆非 2026-12 當期):
  - 2026-03 DOJ 晶片走私調查報導後，StockTwits 情緒一度降至 "extremely bearish" (6/100)，接近 2024 年低點。
  - 同月稍晚，情緒回升至偏多，散戶對走私醜聞後的反彈仍偏樂觀。
  - Reddit 情緒在 2026-03 曾由 82 急降至 12，r/stocks 主要討論為單日股價大跌 26%。
  - 另有一則 StockTwits 摘要提到 Q4 初步業績更新 (record backlog，約 $60B 訂單) 後盤後大漲逾 25%，情緒自 bearish 轉為 neutral，時間點不明。
- 量能: 無法與當期基準比較 (DATA_UNAVAILABLE)。
- 主要主題 (依歷史資料歸納，非當期):
  - 訂單與 AI 伺服器需求 (backlog、AI 支出浪潮)
  - 晶片走私 / DOJ 調查的法律風險
  - 會計與申報延遲、增資稀釋、現金消耗
  - 2026-02 季報為下一個關鍵檢核點

## Insider activity

視窗: 2026-06-21 至 2026-12-21 (6 個月)

- 淨額 (已計價交易): 買入 約 $0.05M，賣出 約 $7.72M，淨賣 約 $7.67M
- 買方: 1 筆公開市場買入，Director Angel Scott，2026-11-06，1,715 股，約 $29.12/股，約 $0.05M
- 賣方: 1 筆大額賣出，CEO Charles Liang 及其關聯的 >10% 受益人 (Liu Liang Chiu-Chu Sara，董事) 申報同一筆交易，2026-09-04，200,000 股，成交價 $36.60–40.00，約 $7.72M。已去重，僅計一次。
- 其他: 2026-06 至 2026-11 間有多筆 Officer / CFO / 董事之申報但未附價格 (多為獎酬歸屬或稅款扣繳性質)，無法估值，未計入淨額。
- 過去 6 個月之外的參考: 2026-05-26 CEO 與關聯受益人各 340,000 股贈與 (無對價)；2025-06 至 2025-07 CEO 大額賣出 (約 $12M–13.5M 等級)。

重點人物:
- Charles Liang (CEO) 與關聯受益人 Liu Liang Chiu-Chu Sara 為 6 個月內最大賣方，單筆 $7.72M。
- David Weigand (CFO) 近 6 個月以申報為主，未見大額公開市場賣出。
- Director Scott Angel 為唯一買方，金額小。

## Ownership shifts

- 快照: 機構 67.9%，內部人 12.6%，機構家數 1,266。
- 趨勢: DATA_UNAVAILABLE (無歷史季度持股資料)。

## Net sentiment score

綜合判斷: **偏中性至偏空 (neutral-to-bearish lean)**，信心: 低。

依據:
- 分析師: 多數為 HOLD (61%)，BUY 22% 與 SELL 17% 相當，整體無明顯方向，略偏保守。目標價共識 (約 $36–44) 在近期參考價位附近，上行空間有限。
- 內部人: 6 個月淨賣 $7.67M，但由單一 CEO 關聯交易主導，且公開市場買入同時存在，訊號有限。
- 散戶: 當期 DATA_UNAVAILABLE，無法納入。歷史上情緒波動大，且對法律與會計新聞反應劇烈。
- 機構: 持股比重高，但缺乏趨勢數據，無法判定流向。

信心偏低的原因: 散戶當期資料缺失、機構趨勢缺失、分析師目標價來源互相矛盾。

Divergence flag: **無法判定 (DATA_UNAVAILABLE)**。分析師端為中性偏保守，散戶端缺當期資料，因此無法確認兩者是否背離。若後續取得當期 StockTwits 或 Reddit 資料，應優先檢查散戶是否在 HOLD 共識與內部人賣出背景下仍偏多。

SENTIMENT REPORT COMPLETE
