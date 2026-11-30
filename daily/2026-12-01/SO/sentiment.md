# Sentiment — SO as of 2026-12-01

資料時點：2026-12-01。所有資料以此日期為上限；晚於此日期的資訊一律視為未知。
資料來源狀態：yf 即時 feed 在本沙箱無法連線，全部數據取自 repo 快取 `prices/yf/SO.json`（_refreshed_at 2026-11-30T19:01:48 UTC，_misses 為空）。Reddit、StockTwits 與財經網站依指示未存取，零售社群欄位為 DATA_UNAVAILABLE。

## 分析師共識

| 評等 | 家數 | 3 個月前 (-3m) | 1 個月前 (-1m) | 本期 (0m) |
|---|---|---|---|---|
| Strong Buy | 1 | 1 | 1 | 1 |
| Buy | 7 | 6 | 7 | 7 |
| Hold | 12 | 13 | 13 | 12 |
| Sell | 2 | 2 | 2 | 2 |
| Strong Sell | 1 | 1 | 1 | 1 |
| 合計 | 23 | 23 | 24 | 23 |

- 目前分布：8 買進（含 Strong Buy）/ 12 持有 / 3 賣出（含 Strong Sell）。
- 3 個月趨勢：買進側由 7 增至 8，持有由 13 減至 12，屬小幅偏多漂移。
- 共識評等 `recommendationKey`：hold。
- 目標價（yf info）：平均 97.23 USD、最高 115.00 USD、最低 74.00 USD；以快取現價 94.36 USD 計，平均目標價約有 3.0% 上行空間。
- 注意：yf info 的 `numberOfAnalystOpinions` 為 20，與評等分布加總 23 不一致，原因未知，兩者皆列出。
- 評等變動：yf feed 只提供彙總家數，沒有逐家的升降評等紀錄，因此無法列出具體 upgrade/downgrade。
- 網路搜尋的二手摘要（未在 yf 中核實，權重低）：Evercore ISI 於 2026-03-05 升至 Outperform；KeyBanc 於 2026-03-04 調整為 Sector Weight；Mizuho 於 2026-07-31 維持 Buy，目標價 106 USD；Morgan Stanley 於 2026-08-21 維持 Underweight，目標價 89 USD。
- 另一份 Investing.com 摘要顯示近三個月為 7 買 / 14 持有 / 3 賣，與 yf 分布略有差異，視為來源差異。

## 機構與內部人流向

**機構持股（yf major_holders / inst_holders，報告期 2026-09-30）**
- 機構持股比例約 73.6%，機構數 2,793 家；內部人持股僅約 0.095%。
- 前幾大持有人（股數、占比、季變化）：

| 機構 | 持股 (M 股) | 占比 | 季變化 |
|---|---|---|---|
| BlackRock | 97.4 | 8.36% | +4.71% |
| Vanguard Capital Management | 74.5 | 6.40% | +1.19% |
| State Street | 68.4 | 5.88% | +5.60% |
| Capital World Investors | 61.3 | 5.27% | -1.90% |
| T. Rowe Price | 38.4 | 3.30% | -17.33% |
| JPMorgan Chase | 33.0 | 2.84% | +0.74% |

- 解讀：前五大中多數增持，T. Rowe Price 大幅減持，為最明顯的負向流向；整體集中度穩定，無明顯籌碼鬆動跡象。

**內部人交易（yf insider，2026-06-01 至 2026-12-01）**

| 項目 | 數值 |
|---|---|
| 買進 | 0 筆 / 0 USD |
| 賣出 | 11 筆（含 1 筆無金額紀錄）/ 約 1.18 M USD |

- 主要交易人（皆為 Officer，皆為賣出）：
  - SPAINHOUR STERLING A. JR.：2 筆，合計 6,666 股，約 0.62 M USD（2026-08-06 約 94.02 USD；2026-11-06 約 91.81 USD）。
  - SENA PETER P III：2026-09-03 賣出 4,266 股，約 0.38 M USD（約 88.59 USD）；另有 2026-06-26 一筆 712 股的紀錄但無金額，性質不明。
  - KIM MATTHEW M.：7 筆，合計 2,000 股，約 0.18 M USD，多為每月小額 100 股的賣出。
- 解讀：淨賣出金額小（約 1.2 M USD，占總市值極低），且多為例行或小額性質；2 年內 134 筆紀錄中未見內部人買進，屬偏中性偏弱的訊號，但規模不大。

## 零售社群情緒

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（依指示未存取，沙箱封鎖）。
- StockTwits：DATA_UNAVAILABLE（依指示未存取）。
- X / 網路聊天：WebSearch 兩次查詢均未找到 2026 年 11 月的散戶討論串或 X 貼文，僅有行情頁與情緒追蹤站。
- 次要參考（TipRanks 平台數據，只代表該站使用者）：Investor Sentiment 標示為 Very Positive。此指標不代表 Reddit 或 X 的散戶語氣，權重低。
- Zacks 等級為 #3（Hold），認為宜等待較佳進場點。
- 近期事件：WebSearch 摘要提到 2026-11-12 SO 承銷發行 1.75B USD 的 Series A equity units，以及 ESOP 5,000,000 股的 shelf 註冊。這屬於潛在股本稀釋事件，為未核實的二手資訊。
- 主題：無法從可靠來源歸納散戶主題。可觀察的敘事主要是公用事業估值、近期財報（2026-11-05 Q3）後的評等調整，以及股權發行。

## 淨情緒評分

- 分析師面：偏中性，略偏多。8 買 / 12 持有 / 3 賣，買進側三個月小幅增加，平均目標價約高於現價 3%。
- 內部人面：偏弱但規模小。6 個月淨賣出約 1.18 M USD，無買進紀錄。
- 機構面：中性偏多。多數前大股東增持，T. Rowe Price 明顯減持。
- 零售面：DATA_UNAVAILABLE，無法評分。
- 綜合：**中性（neutral）**，信心度低到中。主要受限於零售社群資料缺失，且分析師分布以 Hold 為主。

**背離旗標：無法判定（no）。** 因零售語氣資料缺失，無法確認零售傾向是否與分析師傾向相反。在補上 Reddit/StockTwits 資料前，不宜下背離結論。

SENTIMENT REPORT COMPLETE
