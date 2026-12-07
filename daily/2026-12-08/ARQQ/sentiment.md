# Sentiment — ARQQ as of 2026-12-08

## Analyst consensus
資料狀態: `yf ARQQ recommendations` 與 `yf ARQQ rec_summary` 回傳空陣列 (Yahoo cookie/crumb 連線失敗)，無法取得 buy/hold/sell 當前分布，也無近期升降評等與目標價變動的結構化資料。

替代來源 (WebSearch 彙整，多為舊資料或 AI 評分):
- Benzinga: 1 位分析師覆蓋，平均目標價 60 USD，但共識快照標註為 2025-09，視為過時。
- TipRanks AI 評分: Neutral 46，目標價 46 USD (自動化評分，非分析師評等)。另一頁標示 sentiment 為 Negative。
- TipRanks 文章: 定調為 Hold，指出股價一年內漲逾 400%、動能指標顯示可能超買。
- 覆蓋極薄，共識不具統計意義。

## Retail social
- Reddit (r/wallstreetbets、r/stocks): 無法存取 (WebFetch 被阻擋)，本次無樣本。
- StockTwits: 無法解析 api.stocktwits.com，本次無樣本。需在 session 網路設定中允許此網域後才能重試。
- X / 新聞與論壇: WebSearch 能取得的意見多來自 TipRanks 部落格與 Seeking Alpha。TipRanks 統計 4 位部落客，情緒中性；其中 1 位看空 (Seeking Alpha 的 Tangerine Tan Capital)。新聞情緒約 50%，低於板塊平均 62%。Seeking Alpha 文章標題偏空，例如「Maintaining Arqit With A Sell」。Benzinga 期權流顯示 P/C 1.09 (偏空)，空單比率 17.8% 且據報下降，時間戳不明。
- 聲量: 無法量化 (社群來源全數缺失)。
- 主要論點 (依可得來源): 量子加密概念題材與股價大漲後的估值、缺乏明確催化劑、財務表現弱。

## Insider activity
資料窗口: 2026-06-08 至 2026-12-08 (yfinance 資料最新至 2026-10-16)。

| 項目 | 金額 (USD M) | 說明 |
|---|---|---|
| 公開市場賣出 (Sale) | 約 2.68 | 合計約 40 筆，有價格紀錄 |
| 公開市場買入 (Purchase) | 0 | 窗口內無 |
| 衍生性證券行使 (Conversion, 行使價 2.50) | 約 11.98 (不計入買賣) | 6/3 Calabria 12 萬股、6/5 Ritchie 7.4 萬股、9/22 Lefebvre d'Ovidio 460 萬股 |

淨值: 約 -2.68M USD (純賣出，未計行使)。

主要交易:
- 2026-07-01 Lefebvre d'Ovidio Manfredi (Director): 賣出 5.44 萬股，約 1.64M USD，價格 30.07-30.24，為窗口內最大單筆。
- 2026-07-02 Andrew Leaver (CEO): 賣出 9,893 股，約 249K USD，價格 25.20。
- 2026-10-02 / 10-05 / 10-06 CEO Leaver 與 CFO 以外高管多日連續小額賣出，價格約 24.47、23.78、24.19。
- 2026-10-13 CEO Leaver: 賣出 2,573 股，約 42K USD，價格 16.40。
- 其他: General Counsel Patrick Willcocks、Officer Paul Feenan、Nicholas Nilan、COO Ben Wilder、Director Garth Ritchie 多次小額賣出。
- CFO Nicholas Pointon 的賣出在 2026-04，超出窗口。

觀察:
- 賣出價格從 7 月約 30 USD 下滑到 10 月中約 16.40 USD，賣出分布廣 (CEO、GC、COO 與多位董事、高管)，屬於廣泛性減持。
- 多日同價、小額、連續的賣出，樣式可能與計畫性賣出或稅務相關；資料未標示 10b5-1 計畫，無法確認。
- 驗算: 10-06 Leaver 2,398 股 × 24.19 ≈ 58,004 USD，與資料 58,011 USD 吻合。
- 9/22 Lefebvre d'Ovidio 的 460 萬股行使 (行使價 2.50) 金額極大，資料未顯示對應賣出，屬於結構性持股變動，需另行核對 Form 4 才能判斷其意圖。

## Ownership shifts
- 機構持股 82.3% (流通股占比 85.0%)，機構數 98 家。
- 內部人持股 3.1%。
- 單一時點快照，無歷史序列，無法判定機構集中度趨勢。

## Net sentiment score
- 分析師: 中性偏保守 (覆蓋極薄，AI 評分 Neutral 46 / Hold)。信心低。
- 內部人: 偏空 (6 個月淨賣約 2.68M USD，廣泛賣出，價格由高走低)。信心中等，因為資料只到 10 月中。
- 零售: 無資料。
- 新聞/部落客: 中性偏空 (4 位部落客中 1 位看空，新聞情緒低於板塊)。
- 綜合: 偏空 (bearish lean)，信心低。主因為內部人淨賣出，且零售資料缺失使綜合判斷的可靠度下降。
- Divergence flag: 無法判定。零售 tilt 無資料，無法比對與分析師的方向差異。若之後補到 StockTwits 或 Reddit 樣本，且其偏多，則可能形成與內部人/分析師相反的背離訊號。

## 資料缺口與備註
- Yahoo 分析師評等 (recommendations, rec_summary) 為空，需待 Yahoo 連線恢復。
- Reddit 與 StockTwits 無法存取。
- 下一次財報日為 2026-12-16 (TipRanks)，在 as-of 日之後，屬於待確認催化劑。
- 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
