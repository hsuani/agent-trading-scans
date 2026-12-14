# Sentiment — 3363.TWO (上詮) as of 2026-12-14

資料說明：yf 工具回傳疑似 cache（Yahoo cookie/crumb 取得失敗，部分 proxy 連線被 403），以下分析師與股東數據皆視為「快照」而非即時資料。Reddit / StockTwits / PTT / Dcard 在本次環境中無法直接取得，社群面以 WebSearch 結果替代，樣本極少。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| Yahoo 評等分布（rec_summary，0m） | Strong Buy 1 / Buy 1 / Hold 1 / Sell 0 / Strong Sell 0 | 共 3 家；與 -1m、-2m 期數字幾乎相同，疑似 cache，非逐月變化 |
| 統一證券（2026-09） | Neutral（中立） | 預估 2026 / 2027 營收 20.97億 / 76.54億 TWD；EPS -1.4 / 8.38 TWD；認為股價已反映 CPO 量產預期 |
| 高盛（日期不明） | 初次買進 | 預估 2025–2030 淨利 CAGR 250%；報導日期無法確認是否為最新 |
| 外資（2025-08） | 加碼 | 目標價上調至 415 TWD；舊資料，僅供歷史參考 |

Recent moves: Yahoo recommendations 歷史清單無逐筆升降評日期，**升降評明細 DATA_UNAVAILABLE**。2026 年 12 月內未找到新的目標價調整或評等變動公告。

Consensus tilt：偏中性至小幅偏多（Yahoo 樣本 2 買 / 1 持有；本土券商 Neutral）。樣本數少，且目標價數字多為 2025–2026 年中舊值，不能視為 12 月共識。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（直接抓取被阻擋，本次未取得貼文）。
- StockTwits：DATA_UNAVAILABLE（台股覆蓋極低，且直接抓取被阻擋）。
- PTT Stock / Dcard 股票版：WebSearch 未找到相關討論串，DATA_UNAVAILABLE。
- X / 新聞鏈：WebSearch 結果以新聞與產業文章為主，未見散戶貼文。Goodinfo 標題顯示 2026-12-03 矽光子題材股漲停，屬產業題材連動，未必代表上詮本身的散戶情緒。
- 聲量（buzz volume）：無法量化。以新聞覆蓋量來看，上詮 2026 年全年多次出現在 注意股 / 處置股 報導中（3 月、5 月、6 月、11–12 月），題材熱度高，但這是交易所處置資訊，不是散戶言論。
- 散戶傾向（tilt）：**無法判定**。缺乏社群原文，不應以新聞或價格走勢推斷散戶多空。
- 主要題材（來自新聞，非社群）：
  - 矽光子 / CPO 與 FAU 量產進度（3.2T 為主，2027 年推進至 6.4T）
  - 台積電 CPO 合作關係（媒體描述為唯一與台積電 CPO 有合作的光通訊廠，屬媒體說法）
  - 2026 年 Q3 自結 EPS -0.06 TWD，資本支出擴產（有 17.5億 與 21.9億 兩種說法，見風險段）
  - 股價劇烈波動與交易所注意 / 處置措施

## Insider activity

Net 6mo: **DATA_UNAVAILABLE**。yf insider 回傳空清單 `[]`，這不能直接解讀為「無交易」，因為台股董監持股申報（公開資訊觀測站）未被此工具涵蓋，且資料可能為 cache。
- Notable: 無可驗證的 CEO / CFO / 其他董監買賣紀錄。

## Ownership shifts

- insidersPercentHeld：26.4%（yf 快照）
- institutionsPercentHeld：11.0%；institutionsFloatPercentHeld：15.0%
- institutionsCount：35
- 趨勢（季度變化）：**DATA_UNAVAILABLE**，只有單一時點快照，無法判斷集中度方向。

## Price-tape context（非社群，但為市場情緒代理）

- 2026-05-26：收盤 885 TWD，近 5 日 +14.19%，因借券賣出比率偏高列為注意股（時報報導）。
- 2026-06-26：收盤 575 TWD，列為注意股；近 3 日 -16.06%，近 5 日 -19.24%（時報報導）。
- 2026-12-11：盤中 13:30 快照 243.50 TWD，較前收 270.50 下跌 9.98%，成交 827 張（玩股網快照，**非收盤價**）。
- 2026-11-24 至 11-30：曾列處置（wantgoo 頁面），此期間已結束；12 月目前是否仍在處置/注意名單內：**未能確認**。
- 自 5 月高點 885 至 12/11 盤中 243.5，區間跌幅約 -72%。這是最強的市場端負面訊號。

## Net sentiment score

Composite: **偏中性，信心低（low confidence）**

- 分析師面：小幅偏多至中性（樣本 3 家，部分資料過舊）。
- 散戶面：無法判定（社群資料 DATA_UNAVAILABLE）。
- 市場 / 交易面：偏空（價格大幅回落、近期單日跌近 10%、曾多次被列注意 / 處置）。
- 內部人與股東：DATA_UNAVAILABLE，無法加分或扣分。

Divergence flag: **無法判定（insufficient data）**。分析師傾向與價格走勢方向不一致（分析師偏中性至買進、價格大跌），但缺少散戶社群資料，不能確認散戶是否與分析師相反。

## 資料品質與待核對事項

1. 股價 243.50 為 12/11 盤中快照，不是收盤價，且只有單一來源（玩股網），需與交易所資料核對。
2. 資本支出數字不一致：一則報導為「新增 21.9億」，另一則為「總額 17.5億」，單位均為 億 TWD，口徑未確認。
3. 2026 年 Q3 EPS 為 -0.06 TWD（公司自結），與統一證券 2026 年 EPS -1.4 TWD 的全年預估方向一致（虧損），但未能用股本數做 EPS × 股數 ≈ 淨利的交叉驗證，因本次資料未取得股本。
4. Goodinfo 與 Yahoo 頁面日期為 2025-11 至 2026-01，屬舊資料，未用於本報告的結論。
5. 2026 年初法人預估 2026 年 EPS 2.76 TWD，與 Q3 實際虧損、統一 EPS -1.4 TWD 差距極大，屬過時預估，應視為無效參考。
6. 金額單位統一為 億 TWD（營收、資本支出），未與 B 混用。

## 參考來源（WebSearch 結果）

- https://www.wantgoo.com/stock/3363/disposition
- https://wantrich.chinatimes.com/news/20260611900093-420101
- https://wantrich.chinatimes.com/news/20260629900092-420101
- https://wantrich.chinatimes.com/news/20260909900236-420101
- https://uanalyze.com.tw/index.php/articles/7027639885
- https://uanalyze.com.tw/index.php/articles/527839571
- https://money.udn.com/money/story/5607/9604427
- https://poorstock.com/stock/3363

SENTIMENT REPORT COMPLETE
