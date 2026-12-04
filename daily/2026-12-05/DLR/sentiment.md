# Sentiment — DLR as of 2026-12-05

注意: 系統日期為 2026-12-04，任務指定 DATE 為 2026-12-05；yf 工具未回傳資料時間戳，分析師計數的期間標示僅為 "0m"，無法確認確切截止日。超過 2026-12-05 的資料一律視為未知。

## Analyst consensus

當前 (yf rec_summary, 0m) 共 34 家: 6 Strong Buy / 24 Buy / 4 Hold / 0 Sell / 0 Strong Sell，買進比例約 88%，無賣出評級。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m (當前) | 6 | 24 | 4 | 0 | 0 |
| -1m | 5 | 24 | 5 | 0 | 0 |
| -2m | 5 | 24 | 5 | 0 | 0 |

近期動向: 最近一個月多一家 Strong Buy，Hold 減一家，屬小幅上修。近期評級與目標價的個別事件，僅能從新聞得知，且日期不明:
- Wolfe Research 由 Peer Perform 升至 Outperform，目標價 $194 (日期不明)。
- Scotiabank 調降目標價至 $189，維持 Outperform (日期不明)。

資料缺口: yf recommendations 回傳內容與 rec_summary 完全相同，沒有逐家券商的評級變動歷史，無法確認具體的升降評與目標價異動時序。WebSearch 找到的 Barchart 報導 (約 2026 年 5 月，已過時) 提到 33 家分析師、21 Strong Buy / 2 Moderate Buy / 10 Hold、平均目標價 $215.60。該數字與 yf 的計數不一致，來源與日期皆不同，本報告不採用。

## Retail social

- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 public JSON 皆回傳無法存取 (WebFetch 被拒)，已軟失敗。WebSearch 未找到 2026 年 r/wallstreetbets 或 r/stocks 上 DLR 的討論串；唯一可見的 Reddit 提及追蹤頁為 2025 年 6 月快照，不足以代表當前情緒。無法抽樣代表性貼文。
- StockTwits: 無法取得。api.stocktwits.com 無法解析 (DNS 失敗)，需在 session 網路設定中允許該網域後才能重試。
- X: WebSearch 未找到 2026 年 X 上 DLR 的可用貼文。
- Tilt: 無法判定零售傾向 (bullish / bearish / mixed 皆無足夠樣本)。
- Themes (由新聞與分析評論歸納，非零售原文):
  - AI 資料中心需求 (被描述為 AI 基礎建設的「房東」)，為主要多方論點。
  - 高槓桿 REIT 對利率敏感，為主要空方論點。
  - 既有資料中心改造成 AI 用途約需 18 個月，為執行風險。
  - 過去因 DeepSeek 能效模型疑慮曾下跌約 10%，顯示對需求敘事敏感。
- 聲量: 無法與歷史基準比較，定性為「無法評估」。

## Insider activity

6 個月窗口 (2026-06-05 至 2026-12-05):
- 買入: $0 (無公開市場買進)。
- 賣出: 約 $0.039M (US$38,792)。Mark R. Patterson (Director) 於 2026-08-27 以約 $193.96 賣出 200 股，直接持有 (D)。
- 窗口外但相關的紀錄 (僅供脈絡參考，不計入淨額):
  - CEO Andrew P. Power 於 2025-09-15 以約 $175 賣出 58,000 股，約 $10.16M。
  - Director Mary Hogan Preusse 於 2025-12-01 賣出 4,166 股，約 $0.66M。
  - CFO Matt Mercier 於 2024-12-12 賣出 2,518 股，約 $0.47M。
  - 2026-05-29 (Mandeville) 與 2026-03-13 (Kornegay) 為獎勵授予，非市場交易。
- 淨額: 約 -$0.039M (淨賣出)，金額極小，且為董事層級、非 CEO/CFO。
- 注意: 資料最後一筆為 2026-08-27，之後 3 個月無任何紀錄，可能是資料延遲，或確實無申報。建議以 SEC Form 4 核對。

## Ownership

- 機構持股比例 yf 回傳 100.2%，超過 100%，屬資料異常 (可能為聚合重複計算)，不可直接採信。
- 機構數量 1,827 家。
- 內部人持股約 0.03%。
- 缺口: 無歷史時間序列，無法判斷機構集中度的增減趨勢。

## Net sentiment score

綜合: 偏多 (bullish-leaning)，信心: 低至中。
- 分析師面: 強偏多。88% 買進評級、0 賣出，近期小幅上修。
- 內部人面: 輕微淨賣出，金額小，為董事層級，影響中性偏空但權重低。
- 零售面: 無法評估 (Reddit 與 StockTwits 皆無法取得，X 與 WebSearch 無 2026 年可用樣本)。
- 新聞語氣: 建設性但非一面倒，AI 需求為主要多方敘事，利率槓桿與改造時程為主要空方風險。
- 信心降低的原因: 零售資料完全缺漏，分析師評級的歷史時序不可得，insider 資料可能停留在 2026-08-27，機構數據有異常。

Divergence flag: 無法判定。缺少零售傾向，無法與分析師傾向比較，故無法標示是否背離。

## 資料狀態與來源

- yf rec_summary / recommendations / insider / major_holders (recommendations 與 rec_summary 內容相同)。
- WebSearch 新聞與分析師彙整 (多為 2026 年 3 月至 5 月前後的過時或鏡像頁面，日期不完整，僅作定性參考)。
- Reddit 與 StockTwits 失敗，已記錄，未重試。

SENTIMENT REPORT COMPLETE
