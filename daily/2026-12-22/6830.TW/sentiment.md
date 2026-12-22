# Sentiment — 6830.TW (汎銓) as of 2026-12-22

資料狀態：部分 DATA_UNAVAILABLE。Yahoo 端點被 proxy 阻擋，yf 輸出為快取或不完整資料；Reddit 與 StockTwits 無法連線（StockTwits 域名無法解析）。以下結論信心偏低。

## Analyst consensus
yf rec_summary 只回傳當期 1 strongBuy / 0 buy / 0 hold / 0 sell，樣本數極少，不足以代表完整券商共識，應視為不完整。
近期升降評等與目標價變動：未找到 2026 年資料。唯一找到的評等為 CMoney 所載 2024 年 7 月研究報告「增加持股」、目標價 220 元，已過時，不作為現況依據。

| 項目 | 數值 | 備註 |
|---|---|---|
| Buy 類（strongBuy + buy） | 1 | yf 快取，期間 0m |
| Hold | 0 | 不完整 |
| Sell 類（sell + strongSell） | 0 | 不完整 |
| 最近評等變動 | 無法確認 | 2026 年資料缺 |

## Retail social
- Reddit: 無法連線（r/wallstreetbets 與 r/stocks 搜尋皆被擋），無樣本，tilt 無法判定。
- StockTwits / X: StockTwits 域名無法解析，無法取得。WebSearch 未找到 X 上有實質討論的結果。
- 新聞與行情頁面：WebSearch 結果以行情頁與財務評分為主，無明確多空論述。
- 量能：無法與歷史基準比較，屬 DATA_UNAVAILABLE。
- Themes（來自新聞與公告，非社群）：
  - 矽光子新業務布局，被視為題材。
  - 半導體檢測分析業務受惠，見 CMoney 研究摘要（2024 年舊文）。
  - 2026 年現金增資與第一次無擔保轉換公司債相關公告。
  - 第一次無擔保轉換公司債於櫃檯買賣達「注意交易資訊」標準。
- 股價波動：Goodinfo 快照顯示股價約 333 元，單日跌 36.5 元（-9.88%），前一交易日大漲 9.93%。劇烈震盪顯示市場意見分歧，但快照日期不明，無法確定是否為 12/22 當日。

## Insider activity
Net 6mo: 無法確認。yf insider 回傳空陣列，不等於零交易，可能是端點失敗或資料缺漏。
Notable: 無。

持股結構（yf major_holders，快取值，日期不明）：
- 內部人持股比例約 22.14%
- 法人持股比例約 9.91%（流通股口徑約 12.73%）
- 機構家數約 9

法人動向（Goodinfo 快照）：12/03 外資買超約 91 張，投信為零。Yahoo 2026 年 1 月資料顯示外資當時為賣超、投信買進，已過時。機構集中度的趨勢（季度變化）無法取得。

## Net sentiment score
Composite: neutral（信心低）。
- 分析師面：樣本過少，只能判定為無明確偏向。
- 散戶面：無社群樣本，無法判定。
- 籌碼與基本面訊號：外資當日小幅買超、10 月自結 EPS 0.43 元、12 月單月營收年增 22.12%（Yahoo 營收頁），偏正面但時點不一致，且營收數字需以 TWSE 公告核對。
- 股價劇烈震盪，情緒分歧明顯。

Divergence flag: no。分析師樣本不足，無法比較散戶與分析師的傾向，不能判定是否背離。

缺口補正建議：
- 允許 api.stocktwits.com 與 reddit.com 的網路存取後重跑。
- 以 TWSE 或券商資料庫補查 2026 年 12 月評等與目標價。
- 以 TWSE 公告核對 12 月營收與 EPS 數字。

SENTIMENT REPORT COMPLETE
