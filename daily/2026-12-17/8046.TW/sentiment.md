# Sentiment — 8046.TW 南電 as of 2026-12-17

資料時點說明: 本報告以 2026-12-17 為基準日。yf 工具的 rec_summary 在多個期間回傳完全相同的數字，疑為快取值，時效性不足。Reddit 與 StockTwits 無法存取(403/阻擋)，改以 WebSearch 取代，PTT/Dcard 近期討論未能取得。

## Analyst consensus

rec_summary(yf 工具，0m 與 -3m 皆相同): 3 strongBuy / 10 buy / 1 hold / 0 sell / 0 strongSell，合計 14 家。
- **Consensus BUY %: 約 92.9%** (strongBuy + buy = 13 / 14)，sell = 0%。
- 平均目標價 (avg price target): DATA_UNAVAILABLE。yf 工具與本次搜尋皆未取得彙整後的平均目標價。
- 網路搜尋可見的個別目標價(非共識，時點不一):
  - 2026-01: 美系外資連升兩級至買進，目標價由 340 元上調至 655 元；另一外資目標價 490 元。
  - 2026-06: 一家外資維持買進，目標價上調至 1,444 元。
  - 2026-09: 一份報告建議待拉回逢低布局，目標價由 1,800 元下修為 1,600 元。
  - 2026-10 初: 本土法人重申買進，目標價由 1,600 元上調至 2,000 元(以 2027 會計年度 EPS 約 45 元、44 倍本益比推算)；美銀(BofA)買進，目標價 2,000 元(以 2027 下半年至 2028 上半年 EPS 之 35 倍推算)。
  - FactSet 共識目標價 1,100 元的報導早於 10 月上修，已過時，不採用。
- 近期評等變動: 無法從 yf 工具取得可驗證的升降評紀錄(recommendations 回傳與 rec_summary 相同的平盤資料)。網路上可見的 2026-01 升評與 2026-10 目標價上修為主要動態。

## Retail social

- Reddit: DATA_UNAVAILABLE (公開 JSON 端點被阻擋)。
- StockTwits: DATA_UNAVAILABLE (被阻擋)。
- PTT: 僅找到一篇 2022-07 的 Stock 版舊文，屬存股角度，參考價值低，不代表現況。
- Dcard: DATA_UNAVAILABLE (搜尋未取得討論串)。
- CMoney 股市爆料同學: 頁面有 8046 即時行情快照(股價 1,215 元、單日 +9.95%)，但快照日期不明，與 12 月新聞所載價位落差極大，無法判定為近期情緒，僅可視為資料時點不一致的證據。
- 聲量(buzz volume): DATA_UNAVAILABLE 量化數字。定性上，搜尋結果中以 IC 載板題材與價格劇烈波動的新聞、法人報告居多，個人散戶貼文的可見度低。
- 語氣傾向: 無可直接引用的散戶貼文樣本，**無法判定散戶多空傾向**。以價格行為作為代理指標，12 月的價格走勢偏弱(見下方)。
- 主要題材(由新聞與法人報告歸納):
  - ABF 載板供需缺口與稼動率接近滿載
  - BT 載板的凍漲風險，對獲利可能形成壓力
  - AI ASIC 與 AI 伺服器需求
  - 崑山廠稼動率提升
  - 預計 2027 年第一季起供應超微 Venice 平台載板
  - 博通擴產帶來的競爭疑慮，報告認為影響相對有限

## Price action context (代理指標，非散戶情緒本身)

- 2026-12-14 報導: 南電自 10 月初歷史高點 1,560 元至盤中約 521 元，跌幅約 66%，當日盤中約 525 元。
- 同報導指出投信自 11 月 16 日起連日賣超，一檔主動式 ETF 於 12 月 3 日全數出清南電持股。
- 注意: 此段資料來自新聞摘要，原文未完整取得，數字應以行情資料再行核對。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。yf insider 工具回傳空陣列，無法計算買賣金額，亦無法列出 CEO/CFO 或其他董監事的交易明細。不得推論為零交易。

## Ownership shifts

- inst_holders(單一快照，時點未標示):
  - insidersPercentHeld: 61.1%
  - institutionsPercentHeld: 16.7%
  - institutionsFloatPercentHeld: 42.9%
  - institutionsCount: 151
- 機構持股趨勢(多期比較): DATA_UNAVAILABLE。
- major_holders: DATA_UNAVAILABLE (工具回傳空陣列)。
- 近期籌碼動向(新聞): 投信 11 月中起連續賣超，屬於機構持股下降的定性證據，但缺乏可量化的持股比例變化。

## Net sentiment score

Composite: **neutral (信心低)**。
- 分析師面偏多: 14 家中 13 家買進或強力買進，但缺乏平均目標價與近期評等變動的可驗證數據。
- 籌碼與價格面偏空: 投信減碼、股價自高點大幅回落。
- 散戶面無法判定: Reddit、StockTwits、Dcard 皆未取得。
- 整體以「分析師偏多、籌碼與價格偏弱」的分歧為主，信心偏低，因共識數據可能過時且缺少散戶樣本。

Divergence flag: **yes**。分析師的買進傾向(約 93%)與投信減碼及股價大幅回落的方向相反。此類分歧值得後續追蹤，但本報告不作交易建議。

資料缺口:
- 平均目標價、yf 最新 rec_summary 的實際時效
- insider 6 個月買賣金額
- major_holders 與機構持股多期趨勢
- 散戶社群(Reddit、StockTwits、Dcard、PTT 近期)原始貼文與聲量

## 摘要表

| 維度 | 判讀 | 來源 |
|---|---|---|
| 分析師買進比例 | 約 92.9%(13/14，sell 0%)，偏多 | yf rec_summary (0m，數字與 -3m 相同，疑為快取) |
| 平均目標價 | DATA_UNAVAILABLE；個別目標價 1,600–2,000 元(2026-10) | yf 無；WebSearch 新聞彙整 (setn、cnyes、udn、technews 等) |
| 近期評等變動 | 2026-01 外資升至買進；2026-10 目標價上修 | WebSearch 新聞；yf recommendations 無變動紀錄 |
| 散戶社群(Reddit/StockTwits) | DATA_UNAVAILABLE(被阻擋) | 無 |
| 散戶社群(PTT/Dcard) | 僅 2022 年舊文；Dcard DATA_UNAVAILABLE | WebSearch (PTT 舊文、CMoney 討論區) |
| 散戶語氣 | 無法判定 | 無可引用樣本 |
| 內部人交易(6 個月) | DATA_UNAVAILABLE(yf insider 空陣列) | yf insider |
| 機構持股比例 | 機構 16.7%、內部人 61.1%、機構家數 151(單一快照) | yf inst_holders |
| 機構持股趨勢 | DATA_UNAVAILABLE；投信自 11 月中起連續賣超 | yf 無；WebSearch 新聞 (LTN，2026-12-14) |
| 價格行為代理 | 自高點 1,560 元跌至盤中約 521 元(約 -66%) | WebSearch 新聞 (LTN，2026-12-14) |
| 綜合情緒 | 中性，信心低；分析師偏多與籌碼偏空分歧 | 本報告綜合判斷 |
| 分歧旗標 | yes | 分析師 vs 投信與價格面 |

SENTIMENT REPORT COMPLETE
