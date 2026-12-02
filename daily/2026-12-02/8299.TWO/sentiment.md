# Sentiment — 8299.TWO (群聯 Phison) as of 2026-12-02

**工具對照：** 任務指定的 `ratings` 與 `holders` 不是 `yf.py` 的有效參數，實際改用 `rec_summary` / `recommendations`、`major_holders` / `inst_holders`。

## Analyst consensus
目前 13 位分析師：4 Strong Buy / 7 Buy / 0 Hold / 2 Sell / 0 Strong Sell（0m 期間）。
- 近期變化：與前一期（-1m）相比，Hold 由 1 降為 0，Sell 由 1 升為 2，Buy 類數量不變。這與 11 月外資評等下修至「減碼」(Underweight) 的新聞吻合，但 yfinance 不直接標示評等來源，「減碼」對應 Sell 為推論。
- 歷史 -2m 與 -1m 期間結構相近（4 SB / 7 B / 1 H / 1 S），顯示共識在 11 月前相對穩定。
- 目標價：
  - 11 月外資下修目標價由 2,588 元調至 1,357 元，新聞稱該外資承認先前估值模型有計算錯誤。此數字與 7 月市場均價約 2,977 元落差大，未能交叉驗證，標記為待確認。
  - 7 月 Investing.com 平均目標價約 2,977 元（TWD/股），資料日期 2026-07-31，非最新。
  - 5 月一家法人將目標價由 2,300 元上修至 3,000 元，並預估 2026 EPS 約 304.67 元。此 EPS 與另一篇文章的 2026 預估 EPS 92 元差距極大，兩者口徑可能不同，未能確認。
- 11 月下修理由（新聞摘述）：傳統模組毛利率承壓、第三季毛利率低於預期、企業級與 AI PC 用 SSD 可能拖累毛利率。
- 股價參考（TWD/股，皆為新聞快照，非即時行情）：2026-03 盤中跌停 1,595 元；2026-05 盤中一度 2,670 元；2026-07-31 成交 1,495 元。

## Retail social
- **Reddit (r/wallstreetbets, r/stocks):** DATA_UNAVAILABLE。WebFetch 無法連線 www.reddit.com。
- **StockTwits:** DATA_UNAVAILABLE。api.stocktwits.com 無法解析（DNS ENOTFOUND），需在 session 網路設定中允許該網域。
- **X / 新聞與論壇：** WebSearch 僅找到新聞與法人報告，未找到 2026 年 12 月的散戶討論。最新一則為 11 月外資下修。散戶討論聲量與傾向無法量化，無法判斷 retail tilt。
- **Retail buzz volume:** DATA_UNAVAILABLE。
- **Themes（由新聞推得，非散戶原文）：**
  - NAND 與 AI 儲存題材（多數法人仍看好）
  - 毛利率能否維持（11 月下修的主要論點）
  - 股價波動大（3 月跌停、5 月攻上 2,670 元）
  - 本益比估值（一篇文章稱以 2026 EPS 92 元計，股價約 2,020 元時本益比約 22 倍）

## Insider activity
Net 6mo: DATA_UNAVAILABLE（`yf.py insider` 回傳空陣列 `[]`，無法確認是否為真實零交易或資料缺漏）。
- 新聞提及：執行長潘健成於 2025 年 12 月透過承鑠投資加碼約 40 張（約 4 千萬元）。該筆交易在 6 個月窗口之外，僅作背景參考，不計入淨額。
- 此來源為新聞，非交易所申報資料，金額亦為新聞概略數字。

## Ownership shifts
- 內部人持股約 15.83%（`major_holders`）。
- 機構持股約 20.50%，佔流通股約 24.35%，機構家數 183 家。
- `inst_holders` 回傳空陣列，個別機構明細為 DATA_UNAVAILABLE。
- 持股變化趨勢（季度對比）為 DATA_UNAVAILABLE，僅有單期快照。

## Net sentiment score
- **Analyst 側：偏多（中等信心）。** 13 家中 11 家為 Buy 類（約 85%），但近期出現兩家 Sell 且 11 月目標價大幅下修，分歧擴大。
- **Retail 側：DATA_UNAVAILABLE。** Reddit、StockTwits 皆無法取得，僅能以新聞代替，信心低。
- **Insider 側：DATA_UNAVAILABLE。**
- **綜合：中性偏多，信心低。** 主要依據為分析師共識，缺少散戶與內部人資料，無法做完整加權。
- **Divergence flag：無法判定（retail 資料缺失）。** 若僅比較已知資料，分析師側為偏多但近期轉保守，與新聞敘事一致，未見明顯背離。

## 資料來源
- yf.py: `rec_summary`, `recommendations`, `insider`（空）, `major_holders`, `inst_holders`（空）
- WebSearch 新聞：
  - https://wantrich.chinatimes.com/news/20261111900103-420101 (11 月外資下修)
  - https://wantrich.chinatimes.com/news/20260511900228-420101 (5 月法人上修)
  - https://uanalyze.com.tw/articles/9015944037 (潘健成加碼)
  - https://www.moneyweekly.com.tw/ArticleData/Info/Article/209509/ (本益比分析)
  - https://hk.investing.com/equities/phison-electronics (7 月快照)
  - https://stockanalysis.com/quote/tpex/8299/forecast/ (共識快照，6 月)

SENTIMENT REPORT COMPLETE
