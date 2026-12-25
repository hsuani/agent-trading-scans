# Sentiment — 6510.TWO (中華精測) as of 2026-12-25

## Analyst consensus
目前 10 家評等：4 strongBuy / 6 buy / 0 hold / 0 sell（買進比例 100%）。
近 3 個月分布變化：-3m 為 9 家買進（4 strongBuy + 5 buy），-2m 起為 10 家，期間新增 1 家買進評等，無降評。
近期升降評與目標價變動：工具未回傳個別評等變動明細（recommendations 為空陣列），目標價變動 DATA_UNAVAILABLE。
搜尋結果中最近的法人預估（約 2025 年 11 月前後發布）為 2026 年營收年增 50.9%，屬舊資料，不可作為 2026-12-25 的目標價依據。

## Retail social
- Reddit: DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的搜尋端點被 WebFetch 拒絕（無法連線），無法取得貼文樣本與多空傾向。
- StockTwits / X: DATA_UNAVAILABLE。api.stocktwits.com 無法解析網域（DNS 失敗），需由 session 網路設定放行。X 端僅有新聞媒體報導，未取得可辨識的散戶貼文。
- PTT 股板：搜尋未擷取到實際討論內容，只看到 nStock「PTT討論」頁面標題，無法判斷散戶語氣。
- 聲量相對基準：無法量化（無提及次數資料）。
- 主題（由新聞標題推得，非散戶原文）：營收創高（1 月單月年增約 19%，11 月年增約 101%）、HPC/AI/ASIC 測試需求、三廠新建與可轉換公司債募資擴產、年底季節性回落。

## Retail tilt
散戶多空傾向：無法判定（信心：低）。社群來源全部失效，目前沒有可引用的散戶原文。

## Insider activity
Net 6mo: DATA_UNAVAILABLE（yf insider 回傳空陣列，無申報紀錄）。
網路搜尋未找到 2026 年董監事申報買賣的報導。鉅亨網持股頁的「前 15 大董監事經理人持股」欄位擷取為空白。
公司層級資訊：2026 年股東會通過每股現金股利 15.3 元，改選後董事會含洪維國、陳榮貴、黃水可、沈維寧四位董事與三位獨立董事（僅為治理資訊，非買賣訊號）。
若要確認申報紀錄，需至公開資訊觀測站（mops.twse.com.tw）查詢「內部人持股異動申報」。

## Ownership shifts
- 內部人持股比例（insidersPercentHeld）：約 36.8%
- 機構持股比例（institutionsPercentHeld）：約 28.0%；佔流通股約 44.4%
- 機構家數：74
- 趨勢：工具僅提供單一時點快照，無歷史序列，趨勢 DATA_UNAVAILABLE。
- major_holders 其餘欄位（如 float 與 short 資料）未回傳。

## Net sentiment score
Composite: **bullish（信心：低）**。
- 分析師面：bullish，高信心（10/10 買進，3 個月內無降評，且僅新增買進評等）。
- 散戶面：無資料（DATA_UNAVAILABLE）。
- 內部人面：無資料（DATA_UNAVAILABLE）。
- 綜合分數只來自單一來源，因此信心列為低。

Divergence flag: **無法判定**。分析師偏多，但散戶與內部人資料皆缺，無法確認兩者是否背離。

資料來源備註：Yahoo Finance 相關端點與 TWSE 相關主機在本次 session 被代理拒絕（403），僅使用 repo 快取的 yf 輸出與 WebSearch 結果。WebSearch 找到的財務數字在不同來源之間有出入（例如前 11 月累計營收與全年營收數字不一致），本報告未採用任何財務數字。

SENTIMENT REPORT COMPLETE
