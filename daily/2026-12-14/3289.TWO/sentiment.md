# Sentiment — 3289.TWO 宜特 as of 2026-12-14

資料可信度總結：本次情緒資料整體偏弱。yf 分析師評等與內部人交易皆因 Yahoo 端點被代理 403 而取不到（DATA_UNAVAILABLE）；Reddit / StockTwits / PTT / Dcard 未取得有效內容；可用資料主要來自新聞與財報類網頁快照，時間點不一，且股價來源互相衝突。以下結論信心偏低。

## Analyst consensus

DATA_UNAVAILABLE：`pipeline/tools/yf 3289.TWO rec_summary` 與 `recommendations` 回傳空陣列（Yahoo cookie/crumb 取得失敗，代理拒絕 query2.finance.yahoo.com 連線）。

替代來源（僅供參考，信心低）：

| 項目 | 內容 | 時間 / 備註 |
|---|---|---|
| 買 / 持有 / 賣 | 1 / 0 / 0（Investing.com 共識頁） | 樣本僅 1 家券商，無法代表市場共識 |
| 12 個月目標價 | 205 TWD（同一頁面） | 發布日期不明，無法確認是否為 2026-12 當期評等 |
| 近期評等變動 | 未找到 2026-12 有日期可驗證的升降評 | 無法判定 |

Investing.com 的股價快照（約 143.5 TWD）與 Goodinfo 摘要（99.9 元，註明 2026/12/11）衝突，依該 205 TWD 目標價計算的上漲空間在不同股價基準下差異極大，不應直接採用。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：本次未取得有效內容。依任務要求以 WebSearch 為主，未直接抓取 Reddit JSON；另以 WebSearch 查詢亦未索引到相關討論串。DATA_UNAVAILABLE。
- StockTwits：DATA_UNAVAILABLE（未取得，無法評估訊息量與多空比）。
- PTT 股板 / Dcard / 股吧：WebSearch 未找到 2026-12 的討論串或留言，無法評估。
- X / 新聞鏈：未找到 2026-12 有日期的社群情緒文章。
- 聲量（相對於平時）：無法量化，判定為 DATA_UNAVAILABLE。
- 替代的市場氛圍訊號（非社群情緒，僅作旁證）：
  - Goodinfo 摘要（12/11）：近半年股價跌幅約 37%，近一季跌約 24%，當日外資賣超 46 張。
  - TradingView 技術面快照：1 週評等偏 sell；Investing.com 日線技術面為 Strong Sell（快照日期不明）。
  - 3 月 19 日曾漲停至 149.5 元（近 15 個月高點），之後明顯回落。

Themes（來自新聞與法說會，非社群討論）：
- 多頭敘事：2 奈米 ALD 材料驗證、AI ASIC 高速測試、矽光子 / CPO 驗證、子公司宜錦轉盈。
- 空頭敘事：營收年減、2025 年 EPS 4.81 元且營益率 7.29%（近四年低）、Q2 EPS 1.03 元季減約五成、估值偏高（statementdog 本益比約 29.7 倍，為較早期快照）。
- 增資稀釋：股本膨脹使每股盈餘承壓。

## Insider activity

DATA_UNAVAILABLE：`pipeline/tools/yf 3289.TWO insider` 回傳空陣列（同上 Yahoo 端點問題）。無法計算 6 個月淨買賣金額，亦無法判斷 CEO / CFO 或其他董監的交易方向。

## Ownership shifts

`pipeline/tools/yf 3289.TWO major_holders` 有部分資料（Yahoo 聚合欄位，信心中等偏低）：
- 內部人持股比例：約 17.5%
- 機構持股比例：約 2.8%（機構持股 / 流通股比例約 3.4%）
- 機構家數：6

機構持股比例偏低，且 Yahoo 對台股機構資料常不完整，僅可判斷「機構覆蓋度低」，無法判斷 6 個月的持股趨勢。趨勢資料：DATA_UNAVAILABLE。

## Operating context (for interpretation)

- 2026-11 合併營收約 4.31 億元，月增約 19.5%、年增約 7.5%；2026 年前 11 月累計約 41.89 億元，年減約 4.9%。（來源：TechNews 2026-12-10）
- 2026-06 合併營收約 4.26 億元，上半年年減約 2.9%。
- 2025 年全年自結 EPS 4.81 元；2025 Q4 配息約 1.19 元。

## Net sentiment score

- 分析師面：偏正向但樣本過少（1 家買進），信心低。
- 零售社群面：無資料（DATA_UNAVAILABLE）。
- 內部人面：無資料（DATA_UNAVAILABLE）。
- 市場行為 / 技術面（替代訊號）：偏負向（股價自 3 月高點回落、外資賣超、技術評等偏弱）。

**Composite：neutral-to-bearish（信心：低）**。主要依據為價格與技術面的負向訊號，而非社群或分析師資料；缺乏社群與內部人資料，無法做出高信心判斷。

**Divergence flag：無法判定**。零售社群資料缺失，無法比較零售傾向與分析師傾向是否相反。

## Data gaps and follow-up

- yf 端點（rec_summary、recommendations、insider）需解決 Yahoo 代理 403 問題後重跑，或改以 Taiwan 來源（MoneyDJ、Goodinfo 分析師區、公開資訊觀測站內部人申報）補查。
- 社群面需以 PTT 股板、Dcard 或台股論壇的專用查詢補抓。
- 股價基準需先確認（99.9 元 vs 約 143.5 元），才能判讀目標價空間與回落幅度。
- 本次搜尋結果中標示為 2026-12-18 的 Fugle 法說筆記超出分析日期，依規則排除。

SENTIMENT REPORT COMPLETE
