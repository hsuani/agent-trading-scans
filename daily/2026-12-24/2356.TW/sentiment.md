# Sentiment — 2356.TW 英業達 as of 2026-12-24

> 資料時效註記：分析日期為 2026-12-24，但執行當日系統日期為 2026-12-23。部分網頁資料日期不一致（最新可辨識的股價頁為 2026-12-11），以下結論以可取得資料為準，時效有限。

## 分析師共識

| 項目 | 數值 |
|---|---|
| 覆蓋家數 | 10 |
| Strong Buy / Buy | 2 / 1 |
| Hold | 7 |
| Sell / Strong Sell | 0 / 0 |
| %BUY（Strong Buy + Buy） | 30% |
| %HOLD | 70% |
| %SELL | 0% |

- 近期評等變動：評等分布在 rec_summary 的 0m、-1m、-2m、-3m 四個期間完全相同，recommendations 歷史紀錄也未出現評等變動事件。此結果可能是快取值，並非真正無變動，需由人工確認。
- 目標價變動：DATA_UNAVAILABLE（工具未回傳目標價欄位）。
- 判讀：分析師以持有為主，買進比例偏低，賣出評等為零，整體偏中性。

## 散戶社群

- Reddit（r/wallstreetbets、r/stocks）：本次未取得資料。依任務規範，Reddit 與 StockTwits 直接抓取皆未執行，因此無法計算提及次數與帖文傾向。
- StockTwits：DATA_UNAVAILABLE（未執行抓取）。
- WebSearch 結果（PTT、Dcard、CMoney、poorstock 等）：
  - PTT Stock 板搜尋結果多為 2020 至 2021 年舊文，無法代表近期情緒。
  - CMoney 股市爆料同學會的討論近期偏多與偏空並存。主要論點為 AI 伺服器與 BBAND 相關題材帶動成長，同時有人提出風險提醒。此論壇內容為零散的使用者留言，樣本數不足以量化。
  - poorstock 留言多為個人持股成本與加減碼心得，時間分散，無法形成近期共識。
- 聲量：無法與歷史基準比較，定性為 DATA_UNAVAILABLE。
- 主要主題（從零散樣本歸納，信心低）：AI 伺服器題材、長期持有與短線操作的分歧、成本攤平。
- 散戶傾向：混合（mixed），信心低。

## 法人與籌碼流向

- 機構持股比例（major_holders）：institutionsPercentHeld 24.5%，institutionsFloatPercentHeld 34.3%，機構家數 172 家。
- 內部人持股比例：insidersPercentHeld 28.5%。
- inst_holders 工具回傳空陣列（代理連線遭 Yahoo 端點拒絕，快取亦無資料），因此無法取得機構持股的季度變化趨勢。
- 外資與投信買賣超：DATA_UNAVAILABLE。搜尋結果中的法人資料停留在 2025 年，不符合本次分析期間，不採用。

## 內部人交易

- insider 工具回傳空陣列，6 個月淨買賣金額：DATA_UNAVAILABLE。
- 無法判斷是否真的無內部人交易，或是資料來源缺漏。不可將此解讀為「無交易」。
- 未列出任何 CEO、CFO 或其他董監事的交易紀錄。

## 綜合情緒評分

- 分析師面：中性偏保守（30% BUY、70% HOLD、0% SELL），信心中（僅 10 家覆蓋，且評等資料疑似快取）。
- 散戶面：無法可靠評估，混合，信心低。
- 內部人與機構流向：DATA_UNAVAILABLE。
- 綜合評分：**中性（neutral）**，信心低。

**背離旗標：無法判定（否）**。散戶面資料不足，無法確認散戶傾向是否與分析師傾向相反。

## 資料缺漏清單

| 來源 | 狀態 |
|---|---|
| rec_summary | 有回傳，但四期數值相同，疑似快取 |
| recommendations | 有回傳，無評等變動事件 |
| insider | 空陣列，DATA_UNAVAILABLE |
| major_holders | 有回傳（快照值，無趨勢） |
| inst_holders | 空陣列，DATA_UNAVAILABLE |
| Reddit | 未執行 |
| StockTwits | 未執行 |
| WebSearch 社群 | 舊文為主，樣本不足 |
| 目標價 | DATA_UNAVAILABLE |

Summary: 2356.TW 英業達分析師共識為 30% BUY（3/10）、70% HOLD、0% SELL，綜合情緒中性、信心低；內部人與機構流向及散戶聲量皆 DATA_UNAVAILABLE，背離旗標無法判定。

SENTIMENT REPORT COMPLETE
