# Sentiment — 8046.TW (南亞電路板 Nan Ya PCB) as of 2026-12-04

Sector: tw_ic_substrate（ABF / BT 載板）。價格單位 TWD；營收單位 億 TWD。

## Analyst consensus

yf `rec_summary`（14 家）：Strong Buy 3 / Buy 10 / Hold 1 / Sell 0 / Strong Sell 0，即 13 買進、1 持有、0 賣出。

注意：yf 回傳的 0m、-1m、-2m 三期數字完全相同，無法判斷是否為最新快照，也無法據此得出評等趨勢。yf 的 cookie/crumb 取得失敗，快取時間未知。

網路搜尋可見的評等與目標價（依來源，未逐一核對原始報告）：

| 日期 | 機構 | 評等 | 目標價 (TWD) | 備註 |
|---|---|---|---|---|
| 2025-08 | 高盛 | 買進 | 280 | 由 125 上修 |
| 2025-11 | 高盛 | — | 340 | 由 330 上修 |
| 2025-11 | 大和 | — | 328 | 由 210 上修 |
| 2026-初（約二月） | 美系外資 | 買進（連升兩級） | 655 | 由 340 上修 |
| 2026-06-23 | 外資 | 買進 | 1,444 | 由 1,222 上修 |
| 2026-07-14 | 外資 | 買進 | 2,444 | 由 1,444 上修；預估 2026–2028 EPS 上調 20%–42% |
| 2026-09 | 某券商 | 正向 | 1,615 | 由 1,480 上修 |
| 未標日期 | 美系外資 | 加碼 | 1,550 | 由 1,275 上修 |
| 未標日期 | 高盛 | 首選 | 2,310 | 由 1,115 上修；日期不明，與 2,444 是否同一券商無法確認 |

- 近期動向：目標價在 2026 年多次上修，理由集中於 ABF 載板缺貨與漲價（外資估 2026 年 BT 與 ABF 價格漲幅分別超過 70% 與 50%）。
- 搜尋結果提到 Investing.com 平均目標價約 1,756 TWD、區間約 1,100–2,700 TWD，但快照日期不明。
- 評估值：Simply Wall St 認為股價相對同業偏貴（前瞻 P/S 約 2.6x，同業約 0.7x，公允值約 1x）。
- 2026-12 的新增評等變化：DATA_UNAVAILABLE（未找到 11–12 月的升降評與目標價變動的可靠來源）。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 遭拒（"unable to fetch from www.reddit.com"），無法取得貼文、分數、留言數。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com DNS 解析失敗，host 不在本次 session 允許的網域內。需在 session 網路設定允許該網域後才能重試。
- PTT 股板 / Dcard 股票版：搜尋未找到相關討論串，DATA_UNAVAILABLE。
- 提醒性聲量：無法量化 mention count，無法與歷史基準比較，DATA_UNAVAILABLE。
- X 與新聞：WebSearch 找到的主要是新聞與券商報告，不是散戶貼文，因此不能代表散戶情緒。

Themes（僅從新聞報導歸納，非散戶原文）：
- 正面：ABF / BT 載板供給短缺、漲價、AI 伺服器需求、Q3 營收創歷史第三高（163.78 億 TWD，季增 20.65%、年增 49.34%）、10 月營收 62.88 億 TWD 刷新歷史新高。
- 負面：股價自 7 月高點 1,415 TWD 附近回落，1.5 個月內最大跌幅近 64%；9 月初因 BT 載板調漲放緩傳聞一度跌停；估值偏高；若終端需求不如預期或擴產造成價格壓力，後市風險增加。
- 近期價格：11 月 30 日盤中 779 TWD（+9.26%），12 月 1 日盤中漲停 821 TWD，站上 800 TWD。此為新聞報導數字，未與交易所資料核對。

Retail tilt: DATA_UNAVAILABLE（僅有新聞面，無散戶面）。

## Insider activity

yf `insider`：回傳空陣列。Yahoo 對台股內部人申報資料通常不完整，此空值不能視為「無內部人交易」。

Net 6mo: DATA_UNAVAILABLE（台灣內部人申報應以公開資訊觀測站 MOPS 為準，本次未取得）。
Notable: DATA_UNAVAILABLE（無法辨識 CEO / CFO 或其他人員的買賣）。

## Ownership shifts

yf `major_holders`（快照，無日期）：
- insidersPercentHeld：61.14%（可能包含母公司或大股東，Yahoo 分類口徑需自行確認）
- institutionsPercentHeld：16.19%
- institutionsFloatPercentHeld：41.66%
- institutionsCount：144

機構持股趨勢（季度變化）：DATA_UNAVAILABLE，yf 只回傳單一快照。

## Net sentiment score

Composite: **偏多（bullish），信心度低（low）**。

理由：
- 分析師面偏多且一致：14 家中 13 家買進 / 持有，0 家賣出，目標價在 2026 年多次上修。信心度中等，因 yf 快照日期不明，且搜尋到的目標價來源彼此不一致。
- 基本面新聞偏多：營收創高、載板漲價。
- 散戶面、內部人面全部 DATA_UNAVAILABLE，無法驗證。
- 股價自高點大幅回檔後反彈，波動大，情緒可能快速反轉，因此信心度不高。

Divergence flag: **無法判定（DATA_UNAVAILABLE）**。缺少散戶 tilt，無法確認散戶是否與分析師相反。

資料缺口摘要：
1. Reddit、StockTwits、PTT、Dcard 全部不可用。
2. 內部人交易資料為空，需 MOPS 補充。
3. yf 評等數字在各期重複，快照日期不明。
4. 搜尋來源的股價與目標價有時間與口徑不一致的情況，需以交易所與原始券商報告核對。

## 資料來源

- yf 工具：`recommendations`、`rec_summary`、`insider`、`major_holders`（8046.TW）
- WebSearch 新聞與估值來源：pocket.tw 基本介紹、simplywall.st 估值頁、Investing.com 共識頁、technews.tw（2026-06-23、2026-07-14 報導）、money.udn.com、ltn.com.tw（12-01 漲停報導）、wantrich.chinatimes.com（2026-11-30 報導）

SENTIMENT REPORT COMPLETE
