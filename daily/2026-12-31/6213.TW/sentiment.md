# Sentiment — 6213.TW (聯茂) as of 2026-12-31

## 資料可得性
- yf 工具: rec_summary / recommendations 可用; insider 回傳空清單; major_holders 可用。Yahoo cookie/crumb 取得失敗, 數據為工具快取或無認證回傳, 仍可使用。
- Reddit (r/stocks, r/wallstreetbets): WebFetch 被封鎖, 本輪 DATA_UNAVAILABLE。
- StockTwits (api.stocktwits.com): DNS 解析失敗 (不在允許網域), 本輪 DATA_UNAVAILABLE。需在 session 網路設定允許該網域後才能重試。
- 歷史評等變動清單 (upgrade/downgrade 逐筆): 工具僅回傳彙總計數, 無逐筆紀錄, 改以新聞報導中的法人報告補充。

## Analyst consensus
目前 10 家: 3 strong buy / 5 buy / 1 hold / 1 sell / 0 strong sell (即 8 家買進以上, 占 80%)。
近四個月趨勢 (0m → -3m): buy+strong buy 由 7 家增至 8 家 (-2m、-3m 為 7 家; 0m、-1m 為 8 家), hold 與 sell 各 1 家, 無變動。整體買方結構穩定略增。

| 日期 (約) | 機構 | 動作 | 目標價 (TWD) | 備註 |
|---|---|---|---|---|
| 2026-08 下旬 | 民營金控投顧 | 評等升至買進 | 785 | 本益比 15 倍; 預估 2026 EPS 約 20.01、2027 EPS 約 52.32 |
| 2026-09 | 大型投顧 | 上修獲利與目標價 | 未在摘要中取得 | 9 月自結稅後純益約 12.8 億 (TWD 億), 法人預估 Q4 營收季增逾 30% |
| 2026-10 中 | 日系外資 | 上修目標價 | 600 → 1,100~1,110 | 銅箔基板漲價與高階產品占比提升; 同日股價盤中約 805 |
| 2026-11 | 凱基投顧 | 上修 2027 EPS 並調升目標價, 維持增加持股 | 610 → 1,030 | 2027 EPS 預估 46.84 |
| 2026-11 | 富邦 | 目標價下修, 維持買進 | 1,055 → 860 | 2027 EPS 預估 71.52, 但目標本益比由 15 倍降至 12 倍 |

重點: 多數法人在 Q3 至 Q4 上修 EPS 與目標價, 主因銅箔基板 (CCL) 漲價與高階產品組合改善; 富邦為唯一明確下修目標價的案例, 原因是本益比倍數下修而非獲利下修。
目標價分散度大 (約 785 至 1,110 TWD), 差異主要來自 EPS 假設與目標本益比, 不宜取平均解讀。
注意: Investing.com 彙總頁面顯示平均目標價約 270 TWD, 且列出的評等為 2026 年 3 至 5 月舊資料, 與最新法人報告嚴重不符, 判定為過期資料, 不採用。

## Retail social
- Reddit: DATA_UNAVAILABLE (WebFetch 遭封鎖), 無法計算提及量或 tilt。
- StockTwits / X: StockTwits DATA_UNAVAILABLE。X 與一般網路搜尋未找到該檔個股的散戶討論貼文; 一則新聞標題 (LTN, 「外資認錯 點名下一檔千金股」) 顯示媒體有正面報導, 但標題未附日期與完整內容, 僅作為媒體情緒參考, 不計入散戶 tilt。
- 聲量 (buzz volume): 無法量化, 僅能判斷新聞層面有多篇法人調升報導, 屬媒體與法人關注度偏高。
- 散戶 tilt: 無法判定 (資料缺失)。
- Themes (由新聞與法人報告歸納, 非散戶貼文): 銅箔基板 (CCL) 漲價循環; 高階產品占比提升; 2027 獲利預估上修; 目標本益比收縮的估值風險。

## Insider activity
Net 6mo: 資料不可得 (DATA_UNAVAILABLE)。yf insider 回傳空清單, 無法區分「零交易」與「資料缺漏」。台灣董監事持股異動須以 MOPS 公開資訊觀測站之董監事持股申報為準, 本報告未取得該來源。
Notable: 無。

## Ownership shifts
- insidersPercentHeld: 37.6%
- institutionsPercentHeld: 9.8%
- institutionsFloatPercentHeld: 15.7%
- institutionsCount: 60
- 趨勢: 僅有單一時點快照, 無歷史比較, 無法判斷機構集中度方向。內部人持股比例高, 機構持股比例低, 浮動籌碼中機構占比約 16%。

## Net sentiment score
Composite: **bullish (信心中等)**
- 依據: 分析師共識明確偏多 (8/10 買進以上), 近期 EPS 與目標價上修為主流; 扣分項為富邦下修、目標價分散度大、1 家賣出評等。
- 信心受限: 散戶社群與內部人資料全部缺失, 綜合分數僅反映法人面, 無法驗證散戶面是否一致。

Divergence flag: **無法判定 (no)** — 散戶 tilt 資料缺失, 無法判斷是否與法人傾向相反。資料補齊後需重新檢查此欄位。

## 資料缺口與後續
1. Reddit 與 StockTwits 需解除封鎖或允許網域後重試。
2. 內部人交易需改以 MOPS 董監事持股申報核對。
3. 目標價以各投顧原始報告為準, 新聞轉述數字存在版本與日期落差。
4. 本日期 (2026-12-31) 與系統日 (2026-12-30) 不一致, 本報告依任務指定之 DATE 撰寫; 新聞來源最新僅至 2026-11。

SENTIMENT REPORT COMPLETE
