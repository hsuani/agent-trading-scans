# Sentiment — 3260.TW (威剛 ADATA) as of 2026-11-29

## 資料來源狀態

- `yf.py` 子命令：任務指定的 `ratings`、`holders` 不存在。改用 `rec_summary`、`recommendations`、`major_holders`、`inst_holders`、`insider`，全部回傳空值。
- repo 快取 `prices/yf/3260.TW.json`（refreshed 2026-11-29）內 `recommendations`、`rec_summary`、`insider`、`major_holders`、`inst_holders` 皆為空陣列。因此改用的子命令也無資料。
- Reddit、StockTwits：依指示未存取，標示 DATA_UNAVAILABLE。
- WebSearch 可用，以下為新聞與公告來源。

## Analyst consensus

- 買進 / 持有 / 賣出 家數：DATA_UNAVAILABLE（yf 無資料，無法確認完整分布）。
- 2026 年 11 月單一可見評等：玉山投顧維持「增持」，目標價 420 元，認為毛利率提升空間有限、獲利成長較依賴價格與供貨能力。來源為單一文章（[uanalyze](https://uanalyze.com.tw/articles/3527858570)），未交叉確認。
- 華南投顧看好威剛貨源與庫存優勢，但未見評等或目標價，標示 DATA_UNAVAILABLE。
- 歷史評等變動（較舊，僅供參考）：2025 年 11 月法人由 BUY 下調為 Trading BUY，目標價由 297.5 元降為 200 元，當時股價一度觸及 171.5 元跌停（[工商時報/ctee](https://www.ctee.com.tw/news/20251121700950-430201)）。
- 2026 年目標價的完整變動紀錄：DATA_UNAVAILABLE。搜尋結果中的 cnyes 外資評等頁面是代號 2603（長榮），不可用於威剛。

## 基本面與股價背景（非情緒、僅作脈絡）

- 2026 年 10 月合併營收 170.63 億 NT$，月增 8.5%，年增 282.3%（[TechNews](https://finance.technews.tw/2026/11/06/adata-3260-202610-financial-report/)）。
- 1 至 10 月累計營收 1,343.69 億 NT$，年增 222.7%。
- 單位換算核對：170.63 億 NT$ = 17.06B NT$，與來源提供的 17.063 billion 一致，未發生 10 倍單位錯置。
- 11 月 6 日法說：第 4 季營收預計較第 3 季略減，原因為年底客戶庫存結算與 12 月備貨偏保守；管理層仍看好記憶體產業，認為 2027 年 DRAM 缺貨情況可能比今年更嚴重。
- 10 月 30 日股價收盤 346.5 元（來源 nStock，日期為 10 月 30 日，非 11 月行情，僅供參考）。股價跌逾 4%，法人認為第 3 季單季表現低於預期，推估是成本推升毛利率。

## Insider activity

- 6 個月內董監事 / 高階主管買賣淨額：DATA_UNAVAILABLE（yf insider 無資料，WebSearch 未找到 2026 年 11 月的董監持股申報）。
- 公司層級買回：董事會於 2026 年 11 月 9 日決議買回庫藏股，目的為轉讓予員工，期間 11 月 10 日至隔年 1 月 8 日，預定買回 6,000,000 股。公告列示公司已持有 9,960,000 股（[鉅亨網公告](https://news.cnyes.com/news/id/6653403)）。
- 金額估算：6,000,000 股 × 346.5 元 ≈ 20.79 億 NT$（以 10 月 30 日股價估算，實際金額依買回期間股價而定）。這是公司行為，不是內部人交易，不計入內部人淨買賣。
- 持股變動：DATA_UNAVAILABLE。

## Institutional / ownership shifts

- 2026 年 11 月外資、投信買賣超：DATA_UNAVAILABLE。
- Yahoo 股市法人買賣頁面的資料停在 2025 年 12 月，已過時（[Yahoo股市](https://tw.stock.yahoo.com/quote/3260/institutional-trading)），不採用。
- 大股東集中度與機構持股趨勢：DATA_UNAVAILABLE（yf major_holders、inst_holders 無資料）。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：未存取，DATA_UNAVAILABLE。
- StockTwits：未存取，DATA_UNAVAILABLE。
- 聲量（mention volume）：DATA_UNAVAILABLE，無法與常態比較。
- X / 新聞搜尋：未找到以散戶為對象的 2026 年 11 月討論。搜尋結果以法人、公司與媒體報導為主。
- 中文投資社群（PTT、Dcard、股市論壇）：本次未搜尋到可引用的內容，DATA_UNAVAILABLE。
- 散戶語氣：無法直接量測。以新聞語氣作代理，整體偏中性偏正面：記憶體價格與供需仍被看好，但市場對毛利率能否續擴存在分歧。

### 主要主題（來自新聞，非散戶原文）
1. 記憶體價格與 2027 年缺貨預期，為多方論點。
2. 毛利率能否續升，為空方與保守論點的核心。
3. 第 4 季營收季減、客戶庫存結算，為短期疑慮。
4. 庫藏股買回，可視為公司對股價的支撐訊號。

## Net sentiment score

- 綜合判斷：**中性（信心：低）**，略偏正面的基本面與分析師觀點，搭配毛利率與季減疑慮。
- 分項：
  - 分析師面：少量可見評等（玉山增持），其餘 DATA_UNAVAILABLE，偏正面但樣本不足。
  - 內部人面：DATA_UNAVAILABLE；公司買回屬中性偏正面的企業行為。
  - 機構面：DATA_UNAVAILABLE。
  - 散戶面：無直接資料，新聞語氣中性偏正面。
- 背離旗標（retail vs analyst）：**無法判定**。缺少完整分析師分布與散戶數據，無法確認兩者方向是否相反。

## 結構化摘要

- 分析師共識：DATA_UNAVAILABLE（僅見玉山增持，目標價 420 元，單一來源）。
- 機構 / 內部人淨流向：內部人 DATA_UNAVAILABLE；公司買回計畫 6,000,000 股（約 20.79 億 NT$，依 10/30 股價估算）。
- 散戶情緒語氣：無直接量測，新聞代理為中性偏正面，信心低。

## 來源

- [uanalyze：威剛估 Q4 營收略降，DRAM 明年缺貨更嚴重](https://uanalyze.com.tw/articles/3527858570)
- [TechNews：威剛 2026 年 10 月財報](https://finance.technews.tw/2026/11/06/adata-3260-202610-financial-report/)
- [鉅亨網：威剛買回庫藏股公告](https://news.cnyes.com/news/id/6653403)
- [工商時報/ctee：2025 年 11 月評等下調（舊聞）](https://www.ctee.com.tw/news/20251121700950-430201)
- [Yahoo股市：法人買賣（資料過時，未採用）](https://tw.stock.yahoo.com/quote/3260/institutional-trading)

SENTIMENT REPORT COMPLETE
