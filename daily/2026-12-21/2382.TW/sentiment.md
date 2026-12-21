# Sentiment — 2382.TW（廣達 Quanta Computer）as of 2026-12-21

**資料可得性聲明**
- yf 工具的 Yahoo 相關 host 經 proxy 回報 403，工具改用 cache fallback 回傳，評等與持股快照的實際日期無法確認。
- Reddit（r/wallstreetbets、r/stocks）WebFetch 被擋（Claude Code 無法連線 www.reddit.com）。
- StockTwits 因 DNS 解析失敗無法連線，需在 session 網路設定允許 api.stocktwits.com 後才能重試。
- 散戶情緒相關項目全部標示 DATA_UNAVAILABLE。

## Analyst consensus

**yf recommendations（0m 快照，共 20 家）**

| 評等 | 家數 | 占比 |
|---|---|---|
| 強力買進 (strongBuy) | 6 | 30% |
| 買進 (buy) | 11 | 55% |
| 持有 (hold) | 2 | 10% |
| 賣出 (sell) | 0 | 0% |
| 強力賣出 (strongSell) | 1 | 5% |

買進合計 85%，持有 10%，賣出 5%（含 1 家強力賣出）。

**近 3 個月評等分布趨勢（家數）**

| 期間 | 買進側 | 持有 | 賣出側 | 合計 | 買進占比 |
|---|---|---|---|---|---|
| 0m | 17 | 2 | 1 | 20 | 85% |
| -1m | 17 | 2 | 1 | 20 | 85% |
| -2m | 17 | 1 | 1 | 19 | 89% |
| -3m | 17 | 1 | 1 | 19 | 89% |

解讀：買進占比近 3 個月微降約 4 個百分點，主要因為新增 1 家持有與 1 家覆蓋。工具只回傳彙總家數，看不到個別升降評等事件，因此無法確認是否有具名降評。賣出側的 1 家強力賣出在各期間都存在。

**具名券商與目標價（來自 WebSearch，日期不一）**
- 美系外資（未具名，2026-10）：評等「中立」，目標價由 299 元微調至 300 元。理由是 9 月營收月減 23%，主因 AI 伺服器機型切換，外資預期 10 至 12 月回升。
- 高盛：持有，目標價 299 元（Investing.com 標示 2026-06-17）。
- CLSA、摩根大通：買進，目標價各 370 元（約 2026-05 至 06）。
- 野村：買進，目標價 400 元。
- 凱基（2026-08，法說會後）：增加持股，12 個月目標價由 430 元上調至 500 元，2026E EPS 預估 27.06 元。
- 彙整頁目標價平均約 341 至 392 元不等。其中一頁顯示 19 家平均 390.95 元，區間 250 至 524 元。
- 一般技術指標頁面在多個來源顯示 Strong Sell，與分析師買進共識不一致。這屬於技術面訊號，不計入分析師評等。

**價格參照（已過期）**
- 最後一筆可見股價為 2026-07-28 的 NT$322，52 週區間 NT$252.5 至 438。12/21 收盤價 DATA_UNAVAILABLE。
- 以 NT$322 計，平均目標價約 391 元，隱含空間約 21%，僅供參考，因股價已過期。
- 交叉驗算：NT$322 ÷ 凱基 2026E EPS 27.06 元 ≈ 11.9x，與 Morningstar 列示的 P/E 約 12.4x 接近，數量級一致。
- 2026 年資本支出由 300 億元上修至 400 億元（TWD，以億表示）。

## Retail social
- **Reddit（r/wallstreetbets、r/stocks）**：DATA_UNAVAILABLE（WebFetch 被擋）。
- **StockTwits**：DATA_UNAVAILABLE（DNS 解析失敗）。
- **X／新聞討論**：WebSearch 未找到 2026 年 12 月的散戶貼文，搜尋結果以券商報告與新聞彙整為主。聲量（mention count）DATA_UNAVAILABLE。
- **台灣主要散戶社群（PTT、Dcard 等）**：不在本工具清單內，為覆蓋缺口。
- **Themes（取自新聞與研究摘要，非散戶原文）**：
  1. AI 伺服器機型切換造成短期營收波動（9 月月減 23%）。
  2. 2026 Q2 EPS 7.43 元，超出凱基預估與市場共識。
  3. 資本支出上修至 400 億元，反映 AI 基礎建設需求延續。
  4. 估值約 12x P/E，相對 AI 硬體同業偏低（以 Morningstar 與 EPS 驗算）。
- **散戶傾向（tilt）**：無法判定，DATA_UNAVAILABLE。

## Insider activity
- yf insider 回傳空陣列 `[]`。無法區分「近 6 個月無申報交易」與資料缺失，因此淨買賣金額標示 DATA_UNAVAILABLE。
- Net 6mo：DATA_UNAVAILABLE。Notable：無可查證資料。
- 參考持股：yf 的 insidersPercentHeld 為 29.7%。這是持股比例而非交易數據，yf 的內部人定義可能包含大股東，不能直接解讀為 CEO 或 CFO 行為。

## Ownership shifts
- institutionsPercentHeld：34.4%。
- institutionsFloatPercentHeld：49.0%。
- institutionsCount：307 家。
- 以上為單一時點快照，沒有時間序列，機構持股趨勢（流入或流出）DATA_UNAVAILABLE。快照日期未知。

## Net sentiment score
- **Analyst（可用）**：偏多。買進占比 85%，無賣出側的明確降評，但買進占比近 3 個月微降，且具名外資中立評等與高盛持有並存。信心：方向中，時點低（快照日期未知）。
- **Retail（不可用）**：DATA_UNAVAILABLE。
- **Insider（不可用）**：DATA_UNAVAILABLE。
- **Ownership（無趨勢）**：DATA_UNAVAILABLE。
- **綜合**：偏多（僅以分析師面向為依據，僅一項支柱可用）。信心：低至中。
- **Divergence flag：無法判定**。因散戶傾向不可觀察，無法判斷散戶與分析師是否方向相反。
- 本報告為情緒量化，不構成交易建議。

## 來源
- WebSearch：wantrich.chinatimes 2026-10 外資評等
- KGI 凱基 Quanta Computer 2382 TT 2026-08-13 研究報告
- Investing.com Quanta consensus estimates
- Simply Wall St Quanta Computer 估值
- Morningstar 2382

SENTIMENT REPORT COMPLETE
