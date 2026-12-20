# Sentiment — 8021.TW（尖點科技）as of 2026-12-21

> 資料品質警示：本次 yfinance 的 `rec_summary`、`insider`、`inst_holders` 皆回傳空值；Yahoo 相關網域於代理層遭 403 拒絕（query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com），cookie/crumb 取得失敗。僅 `major_holders` 有回傳資料。網路搜尋取得的股價、本益比、EPS 彼此矛盾（見文末），本報告不以單一數字作判斷。搜尋結果最新約落在 2026 年 11 月中，無法確認 12 月 20 日至 21 日的市場情緒。

## Analyst consensus
0 buy / 0 hold / 0 sell（yfinance `rec_summary` 無資料，此為「缺資料」而非「無評等」）。

- 近期升降評等：未找到可靠紀錄。
- 目標價變動：未找到可靠 sell-side 目標價。Investing.com 顯示的區間 72–627 TWD、均值約 417.50 TWD，來自其公平價值模型（Fair Value 10 models），並非券商共識，且區間過寬，不採信。TradingView 一筆 28.00 TWD 與其他數字差距極大，判斷為過期或錯誤。
- 覆蓋度：Simply Wall St 標示分析師覆蓋為 Low；Morningstar 無分析師正式評等。

結論：覆蓋度極低，**無可靠分析師共識可用**。

## Institutional / ownership
`major_holders`（yfinance）：

- 內部人持股 9.84%
- 機構持股 16.27%（流通股口徑 18.05%）
- 機構家數 28

`inst_holders` 無資料，無法判斷法人持股的季度增減趨勢。機構持股約 16% 屬偏低，籌碼以內部人與一般股東為主，其餘約 74% 未歸類（需確認 major_holders 欄位定義）。

## Insider activity
Net 6mo: **無資料**（`insider` 工具回傳空值）。無法得知 CEO/CFO 或其他內部人近 6 個月的買賣方向與金額。此為資料缺漏，**不可推論為「無交易」**。

### 公司行為（與股本稀釋相關，來源為單一搜尋結果，未經公告核對）
- 2026 年 9–10 月間據稱完成可轉換公司債發行與現金增資，募資規模約 21 億 TWD 以上。
- 2025 年 4 月曾宣布買回庫藏股，目的為維護公司信用與股東權益。
- 散戶與媒體討論中，稀釋風險是主要負面因素之一。

### 基本面數字（單一來源，未交叉驗證）
- 2026 年 1 月合併營收約 4.53 億 TWD，年增 59.17%。
- 前 3 季稅後純益約 8.99 億 TWD（年增約 2.75 倍），EPS 6.18 元（凱基法說引述）。
- 另一來源近 4 季 EPS 4.96 元；2026-05-14 財報 EPS 1.17 元。三者時間窗口不同，數字不可直接相互印證。

## Retail social
- **Reddit**（r/wallstreetbets、r/stocks）：本次未查詢。兩個 subreddit 以美股為主，對台股覆蓋極低，預期無有效樣本。
- **StockTwits**：本次未查詢，台股覆蓋同樣有限。
- **PTT**：搜尋未取得討論串內容，無法判斷 PTT 股票板的情緒。建議人工查詢 PTT Stock 板「尖點」或「8021」。
- **poorstock.com 討論區**：留言稀少，最近一則為 2025 年 8 月；一則 2019 年留言提及大戶持股偏少。顯示散戶社群討論量低。
- **自動技術分析**（poorstock，資料日 2026-07-20）：RSI 25.63、MACD 死叉，判讀為偏空。此為機器產生的技術指標，不是散戶情緒，且資料已過期約 5 個月，僅作色彩參考。
- **Investing.com 會員意見**：看好與看衰兩極，部分會員以近期獲利成長與低本益比作為看好理由。
- **新聞提及**：多則報導提及該股曾列為交易注意股並出現跌停，並將其歸為 PCB 概念股。日期不明確。

### Retail buzz volume
定性判斷：**低**。無可量化樣本，與同類 TWSE 中型股相比討論量明顯偏少。

### Retail tilt
**無法可靠判定**（樣本不足）。可見的討論主題偏空（估值、稀釋、技術面），但樣本數與時效性不足以作為情緒結論。

### Themes（依出現頻率排序，定性）
1. 高估值：本益比依來源介於 87 至 120 倍，明顯高於一般水準。
2. 增資與可轉債稀釋。
3. 股價大幅波動與交易注意股、跌停紀錄。
4. 獲利大幅成長（年增數倍）的轉機敘事。
5. PCB 概念股標籤。

## Net sentiment score
Composite: **中性（信心：低）**。

- 分析師面：無訊號（覆蓋不足）。
- 內部人面：無資料。
- 散戶面：樣本稀少；可見討論偏空（估值、稀釋、技術面），證據強度弱。
- 若必須指出方向，僅為**輕微偏空**，理由是稀釋與估值議題，以及過期的技術指標。此方向性不具統計意義。

Divergence flag: **無法判定**。缺乏分析師傾向作為比較基準，因此不設背離旗標。

## 資料矛盾與待查事項
1. 股價：同一來源同段落內出現 418.50 TWD（2026-07-23）與前收 30.60 TWD；其他來源分別為 248.5、294、390.50 TWD。52 週區間亦有 50.50–627.00 與 56.80–627.00 兩種說法。高度疑似資料錯誤或來源時間點不同。
2. 本益比：104.8、119.9、87.2 倍三種說法並存。
3. EPS：前 3 季 6.18 元與近 4 季 4.96 元並存，需查證原始財報。
4. 所有 Yahoo 相關來源因代理層限制無法即時取得，建議以公開資訊觀測站（MOPS）公告與券商報告核對。

## metrics summary

| Metric | Value | Unit | Source | Status |
|---|---|---|---|---|
| Analyst buy / hold / sell | 0 / 0 / 0 | 家數 | yf rec_summary | 無資料 |
| Analyst coverage | Low | 定性 | Simply Wall St | 單一來源 |
| Fair value range (model) | 72–627，均值約 417.5 | TWD/股 | Investing.com | 不採信 |
| TradingView target | 28.00 | TWD/股 | TradingView | 疑過期 |
| Insider net 6mo | N/A | 億 TWD | yf insider | 無資料 |
| Insider holding | 9.84 | % | yf major_holders | 有值 |
| Institutional holding | 16.27 | % | yf major_holders | 有值 |
| Institutional holding (float) | 18.05 | % | yf major_holders | 有值 |
| Institutions count | 28 | 家 | yf major_holders | 有值 |
| Monthly revenue 2026-01 | 4.53 | 億 TWD | 搜尋（單一來源） | 未交叉驗證 |
| Monthly revenue YoY 2026-01 | 59.17 | % | 搜尋（單一來源） | 未交叉驗證 |
| 前 3 季稅後純益 | 8.99 | 億 TWD | 凱基法說（搜尋引述） | 未交叉驗證 |
| 2026 募資規模（可轉債＋現增） | 約 21 以上 | 億 TWD | 搜尋（單一來源） | 未交叉驗證 |
| P/E | 87.2–119.9 | 倍 | 多來源 | 彼此矛盾 |
| RSI(14) | 25.63 | 點 | poorstock（2026-07-20） | 技術面，已過期 |
| Retail buzz volume | 低 | 定性 | poorstock、搜尋 | 無量化樣本 |
| Retail tilt | 不足以判定 | 定性 | 搜尋 | 樣本不足 |
| Composite sentiment | 中性（信心低） | 定性 | 本報告 | 輕微偏空，證據弱 |
| Divergence flag | 無法判定 | 定性 | 本報告 | 缺分析師基準 |

## 來源
- [Investing.com 尖點 consensus estimates (HK)](https://hk.investing.com/equities/topoint-tech-consensus-estimates)
- [Simply Wall St 尖點 valuation](https://simplywall.st/stocks/tw/tech/twse-8021/topoint-technology-shares/valuation)
- [TradingView TWSE-8021](https://in.tradingview.com/symbols/TWSE-8021/)
- [Morningstar 8021](https://www.morningstar.com/quotes/0P0000CEHQ)
- [poorstock 尖點(8021) 討論區](https://poorstock.com/board/8021)
- [Yahoo 股市 8021 major holders](https://tw.stock.yahoo.com/quote/8021/major-holders)
- [StatementDog 8021](https://statementdog.com/analysis/8021)

SENTIMENT REPORT COMPLETE
