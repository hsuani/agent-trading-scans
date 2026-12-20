# Sentiment — MSTR as of 2026-12-21

> 資料時點注意: 本報告以 2026-12-21 為準, 未使用該日之後的資料。執行當下系統日期為 2026-12-20, 實際可取得的最新資料為 2026-12-18 前後的新聞, 故 12-21 當日資料不存在於本報告。

## Analyst consensus
目前 16 位分析師: 2 strong buy / 13 buy / 1 hold / 0 sell (買方佔 15/16, 約 94%)。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m (現在) | 2 | 13 | 1 | 0 | 0 |
| -1m | 2 | 13 | 0 | 1 | 0 |
| -2m | 2 | 13 | 1 | 0 | 0 |
| -3m | 2 | 13 | 1 | 0 | 0 |

Recent moves: 過去一個月內有一位分析師由 Sell 轉為 Hold (由計數推論, 無法確認券商名稱)。評等計數本身沒有大幅變化, 買方家數長期維持 15 家左右。

**與新聞不一致之處**: 次級來源 (Finbold) 提到 Monness 於 12-04 給予 Sell、目標價 59 美元, 但 yf 的 rec_summary 在 0m 顯示 0 sell。兩者可能是評等更新時間差或資料源未收錄, 無法確認。另外, 同一來源提到 Bernstein 12-03 維持 Buy 且目標價 350 美元, 此數字與約 58 美元的股價差距過大, 視為未經驗證, 不採信。

目標價變動: 本次未取得可靠的目標價時序資料 (yf 工具未提供), 無法評估目標價調整趨勢。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 本次抓取失敗 (WebFetch 無法連線 www.reddit.com), 無法取得貼文樣本與情緒傾向。
- StockTwits: 失敗。api.stocktwits.com DNS 無法解析, 需在 session 網路設定中加入允許清單後才能重試。
- X / 新聞媒體: WebSearch 得到的次級報導 (未直接採樣社群貼文) 顯示:
  - 股價自高點跌幅超過 85%, 12-18 報約 58.23 美元 (Coinpedia)。
  - Trefis 統計 8/31 至 12/13 股價跌約 54.7%, 主要由 P/S 倍數收縮帶動。
  - 看空聲音: 強調稀釋風險 (若資本市場收緊)、需追蹤比特幣走勢 (Seeking Alpha 等文章主張「不要買跌」)。
  - 看多聲音: 強調公司債務下降與比特幣持有轉型為營運模式 (247WallSt、Coinpedia 等)。
- 聲量: 無法量化對比基準, 定性判斷為「一般至偏低」, 因未取得社群原始提及數。

- Themes (由次級報導歸納, 非社群原文):
  1. 比特幣走勢是股價主要驅動, 比特幣跌則 MSTR 跌幅放大。
  2. 稀釋與資本結構風險 (融資能力、債務償還) 是看空主論點。
  3. 估值收縮 (P/S 倍數下降) 而非基本面崩壞, 是多方「觸底」論點的核心。

- Tilt: 混合偏空 (信心低, 因原始社群樣本缺失)。

## Insider activity
Net 6mo (2026-06-21 至 2026-12-21, USD): **$0 買入 / $2.89M 賣出, 淨賣出約 $2.89M**。

| 內部人 | 職位 | 期間 | 交易 | 金額 (USD M) |
|---|---|---|---|---|
| PATTEN JARROD MICHAEL | Director | 8/25 至 12/16 | 12 筆賣出 (另有多筆 18.24 美元 option 轉換後賣出) | 2.83 |
| CHOW THOMAS CHIA-SAN | General Counsel | 12/08 | 1 筆賣出 (另有 12/07 option 轉換) | 0.06 |

Notable:
- 無 CEO / CFO 交易紀錄 (本次資料中)。唯一高頻交易者為 Director Patten。
- Patten 持續以 18.24 美元 行權價 option 轉換後立即出售, 在 8 月至 12 月間多次執行, 賣價由約 122 美元下降至約 52-57 美元。此模式看似規律, 可能為預先安排的交易計畫, 但本資料無法確認。
- 公司內部人持股比例僅 0.21%, 內部人本身持股少, 交易數字對整體的參考意義有限。
- Yahoo 端點部分失敗 (cookie / crumb 取得失敗), 交易明細可能不完整, 以上數字為下限估計。

## Ownership shifts
- 機構持股比例 62.6%, 機構家數 1,417 家 (單一時點快照)。
- 無歷史時序, 無法判斷集中度是上升或下降。

## Net sentiment score
**Composite: 偏空 / 中性偏空 (信心: 低)**

- 分析師: 偏多 (15/16 買方), 但評等未隨股價大幅調整, 可信度有待確認 (Monness Sell 與計數不一致)。
- 內部人: 偏空 (6 個月零買入, 約 $2.89M 賣出, 集中於 Director)。
- 散戶: 無法量化 (Reddit、StockTwits 均未取得), 次級報導偏混合至偏空。

信心偏低的主因: 社群原始資料缺失, 且分析師資料存在不一致。

Divergence flag: **部分分歧**。分析師偏多與內部人淨賣出方向相反 (分析師買 / 內部人賣), 此分歧值得留意。散戶與分析師的分歧無法判定 (散戶資料缺失)。

## 資料來源與限制
- yf rec_summary / recommendations / insider / major_holders: 成功 (部分 Yahoo 端點 403, 但回傳資料)。
- Reddit: WebFetch 失敗。StockTwits: DNS 失敗。
- WebSearch: 次級報導 (Finbold、Coinpedia、Trefis、247WallSt、Seeking Alpha、Tikr 等), 非一手社群資料, 目標價與評等數字僅供參考。

SENTIMENT REPORT COMPLETE
