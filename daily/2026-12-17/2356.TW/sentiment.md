# Sentiment — 2356.TW 英業達 as of 2026-12-17

## Analyst consensus
yfinance `rec_summary` 回傳 10 位分析師：2 strongBuy / 1 buy / 7 hold / 0 sell / 0 strongSell。
**BUY % = 30%**（strongBuy + buy = 3 / 10），HOLD 70%，SELL 0%。

- 平均目標價：DATA_UNAVAILABLE（工具未提供）。網路二手來源數字不一致：Investing.com 快照約 53 至 56 TWD，FactSet 共識中位數約 55 TWD，目標價範圍 36 至 77 TWD；日期多半不明或早於 2026 年 9 月，不採信為當前值。
- 近期評等變動（WebSearch 二手快照，未經 yf 交叉驗證）：Goldman Sachs 2026-09-30 維持 Hold（目標 61 TWD）；Macquarie 2026-08-13 升至 Hold（目標 63 TWD）；JPMorgan 2026-08-12 維持 Hold（目標 58 TWD）。另有 JPMorgan 2026-05-13 維持 Buy（目標 71 TWD）的紀錄，與 8 月的 Hold 不一致，時序需再確認。
- `recommendations` 歷史資料與 `rec_summary` 四個期間（0m 至 -3m）完全相同，評等分布在 3 個月內沒有變化，疑為快取或未更新資料，評等動向的可信度有限。

整體傾向：以 Hold 為主的中性共識，沒有任何 Sell 評等。

## Retail social
- Reddit：DATA_UNAVAILABLE（依任務指示改用 WebSearch，未直接抓取；WebSearch 未回傳 r/wallstreetbets 或 r/stocks 相關串）。
- StockTwits：DATA_UNAVAILABLE（任務指示未抓取，未驗證）。
- PTT：WebSearch 未找到可引用的 2026 年討論串。
- Dcard：可見股票相關貼文偏少。有一則年底長期持有推薦文，留言認為公司擴產可能與大客戶長單有關，屬個人推測，樣本數不足以代表整體散戶情緒。其餘多為求職與工作環境討論，與股價無關。
- poorstock.com 股票討論區：內容零散，部分頁面含 AI 自動生成的技術分析，可信度有限。
- 聲量：DATA_UNAVAILABLE（無法取得提及次數，僅能定性判斷為低至中等，缺乏與歷史基期的比較）。

散戶語氣：整體偏正面，主軸是 AI 伺服器擴產與營收成長；但股價走弱後有疑慮。查到的少數貼文多為長期持有與基本面敘事，沒有明顯的情緒極端訊號。

主要主題（依 WebSearch 結果歸納）：
1. AI 伺服器擴產與大客戶長單（Dcard 留言，個人推測）
2. 營收創高（EBC 報導指出 2025 年全年合併營收約 6,911.9 億 TWD，2026 年第一季單季約 2,003 億 TWD，年增約 28%；Wantgoo 報導 6 月單月營收約 1,022 億 TWD）
3. 股價弱勢與處置股標示（Wantgoo 頁面標題含 disposition，摘要提及處置股標示，狀態未經交易所公告核實）
4. 配息：EBC 報導最新現金股利為每股 2.0 TWD

股價參考（二手來源，未交叉驗證）：玩股網頁面顯示 2026-12-11 收盤約 39.95 TWD，單日跌約 3.03%。此價位低於分析師目標價區間（約 53 至 56 TWD）。

## Insider activity
Net 6mo: DATA_UNAVAILABLE。`insider` 工具回傳空陣列，無法區分「無申報」與「資料缺漏」，不可推論為零交易。
Notable: DATA_UNAVAILABLE（無 CEO、CFO 或其他董監事的交易紀錄可引用）。

## Ownership shifts
`major_holders`（單一時點快照）：
- 內部人持股 28.54%
- 機構持股 24.49%（占流通股約 34.27%）
- 機構家數 170 家

`inst_holders` 回傳空陣列。機構持股的時間序列趨勢：DATA_UNAVAILABLE，僅能確認單一時點的集中度，無法判斷增減方向。

## Net sentiment score
Composite: **neutral**（信心：低）

- 分析師面：中性偏保守。BUY 30%、HOLD 70%、SELL 0%，但評等歷史疑為快取，可信度有限。
- 散戶面：偏正面但樣本稀少，主軸為 AI 擴產與營收成長，缺乏量化聲量與情緒指標。
- 內部人面：DATA_UNAVAILABLE，無法納入評分。
- 機構面：持股集中度高（內部人加機構合計超過一半，以 major_holders 的 28.54% 與 24.49% 相加計），但缺趨勢資料。

Divergence flag: **no（資料不足，無法確認）**。散戶敘事偏正面，分析師偏 Hold，兩者方向大致不衝突，但若 2026-12-11 的股價與目標價區間差距屬實，市場價格相對分析師目標價偏弱，這點值得下游代理人核實，不應視為確認的背離訊號。

## 資料限制
- yfinance 的 `rec_summary` 與 `recommendations` 數字完全相同，且 4 個期間不變，疑為快取。
- Yahoo 相關端點（guce、query2、fc）遭 proxy 403 拒絕，`inst_holders` 與 `insider` 皆空，可能是網路限制造成，非資料本身不存在。
- WebSearch 結果多為日期不明的快照，數字互相衝突，只能作為方向性參考。
- 所有 TWD 金額以億 TWD 表示，未與 B 單位混用。

## 摘要表

| 維度 | 判讀 | 來源 |
|---|---|---|
| 分析師 BUY 比例 | 30%（3 / 10），HOLD 70%，SELL 0% | yf rec_summary（疑為快取） |
| 平均目標價 | DATA_UNAVAILABLE（二手來源約 53 至 56 TWD，未驗證） | WebSearch：Investing.com、FactSet 快照 |
| 近期評等變動 | Goldman Hold（09-30）、Macquarie 升 Hold（08-13）、JPMorgan Hold（08-12），JPM 05-13 另有 Buy 紀錄 | WebSearch 二手快照，未交叉驗證 |
| 散戶情緒 | 偏正面，樣本少，主軸為 AI 擴產與營收成長 | WebSearch：Dcard、poorstock |
| 散戶聲量 | DATA_UNAVAILABLE（定性：低至中） | 無可用計數來源 |
| Reddit / StockTwits | DATA_UNAVAILABLE（依指示改用 WebSearch） | 任務指示 |
| 內部人交易（6 個月） | DATA_UNAVAILABLE（工具回傳空） | yf insider |
| 機構持股趨勢 | DATA_UNAVAILABLE（僅單一快照） | yf inst_holders（空）、major_holders |
| 持股集中度 | 內部人 28.54%、機構 24.49%（流通股 34.27%）、170 家機構 | yf major_holders |
| 營收動能 | 2025 年約 6,911.9 億 TWD；2026 Q1 約 2,003 億 TWD（年增約 28%） | WebSearch：EBC、Wantgoo（未經財報核實） |
| 股價與處置標示 | 2026-12-11 收盤約 39.95 TWD，處置股狀態待核實 | WebSearch：玩股、Wantgoo |
| 綜合情緒 | 中性（信心低） | 本報告綜合判斷 |
| 背離旗標 | 否（資料不足，無法確認） | 本報告綜合判斷 |

SENTIMENT REPORT COMPLETE
