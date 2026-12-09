# Sentiment — HPE as of 2026-12-10

資料基準：yf 快取 prices/yf/HPE.json（_refreshed_at 2026-12-09，最後日線 2026-12-08 收盤 47.18 USD）。Reddit、StockTwits 直連於本環境被封鎖，社群色彩以 WebSearch 摘要替代，屬低可信度補充。

## Analyst consensus

rec_summary（當期 0m）：5 Strong Buy / 10 Buy / 9 Hold / 0 Sell / 0 Strong Sell，即 15 buy-side / 9 hold / 0 sell（共 24 筆評等）。recommendationMean 1.96（buy 區間）。

- 近 3 個月趨勢：Strong Buy 由 4 → 5，Buy 維持 10，Hold 由 10 → 9，無 Sell，評等結構略偏多。
- 目標價（yf info，21 位分析師）：mean 64.39 / median 65.00 / high 88.00 / low 50.00 USD，現價 47.18 USD，mean 目標相對現價約 +36%。
- 近期目標價變化（WebSearch，來源摘要，未能逐一以一手報告核實）：
  - 9 月：Evercore ISI 下調評等（保留 $65 目標，屬估值面下調）。
  - 10 月：Barclays 由 Overweight 下調至 Equal Weight，目標 83 → 77；Daiwa 上調至 Outperform，目標 75。
  - 11 月：Citi 維持 Buy，目標 92 → 80（11/16）；Morgan Stanley 維持 Overweight，目標 72 → 64（11/16）。
  - 另有摘要列出 UBS 52（11/20）、Barclays 51（11/25）、Truist 66（11/25），與 Barclays 10 月的 77 落差大，無法確認是否為同一份評等的更新，標為 DATA_UNAVAILABLE 等級的待核實項。
- 財報：11/23 公布 EPS 1.43，高於預估 1.29（+11%）（prices/yf/HPE.json earnings_dates）。

解讀：分析師整體仍偏多，但 11 月目標價普遍下修，mean 目標與現價差距收斂的風險要留意（快取的 mean 64.39 可能仍含 11 月前的舊目標）。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE，直連被封鎖；WebSearch 未找到 2026 年 12 月的 WSB 專屬資料，僅有 2024 年的舊文章。
- StockTwits：DATA_UNAVAILABLE（直連被封鎖）。WebSearch 摘要的第三方聚合站（AltIndex）給出 Stocktwits 情緒 92/100、約 149 則/日提及，屬偏多，但為演算法估計，且 StockTwits 文章多為 2025 年。
- X / 新聞討論：AltIndex 估 X 提及約 239 則/日，高於其近期均值；整體綜合分數 75/100（偏多），但摘要註明「近期情緒較 30 日均值走弱」。
- 量能：以 AltIndex 的提及量推估屬偏高（相對 HPE 一般水準），但無可靠的歷史基準，只能定性為「高於平常，證據弱」。
- 代表性 crowd 語句（WebSearch 摘要，非原文直引）：「value play in tech sector」類論調，認為估值在 Juniper 併購後被低估。
- Bear 聲音極少：僅見一則無日期的 TradingView 論壇貼文指稱散戶在製造恐慌，證據薄弱。

主題（themes）：AI 網路與伺服器需求、Juniper 併購後的綜效、估值（相對 2026 年大漲後的回檔）、Elliott 等激進投資人的管理層壓力。

Retail tilt：偏多（bullish lean），信心低。

## Insider activity

Net 6mo（2026-06-10 至 2026-12-09）：公開市場 **買入 $0，賣出約 $38.5M**（僅計 "Sale at price" 類）。另有 Stock Gift、Stock Award（授予）與 Conversion of Exercise（選擇權行權）未計入淨額，這些多為制度性或非市場交易，且 RAHIM RAMI 於 7/2 的行權轉換規模達 $46M，屬權益轉換而非市場判斷，需另行說明。

Notable（6mo 內公開市場賣出）：
- NERI ANTONIO F（CEO）：9/11 賣出 250,000 股 @ 60.44（$15.1M）；10/05 賣出 250,000 股 @ 68.31（$17.1M）。
- RAHIM RAMI（Officer）：9/29 賣出 34,456 股 @ 61.42（$2.1M）；11/16 賣出 25,555 股 @ 46.34（$1.2M）。
- KARROS KIRT P（Officer and Treasurer）：6/22 @ 48.50（$0.9M）；7/22 @ 47.02（$1.1M）。
- REINER GARY M（Director）：9/14 賣出 17,000 股 @ 56.91（$1.0M）。

觀察：CEO 在 9 月至 10 月於 $60 以上分兩筆賣出，為 6 個月內金額最大的一組；11 月的賣出價 46 美元則與現價接近。6 個月內 0 筆公開市場買入，董事的 Stock Award 屬授予性質，不計入買入。這些賣出是否屬 10b5-1 預排計畫，資料無法判定（DATA_UNAVAILABLE）。

Ownership 方面，insider 持股僅約 0.26%（yf major_holders）。

## Ownership shifts

- 機構持股約 89.9%，機構數 2,200（yf major_holders）。
- 2026-09-30 13F 前十大：BlackRock 10.2%（+0.97%）、Vanguard Capital 6.37%（−2.48%）、Vanguard Portfolio Mgmt 5.18%（−5.46%）、State Street 5.13%（持平）、Capital World 4.05%（−9.68%）、JPMorgan 3.79%（+25.7%）、Geode 2.83%（+2.6%）、Bank of America 2.61%（−12.4%）、Elliott 2.03%（−16.3%，持股 2,700 萬股）、Ameriprise 1.83%（+15.6%）。
- 趨勢：前十大中多家減碼（Capital World、Elliott、BofA、Vanguard 系），JPMorgan 與 Ameriprise 加碼；整體為小幅減持而非集中化，證據僅為單一季度（9/30）。

## Net sentiment score

Composite：**neutral（偏多的分析師、偏空的內部人、低信心的偏多散戶）**，信心：低-中。

- 分析師面：偏多（15 buy-side / 9 hold / 0 sell，目標 mean 高於現價），但 11 月目標下修。
- 內部人面：偏空（6 個月 0 筆買入、約 $38.5M 賣出，CEO 大額賣出於 60 美元以上）。
- 社群面：偏多但證據薄、來源為聚合分數，信心低。
- 籌碼面：機構前十大小幅減持，無集中化跡象。

Divergence flag：**部分是**。散戶（偏多，低信心）與分析師（偏多）方向一致，未形成對立；但內部人賣出與分析師偏多形成明顯分歧，此分歧值得留意。

資料缺口：Reddit、StockTwits 直連、分析師評等的逐筆升降歷史（yf recommendations 只提供彙總計數）、以及部分 WebSearch 目標價數字無法以一手來源核實，均已在上文標註。

SENTIMENT REPORT COMPLETE
