# Sentiment — 3289.TWO as of 2026-12-06

> 資料完整度低：Yahoo 系列資料（分析師評等、內部人交易）無法取得，Reddit 與 StockTwits 無法連線，本報告無法給出有效的情緒判斷。以下只列出實際取得的資料與缺口。

## Analyst consensus
無法取得。`yf recommendations`、`yf rec_summary` 皆回傳空值（fc.yahoo.com 連線失敗，cookie/crumb 取得失敗）。
- 買 / 持有 / 賣 分布：未知
- 近期升降評等與目標價變動：未知
- 網路搜尋僅找到 Investing.com 共識頁的版權聲明，沒有評等或目標價數字，無法採用。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法取得。WebFetch 被封鎖，curl 也無回應，未取得任何討論串或情緒傾向。
- StockTwits：無法取得。api.stocktwits.com 無法解析（DNS 失敗），需要在工作階段的網路設定中允許此網域後才能重試。
- X / 新聞：一次中文與一次英文網路搜尋均未找到 2026 年 12 月前後的散戶或分析師意見。
- 聲量（mention volume）：無法估計，缺乏可比較的基準。
- 情緒傾向（tilt）：無法判定。
- 主要主題：無資料，無法列出。

### 標的身分確認
網路搜尋結果顯示 3289 為「宜特 (Integrated Service Technology)」，但依據為單一股價頁面（poorstock.com），且該頁資料只到 2026 年 3 月中旬（3 月 18 日收盤 136 元，3 月 19 日盤中最高 149.5 元）。這些是價格資料，不是情緒資料，且距離本報告日期（2026-12-06）已有約九個月，不能當成當期參考。公司身分應由其他流程再確認。

## Insider activity
Net 6mo: 無法取得（`yf insider` 回傳空值）。
- 買入 / 賣出金額：未知
- CEO / CFO / 其他人員交易：未知

## Ownership shifts
來源：`yf major_holders`（同樣來自 Yahoo，資料時點不明）
- 內部人持股比例：約 17.55%
- 機構持股比例（占總股本）：約 2.77%；占流通股比例：約 3.36%
- 機構家數：8

解讀上要保留懷疑。台股櫃買標的的機構持股在 Yahoo 資料中經常被低估，2.77% 不一定代表實際機構持股水準。無法判斷近期是增持還是減持，因為沒有前後期的比較資料。

## Net sentiment score
Composite: **中性（信心：低）**。這不是因為資料顯示中性，而是因為可用資料不足以判斷方向。分析師、內部人、散戶三個面向都缺資料。

Divergence flag: **無法判定**。散戶與分析師的傾向都沒有取得，無法比較是否背離。

## 後續建議
1. 允許 api.stocktwits.com 網域後重試 StockTwits。
2. 確認 fc.yahoo.com 的連線狀態，待恢復後重跑 `yf recommendations`、`yf rec_summary`、`yf insider`。
3. 以台灣來源補充：MoneyDJ、Yahoo 股市、櫃買中心（TPEx）重大訊息公告、近期法說會與券商評等新聞。
4. 再確認 3289 的公司名稱與產業，避免直接沿用單一來源的身分判斷。

SENTIMENT REPORT COMPLETE
