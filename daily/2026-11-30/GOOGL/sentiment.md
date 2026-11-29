# Sentiment — GOOGL as of 2026-11-30

注意事項: 今天實際日期為 2026-11-29, 報告日期 2026-11-30 為未來日, 所有資料皆為截至今日可取得的最新值, 非 11-30 收盤後資料。Reddit 與 StockTwits 無法取得, 散戶情緒部分證據薄弱。

## Analyst consensus
目前 (0m) 共 60 家: 11 strong buy / 43 buy / 6 hold / 0 sell (買進類占約 90%, 賣出 0)。
近 3 個月趨勢 (分析師家數, 單位: 家):

| 期間 | Strong Buy | Buy | Hold | Sell |
|---|---|---|---|---|
| 0m (現在) | 11 | 43 | 6 | 0 |
| -1m | 11 | 43 | 5 | 0 |
| -2m | 13 | 44 | 5 | 0 |
| -3m | 13 | 45 | 5 | 0 |

Recent moves: 三個月內總家數由 63 降為 60, 其中 Strong Buy 與 Buy 各減 2 家, Hold 由 5 增為 6。屬於小幅降溫, 無 sell 評級出現。個別升降評級 (upgrade/downgrade 明細) 本次工具未回傳, 無法列出具體機構名稱。
Target price: 單一來源 (Benzinga 韓文頁面, 無日期) 顯示平均目標價 $405, 日期不明, 僅供參考, 未經交叉驗證。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 JSON 搜尋皆回報 fetch 失敗, 無 thread 樣本與聲量數據。
- StockTwits: 無法取得。api.stocktwits.com DNS 解析失敗 (ENOTFOUND), 疑為 session 網路白名單未開放, 需使用者於 session 設定中允許該網域後才能重試, 本次不再嘗試。
- X / news chatter (WebSearch, 無直接 X 抓取):
  - SentiSense 顯示 GOOGL 30 天情緒為 Bullish 但「降溫」, 日期 2026-11-08 (目前最新有日期的散戶讀數)。來源分項: News、X、YouTube 偏多, Reddit 中性, Hacker News 偏空。
  - AltIndex 給出 79/100 偏多分數, 屬論壇聲量推算, 無日期, 可信度低。
  - 一篇 Quiver 報導描述市場「擔憂近期股價下跌約 5%, 但看好 AI 基本面」, 日期不明。
- 聲量 (buzz volume) 相對典型水準: 無法量化。
- Themes (由搜尋摘要歸納, 樣本少): AI 基本面與搜尋業務 (含 AI Mode 傳聞) 為主要多方論點; 近期股價回檔與 AI 投資回報疑慮為主要空方論點。
- 資料警告: 部分情緒與股價頁面明顯過時 (如 StockTwits 摘要提及七月財報日, Meyka 頁面股價無日期), 不作為數據依據。

## Insider activity
過去 6 個月 (約 2026-05-30 起): 公開市場買進 $0, 公開市場賣出 $0。
期間內僅有無現金價值的股票贈與 (gift, 價格 0):
- Sergey Brin (Director, 10% 以上受益人, 間接/直接持有): 2026-08-07 贈與 673,200 股。
- Shriram Kavitark Ram (Director): 2026-10-13 贈與 396,700 股; 2026-11-20 贈與 39,460 股。

Notable: 無 CEO / CFO 交易紀錄。最近一筆公開市場賣出為 John L. Hennessy (Director) 於 2026-02-13, 金額約 18.4 萬美元 (非 6 個月內), 另有 2026-01-13 小額賣出。Ram 2025 年有多筆大額賣出 (2025-08-15 約 533 萬美元、2025-07-18 約 624 萬美元等), 屬較早期資料。
資料注意: 工具輸出中 Brin 2026-08-07 出現一筆重複且 value 為 null 的紀錄, 已視為同一筆處理。
解讀: 內部人士態度中性偏無訊號, 贈與多屬資產規劃性質, 不代表看多或看空。

## Ownership shifts
- 機構持股比例 80.8% (float 比例 82.2%), 機構家數 7,486。
- 內部人持股 1.65%。
- 本工具僅回傳單一時點快照, 無歷史序列, 無法判斷機構集中度趨勢。

## Net sentiment score
Composite: **偏多 (bullish)**, 信心 **低至中**。
- 分析師面偏多 (約 90% 買進類, 無賣出評級), 但三個月來買進家數微幅下降、Hold 增加, 呈小幅降溫。
- 散戶面證據不足: Reddit、StockTwits 皆無法取得, 僅有一筆有日期的第三方情緒讀數 (2026-11-08) 顯示偏多但降溫。
- 內部人面中性 (無 6 個月內公開市場交易)。

Divergence flag: **無法判定** — 因缺乏可靠的散戶 Reddit / StockTwits 資料, 無法確認散戶傾向與分析師是否背離。若取得 StockTwits 或 Reddit 資料後, 應重新評估。

## Data gaps and reliability
- Reddit 與 StockTwits 完全缺失 (見上)。
- 網路搜尋中提到的「76 筆賣出 / 0 筆買進」(Quiver) 為無日期、來源不明的統計, 未採用。
- 目標價 $405 為無日期單一來源, 未採用為結論依據。
- 報告日期 11-30 高於今日 11-29, 所有資料為 11-29 前可取得的最新值。

SENTIMENT REPORT COMPLETE
