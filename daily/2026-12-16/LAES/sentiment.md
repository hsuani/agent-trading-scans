# Sentiment — LAES as of 2026-12-16

> 注意: LAES 為 SEALSQ Corp (NASDAQ), 並非 Laserfiche (Laserfiche 為非上市公司)。本報告所有資料皆指 SEALSQ。
> 資料來源狀態: Yahoo Finance 相關主機於本次執行被代理伺服器拒絕 (HTTP 403), yf 工具回報 cookie/crumb 失敗, 部分數據可能來自快取; 未能確認是否為即時數據。Reddit 與 StockTwits 無法存取 (見下方)。

## Analyst consensus

**BUY% = 100% (2 / 2)** — 樣本僅 2 位分析師, 統計意義極低。
分布 (rec_summary, period 0m): strongBuy 1 / buy 1 / hold 0 / sell 0 / strongSell 0。

| 期間 | strongBuy | buy | hold | sell | strongSell | BUY% |
|---|---|---|---|---|---|---|
| 0m (當期) | 1 | 1 | 0 | 0 | 0 | 100% |
| -1m | 1 | 1 | 0 | 0 | 0 | 100% |
| -2m | 1 | 1 | 0 | 0 | 0 | 100% |

- 近三個月評等無變動 (recommendations 歷史資料三期結構相同)。
- 目標價 (target price) 與目標價變動: **DATA_UNAVAILABLE** (yf 工具未回傳)。
- WebSearch 摘要 (Investing.com) 同樣顯示 2 買、0 賣, 整體評等 "Strong Buy", 與 yf 一致, 但仍屬同一小樣本。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**: DATA_UNAVAILABLE。WebFetch 回傳 "unable to fetch from www.reddit.com", 依規則軟失敗, 未取得貼文樣本與情緒傾向。
- **StockTwits**: DATA_UNAVAILABLE。api.stocktwits.com DNS 解析失敗 (不在本次 session 允許網域內), 未取得訊息量與多空標籤。若需此來源, 需於 session 網路設定中允許該主機。
- **X / 新聞聚合 (WebSearch, 次級摘要, 未逐篇驗證)**:
  - 2026-12-08 前後出現看空研究報告, 股價單日重挫約 23% (Tickeron 報導)。報告作者 Fugazi 的評語 (摘要引用) 為 "uninvestable at any price above zero"。
  - AAII 於 2026-12-12 前後的文章顯示當月漲幅約 93.68%, Momentum Score 81, 評為 "Very Strong"。
  - 同一期間價格資料不一致: 某頁面顯示 $3.01, 另一處顯示 2026-12-11 收盤相對前收 $3.390 下跌 0.59%。本報告不採用單一價格。
- **Buzz 量**: 無可量化的提及次數 (無 Reddit / StockTwits 數據)。新聞層面的波動報導頻繁, 定性判斷為 **偏高**, 但無法與常態基準比較。
- **多空傾向**: **無法判定** (無社群原始數據)。新聞敘事偏向 "投機、事件驅動、波動劇烈", 並非明確多頭或空頭共識。

**主要主題 (依新聞摘要, 非社群原文)**:
1. 看空研究報告與風險揭露 (增發股權、現金消耗、認證延遲)。
2. 股價劇烈波動與動能追價 (AAII 動能評分高)。
3. 估值與基本面可信度爭議。

## Insider activity

以 2026-06-16 至 2026-12-16 (6 個月) 計:

- **公開市場買入 (Purchase)**: $0 (無)
- **公開市場賣出 (Sale), 有列價格者**: 約 $0.35M (US$349,194), 共 6 筆
- **期權行權 (Conversion of derivative, 行權價 $0.01)**: 數筆, 名目金額極小, 本身不代表買入意圖; 行權後是否賣出需對照 Form 4, 本資料無法確認。

**主要交易**:
- **ENGUENT JEAN-PIERRE** (Officer): 6 個月內唯一明確重複賣出者, 2026-07 至 2026-12 共 6 筆, 單筆 1.5 萬至 3.5 萬股, 最近一筆 2026-12-11 以 $3.33 賣出 3 萬股 (約 US$0.10M)。同時伴隨多次 $0.01 期權行權, 屬於規律性的行權後賣出模式。
- **MOREIRA CARLOS CREUS** (CEO): 2026-11-13 行權 1,606,226 股 (行權價 $0.01, 名目 US$16K); 6 個月內未見公開市場賣出 (6 月的 CEO 賣出已超出 6 個月窗口)。
- **O'HARA JOHN CHARLES** (CFO): 2026-11-16 行權 160,624 股; 2026-06-03 前後有賣出紀錄 (超出窗口)。
- 其他: BUONANNO FRANCK JEAN、VERJUS NATHALIE、FEUARDENT MOREIRA ANDREAS 為 Officer, 6 個月內以行權為主。WARD PETER (Director) 2026-06-16 行權 366,746 股。

**判讀**: 6 個月內無公開市場買入, 賣出金額有限 (US$0.35M, 相對市值極小), 以高管行權後賣出為主。CEO 與 CFO 於窗口內以行權為主, 未見明確賣出。整體內部人信號偏中性至略偏空。

## Ownership shifts

- 內部人持股: 3.79%
- 機構持股: 7.44% (流通股占比 7.73%), 登記機構數 120
- 前十大機構 (截至 2026-09-30, 單季資料, 無多季趨勢):
  - Susquehanna International Group: 2.70M 股 (1.41%), 季增 +91.7%
  - Bank of New York Mellon: 1.49M 股 (0.78%), 季增 +0.2%
  - Canada Life Assurance: 1.37M 股 (0.72%), 季增 +100%
  - UBS Group: 1.20M 股 (0.63%), 季減 -11.6%
  - Kessler Investment Group: 0.89M 股 (0.46%), 季減 -9.2%
  - Two Sigma: 0.85M 股 (0.44%), 季減 -23.0%
  - Man Group: 0.73M 股 (0.38%), 季增 +98.1%
  - Jane Street: 0.58M 股 (0.30%), 季增 +100%
  - Millennium Management: 0.47M 股 (0.24%), 季增 +1,107%
  - HRT Financial: 0.42M 股 (0.22%), 季減 -62.5%
- **判讀**: 機構持股比例低 (約 7.4%), 前十大合計約 6.4%。量化與做市型機構 (Susquehanna, Jane Street, Two Sigma, HRT, Millennium) 於 Q3 變動幅度大, 屬交易性持有, 非長期基石投資人。單季資料無法判定趨勢。

## Net sentiment score

**綜合: 中性 (confidence: 低)**

| 維度 | 傾向 | 可信度 | 說明 |
|---|---|---|---|
| 分析師 | 偏多 | 低 | BUY 100%, 但僅 2 位分析師, 無目標價 |
| 散戶社群 | 無法判定 | 無 | Reddit / StockTwits 皆無法存取 |
| 新聞 / X | 混合偏空 | 低 | 看空研究報告引發單日 -23%, 之後動能反彈, 敘事分歧 |
| 內部人 | 偏空 / 中性 | 中 | 6 個月無公開買入, 有規律性小額賣出 (US$0.35M) |
| 機構 | 中性 | 低 | 持股低, 量化機構為主, 單季變動 |

**Divergence flag: 無法判定** — 因缺乏散戶多空傾向數據, 無法確認散戶與分析師是否方向相反。若僅比較已知來源: 分析師 (偏多) 與內部人 (中性偏空) 存在方向差異, 值得後續關注。

**補充限制**:
- 分析師樣本僅 2 位, 結論脆弱。
- 社群來源全數失效, 散戶情緒未納入綜合評分。
- 價格與新聞摘要存在內部不一致, 不應作為價格依據。
- 本報告不構成交易建議。

SENTIMENT REPORT COMPLETE
