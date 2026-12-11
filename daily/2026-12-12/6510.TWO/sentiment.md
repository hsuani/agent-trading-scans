# Sentiment — 6510.TWO as of 2026-12-12

> 標的確認：6510.TWO 為中華精測（CHPT，TPEx 上櫃）。使用者標題寫 WinWay Technology，但 WinWay（穎崴）為 TWSE 6515，搜尋結果中的 6515 目標價與股價（約 3,205 至 10,185 TWD 的區間）皆與本標的無關，已全部排除。

## Analyst consensus
10 家（4 Strong Buy / 6 Buy）/ 0 Hold / 0 Sell（yf rec_summary，0m）。
3 個月前為 9 家（4 Strong Buy / 5 Buy / 0 Hold / 0 Sell），區間內新增 1 家 Buy，無降評。
Recent moves：yf recommendations 只回傳家數，沒有券商個別升降評紀錄，無法確認是哪一家。
目標價：本次搜尋中沒有可驗證的 6510 近期目標價。唯一找到的是中信投顧 2026 年 4 月「買進」，推估合理股價 5,400 TWD，已超過 8 個月，僅供參考，不列為最新共識。外資 2026 年 12 月評等 DATA_UNAVAILABLE。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：抓取被封鎖（WebFetch 回報無法連線 www.reddit.com），無樣本，DATA_UNAVAILABLE。
- StockTwits：api.stocktwits.com DNS 解析失敗（不在本次允許網域內），無樣本，DATA_UNAVAILABLE。需在 session 網路設定中允許該網域後才能重試。
- PTT / Dcard：WebSearch 未找到 2026 年 12 月的相關討論串，DATA_UNAVAILABLE。
- X / 新聞鏈：可見的是財經媒體報導，語氣偏正面。主要題材為 AI / HPC 測試需求、產能擴充、11 月營收大增。沒有可量化的社群多空比例。
- 聲量（buzz volume）：DATA_UNAVAILABLE。無法與歷史基準比較。
- 散戶偏向：無法判定（DATA_UNAVAILABLE）。
- 主要題材（來自媒體，非散戶貼文）：
  - AI 與 HPC 晶圓測試介面需求（GPU、TPU、ASIC 測試板）
  - 產能擴充：公司表示至 2026 年 8 月底產能達現有 1.5 至 2 倍，並預期 2027 年前提升至 2 至 3 倍
  - 長期毛利率看 50% 至 55%
  - 風險：年底季節性拉貨與客戶調整造成單月獲利波動，新產品初期毛利較低，原物料成本壓力

### 基本面佐證（2026 年 12 月 3 日公布的 11 月營收，WebSearch 最近結果）
- 11 月營收 8.01 億 TWD，月增 14.1%，年增 101.0%
- 前 11 月累計 64.05 億 TWD，年增 45.1%
- 換算檢核：11 月 8.01 億 ÷ 1.141 ≈ 10 月 7.02 億；8.01 億 ÷ 2.01 ≈ 2025 年 11 月 3.98 億，與媒體報導 2025 年 11 月 3.99 億吻合，單位一致。
- 法人對後續年度的看法（媒體引述）：獲利成長動能延續至 2027 年。個別法人目標價未取得。

## Insider activity
Net 6mo：DATA_UNAVAILABLE。
yf insider 回傳空陣列，無法區分「無交易」與「資料缺漏」，因此不推論為零交易。
Ownership 欄位（yf major_holders）：insidersPercentHeld 36.8%，此為持股比例，不是交易紀錄。
Notable：DATA_UNAVAILABLE（無 CEO / CFO / 其他人員的買賣資料）。

## Ownership shifts
- 內部人持股（Yahoo 口徑）36.8%
- 機構持股 28.3%（佔浮動股 44.8%）
- 機構家數 76
- 趨勢（季度變化）：DATA_UNAVAILABLE，只有單一快照，無法判斷增減。

## Net sentiment score
Composite：**偏多（bullish），信心低至中。**
- 分析師面：偏多，10 家全數 Buy，3 個月內淨增 1 家 Buy，無 Hold 或 Sell。
- 散戶面：無資料，不計入分數。
- 媒體與基本面語氣：正面，11 月營收大幅成長，產能擴充。
- 內部人面：無資料。
- 信心低的原因：散戶與內部人兩項缺漏，且無 2026 年 12 月的目標價或股價，只能以分析師與媒體為主。

Divergence flag：**無法判定**。散戶資料全數缺漏，無法比較散戶與分析師方向是否相反。

## 資料缺漏與來源狀態
- yf recommendations / rec_summary：成功（只有家數，無個別券商紀錄）
- yf insider：回傳空陣列（視為 DATA_UNAVAILABLE）
- yf major_holders：成功（單一快照）
- Yahoo cookie / crumb：連線遭 403 封鎖，yf 以無 crumb 模式執行
- Reddit：封鎖
- StockTwits：DNS 無法解析，未在允許網域內
- WebSearch：有最近結果（2026 年 12 月營收報導）；舊聞（2025 年 EPS、2025 年 12 月股價區間）已排除，不作為現況

## Metrics table

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 分析師家數（0m） | 10（4 SB / 6 B / 0 H / 0 S） | 家 |
| 分析師家數（-3m） | 9（4 SB / 5 B） | 家，淨增 1 家 Buy |
| 近期目標價 | DATA_UNAVAILABLE | 最近可驗證資料僅 2026-04 中信 5,400 TWD（過時） |
| 11 月營收 | 8.01 | 億 TWD，年增 101.0%，月增 14.1% |
| 前 11 月營收累計 | 64.05 | 億 TWD，年增 45.1% |
| Reddit 樣本數 | DATA_UNAVAILABLE | 403 / 封鎖 |
| StockTwits 樣本數 | DATA_UNAVAILABLE | DNS 解析失敗 |
| 散戶偏向 | 無法判定 | — |
| 聲量相對基準 | DATA_UNAVAILABLE | — |
| 內部人淨交易（6 個月） | DATA_UNAVAILABLE | 金額單位 億 TWD，yf 回傳空陣列 |
| 內部人持股 | 36.8 | % |
| 機構持股 | 28.3 | %（機構家數 76） |
| 機構持股趨勢 | DATA_UNAVAILABLE | 單一快照 |
| 綜合情緒 | 偏多 | 信心低至中 |
| 背離旗標 | 無法判定 | 散戶資料缺漏 |

SENTIMENT REPORT COMPLETE
