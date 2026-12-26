# Sentiment — 4908.TWO (前鼎) as of 2026-12-27

> 資料狀態總覽:分析師評等 (DATA_UNAVAILABLE)、Reddit (DATA_UNAVAILABLE)、StockTwits (DATA_UNAVAILABLE)、內部人交易 (DATA_UNAVAILABLE)。僅能取得網路新聞與資料站的零散資訊,下列結論信心偏低。

## Analyst consensus

DATA_UNAVAILABLE。`pipeline/tools/yf 4908.TWO recommendations` 與 `rec_summary` 皆回傳空陣列 `[]`,同時 Yahoo Finance 相關主機連線遭代理伺服器拒絕 (HTTP 403),無法區分「無覆蓋」與「連線失敗」。無法提供買進/持有/賣出家數、評等調整或目標價變動。

補充:前鼎為櫃買 (TPEx) 掛牌小型股,一般而言分析師覆蓋有限,此項即使可取得也可能樣本極少。

## Retail social

- Reddit (r/wallstreetbets、r/stocks): DATA_UNAVAILABLE。Reddit JSON 端點遭拒絕 (Claude Code unable to fetch from www.reddit.com),未取得任何貼文樣本。
- StockTwits / X: StockTwits 主機無法解析 (api.stocktwits.com DNS 失敗),需在工作階段網路設定中開放該網域後才能重試。X 端未找到可引用的個人貼文。
- PTT 股版: 一次網路搜尋未找到相關討論串,無法評估。
- 網路搜尋結果 (非散戶社群,僅供參考): 找到的內容多為股價資料站與財經新聞,未見 2026 年 12 月的投資人情緒文章。
- 聲量 (mention volume): 無法量化,與歷史基準比較 DATA_UNAVAILABLE。
- 散戶傾向: DATA_UNAVAILABLE (無足夠樣本判斷 bullish / bearish / mixed)。

### 主題 (由新聞與資料站摘要歸納,非散戶原文)

- CPO (共同封裝光學) 題材: 相關新聞指出股價表現明顯受 CPO 題材影響,市場以未來放量預期定價。
- 估值偏高: 多篇報導提及本益比與股價淨值比偏高,為主要風險論述。
- 營收成長: 2026 年 10 月營收約 0.93 億元 (TWD),年增約 47%,屬正面論述素材。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。`pipeline/tools/yf 4908.TWO insider` 回傳空陣列,同樣因 Yahoo 連線失敗無法確認是否真為零筆申報,不能推論為「無內部人交易」。

- 間接資料: histock 籌碼資料顯示 2026 年 5 月至 7 月董監持股比率維持約 13.26%,持股比率未見明顯變動 (來源為第三方資料站,未逐筆核對)。
- 申報轉讓明細: Goodinfo 有董監事、經理人及大股東申報轉讓紀錄頁面,但搜尋摘要中未顯示具體 2026 年申報內容,無法列出 CEO/CFO 或其他人員的買賣金額。
- 主要內部人身分與金額: DATA_UNAVAILABLE。

## Ownership shifts

- `major_holders` 回傳: insidersPercentHeld 0.44178 (約 44%)、institutionsPercentHeld 0.00821 (約 0.8%)、institutionsCount 3。
- 注意: 機構持股 0.8% 與 3 家機構數字對櫃買小型股而言不合常理,疑為 Yahoo 欄位定義或來源問題,不宜作為機構集中度趨勢依據。內部人 44% 也明顯高於 Goodinfo 摘要中董監約 13% 的口徑 (兩者定義可能不同,例如含大股東),需人工核對。
- 機構集中度趨勢: DATA_UNAVAILABLE (無歷史季度資料)。
- Goodinfo 摘要顯示千張以上大股東約持有 41%,為另一口徑,未與上述數字對齊。

## Net sentiment score

Composite: **neutral (信心低)**。

判斷依據僅有間接訊號,且彼此不一致:
- 偏正面: 營收年增約 47%、CPO 題材關注。
- 偏負面: 本益比與股價淨值比偏高 (新聞引用 79 至 92 倍 P/E、約 7 至 10 倍 P/B,數字來自不同日期);2026 年 8 月曾被櫃買中心列為注意股 (本益比 79.29 倍、股價淨值比 6.89 倍);外資近 5 日曾賣超 (9 月報導)。
- 股價資料衝突: 12 月 4 日資料站顯示 152.00 元,12 月 8 日顯示 139.0 元 (當日漲 6.92%),兩者時點與趨勢不一致,需以即時行情核對。

缺乏分析師、散戶社群與內部人交易三大核心來源,無法形成可靠的情緒綜合分數。若任一來源補齊,應重新評估。

Divergence flag: **無法判定** (分析師與散戶兩側皆 DATA_UNAVAILABLE,無法比較傾向是否相反)。

## 資料來源與限制

- yf 工具: recommendations、rec_summary、insider 回傳空陣列 (Yahoo 連線失敗);major_holders 有回傳但數值需核對。
- Reddit: 無法存取。
- StockTwits: 網域未開放,DNS 解析失敗。
- WebSearch: 多為 Goodinfo、nstock、Statementdog、Yahoo 股市、時報/財訊等資料站與新聞,部分頁面日期與股價不一致,未直接引用為散戶情緒來源。
- 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
