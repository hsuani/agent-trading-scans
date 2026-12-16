# Sentiment — IONQ as of 2026-12-16

資料來源說明：Yahoo 直連被封鎖，本次分析完全採用 repo 快取 `prices/yf/IONQ.json`（refreshed 2026-12-16T09:43 UTC，無缺漏項目）。Reddit 與 StockTwits 直接抓取未使用（工具限制），零散社群輿情來自 WebSearch 的二手報導。所有資料日期皆不晚於 2026-12-16。

## Analyst consensus

**BUY% = 86.7%**（13 / 15，含 1 strong buy；12 buy + 1 strong buy；2 hold；0 sell；0 strong sell）

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | BUY% |
|---|---|---|---|---|---|---|
| 當期 (0m) | 1 | 12 | 2 | 0 | 0 | 86.7% |
| -1m | 1 | 11 | 2 | 0 | 0 | 80.0% |
| -2m | 1 | 11 | 2 | 0 | 0 | 80.0% |
| -3m | 1 | 11 | 2 | 0 | 0 | 80.0% |

- 近期動向：買進評級由 -1m 的 11 家增至當期 12 家，持有與賣出家數不變。快取只提供月度彙總，沒有個別分析師的升降評等日期，無法逐筆確認 upgrade / downgrade。
- 次級來源（AAII 頁面，2026-12-11）提到過去一個月有 2 家下修、0 家上修。這與快取的月度計數不一致：快取中持有家數沒有增加，無法以快取驗證下修細節，因此只記為「未能驗證」。
- 目標價變動：DATA_UNAVAILABLE（快取未包含 target price 欄位，搜尋到的目標價多為舊文章，不採用）。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks）**：DATA_UNAVAILABLE。直接 JSON 端點未抓取，本次無法取得 thread 樣本與多空比例。
- **StockTwits / X**：StockTwits 直接 API 未抓取。WebSearch 找到的 StockTwits 相關報導多為 2025 至 2026 年 3 月的內容（例如 Kerrisdale 空頭報告後情緒一度翻轉為偏多 68/100，以及 "Retail Traders Continue To Buy The Quantum Vision" 一類標題），時效不足以代表 12 月現況。
- **2026-12 近期報導**（二手來源，多為 12/1 至 12/13）：整體語氣偏謹慎而非明確看多。12/3 單日大漲約 18%（報導提到至 $34.09），12/11 報價約 $29。報導標題例：「Is $20 the 'Forever Floor' for IONQ Stock?」，反映散戶關注支撐位與下行風險。
- **聲量（buzz volume）**：DATA_UNAVAILABLE。無可靠的提及次數資料，無法與平常水準比較。
- **Tilt**：混合偏謹慎（信心低，樣本僅來自二手新聞標題與摘要）。

### 主要主題
1. 估值爭議：營收倍數高，獲利能力仍是疑慮（二手報導提到 P/S 約 100 倍以上，但此數字來源年份不明，僅供參考）。
2. 股價在 $20 至 $35 區間的支撐與反彈波動，12 月初急漲後回落。
3. 量子運算題材的長期敘事仍有吸引力（二手報導提及 Q-Day 相關論述），但短線交易情緒受大盤與空頭報告影響明顯。
4. 2026 年營收指引與 backlog 數字在二手報導中被引用為支撐論點（未以快取財報數字交叉驗證）。

## Insider activity

Net 6mo（2026-06-16 至 2026-12-16）：**$0.00M 公開市場買進，$0.60M 賣出**（4 筆 Sale，合計 USD 602,780）

| 日期 | 申報人 | 職位 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-06-18 | Toledano Gabrielle B | Director | 賣出 @ $55.01 | 2,757 | 0.15 |
| 2026-06-18 | Raymond John W. | Director | 賣出 @ $55.01 | 3,815 | 0.21 |
| 2026-06-18 | Chou Kathryn K | Director | 賣出 @ $55.02 | 2,757 | 0.15 |
| 2026-09-10 | Raymond John W. | Director | 賣出 @ $37.21 | 2,407 | 0.09 |

- 非市場交易（不計入上述淨額）：2026-12-03 CFO Merrill Gary D 獲配股票 798,258 股（Stock Award，價格 0，屬於授予而非買賣）；6 月與 8 月另有董事會授予。
- 解讀：6 月的賣出價位在 $55 附近，9 月下降至 $37；賣出均為董事層級、金額小，且未見 CEO 或 CFO 的公開市場交易。內部人士的淨賣出規模相對公司市值很小，屬於弱訊號。
- 內部人持股比例：0.79%。

## Ownership shifts

- 機構持股：41.49%（institutionsCount 1,015 家）；內部人持股 0.79%。
- 最新 13F 報告期（2026-09-30）前十大機構，持股數變化（pctChange）：
  - 增持 7 家：Vanguard Capital +15.1%、Vanguard Portfolio +10.8%、State Street +8.4%、Bank of America +30.0%、Geode +3.1%、Goldman Sachs +82.1%（小部位）、Norges Bank（6/30 報告）+16.6%
  - 減持 3 家：Morgan Stanley -1.6%（仍為最大持有人，5.98%）、BlackRock -9.2%、UBS -24.4%
- 解讀：前十大機構淨加碼跡象（7 增 3 減），但權重未加總，且報告日期跨季，屬於中性偏正面訊號，信心中等。

## Net sentiment score

- 分析師：**偏多**（86.7% BUY，0 sell，當期 +1 buy）
- 內部人：**偏空（弱）**（6 個月 $0.60M 淨賣出，無公開市場買進，賣出價位由 $55 降至 $37）
- 機構：**中性偏多**（前十大 7 增 3 減）
- 散戶：**混合偏謹慎**（信心低，資料多為二手新聞）
- 綜合：**中性**（信心：低至中）。分析師與機構偏多，內部人與散戶偏謹慎，訊號相互抵銷。

**Divergence flag：是**（中等信心）。分析師以 86.7% 買進偏多，而可得的散戶報導語氣偏謹慎，兩者方向相反。散戶端證據薄弱，因此此旗標的可靠度有限，需待 Reddit 或 StockTwits 直接數據補強。

## 資料缺口
- Reddit、StockTwits 直接抓取：未取得（DATA_UNAVAILABLE）
- 社群提及次數與聲量比較：DATA_UNAVAILABLE
- 分析師目標價變動：DATA_UNAVAILABLE
- 個別分析師升降評等日期：快取未提供，無法驗證
- 下一財報日（快取）：2027-02-24，EPS 預估 -0.82（僅供參考，超出本次情緒範圍）

SENTIMENT REPORT COMPLETE
