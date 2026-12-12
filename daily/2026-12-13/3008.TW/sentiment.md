# Sentiment — 3008.TW 大立光 (Largan Precision) as of 2026-12-13

資料時點說明：yfinance 端點在本次執行時多數無法連線（Yahoo 相關主機遭 proxy 403），analyst 數字來自 repo 快取。新聞搜尋結果最新約至 2026-12-05。Reddit 與 StockTwits 無法取得。

## Analyst consensus

rec_summary 與 recommendations 回傳的數字相同（快取版本），共 20 家分析師：
- 目前（0m）：Strong Buy 6 / Buy 9 / Hold 3 / Sell 2 / Strong Sell 0
- 三個月前（-3m）：Strong Buy 4 / Buy 9 / Hold 4 / Sell 2 / Strong Sell 1
- 買方（Strong Buy + Buy）由 13 家增至 15 家；賣方由 3 家減至 2 家；Hold 由 4 家減至 3 家。

快取資料沒有逐筆升降評等紀錄，因此無法確認每家券商的具體動作。從新聞可查到的個別券商態度如下（時點不一，部分可能已過時）：
- 伯恩斯坦（Bernstein）：優於大盤，目標價 NT$5,150，看好 CPO 相關 FA 零組件，認為 FAU 產品明年下半年量產。
- 富邦投顧：1 月法說後由買進下修為中立，目標價 NT$2,630，理由為第 4 季毛利率不如預期。
- 元大投顧：持有，目標價 NT$2,830，看好可變光圈鏡頭 2026 年放量。
- 另有一則報導指出某外資由中立升至買進，目標價由 NT$3,060 上調至 NT$5,325（日期不明）。

目標價分歧大：新聞中的目標價從 NT$2,450 到 NT$5,325 不等。搜尋結果中有一處寫 "average target $4,734"，標示為美元，但數字量級應為 NT$，這裡視為 NT$ 且未經驗證。

## Institutional ownership & flow

- 機構持股比例（yf major_holders）：institutionsPercentHeld 29.10%，institutionsFloatPercentHeld 40.97%，機構家數 242。
- 董監/內部人持股比例（insidersPercentHeld）：28.97%。
- inst_holders 回傳空白，無法判斷前十大機構名單與季度增減碼方向。
- 機構資金流向（買賣超）：DATA_UNAVAILABLE。

## Insider transactions

- insider 回傳空白，6 個月內部人買賣金額無法取得：DATA_UNAVAILABLE。
- 新聞提到 2025 年 12 月公司宣布庫藏股，買回上限為 NT$1,796.65 億元。這屬於公司層級的買回，不等同於董監事個人買賣，也不能直接視為內部人買進。

## Retail / social sentiment

- Reddit（r/stocks、r/wallstreetbets）：WebFetch 被封鎖，DATA_UNAVAILABLE。
- StockTwits：api.stocktwits.com DNS 解析失敗，DATA_UNAVAILABLE。
- X / 新聞聲量：搜尋只找到零散報導。11 月下旬蘋果新品規劃傳聞使股價一度漲停至 NT$4,425，並被列入主動式 ETF 加碼題材。
- PTT 股板：搜尋找到的多為 2017 到 2021 年的舊文，沒有 2026 年原文可以引用，故不列為近期散戶情緒證據。
- 聲量相對水準：無法量化，DATA_UNAVAILABLE。
- 主要議題（從新聞與媒體歸納，非散戶原文）：
  - 多方：可變光圈鏡頭放量、CPO / FAU 新應用、iPhone 18 鏡頭拉貨、AI 眼鏡與先進感測的長線成長。
  - 空方：手機需求受記憶體漲價影響、毛利率波動、營收季節性。
- 近期基本面：11 月營收 NT$49.79 億元，月減 14.8%、年減 6.3%；1 至 11 月累計 NT$557.07 億元，年增 0.3%。

## Divergence flags

- 分析師傾向：偏多（買方 15 家 / 20 家，約 75%）。
- 散戶傾向：無可靠即時資料，無法判斷。
- 目前無法確認兩者是否背離。
- 新聞敘述中，外資與投顧在目標價與評等上分歧明顯，這一點比單純的多數偏多更值得留意。

## Summary

| 面向 | 指標 | 數值 | 狀態 |
|---|---|---|---|
| 分析師評等 | 買方 / 持有 / 賣方（家） | 15 / 3 / 2 | 快取，偏多 |
| 評等趨勢（3 個月） | 買方家數變化 | 13 → 15 | 小幅改善 |
| 目標價 | 新聞區間（NT$） | 2,450 – 5,325 | 分歧大，時點不一 |
| 機構持股 | institutionsPercentHeld | 29.10% | 已取得，無趨勢 |
| 機構買賣超 | — | — | DATA_UNAVAILABLE |
| 內部人持股 | insidersPercentHeld | 28.97% | 已取得 |
| 內部人買賣（6 個月） | — | — | DATA_UNAVAILABLE |
| Reddit | — | — | DATA_UNAVAILABLE |
| StockTwits | — | — | DATA_UNAVAILABLE |
| 新聞 / X 聲量 | — | 零散報導 | 無法量化 |
| 散戶傾向 | — | — | 無可靠資料 |

## Net sentiment score

- 綜合：偏多（bullish lean），信心度低。
- 依據：分析師評等明確偏多，且 3 個月內買方家數增加、賣方減少；但內部人、機構流向與散戶資料全部缺漏，只能依賴分析師一個面向。
- 信心度低的原因：單一面向資料、快取版本、目標價時點分散、最新價格來源互相矛盾（新聞中報價從 NT$2,460 到 NT$4,650 不等，無法確認當前股價）。
- 背離旗標：無法判定（散戶資料缺漏）。
- 注意：分析師評等為落後指標，不應視為交易建議。本報告不提供買賣建議。

## 資料缺口與後續建議

1. yfinance（query2.finance.yahoo.com、guce、fc.yahoo.com）被 proxy 封鎖，insider 與 inst_holders 回傳空白。需允許相關主機後重跑。
2. 需允許 www.reddit.com 與 api.stocktwits.com，才能取得散戶原始資料。
3. 建議到 PTT Stock 板與 Dcard 股票版搜尋 2026 年 11 月下旬至 12 月的文章，補充台灣散戶情緒。
4. 建議以 TWSE 公開資訊觀測站補抓董監事持股申報，確認 6 個月內部人買賣。

SENTIMENT REPORT COMPLETE
