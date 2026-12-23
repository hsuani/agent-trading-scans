# Sentiment — ASML as of 2026-12-23

資料完整度注意: Yahoo Finance 相關端點經 proxy 遭 403 封鎖，insider 回傳空陣列；Reddit 直接無法抓取；StockTwits 因 DNS 解析失敗無法存取。本報告的零售情緒主要依賴 WebSearch 取得的新聞與專欄，不是論壇原始貼文，信心度因此偏低。

## Analyst consensus
目前 41 家評級: 7 Strong Buy / 31 Buy / 2 Hold / 1 Sell / 0 Strong Sell（買進占約 93%，持有約 5%，賣出約 2%）。

近期變動:
- 評級分布 3 個月前為 7 / 31 / 3 / 1 / 0（共 42 家），目前持有少 1 家，其餘期間分布不變。工具未提供個別機構升降評等明細，無法確認是哪家機構調整，屬推論。
- Wells Fargo 於 2026-12-17 將目標價由 2,400 下修至 2,200 USD，維持 Overweight。另有來源稱 2,200 為該行 6 月既有目標，12 月屬回到該水準，此處兩說不一，未能獨立證實 2,400 起點。
- BofA、UBS 同期下修目標價，理由是對 2028 年 DRAM 與晶圓廠設備（WFE）支出保守，兩家皆維持 Buy 評等。
- Citi 維持 Buy，目標 1,200 EUR，報導日期年份不明，可能較舊。
- 未發現 2026-12 內的評等降級。
- 參考股價: 2026-12-18 約 1,434 USD。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 無法抓取（WebFetch 被拒），無樣本，無法判斷傾向。
- StockTwits: DNS 解析失敗（api.stocktwits.com 不在允許網域），無樣本。需於 session 網路設定允許此網域後才能重試。
- X / 新聞 / 專欄（WebSearch 取得）:
  - Motley Fool 2026-12-16「Why ASML Stock Popped Today」，屬上漲事件報導，語氣偏正面。
  - 247wallst 2026-12-21 專欄，標題為「wall street just cut asml's target but im buying at 1400」，語氣偏多，但屬作者專欄，非散戶貼文。
  - Mitrade 2026-12-05 標題「ASML Can't Build Enough Machines. Is the Stock Still Worth Holding?」，語氣為估值與持有疑慮。
  - Finimize 概述指出公司品質優異但股價估值偏高，投資人意見分歧（日期不明）。
- 聲量: 無法取得提及次數，僅能定性判斷為中等新聞曝光，未見異常爆量的跡象。
- 零售傾向: 有限證據下偏正面（買進論述與股價回升報導為主），但有估值爭議。

Themes:
- 多頭: 目標價仍有 50% 以上上行空間（依 Wells Fargo 與專欄推算）；公司回購最高 120 億 EUR，期限至 2028-12-31。
- 空頭 / 疑慮: 對中國銷售限制可能性；AI 資本支出是否放緩；估值偏高；2028 年 DRAM 與 WFE 支出前景保守。
- 被引用的股價修正: 「selloff went too far」的說法顯示近期股價曾有回檔。

## Insider activity
Net 6mo: 資料不可得（Yahoo insider 端點回傳空陣列，無法確認是否為真實零交易或資料缺漏）。
Notable: 無可驗證資料。
Insider 持股比例約 0.009%（major_holders），顯示內部人持股極低，屬結構性特徵，非近期交易訊號。

## Ownership shifts
- 機構持股比例約 20.0%，機構數 3,004 家（單一時點快照）。
- 持股比例偏低，與大型權值股常見水準不符，可能是資料來源對 ADR / 荷蘭掛牌股的覆蓋不完整，解讀時需保守。
- 無歷史快照，無法判斷機構集中度趨勢。

## Net sentiment score
Composite: 偏多 (bullish)，信心度: 中低。
- 分析師面高度正面（約 93% 買進評等，近期只有目標價下修而無評等降級）。
- 零售面證據不足，現有新聞與專欄語氣偏多但含估值疑慮。
- 內部人面無資料。

Divergence flag: 否。分析師與可取得的零售語氣方向一致（偏多），但零售端證據來自媒體與專欄而非論壇原文，若日後取得 Reddit / StockTwits 資料，需重新檢查是否出現背離。

SENTIMENT REPORT COMPLETE
