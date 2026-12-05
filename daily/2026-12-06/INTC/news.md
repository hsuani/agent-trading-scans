# News — INTC as of 2026-12-06 (依系統日期 2026-12-05 作業；見下方注意事項)

**注意事項**
- 系統日期為 2026-12-05，任務指定 DATE 為 2026-12-06。本報告只納入 2026-12-05 含以前的新聞，之後的資料一律視為未知。
- `pipeline/tools/yf INTC news` 回傳 proxy 403 (CONNECT tunnel failed)，無法取得 yfinance 新聞清單。新聞深度全部來自 WebSearch，多為二手或聚合來源，部分來源可信度低（標註於下）。
- `info` 快取時間為 2026-12-05 15:34 UTC。最新報價時間戳約為 2026-12-04 美東 15:52 收盤前後，故「最新交易日」為 12/04，不是 12/05。
- 價格資料內部有小矛盾：`regularMarketChange` -4.55 (-7.2%) 與 `fulldayChange` -6.01 不一致。本報告採用 -7.2%（前收 63.06 → 58.51），與 `marketCap` 推算一致。
- 單位：USD，以 B 表示；本報告無 TWD/KRW 金額。

## 關鍵基本面快照（USD B，來源 yf info 快取）

| 指標 | 數值 | 備註 |
|---|---|---|
| 收盤價 | 58.51 USD | 12/04 session，前收 63.06 |
| 市值 | 311B USD | 58.51 × 5.315B 股 ≈ 311B，已核對 |
| 企業價值 EV | 323.8B USD | |
| TTM 營收 | 59.9B USD | 營收成長 +20.9% |
| TTM 淨利 | -12.0B USD | TTM EPS -2.35 × 5.315B 股 ≈ -12.5B，量級一致 |
| 現金 / 總債務 | 54.0B / 50.1B USD | |
| Beta | 2.44 | 對半導體板塊波動高度敏感 |
| 分析師共識 | Hold (2.51)，43 家，目標價均值 89.2 USD | 目標價區間 60–160 USD |

## Top company-specific headlines (last 14d)
- 2026-12-04 — INTC 單日下跌約 7.2%，收於 58.51 USD，成交量約 1.09 億股（yf info 快取，約 2x 均量以上低於 2 倍，屬正常放量）。來源：yf info 快取。Impact: bearish。搜尋未找到該日公司專屬催化劑（"Intel stock falls 7% December 5 2026" 與 "December 4" 查詢皆無確證報導），跌幅與板塊同步走弱的敘事一致，但缺乏直接來源，需待確認。
- 2026-12-02 — 盤中下跌約 5.5% 至約 59.10 USD，前一日盤中曾漲至 60.40 USD。來源：journalarta.com（低可信度聚合站）。Impact: bearish（情緒面）。價格數字與 yf 快取不完全一致，僅作參考。
- 2026-11-24 — 盤前下跌約 5.8% 至 56.23 USD，無公司專屬觸發；同日板塊整體回落。來源：Finviz、Stock Story 摘要。Impact: bearish（板塊連動）。另有 Trefis 稱當日下跌 8.1%，兩來源幅度不一致。
- 2026-11-17 前後 — 約一週內上漲約 16.3%，據報導與首個外部 18A-P 製程客戶相關。來源：單一二手來源，日期與金額不確定，未獲原始新聞稿證實。Impact: bullish（若屬實，為 foundry 故事核心催化劑）。
- 2026-11-13 — 證券集體訴訟提起（聖荷西聯邦法院），被告為 INTC、CEO Lip-Bu Tan、CFO David Zinsner。Class period 2026-07-23 至 2026-10-29；lead plaintiff 截止日 2027-01-12。指控公司延遲揭露 PC 需求疲弱與庫存問題，並質疑 8 月 230 億美元增資（每股 95 美元）動機。來源：TechPowerUp、IBTimes、Business Insurance。Impact: bearish（法律與聲譽壓力，短期多為背景風險，未經法院認定）。此事件在 14 日窗口外，但仍是持續性負面因子。

**背景（窗口外，影響定價）**
- 2026-10-29 Q3 財報：營收 165 億 USD（+21% YoY）；Q4 指引營收 150–160 億 USD，non-GAAP EPS 0.25 USD，遠低於當時共識約 0.45 USD。10/30 單日下跌約 28.6%。來源：Intel 新聞稿（intc.com）、Trefis。CFO 表示 PC 下滑至少延續到 2027 上半年。
- 2026-06 Nvidia RTX Spark PC 晶片發表，Intel 表示「有健康的警惕」。Intel Q1 2026 營收 136 億 USD，其中 PC 晶片業務 77 億 USD，超過一半。來源：Tom's Hardware、Motley Fool（6 月）。
- Apple 18A-P 傳聞：Ming-Chi Kuo 與 WSJ 稱雙方有初步協議，2027 年起量產低階 M 系列或 iPhone 級晶片。來源：Tom's Hardware、Nasdaq、TweakTown。未獲 Intel 或 Apple 正式確認，屬待證實的正面題材。
- Tesla 14A 傳聞：Wccftech 報導 Tesla 為 14A 客戶；Bits&Chips（9 月）稱 CFO 僅表示「有信心」，尚未正式宣布。來源可信度中等，日期不明。

## Sector macro
- 2026-11-20 至 11-25 — 半導體板塊大幅拋售：一則來源稱 SOX 週跌幅為 25 年來最差，一週市值蒸發約 2.3 兆 USD。驅動因素為 AI 基建投資回報疑慮、借貸成本上升、美國限制中國取得先進 AI 晶片。Impact on 半導體板塊: bearish，INTC 高 beta 特性放大跌幅。來源：MarketWatch（Morningstar 轉載）、Finviz、IBTimes。數字來自單一 search 摘要，未逐一核對原始報導。
- 2026-12-09 至 12-10 — FOMC 會議前景。10 月會議維持利率於 3.50–3.75%，兩位委員反對並主張升息。一則 11 月報導稱市場定價 12 月升息機率偏高，但找不到 CME FedWatch 的即時數字，無法確認。Impact on 半導體與高資本支出成長股: 升息預期為 bearish；若 Fed 按兵不動，則為中性偏正面。
- PC 需求與元件成本：Intel 指出 2026 下半年 PC 出貨量將下降，記憶體與零組件成本上升。Impact on INTC CCG 業務: bearish（既有指引下修風險）。來源：Intel 財報與 Q1 電話會議摘要（已於 Trefis 等二手來源轉述）。
- 地緣背景：8 月 Motley Fool 指出市場對伊朗戰爭無明確結束時程感到謹慎，資本密集型成長股承壓。屬背景，本窗口內無新增確證事件。

## Peer signals
- AMD — 2026-12-01 宣布 Waymo 多年期嵌入式處理器合作，股價當日上漲約 8%。Dec 3 盤中約 476 USD。來源：journalarta（低可信度）、Mitrade。價格數字來源不一致（12/02 收盤 457.75 vs 其他來源），僅作方向參考。同業情緒偏多，但未直接影響 PC x86 市佔。
- NVDA — 2026-12-03 Jensen Huang 出席參議院銀行委員會聽證會，NVDA 盤中下跌，AMD 則逆勢上漲。來源：IBTimes AU（日期與細節不完全確定）。Nvidia 在 PC 市場的 RTX Spark 為 INTC 的結構性競爭威脅（見背景）。
- NVDA / AMD — 11-25 前後 NVDA 盤前下跌約 5%，AMD 約 6%，與 INTC 同步回落，顯示板塊連動性高。來源：MarketWatch。
- QCOM — RTX Spark 發表後股價跌幅達兩位數，為 PC 晶片競爭格局變動的受影響者之一。來源：Motley Fool 摘要（6 月）。

## Forward calendar (next 14d, 2026-12-06 至 2026-12-19)
- 2026-12-09 至 12-10 — FOMC 利率決議與點陣圖（來源：EY 行事曆，建議再以 Fed 官網核對日期）。預期影響：若出現升息，對高 beta 半導體為主要負面催化；若維持，可能帶來板塊反彈。
- 12 月中（日期未確認）— 11 月 CPI 等總體數據，可能影響利率預期。尚未核對官方日期，列為待確認。
- 近期待確認 — Intel 官方公布 Q4 2026 財報日期（通常於財報前約兩週公告，預計 12 月下旬至 1 月初）。
- 窗口外參考：Q4 2026 財報（第三方日曆估計 2027-01-21，yf 時間戳約 2027-01-28，均未官方確認）；集體訴訟 lead plaintiff 截止 2027-01-12。

## Net read
淨新聞傾向為偏空，強度中等至偏強。主要負面來自三方面：一是 Q3 財報後的指引下修與 PC 需求轉弱仍在消化，2027 上半年前無明確改善訊號；二是 11 月底以來半導體板塊的大幅拋售，INTC 因 beta 約 2.4 放大跌幅，12/04 單日 -7.2% 亦與板塊同步，但缺乏公司專屬確證來源；三是集體訴訟與 CEO、CFO 被列為被告，屬持續性法律與聲譽風險。正面題材為 18A-P 與 14A 的外部客戶傳聞（Apple、Tesla），以及 data center 成長為 Q3 近 15 年最強，但這些都未經官方正式確認，目前不足以抵銷負面面。12 月 9–10 日 FOMC 是窗口內最大的單一宏觀變數，若升息預期升溫，偏空傾向可能加劇。整體結論：偏空，中等強度，資料可信度中等，部分價格與日期來源有矛盾，建議在使用前以即時報價與原始新聞稿交叉確認。

NEWS REPORT COMPLETE
