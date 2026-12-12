# Sentiment — 6830.TW (汎銓科技) as of 2026-12-13

資料來源限制：Yahoo Finance 相關主機於本次 session 被代理回 403，`yf` 工具回傳的分析師與內部人資料幾乎為空，部分數值可能來自 repo cache。Reddit 與 StockTwits 無法連線（StockTwits 主機無法解析），散戶社群層面以 WebSearch 的新聞與論壇摘要為主，未取得原始貼文樣本。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| Strong Buy | 1 | 來源：`yf rec_summary` 0m 期 |
| Buy | 0 | |
| Hold | 0 | |
| Sell | 0 | |
| Strong Sell | 0 | |
| 分析師目標價 | DATA_UNAVAILABLE | 無 |

結論：樣本僅 1 位分析師，且為 Strong Buy。覆蓋度極低，無法代表市場共識。`yf recommendations` 僅回傳當期快照，沒有歷史評等升降級紀錄，因此近期 upgrade / downgrade 與目標價變動皆為 DATA_UNAVAILABLE。WebSearch 也未找到券商評等或目標價報導。

## Institutional ownership & flow

| 指標 | 數值 |
|---|---|
| 內部人持股比例 (insidersPercentHeld) | 21.21% |
| 機構持股比例 (institutionsPercentHeld) | 9.72% |
| 機構持股占流通股比例 (institutionsFloatPercentHeld) | 12.34% |
| 機構家數 (institutionsCount) | 9 |

- 機構持股占比僅約一成，且家數少，代表法人覆蓋薄弱。
- 內部人持股超過兩成，股權集中度高，流通股相對有限，是股價波動大的結構性因素之一。
- `inst_holders` 未回傳明細，因此機構買賣的季度趨勢（加碼或減碼）為 DATA_UNAVAILABLE。
- 新聞提及公司有現金增資相關公告（2026 年現金增資認股基準日），增資稀釋與認購方向會直接影響股權結構，但本次未取得認購對象資料。

## Insider transactions

`yf insider` 回傳空陣列。依此工具的資料，過去 6 個月內部人申報交易為無紀錄。

- Net 6mo：$0 買 / $0 賣（工具無資料，非確認為零交易，建議以 MOPS 內部人持股申報核對）。
- Notable：無。

## Retail / social sentiment

- Reddit（r/wallstreetbets、r/stocks）：WebFetch 被拒絕，DATA_UNAVAILABLE。
- StockTwits：主機無法解析，DATA_UNAVAILABLE。需在 session 網路設定中允許 `api.stocktwits.com` 才能取得。
- PTT / Dcard / 股市論壇：本次未檢索。
- 新聞與財經網站摘要（WebSearch）：

  - 基本面面向：統計狗顯示 ROE 約 0.56%、ROA 約 0.62%，本益比極高且多數月份無法計算，股價淨值比約 9 倍，財務體質通過排除地雷股檢查的比例僅 33%。
  - 題材面向：矽光子（Silicon Photonics）與 CPO 測試分析需求、AI 晶片測試題材，為近期主要討論焦點。
  - 價格面向：2026 年 3 月曾被證交所列為注意股；多筆快照顯示短期大漲後回檔，波動劇烈。
  - 來源之間的價格快照互有出入（例如 NT$356 單日跌約 5%，另一快照 NT$398.5 單日漲 9.93%），日期標示也不一致，本報告不採用單點價格。

- 數量：無法量化提及次數，相對一般水準為 DATA_UNAVAILABLE。

### 主要題材（依新聞出現頻率）
1. 矽光子 / CPO 業務加速商業化，被視為成長敘事。
2. 現金增資與股權稀釋疑慮。
3. 獲利薄弱與高估值，基本面質疑。
4. 短期股價大幅波動與注意股處置。

## Divergence flags

- 分析師面：僅 1 位 Strong Buy，樣本太小，無實質方向性。
- 零售面：從新聞與題材看，偏向題材驅動的正向敘事（矽光子、AI 測試），但社群原文無法驗證。
- 基本面 / 估值面：ROE 接近零、本益比極端、財務體質評分偏弱，與題材敘事相互矛盾。
- divergence flag：**部分成立（有限資料）**。零售題材敘事偏多，與基本面弱勢及極少數分析師評等之間存在張力，但因社群與分析師樣本均不足，無法確認為典型的散戶與法人反向訊號。

## Summary table

| 面向 | 判讀 | 信心 | 依據 |
|---|---|---|---|
| 分析師共識 | 偏多（樣本 1 人） | 低 | 1 Strong Buy，無 Hold / Sell |
| 機構籌碼 | 中性偏弱 | 低 | 機構持股 9.72%，9 家；無流向資料 |
| 內部人交易 | 無資料 | 低 | `yf insider` 空陣列 |
| 散戶社群 | 題材偏多，無量化 | 低 | Reddit / StockTwits 不可取得，僅新聞摘要 |
| 綜合 Net sentiment | 中性（偏多題材，基本面偏弱） | 低 | 資料覆蓋不足 |
| Divergence flag | 部分成立 | 低 | 題材敘事 vs 弱基本面 / 極少評等 |

## Data gaps
- Reddit、StockTwits：無法連線，需 session 網路放行。
- Yahoo Finance 相關主機 403：analyst 目標價、評等歷史、insider 明細、機構持股明細皆可能不完整。
- 新聞內的股價與日期快照互相矛盾，未作為判斷依據。

SENTIMENT REPORT COMPLETE
