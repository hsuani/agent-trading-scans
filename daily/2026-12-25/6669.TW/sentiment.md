# Sentiment — 6669.TW (緯穎) as of 2026-12-25

資料可得性：Reddit（r/stocks、r/wallstreetbets）抓取遭封鎖，視為 DATA_UNAVAILABLE；StockTwits 依規定不以 WebFetch 抓取財經頁面，略過；Yahoo 相關端點（yf insider 回傳空陣列、recommendations 與 rec_summary 內容相同）部分不可用。以下以 yf 可得資料與 WebSearch 新聞為主。

## Analyst consensus

分析師評級分布（yf rec_summary，當期 0m）：**20 家**，6 Strong Buy / 14 Buy / 0 Hold / 0 Sell / 0 Strong Sell。近 3 個月（-1m 至 -3m）分布幾乎不變，僅 -3m 時 Strong Buy 為 5 家。

近期調整：yf `recommendations` 回傳的歷史序列與 rec_summary 完全相同，無法辨識個別升降評等事件，**升降評等明細：DATA_UNAVAILABLE**。WebSearch 找到 Nomura、JPMorgan 等買進評等的維持（Maintain）紀錄，時間約為 2026 年 9 月，時效較舊。

目標價（WebSearch，來源互相矛盾，僅供參考）：
- Investing.com 鏡像頁：12 個月平均目標價約 7,526，區間 6,000 至 9,500（頁面股價與其他來源差距很大，可信度低）。
- 另一鏡像頁：區間 NT$1,800 至 NT$4,000，19 家分析師，無日期。
- Nasdaq 報導標題「Price Target Increased by 16.78% to 5,452.75」，無法確認日期。

目標價區間差距超過 2 倍，且各來源股價基準不一致，**目標價變動幅度無法可靠判定**。

## Retail social

- Reddit：**DATA_UNAVAILABLE**（兩個子版抓取皆遭封鎖，未重試）。無法提供貼文樣本、提及量與多空傾向。
- StockTwits：**略過**（依規定不以 WebFetch 抓取財經頁面）。
- X / 新聞討論（WebSearch）：未找到可量化的社群提及數。以財經媒體與研究頁為主，整體論調偏多，但多數屬機構或媒體觀點，非散戶社群聲量。
- 聲量：**無法量化**（相對於歷史基準的提及次數無資料）。

主要論述主題（新聞與研究頁，非社群）：
- 營收動能：2026 年 11 月營收約 1,715.66 億元，年增 77.1%；前 11 個月累計約 1.33 兆元，年增 56.7%。
- 第三季營收約 4,346 億元，季增 56.25%、年增 62.89%。
- 高盛預估第四季營收仍可年增 60% 以上，受 ASIC AI 伺服器、一般伺服器與 GPU 機櫃量產推動。
- 客戶集中：前三大客戶營收占比逾 90%，受 CSP 資本支出週期影響大。
- 股本稀釋：除權與海外存託憑證（GDR）發行使股本膨脹，EPS 稀釋為主要爭議點。
- 估值爭議：有外資以 2027 年預估 EPS 約 16 倍本益比，將目標價上調至 3,200 元，但該數字與其他來源的價格基準不一致，需保留。
- 技術與新平台：Vera Rubin 相關平台量產進度與毛利率為關注重點。

## Insider activity

Net 6mo：**DATA_UNAVAILABLE**。yf insider 回傳空陣列，無法判定是否真無交易或資料缺漏，不得解讀為「無內部人交易」。

持股結構（yf major_holders，單一時點快照）：
- 內部人持股約 42.1%
- 機構持股約 29.0%（占流通股約 50.1%）
- 機構家數約 362 家

## Ownership shifts

- 機構持股比例與家數的趨勢：**DATA_UNAVAILABLE**（僅有單一時點快照，無法比較季度變化）。
- 內部人持股占比高達 42.1%，屬高度集中結構，流通股比例較低，這點有助於解讀 GDR 與除權造成的股本變動影響，但本報告無法判定其方向性影響。

## Net sentiment score

Composite：**偏多（bullish），信心中低**。
- 分析師端：20 家全數為買進或強力買進，偏多傾向明確，但目標價與股價基準互相矛盾，削弱其量化參考價值。
- 基本面新聞：營收年增率維持 50% 以上，論述偏多。
- 反向因素：股本稀釋、客戶集中、估值爭議，屬結構性風險，新聞論述中皆有提及。
- 散戶端：無資料，無法納入綜合分數，因此信心被壓低。

Divergence flag：**無法判定（no）**。散戶端資料缺失，無法確認散戶傾向是否與分析師相反。若後續取得 Reddit 或 StockTwits 資料，應再評估。

資料品質警示：WebSearch 結果中的股價（約 1,570 TWD 至 5,000 TWD 以上）互相矛盾，各頁日期不一。本報告未以價格作為判斷依據，建議以交易所最新報價與最新財報為準。

SENTIMENT REPORT COMPLETE
