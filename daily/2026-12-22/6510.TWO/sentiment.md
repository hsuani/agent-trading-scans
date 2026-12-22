# Sentiment — 6510.TWO (中華精測) as of 2026-12-22

資料品質註記: yf 即時來源被代理阻擋,rec_summary / recommendations 來自 repo cache (無法確認快取日期);insider 回傳空陣列;Reddit 抓取被拒;StockTwits DNS 解析失敗 (api.stocktwits.com 不在允許網域內);PTT / Dcard 搜尋無結果。整體可信度: 低。

## Analyst consensus
yf cache 顯示 10 家: 4 strongBuy / 6 buy / 0 hold / 0 sell (近 4 個月期間皆維持相同結構,僅 -3m 時 buy 為 5 家,即近 3 個月新增 1 家買進評等)。注意: 快取快照日期不明,不能當作 12/22 當日數字。

其他來源的評等結構互相矛盾,需以不同來源分開看:
- TradingView 彙整 8 家近 3 個月意見,整體評級偏買進,平均目標價約 1,172.5 元 (日期不明)。
- FactSet 彙整 6 家: 1 積極 / 6 中立 / 0 保守,中位數目標價 800 元 (區間 589–900 元),當時收盤 847 元 (日期不明)。
- 中信投顧 2026 年 4 月給予買進,合理股價 5,400 元 (第一季財報後)。
- 目標價分散極大 (約 589 元至 5,400 元),顯示多數目標價來源時點或計價基準不一致,不宜直接平均。

Recent moves: 無可確認的 12 月內評等調整紀錄。近 3 個月淨變化為買進家數 +1 (cache)。

## Retail social
- Reddit: DATA_UNAVAILABLE。r/stocks 搜尋請求被拒 (Claude Code unable to fetch www.reddit.com),wallstreetbets 未嘗試成功。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 無法解析,需在 session 網路設定中允許。
- PTT / Dcard: 搜尋未找到相關討論串,無法評估。
- X / 新聞版面: 以新聞為主,未找到散戶推文樣本。
- 間接訊號 (非散戶原文): 2026 年 12 月 11 日盤中約跌 9.9%,收在 2130 元附近,同日半導體類股同步走弱 (來源: 玩股網 wantgoo 注意股頁面,資料時點為 12/11)。
- 交易所注意股紀錄: 11 月及 12 月初數次因短期價差或漲幅被列為注意股,最新一筆為 2026-12-08 (依據近六個營業日價差條款)。2026 年 6 月 26 日亦曾因六個營業日價差達 360 元被列注意股。
- 量能: 無法取得提及次數,無法與基準比較。
- Themes (從新聞與法人觀點歸納,非散戶原文): AI ASIC 客戶專案 (預計 2026 下半年貢獻)、高效能運算與 AP 測試需求、新廠擴產 (首波擴產預計 8 月完成)、年底季節性與客戶拉貨節奏是否影響獲利。

## Insider activity
Net 6mo: DATA_UNAVAILABLE。yf insider 回傳空陣列,無法區分「真的無交易」與「來源失效」,不應解讀為無內部人交易。未能從公開資訊觀測站取得董監持股申報。

Notable: 無可確認的個別交易紀錄。

## Ownership shifts
- insidersPercentHeld: 36.8% (yf 定義,通常含大股東與董監)
- institutionsPercentHeld: 28.0%;institutionsFloatPercentHeld: 44.4%
- 機構家數: 74
- 趨勢: 單一時點快照,無法判斷近期增減。需 TDCC 集保股權分散表或法人持股變動資料才能確認。

## Revenue cross-check (單位: 億 NT$)
- 2026 年 11 月營收 8.01 億 NT (月增 14.1%,年增 101.0%);前 11 月累計 64.05 億 NT (年增 45.1%)。
- 2025 全年營收 48.06 億 NT (年增 33.3%)。
- 法人預估 2026 全年營收年增 30–40% 以上;單一券商上修 2026 營收至 72.6 億 NT。
- 一致性檢查: 2025 前 11 月 44.15 億 × 1.451 ≈ 64.05 億,與 2026 前 11 月數字吻合;11 月 3.99 億 × 2.01 ≈ 8.02 億,與 11 月 8.01 億吻合。
- 2025 年 12 月單月稅後純益 8,200 萬 NT (年減 35%),公司歸因年底季節性與客戶調整拉貨。
- 市值: 玩股網 12/11 盤中資料約 701 億 NT (單一來源,未交叉驗證)。

## Net sentiment score
Composite: **neutral** (confidence: 低)

- 分析師端: 偏多 (yf cache 10 家全部買進或強力買進;TradingView 整體買進;FactSet 多數中立)。但樣本日期不明,來源間目標價差距極大。
- 散戶端: 無法直接量測。間接訊號顯示價格波動大、短期多次觸發注意股,市場情緒偏投機與震盪,但沒有可引用的散戶看多或看空原文。
- 內部人端: 無法判斷 (資料缺失)。

Divergence flag: **無法判定**。散戶資料缺失,無法確認散戶與分析師傾向是否相反。若補上 Reddit / PTT 資料後仍偏空而分析師偏多,才會成立背離。

資料缺口與補救:
1. 允許 api.stocktwits.com 網域以取得 StockTwits 串流。
2. Reddit 需另尋可用端點或由人工檢視 r/stocks、r/wallstreetbets 搜尋 "6510" 與 "精測"。
3. 以公開資訊觀測站取得近 6 個月董監持股與內部人申報。
4. 取得 TDCC 集保股權分散表以判斷機構持股趨勢。
5. 確認 yf rec_summary 快取日期,或改用可直接連線的即時來源。

此報告為資訊彙整,不構成買賣建議。

SENTIMENT REPORT COMPLETE
