# Sentiment — 2317.TW (鴻海) as of 2026-12-25

> 資料時效警示：本次可取得的分析師與新聞資料多為 2026 年 1 月至 6 月之間，沒有 2026 年 12 月當下的評論或評等變動。下列數字應視為「最近可得資料」，不代表 12 月底的狀態。

## Analyst consensus

資料來源：yf `rec_summary`（當期 0m）

| 評等 | 家數 |
|------|------|
| Strong Buy | 9 |
| Buy | 12 |
| Hold | 0 |
| Sell | 0 |
| Strong Sell | 0 |
| 合計 | 21 買進 / 0 持有 / 0 賣出 |

近期變化：yf `rec_summary` 顯示，約 2 個月前（-2m）的分布為 7 Strong Buy / 12 Buy / 1 Hold / 1 Strong Sell，之後持有與賣出評等消失，Strong Buy 增至 9。yf `recommendations` 只回傳彙總計數，未列出個別券商的升降評等紀錄，因此無法指名哪家機構調評。

目標價（來自 WebSearch，時間皆早於 12 月）：
- 摩根士丹利：目標價 317 元，樂觀情境 444 元（2026 年初）
- 高盛：目標價 400 元，維持買進（2026 年初）
- 一家本土投顧：由 316 元下調至 278 元，仍維持買進（2026 年 1 月）
- 投資網站彙整的 12 個月平均目標價約 313 元（約 2026 年 5 月）

注意：WebSearch 另一筆結果列出 18 買進 / 1 持有 / 0 賣出，與 yf 的 21/0/0 不一致，本報告以 yf 為準。

## Retail social

- Reddit：WebFetch 遭拒（工具回報無法存取 www.reddit.com），本次無資料，不重試。
- StockTwits：本次未抓取（任務範圍限制，且無可用的穩定來源）。
- X / 新聞討論：WebSearch 僅找到 2026 年初至 5 月的內容，未找到 12 月的散戶或社群評論。
  - 2026 年初的媒體與投顧文章以正面為主，代表樣本：「海公公2026價位地圖」一類的長線看多論述。
  - 2025 年 12 月的評論認為鴻海仍處於上漲初期，屬於逢低買進的論調。
- 聲量：無法量化。缺乏可比較的提及次數資料，只能判定「無法評估」。
- 主要題材（來自已取得的新聞，時間偏早）：AI 伺服器出貨、GB300 系列出貨節奏、ASIC 專案、折疊 iPhone 的市占提升。分歧點集中在 GB300 出貨是否不如預期。

散戶傾向：無 12 月資料，判定為「無法判定」。

## Insider activity

Net 6mo：DATA_UNAVAILABLE（yf `insider` 回傳空清單，無法判斷近 6 個月的買賣方向與金額）。

持股結構（yf `major_holders`）：
- 內部人持股比例：約 12.4%
- 機構持股比例：約 31.8%（占流通股約 36.3%）
- 機構家數：約 440

Notable：無。

## Ownership shifts

yf `major_holders` 只提供單一時點的快照，缺少歷史比較，無法判斷機構持股是增加或減少。判定：趨勢 DATA_UNAVAILABLE。

## Net sentiment score

- 分析師面：偏多（強）。21 家買進、0 家持有或賣出，目標價多數高於 2026 年初的股價區間。
- 散戶面：無法判定（Reddit 與 StockTwits 皆無資料，X 與新聞無 12 月內容）。
- 內部人面：無法判定（insider 資料缺漏）。
- 綜合：偏多（Bullish），信心度低。原因是分析師一面的方向明確，但資料皆早於 12 月，且缺少散戶與內部人資料，無法確認最新狀態。

Divergence flag：無法判定。散戶傾向資料缺漏，無法與分析師傾向比較。

## 資料缺漏清單

- Reddit r/wallstreetbets、r/stocks：WebFetch 被拒，DATA_UNAVAILABLE
- StockTwits：未抓取，DATA_UNAVAILABLE
- yf `insider`：空清單，DATA_UNAVAILABLE
- 12 月當下的分析師評等變動與目標價：DATA_UNAVAILABLE
- 機構持股歷史趨勢：DATA_UNAVAILABLE

SENTIMENT REPORT COMPLETE
