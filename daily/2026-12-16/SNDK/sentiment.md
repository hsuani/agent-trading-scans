# Sentiment — SNDK as of 2026-12-16

資料時點說明：價格取自 `prices/yf/SNDK.json`（2026-12-15 15:49 UTC 更新），收盤價 84.395 USD（前收 86.2）。Yahoo 即時端點部分被 proxy 擋下（403），但工具輸出與快取一致。Reddit / StockTwits 依指示略過。

## Analyst consensus

| 評級 | 家數 |
|---|---|
| Strong Buy | 4 |
| Buy | 17 |
| Hold | 4 |
| Sell | 0 |
| Strong Sell | 0 |

合計 25 家（yf 計 24 家 opinions，數字略有出入，屬來源差異）。Buy 以上佔 21/25，約 84%，無賣方評級。

- 過去三個月 `strongSell` 曾有 1 家，最近一期已歸零；Buy 端維持在 17 家上下，Hold 由 3 家升到 4 家，未見大規模調評。
- 目標價（yf）：mean 233.28 USD、high 375.00 USD、low 85.00 USD。現價 84.40 USD，最低目標價略高於現價，所有目標價都在現價之上。
- 目標價口徑有疑慮：web 上 24/7 Wall St（2026-12-09）引用平均目標價 130.30 USD，Benzinga 引用的共識預測為 198.88 USD，三者差距大。推測 yf 的 mean 目標價混入拆股前（8:1 forward split，2026-11-19 生效）的舊數字。以 233 USD 當作目標價會高估，此處僅作參考。
- 近期評級動態（web 來源，時間不一）：
  - Goldman Sachs 偏好 SNDK 勝過剛被其升評的 Micron，2026-12-10 前後股價單日大漲約 9–12%（Benzinga / TIKR 報導）。
  - Barclays 升評（日期不明，nasdaq 報導）。
  - JP Morgan 首次覆蓋為 Neutral（看起來是較早前的事件，非本月）。
  - Citi、Benchmark 於 2025 年 12 月重申評級，屬舊資料。
- 工具 `recommendations` 回傳與 `rec_summary` 相同（只有各期家數，沒有逐筆升降評事件），所以無法從工具確認具體升降評日期。

財報：最近一次為 2026-10-29，EPS 6.19 USD，對 5.80 USD 預估超出約 6.7%。下次財報 2027-02-10，EPS 預估 7.14 USD。

## Retail social

- Reddit：依指示略過（不可用）。
- StockTwits：依指示略過（不可用）。搜尋結果中有 StockTwits 新聞文章，但大多未標日期，且多為拆股前（以 1,000 USD 為心理關卡）的描述，不能代表 2026-12-16 當週情緒。
- X / 新聞鏈接（WebSearch，時間不明）：
  - 偏多敘事：「AI storage 需求與記憶體供給吃緊」「Wall Street 仍低估這個 AI 儲存機會」（247wallst, 2026-12-09）。
  - 偏空／保守敘事：「Epic Run 上行空間有限」（Yahoo Finance 評論）；「AI breakout 還是投機泡沫」（AOL）。
  - 空方：Nasdaq 報導指出 SNDK 空單比例（short interest）季度層級創歷史新高；有 StockTwits 貼文提到交易者考慮放空。
  - 7 月的 24/7 Wall St 報導指 Reddit 情緒分數 58（中性）、活躍度 13（低），選擇權 flow 偏 put。
- 聲量：無可靠的當週提及數，無法量化與常態比較。現有線索顯示 2026 年上半年散戶聲量高，7 月前後以「散戶沉默、機構看多」為主題，屬定性判斷。
- Themes（定性）：
  1. AI 儲存需求與 HBM/NAND 供給緊俏（多方主軸）。
  2. 估值與波動（拆股後股價相對 52 週高點回落，但仍遠高於早期水準；屬泡沫爭議）。
  3. 空單與擁擠交易風險。
  4. 拆股後的 per-share 價格與舊目標價比較造成混淆。

Retail tilt：就現有可取得資料判斷為「混合偏多」，信心低（缺乏 2026-12 當週的散戶原始資料）。

代表性觀點（短引述，限 15 字內）：
- 「Wall Street is sleeping on this AI storage opportunity」（247wallst, 12/09）
- 「Limited upside ahead」（Yahoo Finance 評論）

## Insider activity

6 個月窗口（2026-06-16 至 2026-12-15）內，依 `Value` 欄位加總（USD，單位 M）：

- 公開市場買入：無。
- 公開市場賣出（Sale）合計約 129.4M USD。
  - CEO David Goeckeler：2026-09-14 與 09-17 合計約 105.0M USD（共約 67,700 股）。為本窗口最大單筆，佔賣出總額約 81%。
  - Alper Ilkbahar（CTO）：約 11.8M USD（含 2026-09-03 約 7.3M USD、06-01 約 3.5M USD）。
  - Bernard Shek（Officer）：約 8.7M USD，多為每月固定約 600 股（06-03、07-01、08-03、09-01、11-02 等），型態類似排程性出售（10b5-1 性質，工具未標示，需自行確認）。
  - Michael Pokorny（Officer）：2026-11-23 約 2.4M USD。
  - Luis Visoso（CFO）：2026-09-15 約 1.6M USD。
- 非公開市場活動（不列入淨買賣）：CEO / CFO / CTO 於 2026-09-17 有 RSU 型 grant；董事於 2026-11-17 有年度 award（每人約 326 股）；Shek 與 Ilkbahar 有 gift 紀錄（非買賣）。
- 淨額：約 -129.4M USD（淨賣出），無買入。
- 解讀：賣出集中於 9 月拆股前高價時段與 11 月，CEO 大額賣出為最需注意的訊號。另一面，本窗口無任何高階主管買進，對多方敘事屬中性偏空。

單位換算檢核：CEO 9 月 17 日 33,841 股、Value 約 53.27M USD，約 1,574 USD/股，與工具所列成交價區間一致。

## Ownership shifts

- Institutions 持股比例 76.97%，機構家數 2,466。
- Insiders 持股比例 1.08%。
- Top 10 機構（2026-09-30 申報）：
  - 以股數計算合計約 4.61 億股，約佔 1.138B 流通股的 40.5%。
  - `pctHeld` 欄位數值（如 BlackRock 71.2%）與股數對 shares outstanding 的推算（BlackRock 約 8.9%）不符，該欄位不可直接採用，本報告以股數重算。
  - 季度股數變動（`pctChange`）：Arrowstreet +36.2%、BlackRock +22.9%、State Street +11.8%、Morgan Stanley +10.4%、Invesco +4.1%、JPMorgan -44.7%、Vanguard Capital -1.0%、FMR -0.8%。
  - 整體趨勢：大型被動與量化機構淨增持居多，JPMorgan 明顯減持。
- 注意：Vanguard 同時列 Capital Management 與 Portfolio Management 兩個實體，加總時可能重複計算。
- `major_holders` 中 Western Digital 為 29.86M 股（約 2.6%）的 10% 以上持有人，但申報日期為 2025-02-13，屬過時資料。

## Net sentiment score

Composite：**偏多（bullish）— 信心中等**

- 分數構成（定性）：
  - 分析師面：強偏多（21/25 Buy 以上，無賣評，目標價普遍在現價之上，但目標價口徑有矛盾）。
  - 內部人面：偏空（6 個月 129.4M USD 淨賣出，CEO 大額賣出，無買進）。不過多數為排程或拆股後前的高價出售，解讀需保留空間。
  - 散戶面：混合（資料多為舊或不明日期，無法確認當週情緒）。
  - 機構籌碼：偏多（機構持股約 77%，多數大型持有人增持，JPMorgan 減持）。
- 信心：中等。主因是分析師與機構面一致，但散戶與目標價資料品質差。

Divergence flag：**無法判定（資料不足）**。
- 若以分析師偏多對照內部人賣出，兩者方向相反，但這屬於常見的「分析師看多、內部人套現」組合，不一定有資訊含量。
- 若以散戶對照分析師，因缺乏 2026-12 當週的散戶資料，無法確認是否背離。
- 建議後續補充：StockTwits 或 Reddit 的當週資料（若可取得），以及 Yahoo 即時評級歷史。

## 資料品質備註

1. `rec_summary` 與 `recommendations` 回傳相同，缺少逐筆升降評明細。
2. 目標價 mean 233.28 USD 與 web 的 130.30 / 198.88 USD 不一致，疑似混入拆股前數字。
3. 內部人交易價格混合拆股前後口徑（2026-11-19 前為約 1,000–2,000 USD，之後約 80–100 USD）。本報告以 `Value` 欄位（USD）加總，未用 Price 欄位。
4. `52 週高點` 294.30 USD 與 `52 週低點` 24.94 USD 的基準不明（可能混合拆股前後），僅作參考。
5. 機構 `pctHeld` 欄位與股數不符，已改以股數重算。
6. WebSearch 結果的日期多數不明或為舊資料，已於上文逐條標註。

SENTIMENT REPORT COMPLETE
