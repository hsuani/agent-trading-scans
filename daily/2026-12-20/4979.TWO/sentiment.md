# Sentiment — 4979.TWO (華星光) as of 2026-12-20

> 資料時效注意: 本次可取得的散戶與新聞資料最新只到約 2026 年 11 月中旬，距離 as-of 日期約五週。12 月的股價與討論未能確認。

## Analyst consensus
2 buy / 0 hold / 0 sell（1 strongBuy + 1 buy，覆蓋樣本僅 2 位分析師）。Recent moves: yfinance 的 recommendations 歷史顯示近三個期間（0m、-1m、-2m）評級分布完全相同，沒有可見的升降評或目標價異動紀錄。

- 12 個月平均目標價約 475 元（來源為第三方投資網站頁面，日期不明，樣本僅 2 位分析師，參考價值有限）。
- 樣本太薄，單一分析師調整就會明顯改變分布，不宜視為穩定共識。

## Retail social
- Reddit: 無法取得。WebFetch 回報 www.reddit.com 無法連線（proxy 對該網域拒絕連線）。soft-fail，未納入評分。
- StockTwits / X: StockTwits API 因 DNS 無法解析（api.stocktwits.com 不在允許網域內）而失敗，soft-fail。X 無直接資料。
- 替代來源（台灣散戶與媒體）: WebSearch 只找到 Dcard 個股分析（日期不明）、UDN 產業文章、statementdog 題材分析、投資網站頁面。沒有可計量的提及次數，因此只能給定性判斷: 台灣繁體社群討論量屬低到中等，以深度分析文為主，缺乏即時情緒流。
- 散戶傾向: 混合。正面聲音集中在 800G DCI 放量與 CPO 接棒的 AI 題材。保守聲音集中在估值、客戶集中度與中國廠商價格競爭。
  - 正面代表句（改寫摘要，非原文）: 「速度越高，對雷射功率與封裝精度要求越高」，視為產業升級受惠。
  - 保守代表句（改寫摘要，非原文）: 「LPO 與 CPO 路線取捨，加上中國廠商價格戰」是主要挑戰。

### 主要題材 (Themes)
1. AI 資料中心 DCI 與 800G 批量生產，營收成長動能。
2. CPO / LPO 技術路線之爭，可能影響長期市占。
3. 估值偏高: 本益比約 64 倍（單一投資網站數字），明顯高於同業中位數。
4. 客戶集中與毛利率不確定。
5. 擴產與資本支出上修，折舊與良率爬坡可能壓縮獲利效率。
6. 中國廠商價格競爭。

### 基本面數字 (來自 statementdog 摘要，未獨立驗證)
- 第三季營收約 16.29 億 TWD，季增 26.4%，年增 51.4%。
- 單位: 第三季營收 16.29 億 TWD（以億計，與原文一致）。
- 11 月 16 日收盤約 341.5 元，單日下跌 9.89%（statementdog 記錄）。
- 股價區間快照 340–384 元，52 週區間 177–762 元。不同頁面快照日期不同，數字互有出入，僅供參考。

## Insider activity
Net 6mo: 無資料（yfinance insider 回傳空陣列）。

- 空陣列可能代表沒有交易，也可能代表 Yahoo 端未收錄台灣內部人申報。台灣內部人申報資料在 MOPS（公開資訊觀測站）較完整，本次未能查詢，屬資料缺口。
- Notable: 無可識別的 CEO / CFO / 其他內部人交易紀錄。
- 內部人持股比例約 12.0%（major_holders）。

## Ownership shifts
- insidersPercentHeld 約 12.0%
- institutionsPercentHeld 約 31.5%（流通股口徑約 35.8%）
- institutionsCount 約 40
- 歷史持股變化趨勢: 工具未提供時序資料，無法判斷集中度是升或降。

## Net sentiment score
Composite: neutral（信心: 低）

- 分析師面: 偏多，但 2 位樣本且無近期異動，權重低。
- 散戶面: 混合偏多於題材、偏空於估值。Reddit 與 StockTwits 皆失敗，有效散戶樣本幾乎為零，只能用媒體與深度文章代替。
- 內部人面: 無資料，中性處理。
- 綜合: 題材面看好、估值與集中度面保留，整體歸為 neutral。信心低，主因是資料時效、樣本數與來源缺口。

Divergence flag: no（無法可靠判定）。分析師面偏多、散戶面混合，表面上有分歧，但散戶樣本來自文章而非即時crowd，不足以構成可靠的背離訊號。若日後取得 Reddit 或 PTT 即時討論，應重新評估。

## Data gaps and soft-fails
- Reddit (r/wallstreetbets, r/stocks): 連線被拒絕，無資料。
- StockTwits: DNS 解析失敗，無資料。
- yfinance 部分端點: Yahoo cookie/crumb 取得失敗，但 recommendations / rec_summary / major_holders 仍有回傳。
- 內部人交易: 空結果，建議人工查 MOPS 申報資料。
- 價格快照來源 (WebSearch): 日期不一，未用於本報告的評分。

SENTIMENT REPORT COMPLETE
