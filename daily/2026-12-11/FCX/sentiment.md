# Sentiment — FCX as of 2026-12-11

## Analyst consensus
目前彙總為 23 家分析師：7 strong buy / 12 buy / 3 hold / 1 sell / 0 strong sell，即 19 買 / 3 持有 / 1 賣，買方比例約 83%。

與前一個月相比（-1m 快照）：strong buy 由 6 增至 7，hold 由 4 減至 3，strong sell 由 1 降為 0、sell 由 0 增至 1。整體變化幅度小，屬於少數評等上調與一家由最悲觀評等轉為賣出的輕微調整；yf 工具只回傳彙總計數，無法逐家辨識升降評等。近三個月（-2m、-3m）結構穩定，買方維持 18 家左右。

目標價（WebSearch 取得，日期不一，需以原始來源為準）：
- Barclays：Overweight，目標價 $82，時間點約 2026-07-27。
- Citigroup：Buy，目標價 $66，時間點約 2026-07-28（Alexander Hacking 重申評等）。
- Investing.com 平均 12 個月目標價約 $71.73，日期不明。
- TipRanks 平均目標價約 $47.13，明顯偏舊，不採用為現況。

Barchart 的描述為「Strong Buy」共識，但其頁面日期未明。綜合來看，目標價區間高於 2026 年中以後的股價水準，分析師面偏多。

## Retail social
- Reddit：DATA_UNAVAILABLE。沙箱封鎖 reddit 網域，無法執行 r/wallstreetbets 與 r/stocks 的 JSON 搜尋。WebSearch 以 "reddit wallstreetbets" 查詢也未回傳任何 Reddit 討論串，因此無法判斷散戶論壇的熱度與多空傾向。
- StockTwits：DATA_UNAVAILABLE。依沙箱規則不重試被封鎖的主機。
- X / 新聞與論壇聊天（WebSearch 代理）：來源以 TradingView 想法、Yahoo Finance、Seeking Alpha、Simply Wall St、Finviz 為主，沒有 X 貼文可用。整體傾向偏多，聚焦在銅礦長期需求與金價、銅價高檔；但也有偏空聲音，主要擔心 Grasberg 礦區的產能與股權變動，並有評論認為股價可能跌回 40 美元以下。這些多為零星個人觀點，不足以代表群眾情緒，且部分內容已過時。
- 聲量：無法量化與典型水準比較，標記為 DATA_UNAVAILABLE。
- 主題（依 WebSearch 結果歸納）：
  1. 銅的長期結構性需求（多方主軸）。
  2. Grasberg 礦區事故、產能下修與股權調整（空方主軸，亦是最常被引用的風險）。
  3. 估值與 AI 題材相比的相對吸引力（偏中性，有人認為其他 AI 股上行空間更大）。
  4. 2026 年股價漲幅 18.3% 左右，明顯跑贏 S&P 500 的 8.5%（來源為 WebSearch 摘要，日期未完全確認）。

## Insider activity
統計區間：2026-06-11 至 2026-12-11（6 個月）。

| 項目 | 金額（USD M） | 說明 |
|---|---|---|
| 公開市場賣出 | 8.39 | 5 筆（見下） |
| 公開市場買進 | 0.00 | 無 |
| 董事薪酬股（Grant） | 約 0.11 | 非公開市場買入，屬例行配發 |
| 贈與（Gift） | 0 | Adkerson 2026-11-27 贈與 2,253 股，不計入買賣 |

Net 6mo：約 $0 買進、$8.39M 賣出，淨賣出約 $8.39M。

主要交易：
- General Counsel Douglas Nicholas Currault II（2026-08-25）：賣出 80,000 股，約 $6.28M（均價約 $78.56），同日行使選擇權 80,000 股（行權價約 $12–28）。屬行權後賣出，是區間內金額最大的一筆。
- Officer Stephen T. Higgins（2026-08-05 與 2026-07-30）：合計賣出約 $1.47M（14,277 股 @ $69.50；7,550 股 @ $63.00）。
- Officer Ellie L. Mikes（2026-08-05）：賣出 4,773 股，約 $0.33M（@ $70.00）。
- Director Lydia H. Kennard（2026-08-27）：賣出 3,798 股，約 $0.30M（@ $79.11）。

CEO（Kathleen L. Quirk）與 CFO（Maree E. Robertson）在此區間沒有公開市場交易，只有 2026-02 的既有配發與 2026-02 的 CFO 賣出（約 $2.99M，已超出 6 個月窗口）。沒有任何高層在此區間公開買進。

解讀：區間內無內部人買進，賣出集中在 2026 年 7–8 月、股價約 $63–79 區間，其中一部分是行權後的例行處分。這屬於偏負面的內部人訊號，但單一 GC 的行權賣出比例偏高，不能直接推論為對前景的看法。

## Ownership shifts
- 機構持股比例約 89.1%（institutionsPercentHeld 0.891），浮動股比例約 89.7%，機構數量約 2,654 家。
- 內部人持股約 0.72%。
- 趨勢：yf 工具只回傳當前快照，無歷史序列，無法判斷機構集中度的增減方向，標記為 DATA_UNAVAILABLE（趨勢部分）。
- 結論：機構持股極度集中，代表股價受機構資金流向影響大，散戶佔比低，散戶情緒對股價的影響可能有限。

## Net sentiment score
Composite：**偏多（信心：中）**。

- 分析師面：偏多，信心高。19/23 買方、目標價普遍高於近期股價，評等分布在各期快照間穩定。
- 內部人面：偏空，信心中。6 個月淨賣出約 $8.39M、無公開市場買進，且 CEO/CFO 未交易。
- 散戶面：無法判定（Reddit、StockTwits 均不可得，僅有 WebSearch 的零星觀點，偏多為主但樣本不足），信心低。
- 綜合：分析師與主流資訊來源偏多，內部人以獲利了結為主，兩者並存。散戶資料缺失，故整體信心降為中。

Divergence flag：**是（分析師偏多 vs 內部人偏空）**。散戶面因資料缺失無法比較，因此無法判斷散戶與分析師是否背離。內部人與分析師的背離屬於常見的「機構看多、高層獲利了結」型態，不代表明確的反向訊號。

---
資料來源與限制：
- analyst 評等與內部人交易來自 pipeline/tools/yf（yf 即時來源被封鎖，回傳 cache 資料）。
- 散戶討論與目標價日期來自 WebSearch，多數結果日期不明或為 2026 年中以前，已在正文中標示。
- 本報告為情緒資料彙整，不含交易建議。

SENTIMENT REPORT COMPLETE
