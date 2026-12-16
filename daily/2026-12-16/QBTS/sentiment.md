# Sentiment — QBTS as of 2026-12-16

資料說明：Yahoo 端點因代理 403 無法即時連線，yf 工具以快取資料回傳（屬正常 fallback，快取時間戳未確認）。Reddit 與 StockTwits 無法取得，零售情緒部分為 DATA_UNAVAILABLE。

## Analyst consensus

**BUY% = 83.3%**（Strong Buy 1 + Buy 14 = 15 / 總評等 18；Hold 3；Sell 0；Strong Sell 0）

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 | BUY% |
|---|---|---|---|---|---|---|---|
| 當期 (0m) | 1 | 14 | 3 | 0 | 0 | 18 | 83.3% |
| -1m | 1 | 14 | 3 | 0 | 0 | 18 | 83.3% |
| -2m | 1 | 14 | 2 | 0 | 0 | 17 | 88.2% |
| -3m | 1 | 14 | 2 | 0 | 0 | 17 | 88.2% |

近期變化：過去三個月 Buy 系（Strong Buy + Buy）維持 15 家，無賣出評等。Hold 由 2 家增至 3 家，合計評等數由 17 增至 18，屬於新增覆蓋或少數維持評等轉為 Hold，工具未提供個別分析師升降評與目標價明細，無法確認具體 upgrade / downgrade 事件。目標價變化：DATA_UNAVAILABLE。

外部搜尋提及（日期不確定，未經驗證）：Mizuho 曾維持 Outperform 並將目標價由 $29 上調至 $35（Motley Fool 報導，時間標註為 2026 年 6 月）；另有 Jefferies 首次給予 Buy 的報導，日期不明。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（WebFetch 遭拒，無法取得貼文樣本與情緒傾向）。
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在工作階段網路設定中允許該網域）。
- X / 新聞：WebSearch 結果僅能提供零星新聞，無法量化聲量。
  - 12 月初 MarketBeat 報導將單日股價上漲歸因於量子運算與加密相關板塊情緒，而非公司自身公告。
  - 同一批搜尋結果提及證券集體訴訟（指控公司誇大成長與營運動能），日期與細節未經原始來源驗證。
  - AAII 於 12 月 10 日列出股價約 $9.24、單日下跌約 7.3%，加權四季相對強弱為 -24.3%，動能評級為 Very Weak。
- 聲量相對基準：DATA_UNAVAILABLE（無法與歷史提及數比較）。
- 主要議題（僅依新聞與搜尋，非社群樣本）：股價走弱與估值爭議、量子板塊情緒帶動的短期波動、訴訟風險。

零售傾向：DATA_UNAVAILABLE。

## Insider activity

評估窗口：2026-06-16 至 2026-12-16（6 個月）。

- 淨買入：$0.00M（無公開市場買入）
- 賣出：$0.07M（2 筆）
- 淨額：-$0.07M，規模很小

窗口內交易明細：

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-09-08 | John David DiLullo | Director | 賣出 @ $18.00 | 1,100 | 0.02 |
| 2026-07-20 | Sophie C. Ames | Officer | 賣出 @ $16.95 | 3,070 | 0.05 |

窗口內另有 4 筆為董事股票獎勵（Gavgani、Krysler 等，0 元，不計入買賣）。

窗口前一個月的重要賣出（僅供背景，未計入 6 個月淨額）：CFO John M. Markovich 於 2026-06-15 以 $24.01–25.75 賣出 246,043 股（約 $6.25M）；董事 Rohit Ghai 於 2026-06-15 以 $26.41 賣出（約 $0.36M）。CEO Alan E. Baratz 於 2026-06-08 以 $26.13 賣出 687,627 股（約 $17.97M）。2025 年 11 月至 12 月也有多筆 CEO / CFO 大額賣出。

最近一次資料為 2026-09-18，快取可能未涵蓋 9 月底之後的申報。

整體來看，2025 年 H2 至 2026 年 H1 內部人以賣出為主，且集中於 CEO / CFO；窗口內僅剩小額賣出，屬於賣壓降溫。

## Ownership shifts

- 機構持股比例：54.8%（機構數 707）；內部人持股：2.2%
- 前十大機構（截至 2026-09-30，除 Norges Bank 為 2026-06-30）：
  - BlackRock 8.57%，較上期 -5.2%
  - Vanguard Portfolio Management 5.98%，-0.5%
  - Vanguard Capital Management 4.52%，+4.1%
  - UBS 3.02%，-4.8%
  - Geode 2.59%，+2.6%
  - State Street 2.49%，+1.2%
  - Norges Bank 1.22%，+27.2%
  - Van Eck 1.13%，+77.1%
  - Goldman Sachs 1.01%，+37.8%
  - Bank of America 0.99%，-16.2%
- 趨勢：前十大中 6 家增持、4 家減持。大型指數型持有人變動小，中小型主動或 ETF 類持有人增幅較大，整體屬於結構性換手，無明顯集中或撤出。

## Net sentiment score

**綜合傾向：偏多（信心：低）**

- 分析師面：偏多。BUY% 83.3%，無賣出評等，但 Hold 近期增加一家。
- 內部人面：中性偏空，但樣本小（6 個月淨賣 $0.07M），且窗口前有大額 CEO / CFO 賣出。
- 零售面：DATA_UNAVAILABLE，無法計入。
- 市場價格面（非本報告核心，僅作對照）：股價約 $9 附近，AAII 動能評級 Very Weak，與分析師評等明顯背離。

信心偏低的原因：零售資料缺失、分析師明細為快取且無目標價、搜尋結果日期不一致。

**背離旗標：無法判定。** 分析師偏多，但零售傾向缺失，無法與之比較。可確定的是「分析師偏多 vs 股價與動能偏弱」的價格背離，這並非零售與分析師之間的背離，但值得後續 Phase 追蹤。

SENTIMENT REPORT COMPLETE
