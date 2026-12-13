# Sentiment — SOI (Solaris Oilfield Infrastructure, NYSE) as of 2026-12-14

> 資料狀態：本次可用資料極為有限，多數來源無法取得，結論信心很低。以下內容主要記錄「無法取得的範圍」與僅有的舊快照，不應作為近期情緒判斷依據。

## Analyst consensus
目前無法取得 2026 年的 buy / hold / sell 分布（yf 工具的 recommendations、rec_summary 因 Yahoo 端點被 proxy 拒絕而回傳空值）。

僅能找到舊快照（非 2026 年資料，視為過時）：
- Piper Sandler（Luke Lemoine）Buy，目標價 USD 11.00。
- Stifel（Stephen Gengaro）Buy，目標價由 USD 13 下調至 USD 12（2023-10-30），另有一則顯示目標價 USD 10.00。
- Citigroup Neutral，目標價 USD 11.00（2023-08）。
- 一份標示為 2024-04 的 Moomoo 彙整：Moderate Buy，平均目標價約 USD 9.83。
- Benzinga 摘要：共 9 筆評等，共識目標價約 USD 12（資料涵蓋近三年，已過時）。

近期（2025–2026）升降評等與目標價變動：**未找到**。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法存取（www.reddit.com 回應無法連線）。無法評估討論量與多空傾向。
- StockTwits：api.stocktwits.com 無法解析，無法取得訊息流。
- X / 新聞聲量：網路搜尋未找到 2026-12 前後可靠的 SOI 情緒文章。唯一可見的近期指標是 MarketBeat 趨勢頁的頁面瀏覽量（約 288 → 291，週變動 +1.0%），但該頁無明確日期，且頁面瀏覽量不等於情緒，無法採計。
- 主題（Themes）：無可用樣本，無法歸納。
- 聲量相對於典型水準：無法判斷。

## Insider activity
Net 6mo：無資料（yf insider 回傳空值；QuiverQuant、MarketBeat 無法存取）。
Notable：無可確認之交易紀錄。

## Ownership shifts
major_holders 回傳空值，機構持股集中度趨勢無法判斷。

## Net sentiment score
Composite: **neutral（信心：極低）**。理由是分析師端只有 2023–2024 的舊快照，零星偏多（Buy 評等居多），但時效不足以代表 2026-12-14 的狀況；散戶端與內部人端完全無資料。不得將「neutral」解讀為有實質證據的中性結論。

Divergence flag: **無法判定（no）**。缺乏 2026 年分析師與散戶兩端的同期資料，無法判斷是否背離。

## 資料缺口與後續建議
1. Yahoo Finance 端點（query1/query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com）遭 proxy 403，yf 工具全部失效。需於 session 網路設定中允許這些主機。
2. Reddit（www.reddit.com）與 StockTwits（api.stocktwits.com）無法存取，需允許連線後重跑。
3. MarketBeat（www.marketbeat.com）與 QuiverQuant（www.quiverquant.com）無法解析，需允許網域，以取得 2026 年評等與內部人交易。
4. 在上述資料補齊前，本報告的情緒判斷不具參考價值，建議標記為「資料不足」。

SENTIMENT REPORT COMPLETE
