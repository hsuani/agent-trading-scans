# Sentiment — INTC (Intel) as of 2026-12-13

**注意事項**
- `yf.py` 不接受 `ratings` 與 `holders` 指令。改用 `rec_summary`（與 `recommendations` 回傳相同的彙總計數）、`major_holders` 與 `inst_holders`。
- Yahoo Finance 的 cookie/crumb 請求遭 proxy 403 拒絕；數值來自 yf 工具的快取回傳。
- Reddit（r/wallstreetbets、r/stocks）與 StockTwits 無法存取，零售情緒以 WebSearch 結果為主，且多為舊資料。

## Analyst consensus

rec_summary（0m，目前）：共 48 家分析師。

| 評等 | 家數 | 佔比 |
|---|---|---|
| Strong Buy | 2 | 4.2% |
| Buy | 12 | 25.0% |
| Hold | 33 | 68.8% |
| Sell | 1 | 2.1% |
| Strong Sell | 0 | 0% |

Buy 側合計 14 家，Sell 側合計 1 家。

趨勢（-1m 至 -3m）：
- Buy 側由 -3m 的 15 家（1 Strong Buy + 14 Buy）降至目前的 14 家，Hold 由 32 家升至 33 家，Sell 側由 2 家（含 1 家 Strong Sell）降至 1 家。
- 整體仍是 Hold 主導，偏中性，3 個月內變動不大。

近期評等動作（WebSearch，時間不完整）：
- JPMorgan（Harlan Sur）：由 Underweight 升至 Neutral，目標價 $85（TheStreet，2026-10-19）。
- Bank of America：降至 Neutral，目標價 $100；Roth Capital：升至 Neutral，目標價 $70（時間點標示為「late October」，年份未明確，無法確認）。
- Freedom Broker：由 Hold 升至 Buy（2026-04-28）。
- Piper Sandler：2026-09 首次覆蓋，Neutral，目標價約 $110。
- Mizuho、Deutsche Bank：維持 Hold（日期不明）。
- yf 的 `recommendations` 只回傳彙總計數，無逐筆評等變動歷史。

目標價區間（WebSearch，來源時間不一）：2026-07 列表顯示 $74–$200；另一份顯示 3 個月平均目標價約 $106.70。

**資料衝突**：WebSearch 摘要提到一份「2026-12 初」的快照為 13 Buy / 30 Hold / 5 Sell，股價約 $120.61，與 yf 的 14/33/1 不一致。本報告以 yf 的 rec_summary 為準，此差異標示未解。

## Institutional ownership & flow

major_holders：內部人持股比例 12.9%；機構持股比例（占總股本）69.1%；機構持股比例（占流通股）79.4%；持有機構家數 4,547。

前 10 大機構（inst_holders，報告日 2026-09-30，13F 資料，約 45 天延遲）：

| 機構 | 持股比例 | 持股數（M 股） | 季度變動 |
|---|---|---|---|
| Vanguard Capital Management | 5.82% | 309.3 | +8.4% |
| State Street | 4.20% | 223.3 | +3.0% |
| Invesco | 3.20% | 169.8 | +7.6% |
| Nvidia | 3.03% | 161.1 | -25.0% |
| Geode Capital | 2.24% | 119.1 | +7.9% |
| Capital Research Global Investors | 1.99% | 105.9 | +43.6% |
| FMR（Fidelity） | 1.90% | 101.1 | +7.0% |
| Vanguard Portfolio Management | 1.87% | 99.4 | +11.1% |
| SoftBank | 1.64% | 87.0 | 0.0% |

- 被動型基金大多為機械性增持，不視為主動看法；Capital Research 大幅加碼（+43.6%）值得注意；Nvidia 季度減持 25% 為前 10 名中唯一明顯減持者，但仍是前 5 大持股者之一。

## Insider transactions

yf `insider` 近 6 個月（2026-06-13 至 2026-12-13）open-market 交易：

| 日期 | 內部人 | 職稱 | 性質 | 股數 | 金額（USD M） | 單價 |
|---|---|---|---|---|---|---|
| 2026-11-02 | Lip-Bu Tan | CEO | 公開市場買入 | 150,000 | 9.71 | $64.73 |
| 2026-08-11 | Lip-Bu Tan | CEO | 公開市場買入 | 105,263 | 10.00 | $95.00 |

6 個月內合計：買入 2 筆共 $19.71M（CEO）；賣出 0 筆。其他紀錄（RSU/選擇權歸屬，無 Value 欄位）不計入。

6 個月外（參考）：2026-05-29 Nagasubramaniyan（CTO）賣出 $2.49M；2026-05-01 Miller 賣出 $4.01M；2026-02-02 Miller 賣出 $0.98M；2026-01-26 Zinsner（CFO）買入 $0.25M。

**價格一致性疑慮**：CEO 於 2026-11-02 以 $64.73 買入，但 WebSearch 提到 2026-12 初股價約 $120.61，兩者路徑不一致，無法驗證，不應直接引用 $120.61 為現價。

解讀：CEO 3 個月內兩次公開市場買入合計約 $19.7M，為明確正向內部人訊號；6 個月內無 open-market 賣出，但 2026-05 前後曾有多名高階主管賣出。

## Retail / social sentiment

Reddit、StockTwits 均無法存取。WebSearch 僅找到 2023–2025 年的舊資料（r/wallstreetbets meme 熱度、看多討論、以及對公司「過度美化」的批評），**無法判斷 2026-12 的即時散戶傾向**。歷史敘事包含政府持股與 Nvidia 投資帶動的單日大漲、伺服器 CPU 成長題材、Apple 可能採用 Intel 代工的傳聞，皆非即時資料。

## Divergence flags

- 分析師 vs 內部人：**有分歧**。分析師以 Hold 為主（68.8%），偏中性；CEO 近 3 個月兩次公開市場買入，明確偏多。
- 分析師 vs 散戶：無法判斷（散戶資料不可得）。
- 機構：Capital Research 加碼、Nvidia 減持，方向不一，整體偏中性。

## Summary table

| 維度 | 結果 | 傾向 | 信心 |
|---|---|---|---|
| 分析師評等 | 14 Buy / 33 Hold / 1 Sell（48 家） | 中性偏空（Buy 比例僅 29%） | 中 |
| 近期評等變動 | Buy 側略降，Sell 側減少，無集體升降 | 中性 | 中 |
| 機構持股 | 69.1% 機構持股，Capital Research 大增，Nvidia 減持 | 中性 | 中 |
| 內部人交易（6 個月） | CEO 買入 $19.7M，無公開市場賣出 | 偏多 | 中（價格資料有疑慮） |
| 零售 / 社群 | 無法存取，僅有舊資料 | 無法判斷 | 低 |

## Net sentiment score

綜合：**中性偏多（neutral-to-bullish），信心低**。分析師面偏中性但無集體看空；內部人面偏多（CEO 買入金額可觀，是最明確訊號）；零售面無資料，未納入計分。信心偏低原因：零售資料缺失、yf 與 WebSearch 評等數字不一致、CEO 買入價與近期股價數據不一致。

Divergence flag：**是**（分析師偏中性 vs 內部人偏多）。

本報告不提供交易建議。

SENTIMENT REPORT COMPLETE
