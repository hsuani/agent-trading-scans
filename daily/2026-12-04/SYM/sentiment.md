# Sentiment — SYM as of 2026-12-04

資料時點說明: 本報告以 2026-12-04 為基準, 2026-12-04 之後的資料一律視為未知。yf 快取回傳的分析師與內部人資料最新至 2026-11-24; 部分網頁搜尋結果無日期, 已標示為待驗證。

## Analyst consensus
yf rec_summary (當期): 9 Buy / 6 Hold / 3 Sell (含 1 Strong Sell, 0 Strong Buy), 共 18 家。
Earnings Whispers (2026-11-13): 9 Buy / 7 Hold / 3 Sell, 共 19 家。兩者大致一致, 差異來自統計日與計入範圍。
recommendationMean 2.28 (1 = Strong Buy, 5 = Sell), 偏向 Buy 區間。
目標價 (yf): 平均 $56.59 / 中位數 $56.73 / 最高 $87 / 最低 $33。以 info 快照價 $42.54 計, 平均目標價隱含約 +33% 上行空間。

近期評等變動:
- yf rec_summary 近一個月: Strong Buy 由 1 降至 0, Hold 由 5 增至 6, 其餘不變。
- AAII (2026-11-17): 過去一個月無分析師變更評等。
- KeyBanc 於 2026-02-19 由 Sector Weight 升至 Overweight (來源: 網頁搜尋, 已確認日期)。
- DA Davidson 於 2026-04-15 升至 Buy, 目標價 $70 (來源: 網頁搜尋)。
- Goldman Sachs 降至 Sell, 目標價 $47 (網頁來源未標示日期, 待驗證)。
- DA Davidson 曾降至 Neutral (日期不明, 待驗證)。
- yf actions 欄位本次回傳為空, 無法由工具確認完整升降評等歷史。

## Retail social
- Reddit: r/wallstreetbets 與 r/stocks 的 JSON 端點均無法連線 (WebFetch 被拒), 本次無法取得 Reddit 樣本。網頁搜尋未找到 r/wallstreetbets 近期 SYM 討論串。r/stocks 與 r/ValueInvesting 曾有多頭論述 (日期不明)。
- StockTwits: api.stocktwits.com 無法解析 (DNS 失敗), 需在 session 網路設定中放行。改以 AltIndex 第三方快照代替: 約 56 則/日提及量, 較三個月前 +24%, 情緒分數 94/100 (偏多)。此快照無明確日期, 只能作為方向參考。
- X / 新聞: 網頁搜尋顯示 2026-11 期間的討論多聚焦於 Q4 財報與指引偏弱, 並未找到具代表性的散戶多空爭論樣本。
- 價格與聲量連動: 11 月下旬財報後股價波動劇烈 (11/24 前一日大漲後盤前轉跌, 11/25 收 $37.39 附近), 散戶聲量通常隨大波動升溫。

整體散戶傾向: 偏多 (依 AltIndex 快照), 但信心低 (樣本來源受限、快照無日期)。

主要主題 (依可取得資料歸納):
- 多頭: 營收成長 (Q4 營收 $7.78億 USD, 年增 26%, 略超預期), 錄得 Walmart 大型合作擴張, 目前股價接近 52 週低點, 被視為逢低買點。
- 空頭: 客戶集中 (約 84% 營收來自 Walmart, 被定位為 vendor 而非 platform), 獲利率平緩, Q1 FY2027 營收指引中位數 $8.15億 USD 低於分析師預期約 $8.22億, 部署速度放緩。
- 籌碼面: 空單比例高 (見下方 ownership 章節)。

## Insider activity
過去 6 個月 (2026-06-04 至 2026-12-04, 資料至 2026-11-24):
- 買入: $0 (0 筆 open market 買入)
- 賣出: 約 $6.09M USD (23 筆, 皆為 open market 賣出)
- 淨額: 約 -$6.09M USD (淨賣出)

依人員賣出金額排序 (USD M):
- James J. Kuffner (CTO): 約 $1.80M, 多筆, 為最大賣家
- Izilda P. Martins (CFO): 約 $1.40M, 含 2026-07-27 單筆 27,463 股 (約 $1.12M)
- William Madison Boyd III (Chief Strategy Officer): 約 $0.97M
- Brian Daniel Alexander (Officer): 約 $0.72M
- Todd J. Krasnow (Director): 約 $0.60M, 每月小額定期賣出 (約 2,000 股/月, 推測為計畫性交易)
- Charles Francis Kane (Director): 約 $0.42M, 同樣為每月約 2,000 股
- Maria G. Freve (Controller / CAO): 約 $0.18M

Notable:
- CEO Richard B. Cohen 於 2025-12-11 以贈與方式轉出 1,000,000 股 (Stock Gift, 價值 0), 不屬 6 個月 open market 範圍, 但屬大額股權移轉, 需留意。
- SoftBank Group (10% 以上持有人) 於 2026-05-27 以 $50.42 賣出 5.59M 股 (約 $281.8M USD), 不在 6 個月窗口內, 但屬大宗減持。
- 2026-11 內部人賣出價區間約 $37-39, 與 2026-10 的 $38-39 接近, 2026-07 約 $40-41。

解讀: 6 個月內無任何買入, 且高階主管 (CTO, CFO) 持續賣出, 屬偏空的內部人訊號。其中 Krasnow 與 Kane 的固定小額賣出較可能為計畫性交易, 其餘大額交易時點集中於股價反彈時, 含義需保留判斷。

## Ownership shifts
- 機構持股比例 81.7% (549 家機構)。
- 內部人持股比例 13.6%。
- 最大持有人: SoftBank Group 30.45% (39.8M 股, 2026-09-30); Walmart 11.47% (15.0M 股, 持平)。兩者合計約 42%, 籌碼集中度極高。
- 2026-09-30 季度變動 (pctChange): Baillie Gifford 減持 0.64%; Vanguard Portfolio Management +20.6%; Morgan Stanley +22.9%; JPMorgan +34.4%; Ameriprise +12.7%; FMR +14.8%。
- 趨勢: 指數型與大型銀行部位增加, 主動型長期投資人 (Baillie Gifford) 減碼。
- 空單: yf sharesShort 17.34M 股 (月初 17.69M, 微減), shortRatio 約 10.4 天。shortPercentOfFloat 欄位回報 31.1%, 與 sharesShort / floatShares (約 15.1%) 不一致, 數值待驗證。網頁來源 (Benzinga) 亦報 31.7%。

## Market data reference (for context)
- 價格: info 快照 $42.54 (快照時間未標示, 介於 2026-11-25 與 2026-12-04 之間, 待驗證)。AAII 2026-11-17 報價 $32.78, 兩者落差大, 需以即時報價確認。
- 52 週區間: $30.33 - $73.97; 52 週漲跌 -43%; 50 日均線 $39.11, 200 日均線 $45.70。
- 市值: 以 sharesOutstanding 130.8M 股 x $42.54 計, 約 $5.56B USD。yf 的 marketCap ($25.8B) 使用 impliedSharesOutstanding (606M), 與 EPS/淨利不一致, 不採用。
- 單位換算檢核: trailingEps $0.22 x 130.8M 股 ≈ $28.8M, 與 netIncomeToCommon $27.6M 相符。
- 營收 (TTM): $2.80B USD。
- Beta 2.06。

## Net sentiment score
- 分析師: 偏多 (Buy 佔多數, 平均目標價高於現價)。信心: 中 (評等數量足夠, 但近一個月微降, 且部分評等日期不明)。
- 散戶: 偏多 (以第三方快照判斷, StockTwits 94/100)。信心: 低 (Reddit 無法取得, StockTwits 直接端點無法連線, 快照無日期)。
- 內部人: 偏空 (6 個月 0 買入, 約 $6.09M 淨賣出, CTO/CFO 持續賣出)。信心: 中-高 (資料完整, 但部分為計畫性交易, 降低偏空權重)。
- 籌碼 / 空單: 偏空 (空單比例高, 但數值待驗證)。信心: 低。

綜合判斷: 中性 (略偏多, 信心低)。分析師與散戶偏多, 內部人偏空, 兩者互相抵消。

Divergence flag: 是 (內部人訊號與分析師 / 散戶傾向相反)。散戶與分析師方向一致 (偏多), 但內部人 6 個月持續淨賣出, 可作為需追蹤的分歧點。資料缺口 (Reddit、StockTwits 直連) 會讓散戶端結論偏弱, 建議補抓後再確認。

資料缺口:
- Reddit 兩個子版無法取得 (WebFetch 被拒)。
- api.stocktwits.com 無法解析, 需在 session 網路設定中放行。
- yf actions (評等變動歷史) 回傳為空。
- 網頁來源多數無日期, 部分為 2024-2025 舊文, 已排除於結論之外或標示為待驗證。

SENTIMENT REPORT COMPLETE
