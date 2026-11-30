# Sentiment — CEG as of 2026-12-01

資料說明：本次以 `pipeline/tools/yf.py` 取得分析師評等、內部人交易與機構持股（Yahoo 的 cookie/crumb 取得失敗，屬沙箱內預期限制，已依指示視為永久情況）。Reddit、StockTwits 直接抓取遭封鎖，未重試；社群情緒僅以 WebSearch 的間接結果判讀，多數來源無明確日期。金額單位：USD，內部人與機構以 M（百萬美元）或 B（十億美元）標示。

## Analyst consensus

目前 25 位分析師：6 Strong Buy / 14 Buy / 5 Hold / 0 Sell / 0 Strong Sell（yf `rec_summary` 與 `recommendations` 數值相同，該工具未提供期間別的評等變動明細）。

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 | 買方比例（SB+B） |
|---|---|---|---|---|---|---|
| 目前 (0m) | 6 | 14 | 5 | 0 | 25 | 80% |
| -1m | 6 | 14 | 5 | 0 | 25 | 80% |
| -2m | 6 | 12 | 4 | 0 | 22 | 82% |
| -3m | 6 | 12 | 4 | 0 | 22 | 82% |

- 近三個月 Buy 由 12 增至 14，Hold 由 4 增至 5，無 Sell 評等。買方比例維持高檔，評等結構未見轉向。
- 個別評等變動（來自 WebSearch 聚合，日期多不明確，需以原始來源核實）：
  - Citi 於 2026 年 3 月由 Buy 下調為 Neutral，理由為估值偏高；之後 PT 由 $348 調降至 $297（7/1 紀錄）。
  - Mizuho 將 PT 由 $390 調降至 $330，維持 Neutral。
  - Bernstein 將 PT 由 $296 調降至 $293，維持 Outperform，表示 PT 約為 24x 遠期盈餘，低於其 3 年平均。
  - Barclays 維持 Overweight，PT 由 $356 升至 $360（4 月紀錄）。
  - BMO 維持 Outperform，PT 升至 $335；另有引述 23% 上行空間的文章。
  - TD Cowen 於 2 月將 PT 升至 $454。
  - 8/19 紀錄：一家分析師將 PT 由 $393 降至 $374，另一家重申 Strong Buy、PT $449。
- Benzinga 彙整的共識 PT 約 $355（19 位分析師，14 Buy / 5 Hold，頁面日期為 7 月底）。
- 注意：上述 PT 的時間序列跨越多個月份，部分來源可能過時，目前股價未能從可靠來源確認。

## Retail social

- Reddit：無法直接存取 r/wallstreetbets 與 r/stocks 的搜尋頁。WebSearch 未找到近期的 WSB 專屬討論串。第三方指標顯示 Reddit 情緒 87/100（偏多），但快照無日期，且同一指標提示近期提及量接近 0，兩者互相矛盾，可信度低。
  - 247 Wall St（2 月）描述：1 月 r/stocks、r/options 偏多，2 月起轉為 r/stockmarket 的正反並陳討論。
- StockTwits / X：StockTwits 相關文章標題偏多（例如「on track to reverse last week's losses」、分析師上行空間 29%），但未能取得即時串流；X 搜尋未得到可辨識日期的近期貼文。
- 提及量：無法量化與平日基準比較，僅能判定為低至中等、缺乏可靠訊號。
- 語調：整體偏多但證據薄弱，且多數來自二手摘要。
- 主要主題（依 WebSearch 摘要整理）：
  1. AI 資料中心需求與核能供電敘事（最常見的正面主軸）。
  2. Calpine 併購完成後的整合與機組表現（Q3 機組可用率被視為亮點，但 FQ2 營收不如預期的說法亦被提及）。
  3. 估值疑慮：股價相對高點仍有明顯回檔，部分人認為估值已偏貴。
  4. 政策風險：德州政策可能影響 Calpine 併入的燃氣電廠，為主要負面議題。
- 代表性引述（均來自摘要，非原文）：「the gap could narrow」（BMO 觀點）；「retail sentiment around CEG stock was bullish」（StockTwits 摘要）。

## Insider activity

6 個月區間（2026-06-01 至 2026-12-01）的公開市場交易：
- 買入：1 筆。Roger W. Crandall（董事）於 2026-08-11 買入 1,500 股，單價 $278.62，合計約 $0.42M。
- 賣出：無紀錄。
- 其他為股權獎勵（Grant），非市場交易，不計入淨額：董事 4/28 授予約 556 股 × 10 位董事（每人約 $0.17M，合計約 $1.70M）；Crandall 8/4 授予 462 股（約 $0.12M）。
- 2 月高階主管（CEO Joseph Dominguez、CFO Daniel Eggers 等）的持股紀錄標示為 Value 缺失，性質未明（可能為年度歸屬或扣繳），且不在 6 個月區間內，未計入。

淨 6 個月：$0.42M 買入 / $0.00M 賣出（僅計公開市場）。CEO/CFO 在區間內無公開市場交易紀錄。內部人持股約 0.35%（yf major_holders），內部人自身的買賣訊號有限。

## Ownership shifts

- 機構持股比例 85.1%，機構數量 2,536 家（yf major_holders）。
- 2026-09-30 13F 前十大持股（股數變化方向）：
  | 機構 | 持股比例 | 持股變化 | 持股市值 |
  |---|---|---|---|
  | BlackRock | 7.36% | +5.4% | $6.19B |
  | Vanguard Capital Management | 6.20% | +3.6% | $5.22B |
  | State Street | 5.80% | +5.1% | $4.88B |
  | Vanguard Portfolio Management | 4.66% | +3.5% | $3.92B |
  | Capital International Investors | 4.10% | +13.9% | $3.45B |
  | ECP ControlCo, LLC | 4.03% | 0.0% | $3.39B |
  | Invesco | 3.08% | -2.4% | $2.59B |
  | Morgan Stanley | 2.69% | +4.7% | $2.27B |
  | Geode Capital | 2.22% | +4.0% | $1.87B |
  | FMR | 1.79% | -3.6% | $1.51B |
- 前十大中 7 家增持、1 家持平、2 家減持，Capital International 增幅最大；ECP ControlCo 持股未變，性質需另行核實。
- 結論：機構結構偏向淨增持，但幅度溫和，無明顯集中或撤出訊號。

## Net sentiment score

- 綜合判讀：偏多（bullish），信心程度：中等偏低。
  - 分析師面：偏多，信心中高（80% Buy、無 Sell，但 Citi、Mizuho 等採中性立場，PT 近期有下修）。
  - 內部人面：中性偏多（僅 1 筆小額公開市場買入，無賣出）。
  - 機構面：中性偏多（前十大多數增持）。
  - 社群面：資料不足，語調偏多但可信度低，不列入加權。
- 背離旗標：否（無法確認散戶語調與分析師方向相反；社群資料不足以判定背離）。

SENTIMENT REPORT COMPLETE
