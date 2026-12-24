# Sentiment — APD (Air Products and Chemicals) as of 2026-12-25

> 資料時點注意：本報告以 2026-12-25 為基準，僅採用該日期前可取得的資料；2026-12-25 之後的資訊一律視為未知。部分資料來源因網路限制無法取得，已標示 DATA_UNAVAILABLE。

## Analyst consensus

yf `rec_summary`（最新期 0m）：**16 buy / 8 hold / 0 sell**（含 5 strong buy、11 buy、8 hold、0 sell、0 strong sell，共 24 筆評等）。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（本期） | 5 | 11 | 8 | 0 | 0 |
| -1m | 4 | 11 | 9 | 0 | 0 |
| -2m | 4 | 11 | 8 | 0 | 0 |
| -3m | 4 | 11 | 7 | 0 | 0 |

- 近期動向：本期 strong buy 較前月增 1，hold 較前月減 1，評等結構略偏多。賣方全數無 sell 評等，近四期未見 sell 出現。
- 目標價：個別券商的近期調整無法從 yf 取得（DATA_UNAVAILABLE）。網路搜尋結果中可見的目標價動作多為 2025 年 12 月，已屬舊資料：Argus 將目標價由 317 下調至 265，維持 Buy；Deutsche Bank 由 285 下調至 255，維持 Hold。兩者都提及股價在 Louisiana 與 NEOM 專案更新後走弱。
- 來源衝突：Barchart（2026 年 8 月）記載 23 位分析師，14 Strong Buy、1 Moderate Buy、8 Hold，共識 Moderate Buy。MarketBeat（2026-12-02 頁面）顯示共識目標價約 336.88 USD。Google Finance 顯示 10 Buy / 5 Hold / 0 Sell，平均目標價約 335 USD（頁面日期不明）。本報告以 yf 為主，其他來源僅供參考。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 被拒（Claude Code 無法存取 www.reddit.com），無法取得討論串樣本、提及次數或多空傾向。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（DNS 失敗），需於 session 網路設定中允許該網域。
- X / 新聞聊天：WebSearch 僅找到財經聚合頁與盈餘分析文章，未找到可辨識的散戶貼文，評論區多為推廣性質，不採為散戶情緒證據。
- 討論量（buzz volume）：DATA_UNAVAILABLE，無法與平日基準比較。
- 散戶多空傾向：DATA_UNAVAILABLE（無法判定 bullish / bearish / mixed）。
- 主題（來自新聞與分析師評論，非散戶原文）：
  - 氦氣（helium）定價壓力：Barchart 認為是近期投資人情緒偏保守的主因。
  - 大型專案進度：Louisiana 與 NEOM 專案更新曾造成股價下跌；Bernstein 維持 Outperform 並提及氫能大型專案（hydrogen megaproject）。
  - 策略夥伴：Bernstein 提及與 Yara 的合作更新。
  - 技術面：TipRanks 技術情緒標示為 Negative（RSI 約 38.7，頁面日期不明），此為技術指標而非散戶情緒。

## Insider activity

yf `insider` 近 6 個月（2026-06-25 至 2026-12-25）公開市場交易：

- 買進（Purchase）：**0 筆，0 USD M**
- 賣出（Sale）：**2 筆，約 0.91 USD M**（合計 905,505 USD）

| 日期 | 申報人 | 職位 | 交易 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-12-04 | Melissa N. Schaeffer | CFO | Sale @ 320.15 | 2,383 | 0.76 |
| 2026-11-16 | Kurt Lefevere | Officer | Sale @ 316.86 | 450 | 0.14 |

- 不計入淨額：股票授予（Stock Award）、贈與（Gift）等 0 USD 交易。
- 6 個月窗口外的大額賣出供參考：Mantle Ridge, L.P.（10% 以上持有人）2026-02-12 賣出 70,175 股，約 19.94 USD M；CFO Schaeffer 2026-05-01 賣出約 0.82 USD M。
- 解讀：淨額為賣出、金額小（約 0.9 USD M），且賣價落在 316–320 USD 區間，屬近期高檔區的獲利了結。CFO 與 Officer 的小額賣出，與 CEO 等人的年度授予交易性質不同，但仍不宜視為強烈看空訊號。

## Ownership shifts

- 機構持股比例：94.57%（institutionsPercentHeld）；機構數 2,253 家。
- 內部人持股比例：0.09%。
- 趨勢（季度變化）：DATA_UNAVAILABLE，僅取得單一時點快照。

## Net sentiment score

- 分析師面：偏多。16 buy / 8 hold / 0 sell，無賣方評等。
- 內部人面：小幅偏空。6 個月內僅有 2 筆賣出，合計約 0.9 USD M，無買進。
- 散戶面：DATA_UNAVAILABLE。
- **綜合：中性偏多（neutral-to-bullish），信心度：低至中**。主要受限於散戶資料缺漏，且分析師來源之間目標價與評等數量存在差異。

**Divergence flag：無法判定（DATA_UNAVAILABLE）**。分析師傾向偏多，內部人小幅賣出，但缺乏散戶多空資料，無法判斷兩者是否背離。若日後取得 Reddit / StockTwits 資料，應優先檢查散戶是否在分析師偏多時轉為偏空。

---
資料缺口摘要：Reddit、StockTwits、散戶討論量與多空傾向、個別券商目標價變動、機構持股季度趨勢。

SENTIMENT REPORT COMPLETE
