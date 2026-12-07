# Sentiment — TLN as of 2026-12-08

**注意：** Reddit 與 StockTwits 皆無法取得，搜尋結果也沒有 2026 年 12 月的資料，故本報告以分析師評等與內部人交易為主，散戶面為空白。

## Analyst consensus

資料來源為 yfinance 的 rec_summary（共 20 位分析師）。

| 評等 | 人數 |
|---|---|
| Strong Buy | 6 |
| Buy | 12 |
| Hold | 2 |
| Sell | 0 |
| Strong Sell | 0 |

合計 20 位，其中 18 位（90%）為 Buy 以上，沒有 Sell。

近三個月趨勢：Buy 由 9 增至 12（+3），Strong Buy 維持 6，Hold 維持 2。這表示近期的變化是評等上調或新增 Buy 評等，但 yfinance 工具無法顯示個別券商名稱與日期。

個別券商動作（僅出現在搜尋摘要，日期無法確認，不宜當作既定事實）：
- Barclays：Overweight，目標價由 $408 調至 $411（2026-05-19 前後）。
- Goldman Sachs：Buy（2026-06-18 前後）。
- JP Morgan：Overweight（2026-03-19 前後）。
- Wells Fargo：目標價 $501（2026-08-06 前後）。
- TipRanks 平均目標價約 $437（日期不明）。

以最近內部人成交價約 $372–381（2026-12-01）估算，平均目標價隱含約 15–17% 上行空間。此為粗估，目標價日期不一。

數據衝突：MarketBeat 彙總顯示 14 Buy、0 Hold、0 Sell，與 yfinance 的 20 位不同，可能是統計口徑或時點差異。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks）**：抓取被拒，無樣本可引用。資料缺口。
- **StockTwits**：api.stocktwits.com 無法解析（DNS 失敗）。資料缺口。
- **X / 新聞**：搜尋只找到 2026 年 6 至 9 月的快照，沒有 12 月資料。散戶傾向無法判定。
- **Buzz 量**：無法量化，無法與平常水準比較。
- **Themes**：無可靠樣本，不列舉主題。搜尋結果中唯一可見的敘事是 2026-06 附近的「resale-share overhang（轉售股份壓力）與估值疑慮」，來自一則 6 月下旬的降評摘要，時效性存疑。

## Insider activity

視窗為 2026-06-08 至 2026-12-08，資料來自 yfinance insider 工具（金額單位為 USD）。

| 日期 | 內部人 | 職位 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-12-01 | Lebsack Dale E Jr. | Officer | 賣出 | 15,000 | 5.62 |
| 2026-12-01 | Wright Andrew M. | Officer | 賣出 | 15,000 | 5.66 |
| 2026-11-23 | Plagens Anthony J. | Officer | 賣出 | 1,874 | 0.69 |
| 2026-11-23 | Muller Cole | CFO | 贈與 | 7,445 | 0 |
| 2026-11-17 | Berryman Brad | COO | 賣出 | 56,091 | 19.83 |
| 2026-11-17 | Casulli Edward T. | Officer | 賣出 | 3,602 | 1.28 |
| 2026-11-11 | Casulli Edward T. | Officer | 賣出 | 3,303 | 1.26 |
| 2026-11-11 | Casulli Edward T. | Officer | 贈與 | 300 | 0 |
| 2026-07-15 | Nutt Terry L. | President | 未揭露（無金額） | 8,312 | n/a |
| 2026-06-15 | Abbas Gizman I. | Director | 賣出 | 2,600 | 0.99 |

加總結果：
- 買進：0（6 個月內無公開市場買入）。
- 賣出：約 $35.3M（97,470 股），其中 COO Berryman 一人約 $19.8M。
- 贈與：7,745 股，無金額。
- CEO McFarland 與 CFO Muller 在視窗內無公開市場賣出（Muller 僅有贈與）。

Notable：
- Berryman（COO），2026-11-17，賣出 56,091 股，約 $19.8M，為最大單筆。
- Lebsack（Officer）與 Wright（Officer），2026-12-01，各賣出 15,000 股，約 $5.6M。
- 年底前的 11 月中至 12 月初出現賣出群聚。工具資料無法判斷是否為 10b5-1 計畫，此點需另行確認。
- 2026-05-22 有大量無金額申報（多為 RSU 或授予性質），在 6 個月視窗之外，已排除。
- 2025 年 Rubric Capital（10% 以上持有人）大量賣出，超出視窗，僅作背景。

## Ownership shifts

- 內部人持股：1.31%。
- 機構持股（yfinance 數值 113.96%，機構數 811）：百分比超過 100%，屬資料異常（疑似重複計算或比例欄位錯誤），不採用。
- 只有單一快照，無法判定機構集中度的趨勢。建議以 13F 季度資料另行核對。

## Net sentiment score

- **分析師面**：偏多（90% Buy 以上，0 Sell，近三個月 Buy 增加）。信心：中。扣分因素是各家目標價與評等日期不一。
- **內部人面**：偏空（6 個月淨賣約 $35.3M，零買入，11 至 12 月賣出集中）。信心：中。扣分因素是部分賣出可能屬既定計畫，無法確認。
- **散戶面**：無資料。信心：無。
- **綜合判斷**：中性（信心：低）。分析師偏多與內部人偏空方向相反，但缺乏散戶面資料，無法完整交叉驗證。

**Divergence flag：部分是。** 分析師（偏多）與內部人（偏空）方向相反，值得留意。散戶與分析師的背離無法判定，因為散戶資料缺失。

SENTIMENT REPORT COMPLETE
