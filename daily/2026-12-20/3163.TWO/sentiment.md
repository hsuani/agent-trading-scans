# Sentiment — 3163.TWO (波若威) as of 2026-12-20

> 資料品質注意: 本次 yf 工具因 Yahoo 端點 (fc.yahoo.com / query2.finance.yahoo.com / guce.yahoo.com) 被 proxy 拒絕, cookie/crumb 取得失敗, 僅回傳部分資料。Reddit、StockTwits 無法取得。整體情緒判斷信心偏低。

## Analyst consensus
- yf rec_summary (當期): 1 buy / 0 hold / 0 sell (strongBuy 0, strongSell 0)。覆蓋家數極少, 不具統計意義。
- yf recommendations: 僅回傳當期一筆彙總, 無歷史評等升降級紀錄, 無法判斷近期 upgrade / downgrade。
- 第三方 (Eulerpool, 快照約 2026-08-10): 9 家分析師中 8 家 buy, 中位數目標價 244.80 TWD。該快照距本報告日已有數月, 且與同期股價差距極大 (快照價約 1,260 TWD 量級, 目標價低於股價約 65%), 數字可信度低。
- TradingView: 單一目標價 330.00 TWD (最高與最低皆為 330), 來源與日期不明。
- Simply Wall St: 標示覆蓋 3 家分析師, 但頁面顯示無可用價格預測。
- 結論: 分析師面無一致共識。唯一可靠訊號是 yf 的 1 buy 與 Eulerpool 的多數 buy 方向相符, 但目標價數字互相矛盾, 不宜作為估值錨點。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 無法取得 (WebFetch 被拒, 該來源無回應)。
- StockTwits: 無法取得 (api.stocktwits.com 無法解析, 會話網路設定未允許該網域)。須在會話設定允許後才能重試。
- PTT / 股市論壇: WebSearch 未找到 2026 年的討論串或聲量資料, 無法量化 mention count。
- 新聞與媒體 (chinatimes wantrich 等): 可見 2026 年多篇報導, 主題集中在股價劇烈波動與估值, 多屬於新聞報導而非散戶情緒。
- Themes (由新聞與公開資料歸納, 非散戶原文):
  - 估值偏高: 報導引用本益比約 67x 至 167x 區間 (不同日期快照), 高於同業中位數。
  - 注意股標記: 2026 年 2 月與 7 月均有因累積漲幅或本益比、股價淨值比過高被列為注意股的紀錄 (7/28 當日本益比 67.48, 股價淨值比 14.71, 近 3 日跌約 23%)。
  - 外資賣超: 7/28 前後外資同期呈現賣超。
  - 來源標註 "Investing.com 技術面強力賣出" 屬單一站點訊號, 僅供參考。
- Retail tilt: 無法判定。現有可用文字多為新聞與風險提示, 偏負面警示, 但不等同散戶看法。
- Buzz volume: 無法量化。

## Insider activity
Net 6mo: 無資料 (yf insider 回傳空陣列 [])。
- 空陣列不等同於 "無內部人交易": 本次 Yahoo 端點部分失敗, 工具可能未能取得完整申報。
- 未找到 2026 年董監事持股申報或轉讓的可靠紀錄 (WebSearch 僅找到 2024 年 PTT 投資人張濬安持股約 5.11% 的報導, 已超過 6 個月, 僅供背景參考)。
- 建議後續由公開資訊觀測站 (MOPS) 董監事持股異動申報查核, 本報告不以空陣列推論內部人態度。

Notable: 無 (資料不足)。

## Ownership shifts
- yf major_holders: 內部人持股約 11.26%; 機構持股約 10.34% (佔總股本), 佔流通股約 11.66%; 機構家數 24。
- 無歷史季度資料, 無法判斷集中度趨勢。
- 背景 (2024 年資料, 已過時): 單一 PTT 知名投資人持股約 5.11%, 為當時最大股東。

## Data discrepancies to flag
- 價格資料前後矛盾: 2026-04-27 收盤約 1,040 TWD (本益比 167); 2026-07-28 收盤約 583 TWD; 2026-11-13 收盤約 506 TWD (該頁題材時間標示 11/1, 年份可能有誤); TradingView 快照約 589 TWD; 其他來源最高約 1,260 TWD。不同來源日期不一致, 須以交易所資料為準。
- 1.175:1 拆股紀錄: 僅見單一來源 (Investing.com) 提及 2026-07-28 拆股, 未經其他來源確認, 未納入結論。
- 財報: 單一來源顯示最新財報 2026-05-04 公布, EPS 1.52 TWD。下一財報預期約 2026-08 (來源時間較舊)。

## Net sentiment score
Composite: **neutral (信心低)**
- 分析師面: 偏多但樣本極少 (1 buy), 目標價資料互相矛盾, 權重低。
- 散戶面: 無可靠 Reddit / StockTwits / PTT 資料, 無法評分。
- 內部人面: 資料缺失, 不計分。
- 新聞風險面: 估值偏高與注意股紀錄偏負面, 但屬新聞敘述而非情緒量測。
- 合併後無足夠資訊支持 bullish 或 bearish 的明確結論。

Divergence flag: **無法判定** — 散戶 tilt 無資料, 無法與分析師 tilt (偏多) 比較。待 StockTwits 或 PTT 資料可取得後再重評。

資料缺口清單:
1. Yahoo 端點被封: recommendations 歷史、insider 6 個月申報無法取得。
2. Reddit / StockTwits 不可用。
3. 台灣散戶社群 (PTT、Dcard、股市爆料同學會) 無可用搜尋結果。
4. 公開資訊觀測站 (MOPS) 董監持股申報未查核。

SENTIMENT REPORT COMPLETE
