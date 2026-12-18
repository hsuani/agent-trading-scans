# Sentiment — 6217.TWO (中探針 C.C.P. Contact Probes) as of 2026-12-19

資料可得性總結: 分析師評等、內部人交易皆為 DATA_UNAVAILABLE (yf live 呼叫遭 proxy 403 擋下, repo cache 之 recommendations / rec_summary / insider 也是空陣列)。Reddit 與 StockTwits 無法取得。唯一可用的散戶側材料是 WebSearch 找到的第三方彙整頁 (CMoney 社群摘要, 機器式摘要, 未附日期與原文), 信心低。整體判讀為資料不足, 偏空傾向僅作為低信心參考。

## Analyst consensus
DATA_UNAVAILABLE。
- yf recommendations / rec_summary 皆回傳空值 (Yahoo 主機 403, cookie/crumb 失敗; repo cache 同為空)。
- 因此無 buy / hold / sell 家數, 無近期升降評等, 無目標價變動。
- 不以 WebSearch 的估值頁面代替分析師意見。

## Retail social
- Reddit: DATA_UNAVAILABLE。r/stocks 的 search.json 被 proxy 擋下 (無法連線), r/wallstreetbets 未取得。無貼文樣本, 無法量化聲量或多空比例。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 無法解析 (不在允許網域內), 需使用者在 session 網路設定允許後才能重試。
- X / 論壇 (WebSearch):
  - 未找到 PTT、Dcard 或 X 上 2026 年 12 月的討論串。
  - 唯一的社群側材料是 CMoney 股票社群彙整頁 (https://www.cmoney.tw/follow/channel/stock-6217)。其摘要描述 "整體偏負面", 提到退場 / 下市疑慮、大量賣壓、以及近期有經理人減持的說法。這是機器摘要的改寫, 沒有可核對的原文, 也未附日期, 不能當作直接引用。
  - 因此不引用任何逐字貼文。
- 聲量 (buzz volume): 無法量化, 定性判斷為低或不可得。
- Themes (依可得來源歸納):
  1. AI 伺服器高頻端子 / 半導體測試題材 (bnext 報導: 新一代 AI 伺服器高頻端子已通過客戶驗證、小量出貨; MEMS 探針與清針紙預計 2027 年貢獻)。報導日期不明, 屬於題材背景。
  2. 基本面疑慮: 營收年減、虧損、股價波動大。
  3. 短線資金與交易限制: 近期有注意股 / 處置股紀錄, 另有外資與自營商買超的報導 (日期未在可得範圍內確認)。
- 時間範圍與可靠性: 可驗證的價格與營收資料最新到 2026-11 (nstock 頁面更新至 2026-11-10); Goodinfo 摘要顯示 2026-12-11 當沖率約 42.6%、成交約 634 張 (二手摘要, 未直接核對)。

## Insider activity
Net 6mo: DATA_UNAVAILABLE (yf insider 空值)。無法判斷 CEO / CFO 或董監事的買賣方向與金額。
- 補充: CMoney 摘要提到 "經理人減持", 但沒有可核對的申報金額、日期或職稱, 不納入計算。
- major_holders 顯示內部人持股約 17.2%, 這是持股水準, 不是 6 個月交易流向, 不能當作買賣訊號。

## Ownership shifts
- 內部人持股 (insidersPercentHeld): 約 17.2%
- 機構持股 (institutionsPercentHeld): 約 3.7%; 占浮動股 (institutionsFloatPercentHeld): 約 4.5%
- 機構家數 (institutionsCount): 8
- inst_holders 為空, 無法判斷機構持股的季度增減趨勢。快照本身未附歷史比較。
- 結構觀察: 機構參與度低、家數少, 股價可能更易受少數大戶或短線資金影響。這是結構特徵, 不是情緒方向。

## Net sentiment score
Composite: 偏空 (confidence: 低)。
理由:
- 分析師側完全無資料, 無法作為基準。
- 散戶側只有一份未附日期的機器彙整摘要, 偏負面, 信心低。
- 可驗證的近期事實 (營收年減、虧損、近期大跌、注意股 / 處置股紀錄) 與負面摘要方向一致, 但這些是基本面與價格事件, 不是情緒量測。
- AI 題材仍在討論中, 屬於正面敘事, 但無近期可核對的散戶聲量來支撐。

Divergence flag: no (無法判定)。分析師端無資料, 無法判斷散戶與分析師是否背離。

## 指標表

| 指標 | 數值 | 單位 / 說明 | 狀態 |
|---|---|---|---|
| 分析師買進 / 持有 / 賣出家數 | DATA_UNAVAILABLE | 家數 | yf 空值 |
| 近期評等變動 | DATA_UNAVAILABLE | 升級 / 降級 | yf 空值 |
| 目標價變動 | DATA_UNAVAILABLE | TWD | yf 空值 |
| Reddit 貼文數與多空 | DATA_UNAVAILABLE | 篇 | r/stocks 被 proxy 擋下, WSB 未取得 |
| StockTwits 訊息與多空標籤 | DATA_UNAVAILABLE | 則 | 主機無法解析 |
| 散戶聲量 (定性) | 低或不可得 | 定性 | 無可核對來源 |
| 散戶傾向 (CMoney 彙整) | 偏負面 | 機器摘要, 無日期 | 信心低 |
| 6 個月內部人淨買賣 | DATA_UNAVAILABLE | 億 TWD | yf 空值 |
| 內部人持股比例 | 約 17.2% | % | 快照, 無日期 |
| 機構持股比例 | 約 3.7% | % | 快照, 無日期 |
| 機構家數 | 8 | 家 | 快照, 無日期 |
| 2026-10 月營收 | 約 2.80 億 TWD | 億 TWD, 年減約 11.0% | nstock 頁面 (2026-11-06) 引述 |
| 綜合情緒 | 偏空 | 多 / 中性 / 空 | 信心低 |
| 背離旗標 | no (無法判定) | yes / no | 分析師端無資料 |

## 資料衝突與限制
- 處置股期間: WebSearch 第一輪 (Wantgoo) 列 2026-08-11 至 08-17; 第二輪 (Goodinfo 公告摘要) 提到 2026-07 起處置至 08-10。兩者不一致, 未確認, 不影響情緒結論。
- 2026-12-11 當沖率等數字來自二手摘要, 未直接核對。
- CMoney 彙整頁為機器摘要, 其 "偏負面" 判讀僅作為低信心訊號。

## 來源
- yf (pipeline/tools/yf.py): recommendations, rec_summary, insider, major_holders (live 失敗, repo cache prices/yf/6217.TWO.json refreshed 2026-12-18)
- WebSearch 結果含: https://www.nstock.tw/6217 , https://www.wantgoo.com/stock/6217/disposition , https://www.cmoney.tw/follow/channel/stock-6217 , https://goodinfo.tw/StockInfo/StockDetail.asp?STOCK_ID=6217 , https://www.bnext.com.tw/article/92629/ccp-contact-probes-6217-ai-test-mems , https://money.udn.com/money/story/5607/9277362

本報告不提供交易建議。

SENTIMENT REPORT COMPLETE
