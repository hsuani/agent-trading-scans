# Sentiment — 5455.TWO as of 2026-12-20

> **標的核對警示**：本次任務指定 5455.TWO 為「英特磊」，但搜尋結果顯示 5455 為**昇益開發股份有限公司（Sheng Yi Development，上櫃，建材營造/住宅大樓開發）**。英特磊（IET-KY）代號為 **4971**（上市）。以下所有內容均針對 5455（昇益），不混用英特磊資料。請上游確認標的名稱與代號是否正確。

## Analyst consensus
資料不足。yf 工具的 `recommendations`、`rec_summary` 回傳空值（Yahoo 端點被代理 403 拒絕）。網路搜尋未找到昇益(5455)的券商評等或目標價。
- 買進 / 持有 / 賣出分布：無法取得（0 / 0 / 0，皆為缺值，非真實 0 家）
- 近期調級 / 目標價變動：無
- 台股小型上櫃建材營造股，預期券商覆蓋度低，此結果可能反映覆蓋不足而非訊號

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：抓取失敗（WebFetch 無法連線 www.reddit.com），無資料。
- StockTwits：無法解析 api.stocktwits.com（DNS 不在允許網域內），無資料。需會話網路設定允許此網域才能重試。
- X / 新聞與論壇搜尋：未找到 5455 相關的散戶討論串。搜尋結果主要為財經站的股價與財報頁面（玩股網、Goodinfo、Yahoo 股市），不是散戶意見。
- 聲量：無法量化，判定為**低**（未見可辨識的散戶討論）。
- 主題：無法歸納。
- 可用的非情緒資訊：Goodinfo 與玩股網列出 2025 年 EPS 約 3.46 元、2025 年 ROE 約 17.96%；2026 Q1 單季 ROE 約 -0.71%（玩股網）。各來源股價快照時間不一（約 27 至 30.7 元），未以此判斷情緒。

## Insider activity
Net 6mo: 無資料。yf `insider` 回傳空值，無法計算 6 個月淨買賣金額，亦無法辨識 CEO / CFO 或其他董監事的交易。

Ownership（yf `major_holders`，部分可用）：
- insidersPercentHeld：70.3%
- institutionsPercentHeld / institutionsCount：回傳 0.0，應視為缺值，不可解讀為「無法人持股」
- 搜尋來源（Goodinfo）另列「超過 1000 張大股東持股 58,299 張」，換算約 5,830 萬股，對照已發行 65,501,813 股，約 89%。此數字與 yf 的 70.3% 不一致，兩者口徑可能不同（大股東定義、統計日期），未經核對不採用。

## Ownership shifts
無法判定趨勢。缺少機構持股的時間序列，yf 的機構欄位為缺值。

## Net sentiment score
Composite: **neutral**（信心：**低**）

理由：三個主要情緒來源（分析師、散戶社群、內部人交易）皆無可用資料，無法形成有依據的多空傾向。中性判定是資料不足下的預設，不代表市場看法平衡。

Divergence flag: **no**（無法判定）。分析師端與散戶端皆無資料，無法比對是否反向。

## 資料缺口與後續
1. 標的核對：5455 為昇益，英特磊為 4971。若任務原意是英特磊，應改以 4971 重跑，本報告不適用。
2. yf 端點被代理 403 拒絕（query1/query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com）。需會話網路設定允許這些網域。
3. Reddit 與 StockTwits 不可用，需會話網路設定允許 www.reddit.com 與 api.stocktwits.com。
4. 台股內部人申報（公開資訊觀測站 MOPS 董監持股申報）與券商評等建議直接查證。

SENTIMENT REPORT COMPLETE
