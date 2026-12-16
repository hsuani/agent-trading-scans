# Sentiment — SMCI as of 2026-12-17

資料說明：Reddit 與 StockTwits 網域在本沙箱遭封鎖，散戶情緒改以 WebSearch 結果（新聞與論壇摘要）推估，信心較低。`yf.py` 無 `ratings` 子命令，分析師資料改用 `rec_summary` 與 `recommendations`，Yahoo 端點多數被 403，部分數據來自快取。機構持股資料為 2026-09-30 的 13F 基準，尚未涵蓋 Q4 申報。

## Analyst consensus

**BUY 比例：約 22%（4 / 18）**。含 strongBuy 2、buy 2、hold 11、sell 2、strongSell 1，合計 18 家。Hold 佔 61%（11 / 18），Sell 合計佔 17%（3 / 18）。

- 近兩個月結構：`rec_summary` 顯示 -2m 期間 buy 為 3，目前為 2，即近期有一家由買進轉為中性或以下。其餘評等數量在三個期間基本持平。
- 平均目標價：**DATA_UNAVAILABLE**（無可核對的 2026-12 數字）。可引用的過往數字如下，日期不一，僅供參考：
  - 2026-04-28 前後的共識目標價約 $35.10，區間 $15.15 至 $60.90。
  - Benzinga 於 2026-10 的摘要顯示 Hold 共識、平均目標價 $40.50。
- 近期評等動向（WebSearch 摘要，多數未標註確切日期）：
  - Goldman Sachs：2026-01 首次覆蓋給予 Sell，目標價 $26；另有 Barchart 摘要提及降評至 Sell，時間未確認。
  - Bank of America：Underperform，目標價 $39。
  - Susquehanna：Negative，目標價 $18。
  - Citi（Neutral，目標價由 $25 上調至 $31）與 JPMorgan（Neutral，由 $28 上調至 $32）：財報後上調目標價、維持中性。
  - Rosenblatt：Buy，目標價由 $32 上調至 $40。
  - Needham：Buy，目標價由 $51 下調至 $40（2026-02）。
  - CJS Securities：升評至 Market Perform。
  - Mizuho：Neutral。
- 整體定調：分析師以 Hold 為主，評等分散，Sell 陣營以 Goldman、BofA、Susquehanna 為代表，Buy 陣營以 Rosenblatt、Needham 為代表。

## Retail social

- **Reddit**：無法直接讀取。WebSearch 摘要指出，r/wallstreetbets 對 SMCI 的情緒指數在三週內由約 82 大幅降至約 12，與法律風險升高同步。曾有一則反向貼文「The Indictment Relating to SMCI is Bullish」短暫推升情緒指數，該貼文約 150 個讚、126 則留言。未找到 2026-12 當月的特定討論串。傾向：偏空為主，但有逆勢買盤。
- **StockTwits / X**：StockTwits 直接 API 無法使用。以新聞標題代替，例如 "Retail Calls It The 'Most Undervalued AI Stock'"（散戶稱其為最被低估的 AI 股），日期未標註。X 端無可用的量化資料。
- **聲量**：**DATA_UNAVAILABLE**（無提及數量資料，無法與基準比較）。定性看，12 月初因股價單日波動（12-01 上漲約 8%，12-04 收在 $24.53、單日下跌約 5%）與法律新聞，討論度偏高。
- **散戶傾向**：**偏空 / 分歧（信心：低）**。
- **主要主題**：
  1. 法律風險：前高階主管因被指控違規出口伺服器至中國而遭起訴，共同創辦人 Wally Liaw 預定 2027-03 受審，市場視此為最大不確定因素。
  2. 毛利率：GAAP 毛利率由 17.5% 降至 12.7%，是空方主要論點。
  3. 稀釋與現金消耗：2026-06 的約 $5.6B 股權出售被反覆提及。
  4. 估值：以低於 4 倍預期獲利計，部分散戶與分析文章認為便宜，是多方論點。
  5. AI 硬體景氣：11 月 AI 類股拋售使股價在一週內下跌約 14%。
  6. 買在低點：部分論壇發文主張回檔即買點。

## Insider activity

Net 6mo（2026-06-17 至 2026-12-17）：**約 $0.05M 買進，約 $7.7M 賣出**。

- 買進：董事 Angel Scott，2026-11-06，1,715 股，單價 $29.12，約 $0.05M。
- 賣出：CEO Charles Liang 與 董事 / 超過 10% 持股人 Liu Liang Chiu-Chu Sara，皆為 2026-09-04 的 200,000 股，價格區間 $36.60 至 $40.00，各申報約 $7.72M。兩筆申報的股數與金額相同，應為同一筆交易的聯合申報，故合計以一筆 $7.7M 計。
- 其餘約 32 筆記錄無價格、無金額，多屬股權獎勵或稅務代扣性質，未納入淨額計算。
- 核對：200,000 股 × 約 $38.6（區間中點附近）≈ $7.7M，與工具金額一致。
- 6 個月內以 CEO 與大股東為主的賣出，發生在股價高點區間，買進則為小額董事買進，於股價回落後發生。

## Ownership shifts

- 機構持股比例：約 67.9%（institutions % held），機構數 1,265 家；內部人持股約 12.6%。
- 前十大（2026-09-30）：
  - BlackRock：7.89%，約 52.0M 股，約 $1.16B，季增約 +9%。
  - Vanguard Capital：5.53%，季增約 +0.3%。
  - Vanguard Portfolio：4.96%，季減約 -0.6%。
  - State Street：3.77%，季增約 +1%。
  - Two Sigma：2.79%，季增約 +88%。
  - Geode：2.40%，季增約 +2%。
  - Shaw D.E.：2.18%，季增約 +344%。
  - Invesco：1.61%，季減約 -10%。
  - Morgan Stanley：1.47%，季增約 +7%。
  - JPMorgan：1.40%，季增約 +509%。
- 趨勢（Q3 單季）：量化與大型被動基金持續加碼，部分主動基金（Invesco）減碼。前十大合計約 34%。方向偏向「量化與部分新進者增持，主動基金減碼」，尚需 Q4 13F（2027-02 前後公布）確認延續性。

## Net sentiment score

- **Composite：偏空至中性（信心：中低）**
  - 分析師：Hold 為主，Buy 約 22%，Sell 約 17%，略偏中性。
  - 散戶：偏空為主，有分歧與逆勢買盤，聲量數據缺。
  - 內部人：6 個月淨賣出約 $7.7M，但買進與賣出幅度不對稱，且賣出集中於 CEO 與大股東；屬偏空信號，但規模相對市值不大。
  - 機構：Q3 淨增持，偏中性偏正面。
- **Divergence flag：否（弱分歧）**。散戶與分析師皆偏謹慎，不屬明顯反向。唯一一處差異是分析師 Buy 比例（約 22%）高於散戶看多聲音，但散戶本身缺乏量化資料，無法確認其強度。

## 結論摘要

SMCI 的情緒以謹慎為主。分析師端為 Hold 主導，Buy 約 22%。散戶端在法律風險與毛利率下滑的壓力下偏空，但存在明顯的逆勢買盤。內部人近半年以大額賣出為主，小額董事買進為輔。機構層面 Q3 有淨增持。本報告不構成交易建議。

| Dimension | Reading | Source |
|---|---|---|
| 分析師 BUY 比例 | 約 22%（4 / 18，含 strongBuy 2、buy 2） | yf.py rec_summary（快取） |
| 分析師 Hold / Sell 比例 | Hold 61%（11 / 18）、Sell 17%（3 / 18） | yf.py rec_summary（快取） |
| 平均目標價 | DATA_UNAVAILABLE（過往參考約 $35 至 $40，日期不一） | WebSearch（Yahoo Finance、Benzinga、StockTwits 摘要） |
| 近期評等變化 | 近兩個月 Buy 由 3 降為 2；Goldman Sell、BofA Underperform、Susquehanna Negative；Citi / JPM 上調目標價維持 Neutral | yf.py rec_summary；WebSearch（Barchart、Yahoo Finance、Nasdaq） |
| Reddit 情緒 | 偏空（情緒指數由約 82 降至約 12），有逆勢買盤 | WebSearch（AOL 摘要）；Reddit 直接讀取受限 |
| StockTwits / X | 無量化資料；新聞標題含散戶看多語句 | WebSearch（StockTwits 新聞標題）；StockTwits API 受限 |
| 散戶聲量 | DATA_UNAVAILABLE | 無來源 |
| 散戶主要主題 | 法律風險（Liaw 2027-03 受審）、毛利率（12.7%）、稀釋、低估值、AI 景氣 | WebSearch（TIKR、StockStory、Quiver 摘要） |
| 內部人淨額（6mo） | 買約 $0.05M，賣約 $7.7M（CEO 與大股東 2026-09-04，$36.60 至 $40.00） | yf.py insider（已依日期與價格過濾） |
| 機構持股比例 | 約 67.9%，1,265 家（2026-09-30） | yf.py major_holders |
| 前十大機構變化 | 多數增持（BlackRock、Two Sigma、Shaw、JPM），Invesco 與 Vanguard PM 小幅減持 | yf.py inst_holders（13F 2026-09-30） |
| 綜合情緒 | 偏空至中性，信心中低 | 本報告綜合判斷 |
| 分歧旗標 | 否（弱分歧） | 本報告綜合判斷 |

SENTIMENT REPORT COMPLETE
