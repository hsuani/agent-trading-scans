# Sentiment — 2344.TW (華邦電) as of 2026-12-25

資料可用性總覽: Yahoo 相關端點多數被 proxy 擋下 (403), Reddit 無法存取, StockTwits 依任務限制未查詢, 12 月的散戶討論找不到。以下每個區塊都標明來源與缺口。

## Analyst consensus

| 來源 | Strong Buy | Buy | Hold | Sell | Strong Sell | 備註 |
|---|---|---|---|---|---|---|
| pipeline/tools/yf rec_summary (期間 0m) | 3 | 4 | 1 | 0 | 0 | 共 8 家; Yahoo 連線失敗, 疑為快取, 日期未確認 |
| Investing.com 彙整 (WebSearch) | — | 5 | 1 | 0 | — | 快照日期不一, 最新評等動作為 JPMorgan 7 月 |

兩來源買進家數不一致 (yf 合計 7 Buy, Investing 5 Buy), 原因未查明, 以區間 5–7 Buy / 1 Hold / 0 Sell 理解。

**近期評等與目標價變化:**
- JPMorgan: 2026-06-15 目標價由 NT$173 升至 NT$255; 2026-07-15 再升至 NT$360, 維持 Buy。
- Morgan Stanley: 2026-03-19 評等降為 Hold, 目標價由 NT$155 降至 NT$140。
- yf 近四期趨勢: Strong Buy 由 4 降至 3, Hold 由 0 升至 1 (最近一個月), 屬小幅轉向保守, 樣本只有 8 家。
- 平均目標價: Investing.com 區間 NT$192–234 (依地區版本不同), 最高 NT$360, 最低約 NT$121。另有一筆 Fintel/Nasdaq 數字 NT$97.54, 明顯較舊, 不採用。
- 缺口: 7 月之後無可查到的評等動作; 無 12 月的評等資料。

## Retail social

- **Reddit**: 無法存取 (WebFetch 回報 unable to fetch from www.reddit.com), 未重試。r/stocks 與 r/wallstreetbets 的 2344 討論無資料。
- **StockTwits**: 依任務規定不對金融網站做 WebFetch, 未查詢。
- **PTT / 社群新聞搜尋 (WebSearch)**: 只找到 2026 年 1 月至 6 月的討論, 12 月無資料。
  - 4 月多方文章 (記憶體 AI 需求會帶動成長, 回檔視為洗盤): 原 PO 表態加碼, 回應多保留甚至反對, 有人認為資金已轉向 CPO、ABF 等題材。
  - 1 月至 4 月空方長文 (DDR4 報價可能 2026 下半年轉弱, 長鑫與力積電擴產): 作者於 4 月中已大部分回補, 並提到散戶籌碼增加。
  - 6 月散戶留言: 記憶體股大漲時華邦電未跟漲停, 對其信心不足, 以「華崩電」自嘲。
- **媒體與基本面語氣 (非散戶, 但影響討論)**: 11 月營收 NT$305.2億 (年增約 254%), 1–11 月累計 NT$2,403.08億 (年增約 201.8%); 第三季營收 NT$823.31億 (年增約 278.2%), 毛利率 70.6%, 單季 EPS NT$7.58。一篇展望文章預估 2027 年 EPS 約 NT$45 並稱本益比約 2 倍, 但其股價基準與其他快照 (NT$139–171, 彼此衝突) 無法對齊, 只當作單一樂觀估計。
- **Themes (可查到的)**: DRAM 供給緊俏與 AI 需求; DDR4 報價循環與中國產能 (長鑫、力積電) 風險; 籌碼與跟漲落後於記憶體同業; 高毛利可持續性。
- **Tilt**: 12 月無散戶樣本, 可查到的 2026 上半年散戶為偏空至分歧; 基本面新聞偏多。

**Buzz volume**: 無法量化。12 月的搜尋與社群資料皆找不到, 不能判斷相對於典型水準的高低。

## Insider activity

Net 6mo: 無法判定 (DATA_UNAVAILABLE)。yf insider 回傳空陣列, 但同批 Yahoo 端點皆連線失敗, 空陣列不能當成「無內部人交易」。台灣董監事持股申報 (MOPS) 也未能存取。

Notable: 無資料。

## Ownership shifts

- insidersPercentHeld: 28.85% (yf major_holders)
- institutionsPercentHeld: 23.29%; institutionsFloatPercentHeld: 32.73%
- institutionsCount: 233
- 趨勢: 單一快照, 無歷史比較, 無法判斷集中度是增加或減少。

## Net sentiment score

**Composite: bullish (信心: 低)**

依據:
- 分析師面偏多: 0 Sell, 多數 Buy, JPMorgan 上調目標價至 NT$360; 但 Morgan Stanley 3 月降評至 Hold, yf 近期 Hold 家數增加, 有保守轉向跡象。
- 基本面新聞強勁 (營收年增兩到三倍, 毛利率 70% 上下), 但這是媒體與公司公布的數字, 不是情緒指標。
- 散戶面無 12 月資料, 上半年樣本偏空至分歧, 資料缺口大。
- 內部人交易與 StockTwits 皆無資料, 無法驗證內部人方向。

信心偏低的原因: 散戶與內部人兩大區塊缺資料, 分析師數字來源之間不一致, 股價快照互相衝突, 無法確認估值是否仍合理。

**Divergence flag: 無法判定 (leaning no)**
- 分析師面偏多, 可查到的散戶 (上半年) 偏空至分歧, 方向上有潛在背離, 但樣本時間不同 (散戶為 1–6 月, 分析師為 6–7 月與 yf 快照), 不能當成同期背離。
- 12 月散戶資料缺失, 無法確認目前是否背離, 因此標示為無法判定而非 no。

## 資料缺口與待補項目
1. 12 月 Reddit / PTT / StockTwits 散戶討論 (本次不可得)
2. 台灣董監事申報 (MOPS) 與 yf insider 的 6 個月淨買賣金額
3. 最新股價 (來源之間差距過大, 未採用任何一個作為現價)
4. Yahoo 端點恢復後重跑 yf rec_summary, 核對 yf 與 Investing.com 的買進家數差異
5. 7 月之後的分析師評等變動

SENTIMENT REPORT COMPLETE
