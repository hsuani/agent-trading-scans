# Sentiment — 3189.TW 景碩 as of 2026-12-31

> 資料限制: Yahoo Finance 端點在本次執行中遭代理 403 阻擋, `insider` 回傳空陣列, `recommendations` 與 `rec_summary` 四期數字完全相同, 疑為過時快取。StockTwits 與 Reddit 無法連線 (DNS 解析失敗 / 無法存取), 散戶社群面無資料。最新可得股價為 2026-12-18 收盤 411 元, 未取得 12/19 至 12/31 價格。

## Analyst consensus

13 家 (Strong Buy 2 / Buy 11 / Hold 0 / Sell 0), 無 Hold 與 Sell。來源為 `rec_summary`, 與 `recommendations` 數字相同, 尚未確認為當日值。

| 日期 | 券商 | 動作 | 目標價 (TWD) | 評等 |
|---|---|---|---|---|
| 2026-12-24 | 美銀證券 | 下修獲利與目標價 | 未取得確切數字 | 買進 (維持) |
| 2026-12-08 | 元大投顧 | 上修 40% (由 450 元) | 630 | 買進 |
| 2026-09 (約) | 統一投顧 | 維持 | 900 | 買進 |
| 2026-09 (約) | 玉山投顧 | 維持增加持股 | 950 | 買進 |
| 日期不明 | FactSet 共識 | 彙整 | 397 | 不適用 |

Recent moves: 12 月初偏向上修 (元大), 12 月下旬偏向下修 (美銀)。下修理由為雲端大廠付款期限拉長、同業擴產, 以及 BT 載板定價壓力升高。評等全數維持買進, 目標價分歧大。FactSet 共識 397 元低於 12/18 收盤 411 元, 且與各家券商目標價落差極大, 日期亦不明, 解讀時需保留。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 無法存取, 無資料。
- StockTwits: DNS 解析失敗 (`api.stocktwits.com` 不在允許網域內), 無資料。需在 session 網路設定中放行才可重試。
- X / 新聞聲量: 以 WebSearch 取得的新聞與論壇為主, 未取得可量化的提及次數, 聲量只能定性描述。12 月的報導集中在法人評等與股價回檔, 散戶口吻的討論樣本不足。
- 散戶 tilt: 無法判定 (DATA_UNAVAILABLE)。
- Themes (由新聞推得):
  - 高階 ABF 載板稼動率高 (報導稱 90-95%), AI 與 HPC 需求能見度延伸至 2029 至 2030 年
  - BT 載板中國競爭與定價壓力, 以及博通自製載板量產的疑慮
  - 股價回檔 (12/18 單日 -7.95%, 5 日跌幅約 6%, 並被列為注意股)
  - 大股東減持 (見下方)

## Insider activity

Net 6mo: DATA_UNAVAILABLE (`insider` 回傳空陣列, 無法確認是否為真實零交易或資料缺漏, 不可直接推論為零)。

Notable (新聞面, 非 insider 資料庫):
- 母公司和碩 (4938) 旗下華瑋投資董事會通過處分景碩約 1.6 萬張 (約 1,600 萬股), 處分後仍持有約 9.69%。消息公布當日股價一度跌停。報導日期標為 8/31, 年份由搜尋結果推斷為 2026, 尚待公開資訊觀測站確認。
- 董監持股頁面僅見 2023 年 8 月資料, 已過時, 無法反映 2026 年異動。
- 以目前股價粗估 1,600 萬股約為 66 億元 (16M × 411 元 ÷ 1e8 ≈ 65.8 億元), 僅為量級參考, 實際成交價與時點未確認。

## Ownership shifts

- insidersPercentHeld 37.28%
- institutionsPercentHeld 20.33% (float 內 32.42%)
- institutionsCount 122
- 趨勢 (季度變化): DATA_UNAVAILABLE, 僅有單一時點快照。

大股東 (和碩系) 持股仍高, 且近期有減持, 籌碼面需留意浮動籌碼增加。

## Net sentiment score

**Composite: 偏多 (bullish-leaning neutral), 信心低。**

- 分析師面: 偏多。13 家全數買進, 但 12 月目標價上下修分歧。
- 散戶面: 無資料。
- 股價與籌碼面: 偏空。12 月回檔, 大股東減持, 乃至注意股標示。
- 資料缺口 (insider 金額、社群、趨勢) 是主要信心限制。

Divergence flag: **無法判定** — 散戶 tilt 無資料, 無法比較與分析師 tilt 是否相反。

資料來源 (新聞與公開資訊, 僅作佐證):
- https://news.tvbs.com.tw/money/4070121
- https://money.udn.com/money/amp/story/5607/9856792
- https://news.cnyes.com/news/id/6405199
- https://wantrich.chinatimes.com/news/20261208900119-420101
- https://www.nstock.tw/stock_info?stock_id=3189
- https://www.cnyes.com/twstock/directorholder.aspx?code=3189

SENTIMENT REPORT COMPLETE
