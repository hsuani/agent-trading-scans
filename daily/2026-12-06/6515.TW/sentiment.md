# Sentiment — 6515.TW (穎崴) as of 2026-12-06

## 資料來源狀態

| 來源 | 狀態 |
|---|---|
| yf recommendations / rec_summary | 成功（Yahoo cookie/crumb 失敗，但資料有回傳） |
| yf insider | 回傳空陣列，無資料 |
| yf major_holders | 成功 |
| Reddit r/wallstreetbets、r/stocks | 失敗：工具回報 "unable to fetch from www.reddit.com"，無法取得 |
| StockTwits | 失敗：DNS 無法解析 api.stocktwits.com |
| WebSearch（英文與中文） | 成功，但多為資料頁與舊新聞，無 2026-12 當月的散戶評論 |

## Analyst consensus

rec_summary 目前為 **12 buy / 0 hold / 0 sell**（strongBuy 4、buy 8）。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m（當月） | 4 | 8 | 0 | 0 | 0 |
| -1m | 4 | 8 | 0 | 0 | 0 |
| -2m | 4 | 8 | 0 | 0 | 0 |
| -3m | 4 | 7 | 0 | 0 | 0 |

近期變化：過去約三個月唯一可見的變化是 buy 由 7 增為 8，評級沒有降級。yf 的 recommendations 工具只回傳彙總快照，沒有逐筆升降評等紀錄，因此無法確認個別券商的升降級日期。

目標價（僅來自搜尋結果，未經驗證）：
- 搜尋結果提到平均 12 個月目標價約 NT$12,112，但與 Investing.com 的 buy 家數（10 家）與 yf 的 12 家不一致。
- 搜尋摘要提到 Nomura buy、目標價 NT$8,315（2026-07）；Citi 目標價 NT$13,000（2026-05）。這兩筆日期與金額都無法用原始券商報告核實。
- 同一批搜尋結果中的現價差異很大：Goodinfo 約 NT$4,775，Investing.com 頁面為 NT$6,250，Yahoo 頁面為較早的 1 月資料。價格來源不一致，目標價與現價的比較只能作為參考。

## Retail social

- Reddit：本次無法取得任何貼文。無法判斷 buzz 量與散戶傾向。
- StockTwits：DNS 失敗，無資料。
- X / 新聞：本次搜尋未找到 2026-12 當月的散戶意見。搜尋結果以資料頁為主（Goodinfo、Yahoo 股市、MoneyWeekly、經濟日報等），沒有可引用的散戶語錄。
- 近期股價表現（依 Goodinfo 月表）：2026 年數個月大幅下跌，其中 7 月約 -28%、10 月約 -23%。這是價格事實，不是散戶情緒資料。
- 投資人關注主題（依搜尋摘要中的新聞標題）：AI / HPC 需求、2026 年營收走勢、股東會後的董事改選、以及挪威主權基金持股超過 5% 的新聞。
- 散戶傾向：無法判定（資料不足）。

## Insider activity

Net 6mo：無法計算。yf insider 回傳空陣列，無任何申報資料。

補充背景（來自搜尋摘要，未核實）：
- 2026-06-17 股東常會完成董事全面改選，董事長暨總經理為王嘉煌。
- 建議到公開資訊觀測站（MOPS）查詢董監事持股轉讓事前與事後申報，以取得 6 個月淨買賣金額。

## Ownership shifts

| 指標 | 數值 | 來源 |
|---|---|---|
| 內部人持股比例 | 29.35% | yf major_holders |
| 機構持股比例（占總股本） | 26.05% | yf major_holders |
| 機構持股比例（占流通股） | 36.87% | yf major_holders |
| 機構家數 | 121 | yf major_holders |
| 外資持股比例（11/30） | 約 22.65% | Goodinfo 搜尋摘要 |

趨勢：本次無法取得逐期機構持股變化，無法判斷集中度是升或降。搜尋摘要提到挪威主權基金持股超過 5%，但未見其他大股東異動的報導。

## 基本面對照（僅供交叉檢查，未重新推導）

- 2025 全年營收約 78.57億 TWD，年增約 35.5%。
- 2025 年 12 月單月營收約 9.28億 TWD。
- 2025 年 EPS 約 NT$46.93（搜尋摘要）。
- 單位檢查：EPS 46.93 與現價 NT$4,775 相除，本益比約 100 倍。此數值與 NT$6,250 或其他價格來源的差異很大，價格來源未能核實，本報告不採用此 P/E。

## Net sentiment score

- 分析師面：偏多（12 buy / 0 hold / 0 sell，buy 數近三個月小幅增加，無降評）。信心中等，因為目標價與家數在不同來源之間不一致。
- 散戶面：無資料，無法評估。
- 內部人面：無資料，無法評估。
- 綜合：**中性偏多，信心低**。分析師一面偏多，但散戶與內部人兩個維度缺資料，且股價在 2026 年數次大跌，市場交易情緒與分析師評等之間可能有落差，尚未能確認。

Divergence flag：**無法判定**。散戶傾向資料缺失，因此無法判斷是否與分析師傾向相反。

## 後續待補

1. 允許 api.stocktwits.com 網路存取後重試 StockTwits。
2. Reddit 被阻擋，需確認 session 網路設定或改用其他來源。
3. 到 MOPS 查詢董監事持股轉讓申報，補足 insider 6 個月淨額。
4. 核實目標價與券商家數，以原始券商報告或 Yahoo 即時頁為準，並統一現價來源。

無交易建議。

SENTIMENT REPORT COMPLETE
