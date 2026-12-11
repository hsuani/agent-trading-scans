# Sentiment — IRM as of 2026-12-12

## Analyst consensus
13 家券商評級：4 strong buy / 7 buy / 1 hold / 1 sell / 0 strong sell（Buy 類 11 家，佔 85%；Hold 1 家；Sell 1 家）。

近期變化：
- 與上一期（-1m：4 SB / 7 B / 0 H / 1 S，共 12 家）相比，本期新增 1 家 hold，總家數由 12 增至 13。工具只提供彙總計數，無逐筆評級事件，無法確認是否為降評或新覆蓋。
- 近 3 個月（-3m 至 -1m）評級結構完全不變，分佈穩定。
- 目標價變化：DATA_UNAVAILABLE（yf 工具未提供 target price 欄位，本次搜尋亦無 2026-12 的目標價資料）。
- 補充（舊資料，僅供參考）：最近一則可見評論為 2026-08-11 RBC 維持 Buy、目標價 147（來源日期早於本報告 4 個月，不納入評分）。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：本次 WebFetch 遭拒（無法連線 reddit.com），DATA_UNAVAILABLE。
- StockTwits：api.stocktwits.com DNS 無法解析，DATA_UNAVAILABLE。需於 session 網路設定中允許該網域後才能重試。
- X / 新聞討論：WebSearch 僅回傳 2025 年末至 2026 年 8 月之間的文章（分析師觀點、SWOT、Zacks 評級等），沒有 2026 年 12 月的散戶或社群討論。依規則，不採用舊資料作為當期散戶情緒。
- 聲量（buzz volume）：DATA_UNAVAILABLE，無法與常態比較。
- 散戶傾向：DATA_UNAVAILABLE（無可引用的 2026-12 樣本，不推論方向）。
- 主題：DATA_UNAVAILABLE。
- 舊聞提及（僅背景，非當期情緒）：2025-11 有 Reuters 報導指 Gotham City Research 與 General Industrial Partners 建立空單，屬於既有空方觀點，但已超過一年，不納入評分。

## Insider activity
回溯窗口：2026-06-12 至 2026-12-12（yf insider 最新一筆為 2026-12-01）。

Net 6mo：$0M 買入（無公開市場買進）、約 $33.2M 賣出（290,683 股，公開市場 Sale 行）。

- 賣出集中於 CEO William L. Meaney：6 筆、230,844 股、約 $26.2M。多數於每月 1 日左右以 $103–$130 區間成交，同時伴隨 $37.00 選擇權行使（Conversion）各月一筆。每月規律節奏疑似預定交易計畫，屬推測，工具未證實。
- 其他高階主管：Mark Kidd（Officer）6 筆、28,000 股、約 $3.2M，同樣為月頻賣出。Greg W. McIntosh（Officer）累計 31,839 股、約 $3.8M。
- 董事：2026-05 有 Robin Matlock、Walter Rakowich 等的股票授予（Stock Award）或贈與（Stock Gift），無公開市場買賣。Pamela Arway（2026-05-12）與 Rakowich（2026-05-20）各有小額 Sale。
- 2026-02-27 有多位高管（CFO Barry Hytinen、CEO、Greg McIntosh 等）的 Form 4 無金額欄位，多為既得股或稅務代扣性質，不計入金額。
- 最近一年唯一的公開市場買進為 2025-11-19 董事 Christie Barton 小額買進（約 $3K），已超過 6 個月窗口。
- 解讀：窗口內內部人淨賣出、無買進。賣出價位從 2026-06 的 $126–130 回落到 2026-12 的 $104–107，賣壓集中於 CEO 的定期計畫，本身不是新的看空訊號，但缺乏內部人加碼買進的正面證據。

## Ownership shifts
- 機構持股：88.03%（institutionsPercentHeld），機構家數 1,594。
- 內部人持股：0.87%。
- 集中度趨勢：工具只給單一快照，無時間序列，趨勢 DATA_UNAVAILABLE。
- 本次無 13F 季度變化資料可比。

## Net sentiment score
Composite: **neutral（信心：低）**

依據：
- 分析師端偏多（11/13 Buy 類，結構三個月穩定，但新增 1 家 hold 需留意）。
- 內部人端偏空訊號：6 個月淨賣 $33.2M，CEO 固定月頻賣出，無公開市場買進。但賣出屬預定或例行性質的可能性高，強度有限。
- 散戶端：完全無當期資料，無法評分。
- 綜合：分析師與內部人方向不同調，且散戶面缺失，故給出 neutral，信心低。

Divergence flag: **DATA_UNAVAILABLE（無法判定）**。散戶傾向無資料，無法判斷與分析師傾向是否背離。若僅比較分析師（偏多）與內部人（淨賣），兩者方向不同，但這是內部人賣出的結構性因素，不等於散戶看法。

資料缺口與注意事項：
- Reddit、StockTwits 不可用；X 搜尋無 2026-12 結果。
- 目標價與逐筆評級事件不可用。
- 機構持股無趨勢資料。
- 所有金額以 USD 計，單位為 M（百萬美元）。

## Metrics table

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 分析師總家數 | 13 | 家 |
| Strong Buy / Buy | 4 / 7 | 家 |
| Hold / Sell / Strong Sell | 1 / 1 / 0 | 家 |
| Buy 類佔比 | 84.6% | （4+7）/13 |
| 較上期家數變化 | +1（新增 hold） | 家 |
| 目標價均值 | DATA_UNAVAILABLE | USD |
| 6 個月內部人公開市場買進 | 0.0 | USD M |
| 6 個月內部人公開市場賣出 | 33.2 | USD M |
| 6 個月內部人賣出股數 | 290,683 | 股 |
| CEO 6 個月賣出 | 26.2 | USD M |
| 內部人淨買賣（淨額） | -33.2 | USD M（負值為淨賣） |
| 機構持股比例 | 88.03 | % |
| 機構家數 | 1,594 | 家 |
| 內部人持股比例 | 0.87 | % |
| Reddit 聲量 | DATA_UNAVAILABLE | 篇 |
| StockTwits 多空比 | DATA_UNAVAILABLE | % |
| 散戶傾向 | DATA_UNAVAILABLE | - |
| 綜合情緒 | neutral（信心低） | - |
| 背離旗標 | DATA_UNAVAILABLE | - |

SENTIMENT REPORT COMPLETE
