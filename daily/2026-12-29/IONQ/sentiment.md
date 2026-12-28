# Sentiment — IONQ as of 2026-12-29

資料狀態: 分析師面 (yf) 與內部人交易 (yf) 有資料；Reddit、StockTwits 無法取得 (DATA_UNAVAILABLE)；X / 新聞面僅有 WebSearch 摘要，可信度中等。

## Analyst consensus
13 buy (含 1 strong buy) / 2 hold / 0 sell。Recent moves: yf 提供的是月度彙總而非逐筆評等變動，近 4 個月 (-3m 至 0m) 結構穩定：buy 由 11 增至 12、strong buy 維持 1、hold 維持 2、sell 維持 0，未見評等下調。目標價: 搜尋摘要引用 12 月初文章，預測區間約 $40–$70、中位數約 $50（二手來源，未經 yf 驗證）。個別升降評等事件: DATA_UNAVAILABLE。

## Retail social
- Reddit: DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 搜尋皆遭 WebFetch 拒絕，無法取樣討論串與 tilt）。
- StockTwits / X: StockTwits 無法連線（api.stocktwits.com DNS 解析失敗，需在 session 網路設定中允許該網域後再試）。X 無直接資料。
- 搜尋摘要 (12 月) 顯示的新聞敘事:
  - 12/21 文章指股價一個月上漲約 55%（約 $36.32），但年初至今仍跌約 19%。
  - 12/23 文章標題為年內跌約 32%，當日因量子股賣壓下跌約 6%；另提及一筆 345 萬股的轉售登記，可能增加賣壓。
  - 12/5 Motley Fool 文章呼籲審慎，指出估值約 29x trailing revenue（12/2 數據）。
- 散戶 buzz 量相對一般水準: DATA_UNAVAILABLE。
- Themes（依新聞摘要，非散戶原文）: 量子股題材與 NSA 加密警示帶動反彈；年底量子股同步拋售；估值偏高的質疑；稀釋 / 股東轉售供給壓力。
- Quote sample: 無法取得散戶原文，不引用。

## Insider activity
Net 6mo (2026-06-29 起算至 2026-12-29): $0.00M buys, $0.60M sells（僅計 open-market Sale，不含 award / 選擇權轉換）。
- 買入: 無。
- 賣出: 
  - 2026-06-18 John W. Raymond（Director）約 $0.21M
  - 2026-06-18 Gabrielle B. Toledano（Director）約 $0.15M
  - 2026-06-18 Kathryn K. Chou（Director）約 $0.15M
  - 2026-09-10 John W. Raymond（Director）約 $0.09M
- Notable: 
  - 2026-12-03 Gary D. Merrill（CFO）獲配 798,258 股限制性股票 (Grant)，非市場買入，金額 0。
  - 2026-02-27 William J. Teuber Jr.（Director）曾以約 $38.38 買入 3,000 股（約 $0.12M），在 6 個月窗口之外。
  - CEO Niccolo M. De Masi 與 CFO Thomas G. Kramer 在窗口內無 open-market 交易（Kramer 最後一筆賣出為 2025-09-03）。
- 解讀: 窗口內為小額董事減持、無 CEO/CFO 出售；但規模遠小於 2025 年中的大額減持（如 CEO 2025-06-11 約 $104.8M），需注意年內變化方向。

## Ownership shifts
- 機構持股比例 41.3%（機構數 1,014）；內部人持股 0.78%。
- 趨勢（多期比較）: DATA_UNAVAILABLE（yf 僅提供單一時點快照）。

## Net sentiment score
Composite: neutral（信心：低）。
- 分析師面: 偏多（13 buy / 0 sell，評等穩定）。
- 內部人面: 偏弱（6 個月無買入、有小額董事賣出，但無 CEO/CFO 出售）。
- 新聞 / 市場面: 偏謹慎（年末拋售、估值質疑、股東轉售供給）。
- 散戶面: 無資料，無法納入。

Divergence flag: 無法確認。散戶端資料缺失，無法判定 retail 與 analyst 是否反向。僅以新聞敘事作為代理，新聞面偏謹慎、分析師面偏多，存在弱分歧，但證據不足以作為確定訊號。

## Data gaps
- Reddit (r/wallstreetbets, r/stocks): 無法取得（WebFetch 拒絕）。
- StockTwits: 無法取得（DNS 解析失敗，需網路白名單）。
- 機構持股趨勢、逐筆分析師評等變動、目標價官方數據: 無或僅二手來源。
- 股價數值來自搜尋摘要，未經行情資料核對。

## Sources
- yf recommendations / rec_summary / insider / major_holders (IONQ)
- WebSearch 摘要: 247wallst.com (2026-12-21, 2026-12-23)、fool.com (2026-12-05)、247wallst.com (2026-12-01)

SENTIMENT REPORT COMPLETE
