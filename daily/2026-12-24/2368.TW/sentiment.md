# Sentiment — 2368.TW (金像電) as of 2026-12-24

資料來源狀態: yfinance 部分端點因代理拒絕 (Yahoo guce / query2 / fc 皆 403) 回傳快取或空值。Reddit、StockTwits 未抓取 (依指示改以 WebSearch 取得零星新聞與影音標題)。以下各項皆標明可信度。

## Analyst consensus

9 buy / 0 hold / 0 sell (含 1 strongBuy + 8 buy)。**%BUY = 100% (9/9)**, %HOLD = 0%, %SELL = 0%。

- 近四個月 (0m 至 -3m) 分布完全相同, 無評級變動, 無升降等紀錄。
- 樣本數僅 9 家, 且快取資料時點不明, 解讀需保守。
- 目標價變動: DATA_UNAVAILABLE (rec_summary 不含目標價; recommendations 端點本次未抓取)。
- 新聞面: 法人上修金像電獲利預估與目標價, 理由是 ASIC 客戶需求強勁 (來源: 經濟日報 money.udn.com 報導)。此為媒體轉述, 未能核對原始研報。

## Institutional flow

- 機構持股比例 (major_holders): 約 40.4%, 機構家數 246 家; 內部人持股約 30.3%。
- 機構持股趨勢 (季度變化): DATA_UNAVAILABLE (inst_holders 回傳空陣列)。
- 近期籌碼訊號 (新聞轉述, 非官方交易所資料): 投信連續賣超, 報導提及連賣 10 日合計約 200 億元 TWD; 大盤下跌日投信賣超約 213.99 億元 TWD。
- 注意: MONEY LINK 頁面的籌碼數據停在 2025 年 9 月, 無法對應到 2026 年 12 月。投信賣超的時間區間須再以 TWSE 三大法人資料核實 (本次 www.twse.com.tw 被代理拒絕)。

## Insider activity

DATA_UNAVAILABLE。insider 端點回傳空陣列, 無法區分「期間內無申報」與「資料缺漏」, 不應推論為零內部人交易。

## Retail social

- Reddit: 未抓取 (本次任務指定以 WebSearch 為主)。
- StockTwits / X: 未取得直接貼文樣本。
- 新聞與影音標題 (histock 個股頁): 多為「要續抱還是停損?」、「有辦法反彈嗎?」一類問題句, 反映近期有停損與反彈的討論。這些是標題, 非情緒量化指標, 樣本代表性有限。
- 討論聲量: 無可靠的提及次數資料, 僅能定性判斷為中等, 集中在股價回檔與停損議題。

Themes (定性):
1. 股價回檔後續抱或停損的選擇 (近期主軸)。
2. 投信賣超與籌碼鬆動。
3. 基本面仍強: 2026 年 11 月合併營收約 93.69 億 TWD, 年增約 71.8%, 前 11 個月累計年增約 70.1%。
4. ASIC / Trainium 3 相關需求與 2026 年第 3 季量產預期。

注意: 營收數字來自媒體與 technews 報導轉述, 未與公司公告逐筆核對。若需精確營收, 應以 MOPS 公告為準。

## Net sentiment score

- 分析師面: **偏多 (強)**, 信心中等 (樣本 9 家, 評級無變動, 無目標價資料)。
- 機構籌碼面: **偏空 (輕度)**, 信心低 (投信賣超為新聞轉述, 期間不明)。
- 散戶面: **偏空至觀望 (中度)**, 信心低 (僅有標題級樣本, 無 Reddit / StockTwits 量化資料)。
- 基本面新聞: **偏多**, 信心中高 (營收年增幅度大, 但數據為轉述)。

Composite: **中性偏多 (neutral-to-bullish), 信心低**。分析師與基本面偏多, 籌碼與散戶情緒偏保守, 短線壓力來自籌碼面而非基本面。

Divergence flag: **是**。散戶與籌碼面語氣偏保守, 與分析師 100% 買進評級方向相反。依過往經驗這類分歧值得留意, 但本樣本薄弱, 不宜據此下結論。

## 資料缺口

- insider: 空陣列, 無法判讀。
- inst_holders: 空陣列, 無季度趨勢。
- rec_summary 與 major_holders 可能為快取值, 時點未標註。
- Reddit / StockTwits: 未取得。
- TWSE 三大法人原始資料: 代理拒絕, 未能核實投信賣超。

SENTIMENT REPORT COMPLETE
