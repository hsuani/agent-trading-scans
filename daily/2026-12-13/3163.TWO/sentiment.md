# Sentiment — 3163.TWO (波若威) as of 2026-12-13

資料可信度提示：本次資料大部分來源受限。Yahoo Finance（fc.yahoo.com、query2.finance.yahoo.com）與 TWSE（mis.twse.com.tw）經 agent proxy 回傳 403，StockTwits API 無法解析，Reddit 無法存取。分析師與持股資料多數來自本機快取，日期不明。下列結論信心偏低，應與其他來源交叉驗證。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| Strong Buy | 0 | |
| Buy | 1 | |
| Hold | 0 | |
| Sell | 0 | |
| Strong Sell | 0 | |

- 目前僅 1 位分析師評等（買進），樣本數極小，不足以代表市場共識。
- `recommendations` 指令回傳的歷史評等變動與 `rec_summary` 相同，只有單一筆當期紀錄，無法判斷近期升降評或目標價變化。
- 目標價資料：DATA_UNAVAILABLE。

## Institutional ownership & flow

| 指標 | 數值 | 來源 |
|---|---|---|
| 內部人持股比例 (insidersPercentHeld) | 11.26% | yf major_holders（快取） |
| 機構持股比例 (institutionsPercentHeld) | 10.35% | yf major_holders（快取） |
| 機構占流通股比例 (institutionsFloatPercentHeld) | 11.67% | yf major_holders（快取） |
| 機構家數 (institutionsCount) | 25 | yf major_holders（快取） |
| 機構持股明細 (inst_holders) | DATA_UNAVAILABLE | 回傳空清單 |

- 機構持股占比偏低（約 10%），家數 25 家，屬小型股的典型結構。
- 無法取得季度變化，因此「機構集中度趨勢」判定為 DATA_UNAVAILABLE。內部人持股約 11%，與機構持股接近，代表前 10 大股東結構中內部人占比不低。
- 三大法人買賣超：未從本次來源取得官方逐日資料（TWSE 被阻擋）。

## Insider transactions

- 近 6 個月內部人交易（`insider`）：DATA_UNAVAILABLE。工具回傳空清單，無法區分「確實無申報」與「來源失敗」。
- 淨買賣金額、申報人身分（董事長 / 總經理 / 財務長等）：DATA_UNAVAILABLE。
- 建議另行查詢公開資訊觀測站（MOPS）的董監事持股申報，以確認。

## Retail / social sentiment

- **Reddit（r/stocks、r/wallstreetbets）**：無法存取（WebFetch 拒絕 www.reddit.com），本次無資料。
- **StockTwits**：api.stocktwits.com 無法解析，本次無資料。
- **X / 新聞 / 台灣論壇**：僅做一次 WebSearch。搜尋結果未標明發文日期，無法確認為 2026 年 12 月的討論。
  - CMoney 股市社群：短線留言偏向看籌碼與法人買超作為底部支撐，同時有人擔心股價易受大盤拖累、情緒偏弱。
  - 長線討論聚焦 AI、高效能運算與光通訊（CPO）供應鏈題材，部分留言認為供應鏈改善可支撐長線表現。
  - 留言內容為單次搜尋摘要，樣本數與提及量無法量化。
- **討論量**：DATA_UNAVAILABLE（無法取得提及次數，無法與歷史水準比較）。
- **主要主題（依搜尋結果）**：
  1. 光通訊 / CPO 與 AI 供應鏈題材
  2. 法人買超與籌碼面
  3. 估值偏高的疑慮
  4. 大盤連動風險

## 基本面與價格資料的矛盾（供參考，非情緒結論）

- 搜尋結果顯示本益比約 81.6 倍、市帳率約 17.8 倍，明顯高於同業中位數，估值偏高是多方與空方都會提到的焦點。
- 除權息：2026-07-28 除息，每股現金股利 1.75 元。
- 2026 年 5 月營收約 2.12 億 TWD（年增約 30%），並由虧轉盈。
- 價格資料互相矛盾：一個來源提到 2026-07-28 有 1.175:1 拆股、收盤 583 元；另一個來源顯示 705 元、單日跌 7.36%。兩者時點不一致，本報告不採用任何價格數字，應以行情資料源確認拆股事件與最新股價後再使用。

## Divergence flags

- 分析師面：1 位買進，樣本過少，只能視為中性偏多的弱訊號。
- 散戶面：依搜尋結果為短線分歧、長線偏樂觀（AI / CPO 題材），情緒並未一面倒。
- 內部人與機構面：資料不足，無法判斷是否與散戶或分析師方向背離。
- 判定：**資料不足，無法確認是否存在背離（divergence flag = 無法判定）**。

## Summary table

| 面向 | 判讀 | 信心 | 依據 |
|---|---|---|---|
| 分析師共識 | 中性偏多（僅 1 位買進） | 低 | rec_summary（快取） |
| 機構持股 | 占比低、家數少，結構中性 | 低 | major_holders（快取） |
| 內部人交易 | DATA_UNAVAILABLE | — | insider 空清單 |
| 散戶情緒 | 分歧，短線偏弱、長線偏多題材 | 低 | 單次 WebSearch，無日期 |
| Reddit / StockTwits | DATA_UNAVAILABLE | — | 來源封鎖 |
| 綜合情緒分數 | **中性（信心低）** | 低 | 以上資料不足 |
| 背離旗標 | 無法判定 | — | 資料不足 |

## Net sentiment score

Composite：**中性（neutral），信心低**。

理由：分析師樣本僅 1 人且為買進，散戶討論分歧，內部人與社群量化資料均缺。沒有足夠證據支持偏多或偏空的判斷。若後續來源恢復（Yahoo、TWSE、MOPS、StockTwits、Reddit），應優先補齊：完整分析師評等與目標價、近 6 個月內部人申報、三大法人買賣超，以及拆股事件的正確時點與股價。

本報告不構成交易建議。

SENTIMENT REPORT COMPLETE
