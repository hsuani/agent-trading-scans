# Sentiment — QBTS as of 2026-12-29

資料狀態：Reddit（r/wallstreetbets、r/stocks）與 StockTwits 無法連線，列為 DATA_UNAVAILABLE；Yahoo 部分端點 403 但 yf 工具回傳快取資料。以下以 yf 工具與網路搜尋結果為主。

## Analyst consensus

| 評級 | 家數 | 期間 |
|---|---|---|
| Strong Buy | 1 | 0m（當期） |
| Buy | 14 | 0m（當期） |
| Hold | 3 | 0m（當期） |
| Sell / Strong Sell | 0 / 0 | 0m（當期） |

當期合計 18 家：15 買進（含 Strong Buy）/ 3 持有 / 0 賣出。
近四個月趨勢：Buy 數穩定在 14，Hold 由 2 增至 3 後維持；無賣出評級。
目標價：yf 工具未提供；搜尋結果引用 MarketBeat（2026-12-22）平均目標價 $28.15，評級為 "Moderate Buy"（13 買、1 持有）。與 yf 家數略有出入，以 yf 為準。
近期升降評：DATA_UNAVAILABLE（yf 歷史評級變動明細未取得，僅有彙總計數）。

## Retail social

- Reddit：DATA_UNAVAILABLE（r/wallstreetbets 與 r/stocks 搜尋均被拒，無法取樣貼文與提及量）。
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需由使用者於 session 網路設定中允許該網域）。
- X / 新聞聊天：網路搜尋可見的散戶觀點以 Tradestie 為主，其散戶情緒欄位偏多，預期突破至 $14–$16，甚至 $20；但同一頁技術面評分僅 23/100，判定為強勢下跌趨勢。
- 其他來源：Benzinga 多空頁面與 Defense World（2026-12-17）可見，但本次未取得可量化的多空比例。
- 提及量（相對常態）：DATA_UNAVAILABLE，無法量化。
- 主要題材（由搜尋結果歸納）：
  1. 量子運算題材與 2027 年展望的成長敘事。
  2. 系統銷售不均、費用上升、毛利承壓等風險。
  3. 證券集體訴訟（主張 2026 年 2 月至 8 月期間誤導投資人，屬未證實指控）。
  4. 近期訂單消息，例如 QuantumCT 1,500 萬美元 17 量子位元閘模型系統採購協議。
- 股價參考：搜尋來源價格不一致（約 $8.69 與 $10.49）；2026-12-18 內部人售股價為 $10.00，可作為近期價位參考。

## Insider activity

以 2026-06-29 至 2026-12-29 為 6 個月窗口，單位 USD M。

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-12-18 | AMES SOPHIE C | Officer | 賣出 @ $10.00 | 492 | 0.005 |
| 2026-09-18 | GAVGANI BERNARD | Director | 股票獎勵（無現金） | 16,493 | 0 |
| 2026-09-08 | DILULLO JOHN DAVID | Director | 賣出 @ $18.00 | 1,100 | 0.020 |
| 2026-08-13 | KRYSLER PATRICK KEVAN | Director | 股票獎勵（無現金） | 15,054 | 0 |
| 2026-07-20 | AMES SOPHIE C | Officer | 賣出 @ $16.95 | 3,070 | 0.052 |

Net 6mo：買入 $0M，賣出約 $0.08M（僅計現金交易，約 5 筆賣出，無公開市場買入）。
Notable：窗口內無高階主管大額交易；最大窗口內賣單為 Sophie Ames（Officer）的小額賣出。
窗口外對照（2026-06 月）：CEO ALAN E. BARATZ 於 06-08 行使衍生性證券並賣出約 1,800 萬美元；CFO JOHN M. MARKOVICH 於 06-09 與 06-15 合計賣出約 760 萬美元；董事 ROHIT GHAI 賣出約 36 萬美元。此批交易早於窗口，但仍反映 2026 年中大額減持，屬顯著的負面內部人訊號背景。

## Ownership shifts

- 內部人持股：2.19%
- 機構持股：54.76%（float 口徑 55.99%）
- 機構家數：708
- 趨勢（季度變化）：DATA_UNAVAILABLE（yf 僅提供單一時點快照，無法判定集中度方向）。

## Net sentiment score

Composite：**中性偏多（信心：低）**

- 分析師面：偏多。15/18 買進、0 賣出、目標價隱含明顯上行空間（相對 $10 附近股價）。
- 內部人面：偏空。窗口內為小額賣出、無買入；2026 年中 CEO/CFO 大額減持為較強的負面訊號。
- 散戶面：資料不足。唯一可得來源（Tradestie）偏多，但技術面評分偏空；Reddit 與 StockTwits 缺失，無法確認多空比例。
- 其他風險：證券集體訴訟與 2027 年獲利展望不確定性，對情緒有壓制作用。

信心偏低的原因：散戶社群兩大來源缺失、目標價與家數資料來源不一致、股價口徑衝突。

Divergence flag：**無法判定（no）**。分析師偏多與可得之散戶來源（Tradestie）同向偏多；但若以內部人賣出與技術面為對照，則分析師面與內部人、技術面存在方向差異，值得留意。Reddit 與 StockTwits 補齊後須重新檢查散戶與分析師是否背離。

SENTIMENT REPORT COMPLETE
