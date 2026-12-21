# Sentiment — 5455.TWO as of 2026-12-21

> **標的核對警示（最優先）**：任務指定 5455.TWO 為「英特磊」，但本次 yf 快取的 `info` 欄位顯示 5455.TWO 為 **Sheng Yi Development Co., Ltd（昇益開發股份有限公司，上櫃，建材營造／住宅大樓開發）**。WebSearch 亦確認 5455 為昇益。英特磊（IET-KY）代號為 **4971**（上櫃，化合物半導體磊晶片）。本報告依指定代號 5455.TWO 執行，所有數字皆屬 5455（昇益），**不可套用於英特磊**。上游需確認標的代號後再決定是否改以 4971 重跑。

## Analyst consensus
DATA_UNAVAILABLE。yf `rec_summary` 與 `recommendations` 皆回傳空陣列（快取亦為空），Yahoo 端點被代理 403 拒絕。
- 買進 / 持有 / 賣出分布：DATA_UNAVAILABLE（不可解讀為 0 家券商）
- 買進佔比 %：DATA_UNAVAILABLE
- 近期調級、目標價變動：DATA_UNAVAILABLE；WebSearch 未找到 5455 的券商評等或目標價
- 備註：5455 為小型上櫃建材營造股，券商覆蓋度可能本來就低，缺值不等於訊號

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 無法連線 www.reddit.com，搜尋無結果可取。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（不在本次 session 允許網域內），依規定停止重試。
- X／論壇／新聞搜尋：未找到 5455 的散戶討論串。搜尋結果以財經資料頁（Goodinfo、玩股網、Money Link、statementdog）為主，不是散戶意見。未抓取的候選來源：poorstock.com 個股討論區（board/5455）。
- 聲量：判定為**低**（未見可辨識的散戶討論；僅為搜尋可見度判斷，非計數）
- 散戶傾向：無法判定（bullish／bearish／mixed 皆不採用）
- 主題：無法歸納

## Insider activity
Net 6mo: DATA_UNAVAILABLE。yf `insider` 回傳空陣列（快取亦空），無法計算 6 個月淨買賣金額，也無法辨識 CEO／CFO 或董監事交易。
- 台股內部人申報需至公開資訊觀測站（MOPS）董監持股申報查證。

## Ownership shifts
- yf `major_holders`：insidersPercentHeld = 70.3%（來源原值 0.70343，口徑未說明）
- institutionsPercentHeld、institutionsFloatPercentHeld、institutionsCount：回傳 0.0，屬缺值，**不可**解讀為「無法人持股」
- 機構持股時間序列、法人買賣超：DATA_UNAVAILABLE；`inst_holders` 空陣列
- 機構資金流向（institutional flow）：DATA_UNAVAILABLE，無法判定趨勢

## Net sentiment score
Composite: **無法評定**（信心：**無**）。分析師、散戶、內部人三個來源皆無可用資料，不能以「中性」作為預設結論；中性僅代表資料缺口，不代表市場看法平衡。

Divergence flag: **無法判定**。分析師端與散戶端皆無資料，無從比對是否反向。

## 資料缺口與後續
1. 標的核對（必要）：5455 為昇益，英特磊為 4971。若任務原意是英特磊，應以 4971 重新派工；本報告不適用於英特磊。
2. yf 端點（query1／query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com）被代理 403 拒絕，快取亦為空，analyst／insider 無法取得。需會話網路設定放行。
3. Reddit（www.reddit.com）與 StockTwits（api.stocktwits.com）不可用，需會話網路設定放行。
4. 券商評等與法人買賣超可改查券商研究報告平台、公開資訊觀測站或財經網站的法人評等頁。

## 附註（4971 參考線索，未納入 5455 結論）
- WebSearch 找到 4971 相關頁面（cnyes、nstock、Goodinfo），但未取得 2026-12-21 當日的外資評等或目標價。
- 搜尋摘要提及 2025 年外資連續買超的報導，屬舊資料，且不可視為 2026-12-21 的情緒訊號。若改以 4971 重跑，需另行抓取。

SENTIMENT REPORT COMPLETE
