# Sentiment — ALB (Albemarle) as of 2026-12-04

資料時點：yf 即時呼叫全數失敗（fc.yahoo.com、query1/2.finance.yahoo.com 遭 egress proxy 403），所有數據來自 repo 快取 `prices/yf/ALB.json`，快取時間 2026-12-03 06:58 UTC（約 1 天內，未晚於 as-of 日）。Reddit 與 StockTwits 直連失敗（Reddit 拒絕、api.stocktwits.com DNS 無法解析），零售端僅能用 WebSearch 的摘要，且多為 2025 至 2026 年初內容。2026-12-04 之後的資料一律視為未知。

## Analyst consensus

截至 2026-12-04（快取 rec_summary，單位：分析師家數）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 | 買方佔比 |
|---|---|---|---|---|---|---|---|
| 本月（0m） | 2 | 12 | 8 | 0 | 0 | 22 | 64% |
| 前一月（-1m） | 2 | 12 | 9 | 0 | 0 | 23 | 52% |
| 前二月（-2m） | 3 | 10 | 9 | 0 | 0 | 22 | 59% |

- 結論：14 buy / 8 hold / 0 sell（以 0m 計）。全部期間皆無 sell 評等。
- 近期變動：買方評等由 -1m 的 14 家維持到 0m 的 14 家，Hold 由 9 降為 8，合計家數由 23 降為 22，其中一家退出或改評，快取無個別評等來源可確認。WebSearch 摘要（AAII，截至 11/30）提及過去一個月 1 家降評、0 家升評。
- 目標價（快取 info，USD）：平均 139.79、最高 211.00、最低 86.00。現價 83.71，平均目標相對現價隱含約 +67% 上行空間。最低目標 86 幾乎等於現價，代表分析師間分歧大。快取 numberOfAnalystOpinions 為 21，與 rec_summary 的 22 有一家差距。
- 缺口：快取不含逐筆升降評與目標價變動歷史，無法列出個別券商的日期與調整幅度。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：本次直連失敗（WebFetch 被拒），無法取得 2026-12 近期貼文，零售 tilt 無法由 Reddit 判定。
- StockTwits / X：StockTwits API 因網域無法解析而失敗，依規則略過。WebSearch 找到的 StockTwits 新聞摘要屬於過去時點（2025 至 2026 年初），內容包括：CATL 礦場重啟後的多方討論、Deutsche Bank 升評後情緒轉為 extremely bullish、一度觸及 52 週高點 215.34 後有人喊 250。這些都不是 12 月的資料，只能當背景參考，不能當作現在的零售傾向。
- TradingView 社群（WebSearch 摘要）：多空對半。多方引用供給限制，空方指鋰價long時間低迷與產能過剩。
- 聲量：無法量化。Reddit 與 StockTwits 都無法取得，無法與常態比較，只能給出低信心的定性判斷。
- 主題（依 WebSearch 摘要整理，非直接引文）：
  1. 鋰價復甦與供給限制（多方核心論點）
  2. 中國供給面變化（CATL 礦場核准）
  3. 產能過剩與鋰價低迷（空方論點）
  4. 價格跌幅後的逢低買進討論

## Insider activity

6 個月窗口（2026-06-04 至 2026-12-04）：
- 公開市場買進：$0M
- 公開市場賣出：$0M
- 其餘為獎勵授予（Stock Award，市值 $0），共 11 筆，包括 2026-09-14 的 COO Mummert、Officer Gagarinas、Officer Norris，2026-07-01 的多位董事。

窗口外但與情緒相關的近期紀錄（USD）：
- 2026-05-15：CEO Jerry Kent Masters 賣出 16,393 股，均價約 183.12 至 184.52，金額 $3.01M（窗口外，距 as-of 約 6.5 個月）
- 2026-03-10：CEO Masters 賣出 11,783 股，均價約 170.26 至 171.82，金額 $2.01M
- 2026-03-12：CEO Masters 贈與 30,716 股，市值 $5.00M（非現金交易，屬贈與）
- 2026-02-20：Officer Norris 賣出 5,692 股，均價 165.45，金額 $0.94M
- 2026-02-26：多位高層（含 CEO Masters 9,032 股、Norris 1,806 股）於 184.93 取得獎勵股，屬於授予而非市場買進

淨值判讀：6 個月內無公開市場買進，也無公開市場賣出。CEO 於 2026 年 3 至 5 月的公開賣出（合計約 $5.0M）發生在股價約 165 至 184 區間，現價 83.71 已較當時下跌約 55%。內部人持股比例 0.2%（快取 insidersPercentHeld 0.00204），對情緒訊號的權重有限。

## Ownership shifts

快取 major_holders：機構持股報告值 1.03（即 103%），超過 100%，明顯為資料異常（可能為重複計算或 float 基準不一致），本報告不採用此數字。機構家數 1,243（institutionsCount）。

前十大機構（資料日期 2026-09-30，USD，單位 B 為十億美元）：

| 機構 | 持股比例 | 持股數（M 股） | 市值（B USD） | 季度變化 |
|---|---|---|---|---|
| BlackRock | 8.50% | 10.03 | 0.84 | +5.6% |
| Capital World Investors | 8.18% | 9.65 | 0.81 | -2.5% |
| Vanguard Capital Management | 6.55% | 7.74 | 0.65 | +0.4% |
| Vanguard Portfolio Management | 5.47% | 6.46 | 0.54 | +0.3% |
| State Street | 5.36% | 6.32 | 0.53 | +15.0% |
| FMR | 3.91% | 4.61 | 0.39 | +71.6% |
| Franklin Templeton | 2.86% | 3.38 | 0.28 | 報告值 6.02（單位待核對，疑為 +602%） |
| Geode Capital | 2.66% | 3.14 | 0.26 | +0.4% |
| Morgan Stanley | 2.58% | 3.05 | 0.26 | +5.3% |
| Primecap Management | 2.26% | 2.67 | 0.22 | +0.7% |

- 前十大合計約 50.3%，集中度中等偏高，以指數型與大型主動基金為主。
- 趨勢：FMR 與 Franklin 明顯加碼，State Street 小幅增加，Capital World 略減。整體沒有大規模撤出跡象。
- 市值參考：快取 marketCap 9.88B USD，流通股數 118.0M，與 BlackRock 持股推算一致。

## Net sentiment score

- 分析師面：偏多（14 buy / 8 hold / 0 sell，平均目標 139.79 高於現價）。信心：中高。
- 內部人面：中性偏保守（6 個月無公開買進，CEO 2026 年 H1 有賣出，但發生在較高價位）。信心：中。
- 零售面：無法判定（Reddit 與 StockTwits 皆失敗，WebSearch 只有舊資料）。信心：低。
- 機構面：中性偏多（前十大多數持平，FMR 與 Franklin 加碼）。信心：中。

綜合：中性（neutral），信心低。分析師多數偏多，但股價相較 2026 年 2 月至 5 月高點已下跌約 55%，內部人未在低價買進，零售端缺資料。

Divergence flag：無法判定。零售 tilt 資料缺漏，無法確認是否與分析師反向。若之後取得 12 月的 Reddit 或 StockTwits 資料，再重新評估。

## 資料缺口與可信度注意

1. yf 即時來源全數 403，全部數據為 2026-12-03 06:58 UTC 快取。
2. Reddit 與 StockTwits 直連失敗，零售面為空白。StockTwits 需在 session 網路設定中允許 api.stocktwits.com 才能重試。
3. 機構持股總和 103% 為資料異常，已排除。
4. 分析師家數 22（rec_summary）與 21（info）不一致，以 rec_summary 為主。
5. Franklin 的季度變化值 6.02 單位不明，未當作確定數字。
6. 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
