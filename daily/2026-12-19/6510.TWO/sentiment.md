# Sentiment — 6510.TWO (中華精測) as of 2026-12-19

資料時點說明: 分析基準日 2026-12-19。yfinance 即時源多數連線失敗 (fc.yahoo.com / query2.finance.yahoo.com 被代理拒絕), 分析師與持股數據採用工具回傳的快取值。超過基準日的資料視為未知。

## Analyst consensus

| 項目 | 目前 (0m) | 約 3 個月前 (-3m) | 變化 |
|---|---|---|---|
| Strong Buy | 4 | 4 | 0 |
| Buy | 6 | 5 | +1 |
| Hold | 0 | 0 | 0 |
| Sell | 0 | 0 | 0 |
| Strong Sell | 0 | 0 | 0 |

10 buy / 0 hold / 0 sell (其中 4 家 Strong Buy)。

近期動向: yf recommendations 顯示過去約 3 個月僅增加 1 家 Buy, 未見降評。

目標價: DATA_UNAVAILABLE (yf 工具未回傳 target price 欄位)。單一可查證的目標價為中信投顧 2026-04 給予「買進」, 合理股價 5,400 TWD (來源: 經濟日報/中時相關報導, 非 12 月更新, 僅供參考)。
2026-12 的目標價調整未查到。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 未檢索。本標的為台股上櫃, 美國 Reddit 討論量預期極低, 不納入判斷。
- PTT / Dcard / 股市論壇: DATA_UNAVAILABLE。WebSearch 未回傳 PTT Stock 板或 Dcard 的具體貼文內容, 無法引用代表性討論或估計多空比例。
- StockTwits: 不適用 (未覆蓋台股上櫃標的)。
- 玩股網 / 威報 (wantgoo) 相關頁面: 僅取得搜尋摘要, 未能直接讀取頁面。摘要顯示 2026-11 至 2026-12 初有多次注意股 / 處置股公告, 反映交易熱度與價格波動升高, 但不代表多空方向。
- 新聞面 (法人與媒體觀點, 非散戶):
  - 2026-12-03 公布 11 月營收 8.01 億 TWD, 月增 14.1%, 年增 101.0%; 前 11 月累計 64.05 億 TWD, 年增 45.1%。
  - 11 月單月獲利約 0.98 億 TWD, EPS 2.97 TWD, 法人評價優於預期。
  - 2026-10 法說會: 預期 2026 年營收逐季走高, 全年約成長近 50%, 2027 年延續成長的看法樂觀。
  - 媒體引述權證發行商提醒: 測試介面族群受景氣循環與大客戶進度影響, 建議關注月營收與法人買賣超。
- 量化:
  - 散戶聲量 (mention count) 相對典型水準: DATA_UNAVAILABLE。
  - 從注意股 / 處置股公告頻率推論, 交易活躍度偏高 (定性)。
- 代表性 crowd take: 無可引用貼文 (DATA_UNAVAILABLE)。
- 主要議題 (來自新聞與法人文章, 非論壇原文):
  1. AI ASIC 與 HPC 測試需求成長, 新客戶自下半年貢獻營收
  2. GPU / TPU 測試板市占提升
  3. 桃園平鎮第三廠擴產: 目標 2028 Q1 完工, 同年 Q4 量產
  4. 股價高檔震盪與波動: 報導中出現單日跌幅接近 10% 的紀錄 (需注意: 部分數字日期不完全可核對, 見資料限制)
  5. 季節性與客戶拉貨調整: 2025 年 12 月營收月減 (2025 年資料, 僅作背景)

## Insider activity

Net 6mo: DATA_UNAVAILABLE。

- yf insider 工具回傳空陣列, 無法區分「期間無申報交易」與「資料源失敗」。
- 台灣董監事持股申報 (公開資訊觀測站) 未取得。
- 不推定為零交易或淨買/淨賣。

## Ownership shifts

- insidersPercentHeld: 36.82% (yf major_holders 快取值, 通常包含大股東與董監持股, 定義不完全等同台灣董監申報口徑)
- institutionsPercentHeld: 28.03%
- institutionsFloatPercentHeld: 44.36% (以流通股計)
- institutionsCount: 74
- 趨勢: 僅單一時點快照, 無法判斷法人持股是增加或減少。 Trend DATA_UNAVAILABLE。

## Net sentiment score

Composite: 偏多 (信心: 低)

依據:
- 分析師面 (偏多, 信心中): 10 買 / 0 持有 / 0 賣, 近 3 個月僅上調 1 家。但樣本少 (10 家), 且目標價缺失。
- 新聞 / 基本面敘事 (偏多, 信心中): 營收年增 101% (11 月), 2026 年營收估成長近 50%。
- 散戶論壇面: DATA_UNAVAILABLE, 不納入加權。
- 內部人交易: DATA_UNAVAILABLE, 不納入加權。
- 價格與交易面: 注意股 / 處置股頻繁, 波動大, 偏向風險提示, 非方向訊號。

Divergence flag: 無法判定 (no retail data)。
若未來取得散戶論壇資料, 以下判斷應重新檢視:
- 若散戶偏空、分析師全數買進: 屬於典型背離, 值得留意。
- 若兩者同向偏多: 情緒一致, 但需注意擁擠風險。

## 資料限制與品質旗標

1. yf 即時連線多數失敗 (ConnectionError / proxy 403), 分析師評等與持股為快取值, 基準日不明確。
2. insider 空陣列, 未能確認。
3. 目標價與散戶論壇資料皆缺失。
4. 部分搜尋摘要的日期與價位需交叉驗證: 例如 "2026-12-11 股價 2130 元, 跌 9.94%" 來自玩股網頁面摘要, 未能完整確認頁面日期。另外多篇新聞混有 2025 年 12 月與 2026 年資料, 已分開標示。
5. 金額單位: 本報告金額以 TWD 計 (營收 億 TWD, 獲利 億 TWD)。市值與 B/M 換算未取得, 不作推算。

## 來源 (WebSearch 摘要引用)

- 玩股網 精測 注意股 / 處置股頁面: https://www.wantgoo.com/stock/6510/attention
- 鉅亨網 6510 討論頁: https://hao.cnyes.com/hot/newest/6510精測
- 經濟日報 / 聯合新聞網 精測 11 月獲利: https://money.udn.com/money/story/5607/9217245
- TechNews 精測 2026-11 財報: https://finance.technews.tw/2026/12/03/chpt-6510-202611-financial-report/
- 聯合新聞網 精測 2025-12 EPS: https://udn.com/news/story/7254/9292432
- 中時 精測 2026-10 法說 (法人評價): https://wantrich.chinatimes.com/news/20261028900425-420101
- 永豐 sinotrade 精測 AI ASIC 專題: https://www.sinotrade.com.tw/richclub/hotstock/AI-ASIC-%E7%88%86%E7%99%BC%E5%89%8D%E5%A4%9C-%E7%B2%BE%E6%B8%AC-6510-TT-%E7%82%BA%E4%BD%95%E6%88%90%E7%82%BA%E6%B3%95%E4%BA%BA%E6%90%B6%E9%80%B2%E7%9A%84-%E6%B8%AC%E8%A9%A6%E8%BB%8D%E7%81%AB%E5%BA%AB-69780c659c4008268f03ebef

SENTIMENT REPORT COMPLETE
