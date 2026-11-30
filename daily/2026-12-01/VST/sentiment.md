# Sentiment — VST as of 2026-12-01

資料基準: 快取 `prices/yf/VST.json` (refreshed 2026-11-30 19:02 UTC)。即時 yf 端點 cookie/crumb 連線失敗，依規定以快取為準（沙箱永久限制，非錯誤）。最新價 USD 125.73，市值約 USD 42.67B（125.73 × 339.39M 股，與快取 marketCap 吻合）。2026-12-01 之後的資料一律視為未知，未採用。

## Analyst consensus

單位: 家數（分析師評等）

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 本月 (0m) | 4 | 19 | 2 | 0 | 0 | 25 |
| 前1月 (-1m) | 4 | 18 | 0 | 0 | 1 | 23 |
| 前2月 (-2m) | 4 | 15 | 0 | 0 | 1 | 20 |
| 前3月 (-3m) | 4 | 15 | 0 | 0 | 1 | 20 |

目前 25 家中 23 家為 Buy 以上（約 92%）。

目標價（單位 USD）:

| 指標 | 目標價 USD | 相對現價 125.73 |
|---|---|---|
| 平均 (mean) | 197.05 | +56.7% |
| 中位數 (median) | 194.00 | +54.3% |
| 最高 | 270.00 | +114.8% |
| 最低 | 106.00 | -15.7% |

近期動向:
- 快取只有期間彙總計數，沒有逐家 upgrade/downgrade 紀錄，因此逐家評等變動為 DATA_UNAVAILABLE。
- 近一個月 Hold 由 0 增至 2、Strong Sell 由 1 降至 0、Buy 由 18 增至 19，合計由 23 增至 25。快取 info 欄位顯示 23 家，與 rec_summary 本月合計 25 家不一致，兩者差異未能查證。
- 二級來源（TIKR，WebSearch 取得，日期可查）: BMO Capital 於 11/17 重申 Buy，目標價上調至 USD 196；Siebert Williams Shank 於 11/13 維持 Buy，目標價 USD 202。
- 另有 Barchart 摘要稱 16 Strong Buy / 1 Hold，與快取計數不符，日期無法確認，不採用。
- 財報: 11/09 報告 EPS 3.23 vs 預估 2.28（+41.4%）；前一季 (8/10) EPS 0.76 vs 預估 1.66（-54.2%）。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 無法取得。沙箱封鎖該來源，依規定未以 WebFetch 嘗試，未重試。
- StockTwits: 無法取得。同上，依規定未嘗試。
- X / 新聞 / 聚合站 (WebSearch，無法確認日期，信心低):
  - LunarCrush 聚合頁顯示社群情緒 85%–96% 正面（各語系頁數字不一，未標日期）。
  - TipRanks 顯示 VST Investor Sentiment "Very Positive"（未標日期）。
  - StockTwits 舊文顯示情緒曾為 "bearish" (44/100)，發生於某次財報期間（日期不明）；另有 2025-03 文章稱 "bullish"、聲量 "extremely high"。
  - Quiver Quant 摘要提到 CEO 大額賣股 USD 3.6M 引發討論。此數字與快取 2025-12-11 CEO 賣出 USD 3.61M 相符，屬舊事件，非近期。
- 聲量: 無法與歷史基準做量化比較（Reddit/StockTwits 缺資料）。聚合站資料未見異常高峰。
- 主要話題:
  - 偏多: AI 資料中心電力需求、分析師調升目標價、信用評等上調。
  - 偏空: 德州電價疲弱、新任州長提議暫停資料中心開發（TIKR 11 月文章）、獲利預估下修。
  - 關鍵觀察點: 2027-02 第四季財報中 2028 年對沖比例（TIKR 作者提及）。
- 代表性標題引用（二級來源）: "Vistra Keeps Sliding: Why BMO Sees 51% Upside"。

整體語氣: 聚合站偏多，但日期不明，信心低。Reddit/StockTwits 缺資料，無法判斷近期散戶語氣的實際變化。

## Insider activity

視窗: 2026-06-01 至 2026-11-30（快取最新一筆為 2026-10-07，10/08 至 11/30 無紀錄，原因為無交易或資料延遲，未能確認）。僅計入公開市場買賣 (Purchase / Sale)，不含 Stock Award 與 Gift。

單位: USD M（百萬美元）

| 人員 | 職稱 | 買入 USD M | 賣出 USD M | 交易次數 |
|---|---|---|---|---|
| BURKE JAMES A. | CEO | 1.17 | 0.00 | 2 |
| HUDSON SCOTT A | Officer | 0.00 | 10.31 | 2 |
| MOLDOVAN KRISTOPHER E. | CFO | 0.00 | 6.32 | 2 |
| HELM SCOTT BRADFORD | Director | 0.00 | 4.00 | 1 |
| ACOSTA ARCILIA C | Director | 0.00 | 2.51 | 1 |
| MONTEMAYOR MARGARET M. | Officer | 0.00 | 0.74 | 1 |
| SULT JOHN R | Director | 0.00 | 1.11 | 1 |
| BARBAS PAUL M | Director | 0.00 | 0.07 | 1 |
| 合計 | | 1.17 | 25.05 | 11 |

Net 6mo: 買入 USD 1.17M、賣出 USD 25.05M，淨賣出約 USD 23.88M。

Notable:
- CEO James A. Burke 為視窗內唯一公開市場買方：2026-08-24 以 USD 135.00 買 2,000 股（約 USD 0.27M）；2026-09-01 以 USD 135.25–135.99 買 6,665 股（約 USD 0.90M）。視窗內無 CEO 賣出。
- CFO Kristopher Moldovan 於 2026-09-08 以 USD 151.03 賣 20,000 股（約 USD 3.02M），2026-10-07 以 USD 165.00 賣 20,000 股（約 USD 3.30M）。
- Scott Hudson（Officer）於 2026-09-08 賣 44,444 股（約 USD 6.75M）、2026-10-06 賣 22,222 股（約 USD 3.56M）。
- Director Scott Helm 於 2026-06-16 以 USD 160.00 賣 25,000 股（約 USD 4.00M）。
- 6 月多位董事賣出 (Acosta, Sult) 價格區間 USD 165–170。
- 2026-02-24 大額股票獎勵（如 CEO 320,000 股）與 Stock Award 不計入現金流。

解讀: 視窗內賣出價格多在 USD 150–170，高於現價 125.73。賣出金額集中於 6 月與 9–10 月。賣出者以高階主管與董事為主，CEO 為淨買方，屬於罕見的反向訊號，值得留意。

## Ownership shifts

- 機構持股: 88.44%（流通股 89.13%），機構數 1,891。
- 內部人持股: 0.77%。
- 前十大機構合計約 38.3%。

前十大機構（USD B；持股日期 2026-09-30，NORGES BANK 為 2026-06-30）:

| 機構 | 持股比例 | 持股 M 股 | 市值 USD B | 持股變動 |
|---|---|---|---|---|
| BlackRock | 8.47% | 28.76 | 3.62 | -1.05% |
| Vanguard Capital Mgmt | 6.29% | 21.34 | 2.68 | -0.25% |
| State Street | 5.10% | 17.33 | 2.18 | +2.82% |
| Vanguard Portfolio Mgmt | 4.99% | 16.94 | 2.13 | 0.00% |
| FMR (Fidelity) | 3.53% | 11.98 | 1.51 | -15.40% |
| Morgan Stanley | 2.79% | 9.47 | 1.19 | +6.59% |
| Geode Capital | 2.67% | 9.08 | 1.14 | +0.43% |
| Norges Bank | 1.71% | 5.81 | 0.73 | +25.55% |
| UBS Group | 1.62% | 5.48 | 0.69 | +1.57% |
| Bank of America | 1.14% | 3.89 | 0.49 | +31.61% |

趨勢: 指數型基金與大型主動基金持股大致持平。FMR 減持幅度最大（-15.4%）。Norges、BofA、Morgan Stanley 增持。整體沒有明顯集中或撤離趨勢，機構結構偏穩定。

## Net sentiment score

- 分析師: 偏多（高信心）。25 家中 23 家 Buy 以上，平均目標價較現價高約 57%。信心受限於計數來源不一（23 vs 25）與缺逐家變動紀錄。
- 內部人: 偏空（中信心）。淨賣出 USD 25.05M，僅 CEO 買入 USD 1.17M。賣出集中於高價區。
- 散戶: 偏多（低信心）。聚合站正面，但日期不明；Reddit/StockTwits 缺資料。
- 機構: 中性。前十大持股變動方向分歧，總持股穩定。

Composite: 中性偏多（信心中低）。分析師與散戶（低信心）偏多，內部人淨賣與機構持平則拉低分數。

Divergence flag: 否（retail 與 analyst 同向偏多，但 retail 證據弱）。另註: 內部人淨賣與分析師偏多方向相反，屬於需要留意的分歧。

## Data status

| 來源 | 狀態 |
|---|---|
| yf live (cookie/crumb) | 連線失敗，已改用快取 |
| yf 快取 (2026-11-30 19:02 UTC) | 可用 |
| Reddit | 沙箱封鎖，未取得 |
| StockTwits | 沙箱封鎖，未取得 |
| WebSearch 聚合站 / 新聞 | 可用，日期多不明，信心低 |
| 逐家評等變動 | DATA_UNAVAILABLE |

SENTIMENT REPORT COMPLETE
