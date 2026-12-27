# Sentiment — ASML as of 2026-12-28

資料範圍說明：依任務指示只使用 `pipeline/tools/yf` 與 WebSearch，未查詢 Reddit、StockTwits。Yahoo 相關端點於本次執行時多數遭 proxy 403 拒絕，僅部分 yf 指令回傳資料。未引用任何舊報告內容。

## Analyst consensus

rec_summary（本地 yf 工具，單位：家數）

| 評等 | 家數 |
|---|---|
| Strong Buy | 7 |
| Buy | 31 |
| Hold | 2 |
| Sell | 1 |
| Strong Sell | 0 |
| 合計 | 41 |

買進側（Strong Buy + Buy）佔 38 / 41，約 93%；賣出側 1 家，約 2%。

近四個月（0m 至 -3m）評等分布幾乎不變，僅 -3m 時 Hold 為 3 家、其餘同現值。推算為近期無顯著評等轉向。

- 升降評（upgrade/downgrade）事件明細：DATA_UNAVAILABLE（recommendations 指令只回傳各期評等計數，未列出個別券商的變動）。
- 目標價變動：DATA_UNAVAILABLE（本地工具未提供）。WebSearch 摘要提到 Wells Fargo 於 12 月中將目標價由 USD 2,400 下調至 USD 2,200，維持 Overweight；MarketBeat 彙整的共識目標價約 USD 2,161.86。此為第三方來源，未經本地工具驗證。
- 第三方評等數字（MarketBeat：2 Strong Buy / 17 Buy / 1 Hold / 2 Sell）與本地 rec_summary 不一致，本報告以本地工具數字為準。

## Retail social

- Reddit：DATA_UNAVAILABLE（依任務範圍未查詢，且 r/wallstreetbets、r/stocks 不在本次資料來源內）。
- StockTwits：DATA_UNAVAILABLE（依任務範圍未查詢）。
- X / 新聞評論（WebSearch 結果，非散戶社群原始資料）：
  - 247wallst 專欄（2026-12-21）標題語氣偏多，作者表示在約 USD 1,400 價位加碼，認為分析師下調目標價忽略了上檔空間。
  - Motley Fool 於 2026-12-16 有「股價走高」的當日報導，屬事件型新聞，無法判斷情緒強度。
  - Finimize 摘要指出股價相對於業務估值偏高，投資人意見分歧。
- 聲量（buzz volume）：DATA_UNAVAILABLE（無社群提及次數資料，無法與常態比較）。
- 主要議題（依新聞與評論歸納）：
  - 中國出口管制與國會相關行動（風險項）
  - AI 資本支出假設與目標價下修（風險項）
  - FY2027 盈餘重估（多方論點，BofA 列為 Top Pick）
  - 回購計畫：最高 €12B，期限至 2028-12-31（支撐項）
- 散戶傾向：無法從社群原始資料判定。新聞評論整體偏多但附帶明確風險，判定為混合偏多（低信心）。

## Insider activity

Net 6mo：$0 buys / $0 sells（yf insider 回傳空陣列，視為近 6 個月無資料或無申報交易）。
Notable：無。

注意：空陣列可能代表資料源缺漏而非確定無交易，建議以 SEC 或荷蘭 AFM 申報資料另行核對。CEO/CFO 交易：DATA_UNAVAILABLE。

## Ownership shifts

yf major_holders：
- 機構持股比例：約 20.0%（institutionsPercentHeld 0.19999）
- 機構家數：3,004
- 內部人持股比例：約 0.009%（insidersPercentHeld 0.00009）
- 機構持股趨勢（季度變化）：DATA_UNAVAILABLE（工具只回傳當期快照，無時間序列）。

## Net sentiment score

Composite：**偏多（bullish），信心低至中**

- 分析師側：強烈偏多。41 家中 38 家買進側，評等分布在四個月內穩定，屬高信心偏多。
- 散戶側：無原始社群數據，僅能依新聞評論判斷為混合偏多，信心低。
- 內部人側：無交易紀錄，中性（資料可能不完整）。
- 機構側：持股比例穩定但無趨勢資料，中性。
- 綜合信心降低的原因：散戶與內部人資料缺失，且 WebSearch 來源的股價數字彼此矛盾（USD 1,342 至 1,434 不等），部分來源標示為 2025 年或屬宣傳性質，因此僅採用其定性敘述。

Divergence flag：**無法判定（DATA_UNAVAILABLE）**。由於缺少散戶原始社群數據，無法確認散戶傾向是否與分析師傾向相反。新聞評論與分析師的方向一致偏多，但評論者的風險論述（中國、AI 資本支出）較分析師評等更保守，屬於論述層面的分歧，非散戶情緒的直接證據。

日期與來源備註：本任務日期為 2026-12-28，而執行環境當前日期為 2026-12-27；本報告依任務指定日期撰寫，WebSearch 結果以 2026 年 12 月為主，已排除標示為 2025 年的條目。

## 參考來源（WebSearch）
- [247wallst：分析師下調目標價但仍看到上檔空間（2026-12-21）](https://247wallst.com/investing/2026/12/21/wall-street-just-cut-asmls-target-but-im-buying-at-1400-because-theyre-missing-the-58-upside-call-still-buried-inside/)
- [Motley Fool：Why ASML Holding Stock Popped Today（2026-12-16）](https://www.fool.com/investing/2026/12/16/why-asml-holding-stock-popped-today/)
- [MarketBeat：ASML FY2026 估計彙整（2026-12-24）](https://www.marketbeat.com/instant-alerts/estimates-equities-analysts-offer-predictions-for-asml-fy2026-earnings-2026-12-24/)
- [MarketBeat：Erste Group FY2027 估計（2026-12-25）](https://www.marketbeat.com/instant-alerts/estimates-erste-group-bank-has-weak-estimate-for-asml-fy2027-earnings-2026-12-25/)
- [Finimize：ASML 資產概況](https://finimize.com/content/asmlf-asset-snapshot)

SENTIMENT REPORT COMPLETE
