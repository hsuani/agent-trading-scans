# Sentiment — 8299.TWO (群聯 Phison) as of 2026-11-29

資料來源狀態: Reddit、StockTwits 依指示未抓取 (沙箱代理封鎖)，屬 DATA_UNAVAILABLE。yf 工具為 cache 回填 (source: cache，屬正常)。yf 的 `ratings` / `holders` 子指令不存在，改用 `rec_summary`、`recommendations`、`major_holders`、`inst_holders`、`insider`。

## Analyst consensus

rec_summary 最新期 (0m) 分布 (家數):

| 評等 | 0m (最新) | -1m | -2m | -3m |
|---|---|---|---|---|
| Strong Buy | 4 | 4 | 4 | 4 |
| Buy | 7 | 7 | 7 | 7 |
| Hold | 0 | 1 | 1 | 1 |
| Sell | 2 | 1 | 1 | 1 |
| Strong Sell | 0 | 0 | 0 | 0 |

最新共 13 家: 11 買進 (含 Strong Buy) / 0 中立 / 2 賣出。相較前一期 (-1m)，Hold 由 1 家降為 0、Sell 由 1 家增為 2，等同多一家轉為賣方評等。`recommendations` 只給家數，沒有逐家券商名稱與日期，因此無法逐一確認誰升降評。

Recent moves (新聞搜尋，未經 yf 交叉確認):
- 外資將評等調降至「減碼」，目標價由 2,588 TWD 下修至 1,357 TWD (降幅約 48%)，並表示先前估值模型有計算錯誤。此與 rec_summary 新增的 1 家賣方方向一致，但無法確認是否即為同一家。
- 11/9 前後，本土投顧多家下修評價。統一投顧由買進降為中立；凱基、永豐維持買進但降低目標價。若統一降為中立，應使 Hold 增加，與 rec_summary 的 Hold 由 1 降為 0 不一致，因此此項標為 DATA_UNAVAILABLE (無法對齊)。
- 目標價各來源互相矛盾且日期不一:
  - Investing.com 加拿大頁: 平均 12 個月目標 2,977.27 TWD，CLSA Buy 3,000 TWD (日期 2026-05-11)。
  - stockanalysis.com: 11 家平均 2,921 (頁面標示 USD，但數值量級應為 TWD，單位存疑)。
  - TradingView: 平均 1,225.67 TWD，區間 588–1,600 TWD (無日期)。
  - Investing.com 全球頁: 平均 2,252.85 TWD，區間 1,357–3,300 TWD (無日期)。
  - Simply Wall St: 目標約 3,800 TWD、共識約 2,718 TWD (日期不明)。
- 結論: 目標價共識 DATA_UNAVAILABLE，各來源日期皆早於 2026-11-09 的評等下修，不可直接採用。

## Retail social

- Reddit: DATA_UNAVAILABLE (依指示未抓取)。
- StockTwits: DATA_UNAVAILABLE (依指示未抓取)。
- PTT / 新聞論壇: 搜尋僅找到 2025 年 12 月的 PTT 討論，當時留言偏多 (例如「明天帶領記憶體再攻一波」)。該資料已超過一年，不代表 2026-11 的情緒，不納入評分。
- 2026-11 的散戶論壇內容: DATA_UNAVAILABLE。搜尋未找到可確認的 2026-11 散戶討論樣本。
- 聲量 (buzz volume): DATA_UNAVAILABLE，無法與常態值比較。
- X / 新聞聲量: 11 月主要話題為財報與庫藏股，資訊面以新聞為主，而非散戶討論。

Themes (依 11 月新聞，屬媒體報導主題，非散戶原話):
1. 財報強勁與回購: Q3 合併營收約 860.76 億 TWD、稅後純益約 305.48 億 TWD、EPS 約 138 TWD (歷史新高)。董事會通過買回 2,000 張庫藏股，價格區間 1,680–2,280 TWD，金額上限約 45.6 億 TWD (與 2,000,000 股 × 2,280 TWD 相符)。
2. 毛利率疑慮: Q3 毛利率由 65.3% 降至 59.7%。執行長表示低價買入的 NAND 庫存消耗後，六成以上毛利率難以長期維持。
3. 2027 年 NAND 供需分歧: 公司認為缺貨可延續多年；研調機構則預期 2027 年供需反轉。

Retail tilt: 無法判定。最近期可用資料僅為媒體與投顧層級，偏多的基本面與回購題材，對上偏空的毛利率與供需反轉疑慮。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。
- yf `insider` 回傳空陣列 ([])，且為 cache 回填，無法確認是否確實無交易或資料缺漏。
- 台灣董監事持股申報 (MOPS) 未納入本次工具範圍，無法補足。
- 注意: 公司董事會通過買回庫藏股 (2,000 張)，屬公司層級回購，並非內部人買賣，不應計入內部人淨買入。
- 依 yf major_holders，內部人持股比例約 15.83%。

## Ownership shifts

- 內部人持股 (insidersPercentHeld): 15.83%
- 機構持股 (institutionsPercentHeld): 20.43% (占流通股 24.27%)
- 機構家數: 182
- inst_holders 回傳空陣列，無個別機構明細。
- 時間序列趨勢: DATA_UNAVAILABLE，僅有單一時點數值，無法判斷增減。

## Market data cross-check (cache)

| 項目 | 數值 | 單位 | 備註 |
|---|---|---|---|
| 市值 (marketCap) | 3,467 | 億 TWD | 346,713,620,480 TWD，cache |
| 流通股數 | 2.194 | 億股 | 219,439,000 股 |
| 股價 (regularMarketPrice) | 1,580 | TWD | cache，可能落後；11/9 新聞提及漲停至 1,650 TWD |
| 滾動 EPS (trailingEps) | 318.22 | TWD | cache |
| 淨利 (netIncomeToCommon, 滾動) | 765.7 | 億 TWD | 76,566,134,784 TWD，cache |
| Q3 稅後純益 (新聞) | 305.48 | 億 TWD | 與 Q3 EPS 138 TWD 相除，約得 2.21 億股，與 cache 股數 2.19 億相符 (單位檢核通過) |

單位檢核: Q3 純益 305.48 億 TWD ÷ 股數 2.194 億 ≈ 139 TWD，與新聞 EPS 138 TWD 吻合。市值 1,580 TWD × 2.194 億股 ≈ 3,467 億 TWD，與 cache 市值一致。

## Net sentiment score

Composite: **偏多但信心低 (bullish-leaning, low confidence)**

- 分析師面 (偏多, 中等信心): 13 家中 11 家買進，但 0m 賣方由 1 增至 2 家，且目標價 (依新聞) 在 11 月大幅下修，方向偏向降溫。目標價數據彼此矛盾，信心降為中等。
- 散戶面 (無法判定): Reddit、StockTwits、2026-11 PTT 皆無資料，不納入評分。
- 內部人面 (無法判定): insider 資料缺失。
- 資訊面 (偏多): 強勁財報與庫藏股支撐，但毛利率下滑與 2027 供需分歧為主要風險。

Divergence flag: **無法判定 (DATA_UNAVAILABLE)**。因缺少可信的散戶語氣，無法判斷散戶與分析師是否方向相反。若僅就可得資料，分析師端由買進多數但有轉弱跡象，與媒體的基本面多頭敘事大致同向，未見明顯背離。

## Structured summary

- 分析師共識: 13 家中 11 買進 / 0 中立 / 2 賣出 (rec_summary 0m)。近期外資降為減碼、目標價大幅下修 (依新聞)。目標價共識 DATA_UNAVAILABLE。
- 機構 / 內部人淨流向: 內部人 6 個月淨交易 DATA_UNAVAILABLE (yf 空陣列)；公司層級庫藏股買回 2,000 張 (上限約 45.6 億 TWD) 為正面訊號，非內部人交易。機構持股 20.43%，趨勢 DATA_UNAVAILABLE。
- 散戶情緒語氣: DATA_UNAVAILABLE (Reddit / StockTwits 未抓取；PTT 資料為 2025 年 12 月，已過期)。
- 綜合: 偏多但信心低。

SENTIMENT REPORT COMPLETE
