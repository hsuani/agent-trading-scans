# Sentiment — FN (Fabrinet) as of 2026-12-24

**資料可靠度總覽：** Reddit、StockTwits 無法存取（Reddit 直接拒絕，StockTwits 因網路白名單無法解析）。散戶情緒僅能依搜尋摘要推估，信心低。yf 的 cookie/crumb 也失敗（Yahoo 網域被 proxy 擋下），評等與內部人資料可能是快取或過期值。

## Analyst consensus
9 家：7 buy（3 strongBuy + 4 buy）/ 2 hold / 0 sell（yf rec_summary，與 investing.com 快照的 7 buy / 2 hold 一致）。yf 三個期間（0m、-1m、-2m）數值完全相同，疑為單一快照，非真實趨勢。

近期動向（多為聚合站摘要，未逐一核對原始報告）：
- Barclays：目標價 702 → 739 美元，維持 overweight（2026-08-18）。
- JPMorgan：目標價 680 → 695 美元，維持 neutral。
- Needham：目標價 800 → 650 美元（2026-07-22 下修），之後重申 buy，目標 650。
- Rosenblatt：目標價 715 → 750 美元，重申 buy。
- Fox Advisors：升級至 overweight（2026-08-19）。
- Wall Street Zen：buy → hold（2026-07-20）。Weiss Ratings：8/12 buy → hold，8/26 又回到 buy。
- 目標價區間約 635–850 美元，平均約 736–749 美元（Fintel、investing.com 不同日期快照）。

**價格與目標價的落差：** 近期股價約 354.17 美元（ta/pricefeed cache，2026-12-23 收盤），遠低於多數目標價。TIKR 稱 YTD 跌 31%、較 5 月高點低 58%；AAII 的 12/16 數據則為 YTD 跌 13.57%。兩者不一致，需以即時報價核對。

## Retail social
- Reddit：無法存取 r/wallstreetbets 與 r/stocks 搜尋 JSON。ChartExchange 僅找到 2025-08 的一則 r/wallstreetbets 貼文（「Good week so far with $FN」，情緒分數 0.44），已過期，不具參考價值。
- StockTwits / X：StockTwits 無法連線。X 無直接結果。Quiver Quantitative 的 AI 摘要描述社群情緒偏正面（AI 資料中心、矽光子合作），但摘要未註明來源與日期。
- 提及量：無法量化，缺乏與常態比較的依據，定性為「無法判斷」。
- 散戶傾向：無法直接判定。間接訊號為偏正面（AI 基礎建設題材），但未獲驗證。
- 主要題材（依搜尋摘要）：AI 資料中心與 HPC 需求、矽光子（co-packaged optics）與台灣投資、AWS 相關出貨、股價大跌後的反彈與估值爭議。
- 負面題材：2026-08 財報後股價重挫（毛利與現金流低於預期）；FY26 Q4 資本支出 9,200 萬美元、自由現金流為負 3,700 萬美元。

## Insider activity
yf insider（USD）：近 6 個月（2026-06-24 至 2026-12-24）：
- 買入：0 筆公開市場買進。
- 賣出：1 筆，Edward T. Archer（Officer）2026-09-03 賣出 2,500 股，約 96.5 萬美元（均價約 386 美元）。
- 其餘為 Stock Award（授予）與零成本的 Gift，不計入買賣淨額。
- 淨額：買入 0.00 M 美元，賣出 0.96 M 美元，淨 -0.96 M 美元。

超出 6 個月區間但值得注意的賣出：Homa Bahrami（董事）2026-05-22 賣出 2,500 股，約 178 萬美元（均價 711.91 美元）；Thomas F. Kelly（董事）2026-02-25 賣出 1,850 股，約 115 萬美元。

職位：CEO Seamus Grady 與 CFO Csaba Sverha 在近期僅有 2026-08 的授予，無公開市場交易。

## Ownership shifts
- 內部人持股約 0.27%（yf insidersPercentHeld = 0.00268）。
- 機構持股：yf 回傳 institutionsPercentHeld = 1.04，超過 100%，明顯為資料錯誤，不可採用。
- 機構數：yf 顯示 980 家；Portfolio Savvy 為 658 家（2026 Q1）。
- 13F 動向（來源不同季度，未能對齊）：BlackRock 為最大持股人，約 12%–13.5%（Trendlyne 顯示 Q3 減持約 13.8%）。整體趨勢為機構淨賣出偏多，但信心中等。

## Net sentiment score
- 分析師面：偏多（7 buy / 2 hold / 0 sell），但近期股價遠低於目標價，共識可能已落後價格；信心：中。
- 散戶面：無法可靠判定，間接訊號偏正面；信心：低。
- 內部人面：偏中性略空（6 個月僅 1 筆 96.5 萬美元賣出，無買入；2026 年 5 月與 2 月另有大額賣出）；信心：中。
- 機構面：Q3 淨賣出，略偏空；信心：低（季度資料不一致）。
- **綜合：中性（分析師偏多、內部人與機構偏空、散戶無法確認），信心：低至中。**

**Divergence flag：無法判定。** 散戶傾向因缺乏 Reddit/StockTwits 數據而無法與分析師方向比較，不應視為已確認的背離。

## 資料缺口
- StockTwits 需在 session 網路設定中加入 api.stocktwits.com 才能存取。
- Reddit 直接存取被拒。
- yf 的 cookie/crumb 需放行 Yahoo 網域。
- 下一次財報為 FY27 Q2，季度結束日為 2026-12-25，即在本報告日期之後（屬於未來催化劑）。

SENTIMENT REPORT COMPLETE
