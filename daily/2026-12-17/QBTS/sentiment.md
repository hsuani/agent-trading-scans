# Sentiment — QBTS as of 2026-12-17

## 分析師共識

截至 2026-12-17，`rec_summary` 顯示 18 位分析師評等：1 Strong Buy、14 Buy、3 Hold、0 Sell、0 Strong Sell。Buy 類（含 Strong Buy）佔 83.3%（15/18），Hold 佔 16.7%，Sell 為 0。

近期趨勢：工具回傳的 -2m 期間為 15 Buy 類 / 2 Hold（17 家），最近一期 Hold 增為 3、總家數升為 18。Buy 類比例由約 88% 降至 83%，屬小幅降溫，共識仍明顯偏多。

個別券商升降評等與目標價變動：`recommendations` 端點只回傳彙總計數（與 `rec_summary` 相同），沒有個別券商明細，因此無法列出具體升降評券商。目標價修正：DATA_UNAVAILABLE。`yf.py` 無 `ratings` 子命令，本次以 `rec_summary` 代替。

## 散戶社群

- **Reddit**：sandbox 封鎖 reddit 主機，依指示未重試，改用 WebSearch。第三方聚合站 AltIndex（時點不明）估計約 4 則/日提及，同業排名約第 3 百分位，屬低討論量。兩個頁面的 Reddit 情緒分數不一致（63 中性、66 偏多），不可作為可靠依據。WSB 相關搜尋結果多為 2025 年 12 月的舊貼文，無法取得 2026 年 12 月的可驗證 thread 樣本，此項為 DATA_UNAVAILABLE。
- **StockTwits**：主機受限，未取得。
- **X / 新聞聚合**：Quiver Quantitative 的 AI 摘要提到，X 上關於「最高 3000% 漲幅」的技術突破報導引發爭論，部分人質疑 D-Wave 退火技術路線。
- **價格背景**：AAII 文章（2026-12-10）記載當日收 $9.24、單日跌 7.32%，但當月仍累計上漲約 13.8%；4 季加權相對強度 -24.3%，動能評分 14，屬「極弱」。散戶情緒與近期價格動能明顯背離。

主要論述主題：
1. **估值偏高**：一篇 Motley Fool 相關文章（引用資料為 2025 年末）指股價約為前瞻營收預估的 335 倍，是最常被引用的看空論點。
2. **動能轉弱**：相對強度長期落後，散戶多以「量子概念股投機」形容本股。
3. **技術路線爭議**：退火路線與通用量子運算路線的優劣仍有爭論。
4. **板塊連動**：量子板塊消息（如政府資助、同業技術公告）會帶動本股情緒，但持續性有限。
5. **財務緩衝**：第三方文章提及現金規模近 10 億美元，時點不明，被視為研發彈性來源。

散戶整體傾向：**混合偏中性**，多頭多聚焦於技術進展與板塊題材，空方集中在估值與動能，樣本時效性不足，信心低。

## 內部人活動

窗口定義：2026-06-17 至 2026-12-17（6 個月）。

**窗口內（6 個月）**

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-07-20 | Sophie C. Ames | Officer | 賣出 @ $16.95 | 3,070 | 0.05 |
| 2026-09-08 | John David Dilullo | Director | 賣出 @ $18.00 | 1,100 | 0.02 |
| 2026-08-13 | Patrick Kevan Krysler | Director | 股票授予（非現金） | 15,054 | 0 |
| 2026-09-18 | Bernard Gavgani | Director | 股票授予（非現金） | 16,493 | 0 |

窗口內公開市場買入 0 筆（$0M），公開市場賣出約 $0.07M。

**窗口外但緊鄰（2026-06-05 至 06-15，規模最大）**

- CEO Alan E. Baratz：2026-06-08 行使衍生性證券 687,627 股（行權價約 $0.85–0.91），並以 $26.13 全數賣出，約 $17.97M。
- CFO John M. Markovich：2026-06-09 賣出 51,049 股（約 $26.24–26.54，約 $1.34M）；2026-06-15 賣出 246,043 股（約 $24.01–25.75，約 $6.25M）。
- Director Rohit Ghai：2026-06-15 賣出 13,518 股 @ $26.41，約 $0.36M。
- 上述 6 月 8 日至 15 日合計賣出約 $25.9M。資料未標示是否屬 10b5-1 計畫，無法判斷是否為預先安排。

**淨額判讀**：6 個月窗口內淨賣出約 $0.07M，規模小；但 6 月初的 CEO 與 CFO 大額賣出剛好落在窗口外，若以較寬鬆的時間範圍看，高階主管集中減持是明顯的偏空訊號。無內部人公開市場買入。

換算核對：Baratz 687,627 股 × $26.13 ≈ $17.97M；Markovich 246,043 股 × $25.39 ≈ $6.25M，與工具數值一致。

## 機構持股

- 機構持股比例 54.8%（流通股口徑 56.0%），機構家數 707；內部人持股 2.19%。
- 前十大持股（2026-09-30 申報，Norges Bank 為 2026-06-30）：

| 機構 | 持股比例 | 股數變化 |
|---|---|---|
| BlackRock | 8.57% | -5.2% |
| Vanguard Portfolio Management | 5.98% | -0.5% |
| Vanguard Capital Management | 4.52% | +4.1% |
| UBS | 3.02% | -4.8% |
| Geode Capital | 2.59% | +2.6% |
| State Street | 2.49% | +1.2% |
| Norges Bank | 1.22% | 工具欄位 +27.16，單位不明 |
| Van Eck | 1.13% | +77% |
| Goldman Sachs | 1.01% | +38% |
| Bank of America | 0.99% | -16% |

- 前十大中 6 家增持、4 家減持；以股數粗估，減持約 3.3M 股、增持約 3.5M 股（不含 Norges），合計大致持平、略偏淨增。
- 判讀：機構流向**中性**，無明顯集中化或大規模撤出跡象；最大持股 BlackRock 小幅減持。

## 綜合情緒評分

| 來源 | 傾向 | 信心 |
|---|---|---|
| 分析師共識 | 偏多 | 高（缺目標價與個別升降評明細） |
| 散戶社群 | 中性／混合 | 低（樣本舊、Reddit 與 StockTwits 受限） |
| 內部人交易 | 偏空 | 中（窗口內規模小，窗口外大額） |
| 機構持股 | 中性 | 中 |

**綜合：中性**（信心：低至中）。分析師高度偏多，但內部人於 6 月大額減持、散戶情緒混合偏中性，且價格動能極弱，多方訊號未獲得其他來源確認。

**分歧旗標：是（弱）**。分析師傾向（83% Buy）與散戶及內部人傾向不一致；散戶與內部人並未跟隨分析師的偏多看法。

## 資料限制

- Yahoo 相關主機於本次執行被代理封鎖，部分資料來自 repo cache（`source: cache`，屬正常）。
- `recommendations` 與 `rec_summary` 回傳相同，無個別評等變動明細。
- 無目標價資料。
- Reddit 與 StockTwits 主機受限；WebSearch 結果多為 2025 年或時點不明，視為低時效參考。
- 機構 `pctChange` 中 Norges Bank 欄位單位不明，未納入判讀。

## 指標表

| 指標 | 數值 | 單位／口徑 | 備註 |
|---|---|---|---|
| 分析師 Buy 類比例 | 83.3% (15/18) | % | 前期約 88.2% (15/17) |
| 分析師 Hold 比例 | 16.7% (3/18) | % | 前期約 11.8% |
| 分析師 Sell 比例 | 0% (0/18) | % | |
| 目標價 | DATA_UNAVAILABLE | USD | |
| 內部人 6 個月公開市場買入 | 0 | USD M | |
| 內部人 6 個月公開市場賣出 | 約 0.07 | USD M | 窗口內 |
| 內部人大額賣出（2026-06-08 至 06-15） | 約 25.9 | USD M | 緊鄰窗口外 |
| 機構持股比例 | 54.8% | % | 流通股口徑 56.0% |
| 機構淨流向（前十大） | 中性，約持平略增 | 股數變化 | |
| 散戶情緒 | 中性／混合（信心低） | 定性 | |
| Reddit 提及量 | 約 4 則/日 | 則/日 | 第三方，時點不明 |
| 綜合情緒 | 中性 | 定性 | 信心低至中 |

Sources:
- [AAII: Why D-Wave Quantum Inc.’s (QBTS) Stock Is Up 6.50%](https://www.aaii.com/investingideas/article/577141-why-d-wave-quantum-inc8217s-qbts-stock-is-up-650)
- [AltIndex QBTS Reddit mentions](https://altindex.com/ticker/qbts/reddit-mentions)
- [AltIndex QBTS sentiment](https://altindex.com/ticker/qbts/sentiment)
- [Quiver Quantitative: QBTS opinions on quantum computing breakthroughs](https://www.quiverquant.com/news/D-Wave Quantum Inc. Stock (QBTS) Opinions on Quantum Computing Breakthroughs and Valuation Concerns)

SENTIMENT REPORT COMPLETE
