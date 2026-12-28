# Sentiment — 2308.TW 台達電 as of 2026-12-29

資料狀態摘要：分析師評等（yf）取得；Reddit、StockTwits 無法連線（403 / 網域未允許）；內部人交易 yf 回傳空值；持股結構取得但無歷史趨勢。以下以可取得資料為準，缺漏部分標示 DATA_UNAVAILABLE。

## Analyst consensus

21 buy（6 strongBuy + 15 buy）/ 1 hold / 0 sell（yf rec_summary，期間 0m）。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m（當期） | 6 | 15 | 1 | 0 | 0 |
| -1m | 6 | 15 | 1 | 0 | 0 |
| -2m | 6 | 15 | 1 | 0 | 0 |
| -3m | 6 | 15 | 1 | 0 | 0 |

- 評等分布四期完全相同，疑為 yf 快取或資料未更新，無法據此判斷評等變化趨勢。
- 近期升降評（upgrade / downgrade）個別事件：DATA_UNAVAILABLE（yf recommendations 僅回傳彙總計數，未列個別事件）。
- 目標價變動：DATA_UNAVAILABLE。網路搜尋僅找到一則 udn 報導提及「台達電目標價 最高1,400」，但未標示日期，無法確認是否為本期目標價，僅供參考，不列入計分。
- 基本面背景（網路搜尋）：11 月合併營收約 719.59 億 TWD，月減 3.6%、年增 42.4%。市場焦點為 AI 資料中心相關題材（液冷、800V 高壓直流供電）。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。來源回傳 403 / 無法連線，未取得任何貼文樣本與聲量數據。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（網域未在本次 session 允許清單內）。
- X / 新聞聲量（WebSearch，單次查詢）：未找到散戶留言統計或 PTT / Dcard 聲量數據。可見的是媒體與股市話題平台的報導，語氣偏中性，重點在股價波動與 AI 題材。
- 股價事件（網路搜尋彙整，時間點與數字彼此有落差，僅作方向參考）：12 月初曾因股價站回千元而漲停（報導指 1,235 元），隨後大盤拖累重挫跌停（報導指 1,080 元）；另一來源 12 月 10 日盤中約 1,050 元。短期波動劇烈，散戶情緒可能隨之擺盪，但無法量化。
- 聲量相對基準（buzz volume vs typical）：DATA_UNAVAILABLE。
- Themes（由新聞與報導歸納，非散戶貼文直接統計）：
  - AI 資料中心與液冷出貨進度
  - 800V 高壓直流供電題材
  - 股價大幅波動與注意股紀錄
  - 營收高成長與月營收動能是否延續

## Insider activity

Net 6mo：DATA_UNAVAILABLE。yf insider 回傳空清單，無法區分「期間無交易」與「資料缺漏」，不宣告為零交易。
Notable：無可確認之個別申報人與交易。

## Ownership shifts

- 內部人持股比例：約 25.9%（yf major_holders）
- 機構持股比例：約 38.2%；流通股機構持股比例約 51.5%
- 機構家數：565
- 持股趨勢（季度變化）：DATA_UNAVAILABLE（僅取得當期快照，無歷史序列）

## Net sentiment score

Composite: **bullish（信心：中低）**

- 分析師面：偏多。21 買 / 1 持有 / 0 賣，評等結構明確偏多；但四期數據完全相同，時效性存疑，信心下修一級。
- 散戶面：DATA_UNAVAILABLE。Reddit 與 StockTwits 皆無資料，無法判定散戶傾向。
- 內部人面：DATA_UNAVAILABLE，無法作為輔助訊號。
- 媒體 / 聲量面：中性偏多，以 AI 題材與營收成長為主要敘事，同時伴隨股價劇烈波動。

Divergence flag: **無法判定（no）**。缺少散戶傾向資料，無法確認散戶與分析師是否方向相反。待 Reddit 或 StockTwits 可連線後再行判斷。

資料缺口與後續：
- 需在 session 網路設定允許 www.reddit.com 與 api.stocktwits.com，方能補齊散戶聲量與傾向。
- yf recommendations 四期數據相同，建議確認是否為快取問題，並取得個別評等變動事件與目標價日期。
- 內部人交易與持股歷史需另行確認資料來源。

SENTIMENT REPORT COMPLETE
