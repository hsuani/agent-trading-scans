# Sentiment — SMCI as of 2026-12-19

## 資料品質說明
- yf 工具：Yahoo cookie/crumb 取得失敗，proxy 對 Yahoo 多個 host 回 403，但工具仍回傳數值；`recommendations` 與 `rec_summary` 回傳相同的彙總數字，**沒有逐家券商的評等變動歷史**。
- Reddit（r/wallstreetbets、r/stocks）WebFetch 被擋（無法存取 reddit.com），改用 WebSearch 間接取得資料。
- 零售情緒搜尋未找到 2026-12 月的實際討論；最新可用的零售讀數為 2026-08 初（StockTwits）。零售面為「低可信度」。

## Analyst consensus
目前 18 家覆蓋：**4 buy（含 strongBuy 2）/ 11 hold / 3 sell（含 strongSell 1）**，買進占 22%、持有 61%、賣出 17%。
- 與約兩個月前相比（19 家：5 buy / 11 hold / 3 sell），buy 由 5 減為 4，hold 與 sell 不變，覆蓋家數由 19 降為 18。
- 網路彙整的近期動態（日期多不明確，未經 yf 交叉驗證）：
  - GF Securities 升評為 Buy，目標價 $48。
  - Citigroup 目標價由 $39 上調至 $45，維持 Neutral。
  - Susquehanna 評 Negative，目標價 $18。
  - Bank of America 評 Underperform，目標價 $39。
  - 2026-12-17 一篇文章引述的共識目標價為 $43.60。
- 較早紀錄：2026-04-28 平均一年目標價為 $35.10（區間 $15.15–$60.90），已過時。

## Retail social
- **Reddit**：無法直接讀取。WebSearch 找到的最近可用資料為 2026-03 下旬：Reddit 情緒分數由 2026-02-28 的 82（非常看多）跌至 03-21 的 12，起因是聯邦檢方起訴共同創辦人 Yih-Shyan Liaw 涉嫌將 Nvidia AI 晶片轉往中國。r/wallstreetbets 另有一則反向貼文（150 upvotes / 126 comments）主張起訴是利多，使該板短暫回到 78。2026-05-08 有文章指 r/investing 情緒偏空。
- **StockTwits**：最近可用讀數為 2026-08-12，零售情緒由「bullish」升至「extremely bullish」，討論量升至「extremely high」，當時盤前一度上漲約 10%（財報後）。2026-07-22 情緒由 bearish 轉為 bullish。12 月沒有可引用的讀數。
- **X / 新聞**：未找到可靠的 2026-12 月社群貼文。
- **聲量**：無法量化與常態比較。以 StockTwits 最近的標示，8 月聲量為「extremely high」，之後無資料。
- **零售傾向**：無法判定 2026-12 月的實際方向。最近兩個可得讀數分別是 3 月偏空、8 月偏多，過去半年零售情緒振幅很大。
- **主要主題**（依出現頻率排序）：
  1. 法律與出口管制風險：Liaw 起訴案（3 月）、11-12 美國司法部晶片走私調查傳聞後股價重挫（約 -11%）、股東集體訴訟。
  2. 獲利能力與毛利率：有人指 AI 伺服器毛利率下滑、年增率疲弱。
  3. 積壓訂單與軋空（short squeeze）題材：Q4 初步更新後「$60B backlog」引發軋空討論。
  4. 估值爭議：StockTwits 有標題稱其為「最被低估的 AI 股」，同時承認有降評。
  5. 下一個催化劑：2026 年 12 月季財報（2 月初公布）需達營收 $19.5B–$21.5B、毛利率 11.8% 以上、營業現金流為正。

## Insider activity
6 個月窗口：2026-06-19 至 2026-12-19。金額單位 USD M。

| 日期 | 申報人 | 職位 | 性質 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-09-04 | Charles Liang（CEO）及 Sara Liu Liang（10% 大股東） | CEO / 10%+ 股東 | 賣出 @ $36.60–40.00 | 200,000 | -7.72（同一筆交易雙重申報，計一次） |
| 2026-11-06 | Scott Angel | 董事 | 買入 @ $29.12 | 1,715 | +0.05 |

- **6 個月淨額：約 +$0.05M 買入 / -$7.72M 賣出，淨賣出約 $7.67M。** 只計有價格的公開市場交易。
- 窗口內另有多筆無價格欄位（Value = null）的申報，日期集中在 06-17、06-30、07-01、08-10、08-17、11-10、11-17，涉及 CEO、CFO（David Weigand）、董事與其他經理人，股數 1,000–19,725 股不等。這類多半是獎勵股歸屬或代扣稅，性質未明，本報告不計入淨額，建議以 Form 4 確認。
- **注意**：2026-05-26 CEO 與 10% 大股東各有 340,000 股的「stock gift」（價格 0），不列入買賣。
- **歷史背景（窗口外）**：2025 年 CEO 有數筆大額賣出（2025-06-18 $13.5M、2025-07-28 $12.0M，各 300,000 股與 200,000 股）。2025 年 9 月 CFO 亦有賣出。2026-02-27 有 CEO 之 20,980 股選擇權行權（$88,850，行權價 $4.24）。
- 結論：近 6 個月內部人以賣出為主，且集中在 CEO 一人的一筆大額交易；僅董事 Scott Angel 有一筆小額公開市場買入。

## Ownership shifts
- 內部人持股比例：12.6%。
- 機構持股比例：67.9%（占流通股 77.7%），機構數 1,266 家。
- 工具只給單一時點快照，**無歷史序列，無法判定機構集中度的趨勢方向**。

## Net sentiment score
- **分析師面：中性偏空（信心中等）**。持有占多數（61%），買入 22% 對賣出 17%，窗口內買入 5 降為 4；降評與目標價調整分歧。
- **內部人面：偏空（信心中等）**。CEO 與大股東一筆約 $7.7M 的賣出是窗口內最大的公開市場交易，僅一筆小額董事買入。
- **零售面：無法判定（信心低）**。12 月無可引用讀數，最近的 8 月讀數偏多，3 月偏空。
- **綜合：中性（信心低）**。主要依據為分析師與內部人面的偏空傾向，零售面缺少當期資料無法抵銷或加強。

**背離旗標：無法判定。** 分析師傾向（中性偏空）與內部人傾向（偏空）方向一致；零售傾向缺少 2026-12 月的實際讀數，無法判斷是否與分析師背離。若取得 12 月的 StockTwits 或 Reddit 讀數，再重新評估此旗標。

## 來源（WebSearch 彙整，僅供參考）
- https://www.tikr.com/blog/super-micro-is-still-down-13-this-year-is-it-time-to-sell-or-load-up
- https://247wallst.com/investing/2026/03/27/reddit-sentiment-on-smci-collapsed-from-82-to-12-in-three-weeks-as-legal-crisis-deepens/
- https://stocktwits.com/news-articles/markets/equity/super-micro-computer-retail-traders-look-past-near-term-weakness-to-stay-bullish/chr1qg1RdPm
- https://www.barchart.com/story/news/2648509/supermicro-stock-jumps-on-wall-street-upgrade-the-real-test-is-still-ahead

SENTIMENT REPORT COMPLETE
