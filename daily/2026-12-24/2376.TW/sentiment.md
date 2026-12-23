# Sentiment — 2376.TW 技嘉 as of 2026-12-24

註: 本報告依任務指定之日期 2026-12-24 命名。執行當日系統日期為 2026-12-23，因此部分資料為執行當日可取得之最新值。

## Analyst consensus

目前 (0m) 共 11 家券商評等: 強力買進 2 / 買進 4 / 持有 5 / 賣出 0 / 強力賣出 0。
%BUY (強買+買進) = 6/11 = **54.5%**，%HOLD = 45.5%，%SELL = 0%。

近四個月趨勢 (yfinance rec_summary):

| 期間 | 強買 | 買進 | 持有 | 賣出 | 強賣 | 合計 | %BUY |
|---|---|---|---|---|---|---|---|
| 0m (本期) | 2 | 4 | 5 | 0 | 0 | 11 | 54.5% |
| -1m | 3 | 6 | 3 | 0 | 0 | 12 | 75.0% |
| -2m | 3 | 6 | 3 | 0 | 0 | 12 | 75.0% |
| -3m | 3 | 6 | 3 | 0 | 0 | 12 | 75.0% |

Recent moves: 本期相較前期，%BUY 由 75% 降至 54.5%，持有家數由 3 增至 5，強買與買進各減 1 與 2 家，合計家數由 12 降為 11。依 rec_summary 聚合數字無法確認個別升降評等的券商名稱與日期，`recommendations` 端點回傳結構與 rec_summary 相同，未提供逐筆異動紀錄。目標價異動無法由工具取得。

外部補充 (WebSearch，非本工具資料):
- 美系外資維持「中立」，目標價由 487 元上調至 492 元 (報告約 10 月，來源為 my-finance 個股分析頁)。
- Investing.com 彙整為「買進」共識，11 位分析師平均目標價約 473 元，頁面未標示日期，數字可能過時。
- 上述外資「中立」評等與 rec_summary 持有家數增加方向一致；但 Investing.com 的「買進」共識與 rec_summary 的 54.5% 買進比重屬不同口徑，需以最新資料再核對。

## Retail social

- Reddit: 本次未檢索 (任務指定以 WebSearch 取代 WebFetch 檢索)。DATA_UNAVAILABLE。
- StockTwits: 本次未檢索。DATA_UNAVAILABLE。
- X / 新聞與論壇 (WebSearch): 未找到 2026 年 12 月的股民論壇或社群貼文，無法計算提及次數，聲量相對基準無法判定。DATA_UNAVAILABLE。
- 可得的媒體語氣為偏正向但有保留: 多篇近期文章聚焦 AI 伺服器占比提升與獲利改善，例如 11 月營收約 307 億元、接近歷史次高，並指 2026 年 AI 伺服器占營收比重可能達 67%。其中一篇 12 月中的個股分析提到，第三季毛利率明顯跳升，但 12/15 股價仍下跌，市場關注點在整櫃能否準時交付、獲利能否換成現金。這是媒體與投顧觀點，不代表散戶情緒的直接量測。
- Themes (由新聞推得): AI 伺服器占比提升與 GB 系列出貨、2027 EPS 預估、整櫃交付與現金流、AI 伺服器出貨數據可靠性 (有公告提醒應以公司原文與主管機關結果為準)。

## Insider activity

Net 6mo: 資料不可用。`insider` 端點回傳空陣列 (DATA_UNAVAILABLE)，無法判定 6 個月內董監或經理人買賣淨額，亦無法判定是否來自 CEO / CFO 或其他人員。此為資料缺漏，不應解讀為零交易。

## Ownership shifts

- 內部人持股比例 (insidersPercentHeld): 17.60%
- 機構持股比例 (institutionsPercentHeld): 33.14%
- 機構占流通股比例 (institutionsFloatPercentHeld): 40.22%
- 機構家數 (institutionsCount): 187
- 機構持股趨勢: DATA_UNAVAILABLE。`inst_holders` 端點回傳空陣列，且 major_holders 僅提供單一時點快照，無法判定增減持方向。

工具執行時 yfinance 端點 (query1/query2.finance.yahoo.com、fc.yahoo.com 等) 經代理回傳 403，Cookie/crumb 取得失敗，因此 insider 與 inst_holders 可能為端點受限造成的空結果，而非真實無資料。建議於網路條件允許時重跑。

## Net sentiment score

- 分析師面: **偏多但降溫**。%BUY 54.5%，無賣出評等；相較前期 75% 的買進比重明顯下降，持有家數增加。
- 內部人面: **無法判定** (資料缺漏)。
- 機構面: **無法判定趨勢**，僅有持股水準 (機構 33.1%、187 家)。
- 散戶面: **無法判定** (社群資料缺漏)。媒體語氣偏正向，但股價在利多消息後仍走弱，市場似乎已部分反映基本面改善。

Composite: **中性偏多 (neutral-to-bullish)，信心度低**。依據僅有分析師一項可靠資料，其餘面向皆為 DATA_UNAVAILABLE。

Divergence flag: **無法判定**。散戶資料缺漏，無法比較散戶語氣與分析師語氣的方向是否相反。

## 資料缺漏彙整

| 項目 | 狀態 |
|---|---|
| 分析師評等分布 (rec_summary) | 可用 |
| 分析師評等歷史 (recommendations) | 僅聚合快照，無逐筆異動 |
| 目標價變動 | DATA_UNAVAILABLE |
| 內部人交易 (insider) | DATA_UNAVAILABLE (空結果，疑端點受限) |
| 機構持股 (inst_holders) | DATA_UNAVAILABLE (空結果，疑端點受限) |
| 大股東結構 (major_holders) | 可用 (單一時點) |
| Reddit / StockTwits | DATA_UNAVAILABLE (依任務指定未檢索) |
| X / 論壇聲量 | DATA_UNAVAILABLE |

SUMMARY: 2376.TW 分析師 %BUY 54.5% (11 家，無賣出，持有家數增加，較前期 75% 降溫)；內部人與機構趨勢及散戶語氣資料缺漏；綜合情緒中性偏多、信心低。

SENTIMENT REPORT COMPLETE
