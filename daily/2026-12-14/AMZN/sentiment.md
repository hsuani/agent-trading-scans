# Sentiment — AMZN as of 2026-12-14

> 資料缺口警示：Reddit（r/wallstreetbets、r/stocks）與 StockTwits 在本次執行中皆無法取得（見下方「Retail social」）。本報告的散戶情緒部分**無實際樣本**，綜合評分的信心度因此偏低。所有資料日期皆在 2026-12-14 或之前；2026-12-14 當日之後的資料一律視為未知。

## Analyst consensus

| 評級 | 家數 |
|---|---|
| Strong Buy | 14 |
| Buy | 46 |
| Hold | 3 |
| Sell | 0 |
| Strong Sell | 0 |

合計 63 家，其中 60 家（約 95%）為買進類評級、3 家持有、0 家賣出。

評級分布的月度變化（rec_summary，期別以月計）：

| 期別 | Strong Buy | Buy | Hold | Sell | 買進類合計 |
|---|---|---|---|---|---|
| 當月（0m） | 14 | 46 | 3 | 0 | 60 |
| -1m | 14 | 45 | 3 | 0 | 59 |
| -2m | 16 | 43 | 2 | 0 | 59 |
| -3m | 16 | 44 | 2 | 0 | 60 |

Recent moves: 近四個月評級分布幾乎沒有變化，買進類家數在 59 至 60 之間，持有家數從 2 家變為 3 家，沒有賣出評級。`yf recommendations` 在此環境只回傳與 rec_summary 相同的月度彙總，無法取得個別券商的升降評等與目標價變動紀錄；`yf actions` 因 Yahoo 端點被 proxy 拒絕而無資料。因此「近期升降評等與目標價調整」無法具體列出，僅能確認評級分布穩定。

## Retail social

- Reddit：r/wallstreetbets 與 r/stocks 的 search.json 皆因 www.reddit.com 無法存取而失敗（WebFetch 回報 unable to fetch）。**無樣本，無法判斷散戶傾向。**
- StockTwits / X：api.stocktwits.com 在此環境 DNS 解析失敗（不在允許網域內）。StockTwits 無樣本。X 端僅有一次網路搜尋，結果大多為 2025 年的舊文章，未能取得 2026-12 的散戶貼文，故不納入情緒判斷。
- 搜尋中唯一提及 2026-12 的資料為 Trefis 頁面，記載 2026-12-10 收盤約 249.89 美元（單一次級來源，信心低）。該頁面另指出 2026-08-31 至 2026-12-10 股價下跌約 3.8%，主要受本益比倍數下修拖累。此數字與內部人 2026-11 下旬成交價區間（約 251 至 262 美元）大致吻合，但未經獨立驗證。
- 網路搜尋中的其他「看空/看多」敘述（例如 prediction market 96% 認為持平、Motley Fool 認為多數人應持有）皆為 2025 年底至 2026 年初的內容，已超出本報告時間窗，不採信。
- retail buzz 量：無法量化，屬未知。
- Themes：無法從本次資料歸納。

## Insider activity

6 個月區間（2026-06-14 至 2026-12-14，以資料可得的最後一筆 2026-12-01 為準）：

| 項目 | 金額（USD，M） | 筆數 |
|---|---|---|
| 公開市場買入 | 0 | 0 |
| 公開市場賣出 | 383.6 | 22 |
| 淨額 | -383.6 | — |

依人員拆分（賣出，USD M）：

| 人員 | 職稱 | 金額（USD M） |
|---|---|---|
| Jeffrey P. Bezos | Officer and Director | 346.5（2026-08-03，約 1.21M 股，均價約 286.41 美元） |
| Andrew R. Jassy | Chief Executive Officer | 10.3 |
| David A. Zapolsky | Officer | 7.9 |
| Matthew S. Garman | Officer | 7.5 |
| Douglas J. Herrington | Officer | 6.8 |
| Brian T. Olsavsky | Chief Financial Officer | 3.2 |
| Shelley L. Reynolds | Officer | 1.2 |
| Daniel P. Huttenlocher | Director | 0.2 |

Notable:
- Bezos（Officer and Director）2026-08-03 賣出約 346.5M 美元，為本區間最大單筆，但其交易性質與 CEO/CFO 的例行出售不同，需留意為大額個人處分。另有多筆 Bezos 股票贈與（Stock Gift，價值 0），已排除於金額計算之外。
- CEO Jassy 本區間於 2026-08-21 與 2026-11-23 各賣出 20,000 股（合計約 10.3M 美元）。CFO Olsavsky 於 2026-08-21 賣出 6,172 股（約 1.6M 美元）。
- 高階主管出售集中在固定日期（2026-02-23、05-21、08-21、11-23 前後），且多名主管同日出售相近股數，符合例行性（如制度化）的股權處分模式，而非單一事件。屬推論，未能由資料確認是否為 10b5-1 計畫。
- 本區間沒有任何內部人公開市場買入，屬偏空的內部人訊號，但主要為例行出售，解讀強度應低於金額所示。
- 資料中另有數筆無金額的紀錄（多為同日的股權或選擇權相關申報），未計入金額。

## Ownership shifts

- 機構持股比例約 69.1%（institutionsPercentHeld），以流通股計約 75.9%；機構數量約 8,011 家。
- 內部人持股約 8.9%。
- 本次僅取得單一時點快照，無法判定持股集中度的趨勢方向。

## Net sentiment score

- 分析師面：**偏多（高信心）**。約 95% 買進類評級，近四個月分布穩定，無賣出評級。
- 內部人面：**偏空（中信心）**。6 個月淨賣出約 383.6M 美元、零買入，但主要為例行出售，Bezos 單筆為主要金額來源。
- 散戶面：**未知（無資料）**。
- 綜合：**中性偏多（信心：低）**。分析師一面強烈偏多，但內部人淨賣與散戶資料缺失使整體信心不足。若補齊散戶資料，結論可能改變。

Divergence flag: **無法判定**。散戶傾向缺失，無法確認是否與分析師傾向相反。若日後取得 Reddit 或 StockTwits 資料，應重新檢視此欄位。

## 待補資料與來源限制

1. 允許 `www.reddit.com` 與 `api.stocktwits.com` 於 session 網路設定後，重跑散戶部分。
2. `yf recommendations` 與 `yf actions` 目前無法取得個別券商升降評等與目標價明細，需 Yahoo 端點放行。
3. 2026-12-14 當日（含）之後的任何資料均未納入。

SENTIMENT REPORT COMPLETE
