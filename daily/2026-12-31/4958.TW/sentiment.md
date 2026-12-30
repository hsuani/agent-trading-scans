# Sentiment — 4958.TW（臻鼎-KY） as of 2026-12-31

> 資料時效注意：本報告依任務指定的 DATE=2026-12-31 撰寫，但執行當下系統日期為 2026-12-30。Yahoo 相關介面大多連線失敗，分析師資料可能是快取或非當日快照，請以下游流程的時間戳為準。

## Analyst consensus
10 家（Buy 8 / Strong Buy 2 / Hold 0 / Sell 0 / Strong Sell 0）。
- 本期（0m）、前一期（-1m）、前兩期（-2m）的分布完全相同，代表過去三個快照期間沒有評等變動。
- 近期升降評等：無（recommendations 歷史資料三期皆為 8 Buy + 2 Strong Buy，沒有 upgrade / downgrade 紀錄）。
- 目標價：來源為 Investing.com 彙整（經 WebSearch 摘要），12 個月平均目標價約 TWD 640.44。目標價的調整歷史未取得，無法判斷修正方向。
- 注意：摘要中的目標價與分析師人數來源為第三方彙整，未經 yf 工具交叉驗證。

## Retail social
- Reddit：DATA_UNAVAILABLE。r/stocks 與 r/wallstreetbets 的 JSON 介面被封鎖（WebFetch 回傳 "unable to fetch from www.reddit.com"），無法取得提及次數與發文傾向。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 在本環境無法解析（網域未在允許清單內），依規定略過，未重試。
- X / 新聞：WebSearch 回傳的內容以行情頁為主，缺乏可引用的散戶言論。Investing.com 留言板的近期發言極少，樣本不足以代表整體散戶情緒。
- 聲量相對基準：無法量化，定性判斷為低可見度（樣本不足）。
- 主要價格相關敘事（來自新聞摘要，日期不完全確定）：
  - 股價在 12 月出現連續下跌，並伴隨台股大跌與 AI 投資疑慮的市場背景。
  - 基本面支撐敘事：2025 年 AI 相關產品營收占比接近 70%，2025 年歸屬母公司淨利約 TWD 67.91 億、EPS 約 TWD 6.91。以 EPS × 股數（約 9.8 億股）反推淨利約 TWD 67.7 億，與來源相符。
- 散戶傾向：無法判定，DATA_UNAVAILABLE。
- 主題：AI 需求與產品組合（偏多）、股價回檔與總體利率疑慮（偏空）。

## Insider activity
Net 6mo：DATA_UNAVAILABLE。`pipeline/tools/yf 4958.TW insider` 回傳空陣列，但同時出現 Yahoo cookie/crumb 取得失敗的錯誤，因此無法區分「無申報資料」與「連線失敗造成資料缺漏」。
- 不得將空陣列解讀為內部人無交易。
- 未取得買賣金額、身份（CEO / CFO / 其他）與交易日期。

## Ownership shifts
- 內部人持股比例：約 26.9%（insidersPercentHeld 0.26861）。
- 機構持股比例：約 30.9%（institutionsPercentHeld 0.309），占流通股比例約 42.2%。
- 機構家數：234。
- 歷史趨勢：工具僅提供單一時點快照，無法判斷機構集中度是上升或下降。

## Net sentiment score
Composite: **neutral（信心：低）**
- 分析師面：偏多（10 家中 10 家買進或強力買進，0 家賣出）。權重高，但資料時效不明。
- 散戶面：無資料（Reddit / StockTwits 封鎖，留言板樣本不足）。
- 內部人面：無資料（空陣列，無法確認是否為真實無交易）。
- 價格面（新聞摘要）：近期偏弱，股價大幅回檔。屬於價格敘事，不計入情緒分數。
- 綜合：分析師偏多與價格偏弱並存，散戶與內部人資料缺失，因此綜合結論為中性，信心低。

Divergence flag: **無法判定（no）**。缺少散戶傾向資料，無法確認散戶與分析師方向是否相反。若後續取得 Reddit 或 StockTwits 資料，應重新評估此旗標。

## 資料來源狀態
- yf recommendations / rec_summary：成功（資料可能為快取）。
- yf insider：空陣列，疑似因 Yahoo 連線失敗而缺漏。
- yf major_holders：成功，單點快照。
- WebSearch：成功，但多為行情頁摘要，日期不一致。
- Reddit（r/stocks、r/wallstreetbets）：封鎖，DATA_UNAVAILABLE。
- StockTwits：DNS 解析失敗，DATA_UNAVAILABLE。

SENTIMENT REPORT COMPLETE
