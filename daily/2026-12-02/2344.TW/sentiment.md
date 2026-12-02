# Sentiment — 2344.TW 華邦電 (Winbond) as of 2026-12-02

**注意：** 工具名稱與任務指令不符：`pipeline/tools/yf.py` 沒有 `ratings` 與 `holders` 子命令，改用 `rec_summary` / `recommendations`、`major_holders` / `inst_holders`。Yahoo cookie/crumb 取得失敗，資料可能為快取，且無統一快照日期。

## 資料來源狀態

| 來源 | 狀態 |
|---|---|
| yf rec_summary / recommendations | 可用（快照日期未標示） |
| yf insider | DATA_UNAVAILABLE（回傳空陣列，無法區分「無交易」與「取數失敗」） |
| yf major_holders | 可用（單一快照） |
| yf inst_holders | DATA_UNAVAILABLE（回傳空陣列） |
| Reddit (r/stocks 等) | DATA_UNAVAILABLE（WebFetch 被拒絕） |
| StockTwits | DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中允許） |
| WebSearch（X / 論壇新聞） | 可用，但多為 2026 年 1 至 11 月內容，無 12 月資料 |

## Analyst consensus

Yahoo 0m 期間：8 家分析師，3 strongBuy / 4 buy / 1 hold / 0 sell / 0 strongSell，即 7 買 / 1 持有 / 0 賣。
- 前 1 個月（-1m）：8 家，4 strongBuy / 4 buy / 0 hold / 0 sell，全部偏多。
- 前 2 個月（-2m）：8 家，4 strongBuy / 4 buy，同樣全部偏多。
- 最新期間出現 1 家 hold，但來源未指明是哪家券商，也沒有時間點。

Investing.com 共識頁面（快照時間不一）顯示 6 家分析師、5 買 / 1 持有 / 0 賣，與 Yahoo 家數不同，應視為不同日期或不同樣本。
- 摩根士丹利於 2026 年 3 月降評為 Hold（Investing.com 記載）。
- 摩根大通維持 Buy，目標價 255 TWD（2026 年 6 月）。

目標價（TWD，每股）各來源差異很大：234 / 146 / 141 TWD，各為不同快照。一則 Nasdaq 標題為「目標價上調 73.14% 至 51.51」，單位與基期不明，不採用。
- 近期盤價紀錄：2026/06/05 約 162 TWD（盤中急跌後）；2026/10/19 約 155.5 TWD（月跌約 10%，年初至今約 +88%）；2026/11/16 約 113 TWD（單日跌 9.6%）。
- 不同來源的盤價快照互相矛盾，12 月現價 DATA_UNAVAILABLE。

## Retail social

- Reddit：DATA_UNAVAILABLE（請求被拒）。
- StockTwits：DATA_UNAVAILABLE（DNS 解析失敗，需在網路設定中允許該 host）。
- X / 論壇（WebSearch 結果）：意見分歧明顯。
  - 偏多派認為近期回檔屬於洗盤，AI 與記憶體需求會帶動營運成長。
  - 偏空派認為資金已轉向其他族群，短線缺乏動能。
  - 一篇空方文章（2026 年 1 月）以 2026 年 EPS 約 6 元、2027 年約 4 元推算估值偏高，且作者同時以放空華邦電作為 MU 多單的對鎖。此為舊觀點，時效有限。
- 討論量（buzz volume）：DATA_UNAVAILABLE，無法與歷史基期比較。
- 主要題材：
  - 高雄與台中擴產、製程微縮與長約（公司表示約五成 DRAM 客戶已簽長約）。
  - 設備交期、折舊上升、融資需求與需求反轉後的產能利用率。
  - 2026 年 10 月採購機台約新台幣 17 億元（MarketScreener 記載，屬擴產資本支出，非 12 月事件）。
  - Simply Wall St 預估獲利成長率約 90%/年，2026 年共識 EPS 由 13.80 元上修至 16.13 元。

Retail tilt：mixed（WebSearch 樣本中多空並陳，無可靠量化）。

## Insider activity

Net 6mo：DATA_UNAVAILABLE（`yf insider` 回傳空陣列，無法判定是無申報或取數失敗）。
- 缺少 CEO / CFO 等高階主管交易資料，無法評估內部人情緒。

## Ownership shifts

- 內部人持股比例：28.85%。
- 機構持股比例：24.05%（占浮動股 33.80%）。
- 機構家數：225。
- 機構持股趨勢（多期比較）：DATA_UNAVAILABLE，僅有單一快照；inst_holders 回傳空陣列。
- 內部人持股比例高，屬籌碼相對集中，但單看快照無法判斷近期增減。

## Net sentiment score

- Composite：**bullish（信心低）**。
  - 分析師面：偏多，7/8 買，近兩期無賣出評等，目標價普遍在 140 TWD 以上（來源時點不一）。
  - 散戶面：mixed，無可靠量化樣本，權重受限。
  - 內部人面：DATA_UNAVAILABLE。
  - 盤價：近月大幅震盪（單日 -9.6%），12 月現價未知。
- 信心偏低的原因：Reddit、StockTwits、內部人交易三項主要來源皆缺，分析師快照日期不明，且盤價與目標價來源互相矛盾。
- Divergence flag：**無法判定（DATA_UNAVAILABLE）**。散戶語調無量化基礎，無法確認是否與分析師方向相反。目前僅能看出論壇內部分歧，並未形成明確的散戶偏空共識。

本報告不含交易建議。

SENTIMENT REPORT COMPLETE
