# Sentiment — 2455.TW (全新) as of 2026-12-14

資料狀態：yfinance 的 Yahoo 端點在本環境被 proxy 擋下（403），`rec_summary` 與 `recommendations` 回傳相同快照，屬快取資料（預期行為）。Reddit、StockTwits、PTT、Dcard 無法直接取得內容，本報告以 WebSearch 聚合的新聞與券商評等為主。標示 DATA_UNAVAILABLE 的項目未填入任何推估值。

## Analyst consensus

快取快照（yf rec_summary）：11 家，2 Strong Buy / 8 Buy / 1 Hold / 0 Sell / 0 Strong Sell，即 10 買、1 持有、0 賣。
三個月前為 3 SB / 7 B / 1 H，結構約持平，但 Strong Buy 近一個月由 3 降為 2。
Investing.com 頁面的統計為 9 買 / 1 持有 / 0 賣（來源口徑不同，未統一）。

12 個月平均目標價約 NT$391（區間 NT$160–600，來源：Investing.com 快照，日期不明）。

近期評等變動（依日期排序）：

| 日期 | 券商 | 評等 | 目標價變動 | 來源性質 |
|---|---|---|---|---|
| 2025-08 | CLSA | 未明 | NT$150 | 舊，已過時 |
| 2025-09 | Goldman Sachs | 未明 | NT$186 | 舊，已過時 |
| 2025-12 | 美系外資 | 觀望 | NT$130 | 舊，已過時 |
| 2026-04-29 | Macquarie | Buy | NT$300 → NT$500 | Investing.com |
| 2026-05 | 美系外資（經紀商） | 未明 | 調高至 NT$290 | WebSearch 摘要 |
| 2026-07-14 | Macquarie | Buy | NT$500 → NT$600 | Investing.com |
| 2026 年中（日期不明） | 多家法人 | 偏多 | 目標價調升逾六成，理由為磷化銦（InP）缺料改善、7 月營收創高 | 經濟日報／鉅亨類新聞摘要 |
| 2026 下半年（日期不明） | 法人 | 偏多 | 上修獲利預估與目標價，7、8 月出貨增加；預估 2027 光電子營收將超越微電子 | WebSearch 摘要 |

2026-07 之後未找到新的評等動作，最新目標價可能已有變動，需以券商報告確認。

評等方向：近一年以上調為主，無下修紀錄；舊的保守評等（觀望、NT$130–186）已被大幅超越。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebSearch 未找到相關討論串，直接抓取被擋。
- StockTwits：DATA_UNAVAILABLE。
- PTT Stock 板、Dcard：WebSearch 未找到 2026-12 的相關討論串，僅有一則 PTT Stock 板 2025-10 的索引，內容不可讀。無法判斷散戶情緒方向。
- X / 新聞轉貼：無可用的 2026-12 輿情樣本。
- 聲量（mention count）：DATA_UNAVAILABLE，無法與平常基準比較。
- 量化代理指標：股價波動劇烈。Goodinfo 頁面（時點不明）顯示單段「連 4 跌、-29.03%」與「連 2 漲、+20.91%」，顯示短線籌碼或題材交易活躍。此為價格行為，不能直接推論為散戶情緒。
- 散戶傾向：DATA_UNAVAILABLE（無直接樣本）。

主題（來自新聞與法人摘要，非散戶原文）：
1. 磷化銦（InP）基板缺料改善，帶動營運動能。
2. 光通訊與 AI 資料中心需求，光電子（雷射二極體、光偵測器）占比提升。
3. 砷化鎵（GaAs）代工訂單與美系客戶新規格認證後出貨增加。
4. 估值偏高：本益比約 59–68 倍（來源時點不同），是多空討論的主要分歧點。
5. 微電子業務仍受記憶體景氣拖累（較早期報導）。

## Insider activity

Net 6mo: DATA_UNAVAILABLE（yf insider 回傳空陣列，未取得個別交易金額）。
Notable: 未識別到 CEO／CFO 或其他董監的具體交易。
補充：histock 籌碼資料顯示，2026-05 至 2026-07 多個週次，董監持股比例維持 6.05%，無變動。yf major_holders 的 insidersPercentHeld 為 5.12%，兩者口徑不同，未統一。
公司層面資本操作（非個人交易）：董事會決議發行第四、第五次無擔保轉換公司債（日期與金額未取得）；第二次無擔保轉換公司債約 NT$5.01 億，2026-01 公告，另有贖回與終止櫃檯買賣事宜。CB 發行與轉換可能帶來稀釋，不屬於內部人買賣訊號。

## Ownership shifts

- 機構持股（yf major_holders）：institutionsPercentHeld 37.25%，流通股機構持股 39.26%，機構家數 77。
- 趨勢（時間序列）：DATA_UNAVAILABLE，本次僅取得單一時點快照，無法判斷集中度是升或降。
- 外資買超：Yahoo 股市機構買賣頁存在但未能抓取，以 WebSearch 摘要提及「外資連 3 買」，時點不明。

## Fundamental cross-check（僅作數字一致性檢查）

- 2026 年 11 月營收：NT$4.68 億，月增 -0.7%，年增 64.1%。
- 2026 年 1–11 月累計營收：NT$42.06 億，年增 37.4%。
- 2025 全年營收：約 NT$33.8 億（來源寫 3.38 billion NT，已換算為億）。累計數字與年增率互相一致。
- 2026 每股獲利預估：約 NT$4.3（經濟日報摘要）。
- 股價參考：WantGoo 顯示 2026-12-10 收盤約 NT$332（PER 約 65.1）。Investing.com 另列 NT$375，日期不明，未採用。52 週區間約 NT$129.5–460。

## Net sentiment score

Composite: **偏多（bullish），信心低至中**。

- 分析師面：偏多，評等結構與目標價上修一致，信心中等。扣分因素：快照時點不一、2026-07 之後的評等動作未找到。
- 散戶面：DATA_UNAVAILABLE，無法計分。
- 價格與估值面：短線波動劇烈，PER 偏高，情緒容易反轉。

Divergence flag: **無法判定（DATA_UNAVAILABLE）**。因缺少可靠的散戶傾向樣本，不能判斷散戶與分析師是否背離。若日後取得散戶樣本，可再評估。

資料限制摘要：
- Reddit、StockTwits、PTT、Dcard 均無可用樣本。
- 內部人交易金額與 6 個月淨買賣無資料（yf 空回傳）。
- 機構持股無時間序列。
- 目標價與股價快照日期混雜，部分來源日期不明。

SENTIMENT REPORT COMPLETE
