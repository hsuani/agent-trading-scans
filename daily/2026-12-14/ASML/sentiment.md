# Sentiment — ASML as of 2026-12-14

資料截止: 2026-12-13 可取得之資料。2026-12-14 之後的資料一律視為未知, 未納入。

## Analyst consensus
41 家券商: 7 strong buy / 31 buy / 2 hold / 1 sell / 0 strong sell (buy 側 38 家, 約 93%)。
近 4 期 (0m 至 -3m) 分布幾乎不變, 僅 -3m 時 hold 為 3 家, 目前為 2 家, 顯示近三個月略有一家由 hold 轉為偏多, 但 yf 工具回傳的是月度分布快照, 未提供個別評等變動明細, 因此無法確認具體升降評事件。

目標價 (來源為網路搜尋, 日期精度有限, 以下為 2026 年中以後之報導):
- Wells Fargo: 目標價由 $1,750 上調至 $2,200, 維持 Overweight (約 2026 年 6 月下旬)。
- BofA: 目標價上調至 $2,345 (由 $2,268), 理由為 EUV 出貨量預期上修與 2028 年前獲利能力信心增加。
- Citi: maintain, 目標價 2,200 (2026-07-17 報導)。
- 另一來源列出共 34 家分析師平均目標價 1,995.11 EUR; 24/7 Wall St 引用之 41 家共識隱含上漲空間約 41%。各來源分析師數與幣別不一, 僅供參考。

目前無法取得 2026-12 月份的具體評等異動或目標價修正。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 抓取失敗 (WebFetch 無法連線 www.reddit.com), 本次無資料。依 soft-fail 規則略過, 無法判斷聲量或傾向。
- StockTwits: api.stocktwits.com 無法解析 (DNS 失敗), 需於 session 網路設定中開放該網域後方可重試。本次無資料。
- X / 新聞輿情: 網路搜尋未找到 2026-12 當週的散戶觀點文章。唯一 2026-12 資料為 Mitrade 2026-12-05 文章 "ASML Can't Build Enough Machines. Is the Stock Still Worth Holding?", 摘要中未見具體論點, 僅能確認其標題討論「是否仍值得持有」, 語氣偏中性審視。
- 聲量: 無法量化 (無社群原始資料)。
- 傾向: 無法判定 (bullish / bearish / mixed 皆無依據)。
- 主題: 無法萃取。唯一可辨識的主題為「產能跟不上需求」與「估值是否過高」兩個對立敘事, 來源為單篇新聞標題, 非散戶貼文。

## Insider activity
yf insider 回傳空陣列, 無法確認 6 個月內內部人買賣。注意: 同一批 yf 呼叫中 Yahoo 相關網域遭代理 403 拒絕, 空值可能源於連線限制而非真實無交易, 應視為資料缺口而非「無內部人交易」。
Net 6mo: 無資料 (無法計算 $ 買入 / 賣出)。
持股結構參考 (major_holders): 內部人持股約 0.009%; 機構持股約 20.0%, 機構數約 3,000 家。機構集中度趨勢無歷史比較資料, 無法判斷增減方向。

## Ownership shifts
僅有單期快照, 機構持股約 20%, 無歷史序列, 趨勢無法判斷。

## Net sentiment score
Composite: **偏多 (bullish-leaning), 信心低-中**
- 分析師面: 偏多, 信心中。38/41 買進評等, 2026 年中以後目標價多數上修, 且 Citi, Wells Fargo, BofA 近期皆維持或上調正面立場。
- 散戶面: 無資料, 不納入計分。
- 內部人面: 無資料, 不納入計分。
- 信心受限於: 散戶與內部人資料全缺, 且分析師目標價日期精度不足, 無法確認 2026-12 當週的最新評等。

Divergence flag: **無法判定**。散戶傾向未取得, 無法與分析師傾向比較。若日後取得 Reddit 或 StockTwits 資料, 而散戶轉為偏空, 則分析師偏多與散戶偏空會構成背離, 值得進一步查核。

## 資料缺口與後續
1. Reddit 與 StockTwits 不可用, 需於網路設定開放 www.reddit.com 與 api.stocktwits.com 後重試。
2. Yahoo 網域遭代理拒絕, yf insider 與 recommendations 明細不完整, 建議補查 insider Form 4 申報資料。
3. 2026-12 當週之分析師評等變動需以 Benzinga, MarketBeat 或 Reuters 等來源核對。

SENTIMENT REPORT COMPLETE
