# Sentiment — LIN as of 2027-01-01

> 資料時點注意：執行當日系統日期為 2026-12-31，報告日期依指令標示為 2027-01-01。所有數字取自工具當下可得的最新資料（價格與分析師彙整多落在 2026-11 至 2026-12），非 2027-01-01 當日收盤資料。

## Analyst consensus
yf `rec_summary`（29 位分析師）：Strong Buy 6 / Buy 18 / Hold 4 / Sell 1 / Strong Sell 0，即買進類 24 位（約 83%）、持有 4 位、賣出 1 位。
與 3 個月前相比（yf `-3m`，28 位）：買進類 22 位、持有 5 位、賣出 1 位。買進類增加 2 位，持有減少 1 位，評級小幅上移。

Recent moves：
- yf `recommendations` 只回傳彙總計數，未列出個別升降評等事件，無法從結構化資料確認近期升降級。
- 網路彙整（日期未完全確認）：RBC 維持 Outperform/Buy（一則來源標示 2026-10-30，另一則將 BMO/RBC 標為 2025-12，日期互相矛盾）；CICC 首次給予 Outperform（日期不明）。
- 較有日期依據的個別動作：JP Morgan 於 2026-03-13 由 Neutral 升至 Overweight；Citi 於 2026-01-21 將目標價調至 540 美元並維持 Buy。
- 目標價：Fintel 彙整（2026-11-24）平均 564.09 美元、中位數 576.30 美元、區間 424.20–631.05 美元；另一來源（日期不明）平均 505.88 美元。兩者差距大，以 Fintel 為較新來源。
- 股價參考（來源互相矛盾，未驗證）：Benzinga 圖表頁 2026-11-25 收盤 524.61 美元；另一來源標示 2026-12-28 為 510.27 美元。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 被封鎖（無法連線 reddit.com），依指示未重試。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（需在 session 網路設定中允許該網域），未重試。
- X / 新聞聲量：WebSearch 未找到 Reddit 或 X 上的 LIN 討論串，只找到資料聚合站與低品質內容站。TipRanks 標示投資人情緒「非常正面」，但該站是平台用戶行為彙整，非零售社群提及量，不能當作 retail tilt。
- 聲量（相對歷史）：DATA_UNAVAILABLE，無法估計提及次數。
- 零售傾向（bullish / bearish / mixed）：DATA_UNAVAILABLE。
- 主題（取自新聞與分析師文章，非零售貼文）：
  - 工業氣體防禦性與穩定獲利（分析師常用語）
  - 過去四季 EPS 皆優於預期；市場預估當年度 EPS 成長約 8.5% 至 17.86 美元（稀釋後）
  - 估值偏高：一則來源指出約 33.3 倍 trailing P/E、約 5.9 倍 P/B
  - 2026 年股價上漲約 15.5%（Barchart 數據，截止日不明），但落後 XLB 材料類 ETF
  - 下一次財報預計 2027-02-04（Benzinga）

## Insider activity
資料區間：2026-07-01 至 2027-01-01（yf `insider`，最近 6 個月）。

| 日期 | 姓名 | 職稱 | 交易 | 股數 | 單價（USD） | 金額（USD M） |
|---|---|---|---|---|---|---|
| 2026-08-18 | REYNOLDS PAULA ROSPUT | Director | 公開市場買進 | 100 | 479.12 | 0.05 |
| 2026-11-02 | BICHARA GUILLERMO | Officer | 選擇權行使轉換（衍生性） | 26,155 | 173.13 | 4.53 |
| 2026-11-02 | BICHARA GUILLERMO | Officer | 公開市場賣出 | 9,350 | 518.91 | 4.85 |

- 6mo 買進（公開市場）：約 0.05 M USD（1 筆，董事）
- 6mo 賣出（公開市場）：約 4.85 M USD（1 筆，職稱 Officer，feed 未寫明確切職位）
- 6mo 淨額：約 -4.80 M USD（淨賣出）。選擇權行使轉換的 4.53 M USD 未計入淨額。
- 核算驗證：9,350 × 518.91 ≈ 4,851,818 USD，與 feed 金額一致。

未納入 6mo 合計的紀錄：
- CEO Sanjiv Lamba：最近一次公開市場買進為 2025-12-08，2,520 股 @ 396.68（約 1.00 M USD），在 6 個月窗口之外。2026-03-09 有 33,922 股但無金額，性質不明（可能為授予或扣繳），未分類。
- 董事 Robert L. Wood：2026-05-15 賣出 5,215 股，約 2.64 M USD，在窗口之外。
- 網路來源提到前任總裁 2026-12-04 以 530 美元賣出 411 股（約 0.22 M USD），yf feed 未收錄，未驗證，未納入合計。

CEO / CFO：窗口內 CEO 與 CFO 無公開市場交易。窗口內唯一賣出者為 Officer 職級的 Bichara。

## Ownership shifts
- 機構持股比例：約 90.5%（institutionsPercentHeld 0.905）；持有機構數 3,412 家
- 內部人持股：約 0.25%
- 趨勢：yf 只提供單一時點快照，無前期比較，趨勢判定為 DATA_UNAVAILABLE。

## Net sentiment score
Composite：**偏多（中等信心）**
- 分析師面（權重最高，資料完整）：偏多。29 位中 24 位買進類，3 個月內買進類增加 2 位，目標價平均高於近期股價區間。
- 內部人面：偏空（輕度）。6 個月內僅一筆公開市場大額賣出（約 4.85 M USD），與選擇權行使同日發生，部分可能為計畫性出售；買進僅 0.05 M USD 且為董事小額買進。
- 零售面：DATA_UNAVAILABLE，無法納入評分。
- 信心降低原因：零售社群三個來源全數無法取得；股價來源互相矛盾；分析師個別升降級日期不完整。

Divergence flag：**無法判定（DATA_UNAVAILABLE）**。零售傾向缺失，無法判斷是否與分析師傾向相反。

SENTIMENT REPORT COMPLETE
