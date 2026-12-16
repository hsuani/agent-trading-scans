# Sentiment — 2368.TW 金像電 as of 2026-12-17

## 資料狀態與限制

- Yahoo 端點在本次執行被代理以 403 擋下（query2.finance.yahoo.com、fc.yahoo.com 等）。yf 的 `insider` 與 `inst_holders` 回傳空陣列，原因可能是抓取失敗，不能解讀為「零交易」或「無機構資料」。
- Reddit 與 StockTwits 依指示未查詢，列為 DATA_UNAVAILABLE。
- 環境系統時間為 2026-12-16，本報告依指定日期 2026-12-17 撰寫。

## Analyst consensus

yf `rec_summary` 四期快照一致：共 9 家分析師，1 家強力買進（strongBuy）、8 家買進（buy）、0 家持有、0 家賣出。**買進比例（BUY %）為 100%（9/9）**，依 yf 計數。期間快照無變化，但無法確認是否為最新即時數據。

平均目標價：yf 無資料，DATA_UNAVAILABLE。WebSearch 聚合站數字彼此不一致，且日期與幣別標示不清：
- stockanalysis（S&P Global，9 家）：平均約 1,475，標示為「$」，推測應為 TWD；區間 750 至 1,810。
- investing.com：12 個月平均約 1,485 TWD。
- valueinvesting.io：12 個月平均約 1,491 TWD。
- TradingView 舊快照約 276 TWD，應為過時或未調整數字，不採用。

近期評等與目標價變動（新聞來源，部分報導未標月份）：
- 大和資本：買進，目標價由 1,100 上調至 1,380（約 +25%），2026/2027 EPS 預估 36.2 / 54.5 元，以 30 倍 P/E 估值。**內部一致性檢查**：30 × 36.2 ≈ 1,086，30 × 54.5 ≈ 1,635，兩者皆不等於 1,380，估值基準年不明，需回原報告核對。
- 文中提及單日大漲 95 元收 1,150 元、創歷史新高，報導未標明月份，依語境推測為 2026 年 12 月中，未核實。
- 美系券商：上修 2026–2028 EPS 至 35.1 / 52.2 / 65.3 元，以 2027 年 22 倍 P/E 評價，文中未列目標價。
- 美銀證券：目標價由 755 上調 19.2% 至 900，維持買進，日期未明。
- 投顧（2026 年 1 月）：目標價 1,020，買進。
- 歷史脈絡（2025 年 11 月）：大摩 525、大和 565、里昂 650、高盛 700。

基本面動能（新聞）：
- 2026 年 8 月合併營收 103.84 億元，年增 76.39%。
- 2026 年 11 月合併營收 93.69 億元，年增 71.8%。月減約 5.5%，與 10 月約 99.1 億的反推值一致。
- 2026 年 1–11 月累計營收 926.61 億元，年增 70.1%。
- 最近可見的收盤價為 1,020 元（11/30，單日 +9.8%），但各網站價格快照時點不一致（692 至 1,420 元都有），**目前股價 DATA_UNAVAILABLE**，不以任何快照代替即時價。

## Retail social

- Reddit：DATA_UNAVAILABLE（依指示未查詢）。
- StockTwits：DATA_UNAVAILABLE（依指示未查詢）。
- PTT / Dcard：DATA_UNAVAILABLE，WebSearch 未找到相關討論串。
- CMoney 股市社群（WebSearch 摘要，單一聚合頁）：多空分歧，偏謹慎。悲觀一派認為風險偏高，並預估股價可能落到 500 元左右，有網友留言「完全看不到希望的一隻」。樂觀一派看好 PCB 與 AI 題材，並觀察到主動式 ETF 與法人買超。
- 聲量（buzz volume）：DATA_UNAVAILABLE，無提及次數資料，無法與基準比較。
- 散戶傾向：偏分歧、略偏悲觀，信心低（樣本僅一個聚合頁）。
- 主要話題：AI 伺服器與 ASIC 客戶需求、營收高成長、高位震盪與估值風險、法人持股能否支撐股價。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。yf `insider` 回傳空陣列，且 Yahoo 端點本次被擋，不能判定為無交易。Notable：DATA_UNAVAILABLE。
補充：yf `major_holders` 顯示內部人持股比例 30.27%，這是持股結構數字，不是交易數字。建議之後以台灣公開資訊觀測站（MOPS）的董監持股申報補查，或於 Yahoo 恢復後重跑。

## Ownership shifts

- 機構持股比例 40.56%，機構家數 248 家（yf `major_holders`）。
- 機構持股占流通股比例 58.17%。交叉檢查：1 − 30.27% ≈ 69.73%，40.56% ÷ 69.73% ≈ 58.2%，與 yf 數字一致。
- 機構持股趨勢：DATA_UNAVAILABLE。只有單一快照，`inst_holders` 為空，無時間序列，無法判斷增減。

## Net sentiment score

- 分析師：偏多。方向信心中高，目標價幅度信心低（聚合站數字互相矛盾）。
- 散戶：混合偏謹慎，信心低。
- 內部人：DATA_UNAVAILABLE。
- 機構持股：中性，無趨勢資料。
- **綜合：偏多（信心中低）**。主要由分析師一面倒買進與營收高成長支撐，散戶情緒未明顯跟進。

**Divergence flag：有條件是**。散戶摘要略偏悲觀，分析師則 9 家全數買進，方向相反；但散戶樣本只有一個聚合頁，PTT 與 Dcard 皆無資料，證據薄弱，不宜當作強訊號。本報告不提供交易建議。

## 關鍵來源

- yf：`rec_summary`、`insider`、`major_holders`、`inst_holders`（本次執行）
- stockanalysis.com/quote/tpe/2368/forecast/
- in.investing.com/equities/gold-circuit-e-consensus-estimates
- valueinvesting.io/2368.TW/estimates
- money.udn.com (多篇報導)
- finance.technews.tw/2026/12/08/gce-2368-202611-financial-report/
- cmoney.tw/follow/channel/stock-2368

## 摘要表

| dimension | reading | source |
|---|---|---|
| 分析師評等 | 9 家：1 強力買進 + 8 買進，0 持有，0 賣出；BUY % = 100% | yf rec_summary（四期快照一致） |
| 平均目標價 | 約 1,475–1,491 TWD（聚合站，日期與幣別未核實） | stockanalysis / investing.com / valueinvesting.io（WebSearch） |
| 近期目標價調整 | 大和 1,100 → 1,380 TWD，買進；內部估值數字不一致，待核 | udn / money.udn.com（WebSearch） |
| 基本面動能 | 11 月營收 93.69 億 TWD，年增 71.8%；1–11 月 926.61 億，年增 70.1% | technews / udn（WebSearch） |
| 目前股價 | DATA_UNAVAILABLE（快照時點不一致） | WebSearch 多來源 |
| 散戶社群（CMoney） | 分歧，略偏悲觀，信心低 | cmoney.tw（WebSearch 摘要） |
| Reddit / StockTwits | DATA_UNAVAILABLE（依指示未查） | 未查詢 |
| PTT / Dcard | DATA_UNAVAILABLE（無討論串） | WebSearch |
| 聲量 | DATA_UNAVAILABLE | 無資料 |
| 內部人交易 6 個月 | DATA_UNAVAILABLE（yf 空陣列，Yahoo 被擋） | yf insider |
| 內部人持股比例 | 30.27% | yf major_holders |
| 機構持股比例 | 40.56%，248 家；占流通股 58.17% | yf major_holders |
| 機構持股趨勢 | DATA_UNAVAILABLE（無時序） | yf inst_holders（空陣列） |
| 綜合情緒 | 偏多，信心中低；散戶與分析師有潛在分歧，證據薄弱 | 本報告綜合判斷 |

SENTIMENT REPORT COMPLETE
