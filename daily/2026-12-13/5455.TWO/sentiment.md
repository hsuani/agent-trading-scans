# Sentiment — 5455.TWO (英特磊 IntelliEpi) as of 2026-12-13

> **資料可信度警示**：本次主要資料來源大多無法取得。Yahoo Finance 端點經 agent proxy 遭 403 拒絕，`rec_summary`、`recommendations`、`inst_holders`、`insider` 皆回傳空陣列。Reddit 無法連線，StockTwits 因 DNS 無法解析而失敗。另外，網路搜尋顯示英特磊（IET-KY）實際代號為 **4971**，搜尋結果中找不到代號 **5455** 的對應公司。本報告需先確認標的身分，才能使用下列內容。

## 標的身分核對

| 項目 | 任務指定 | 搜尋結果 | 狀態 |
|---|---|---|---|
| 公司名稱 | 英特磊 IntelliEpi | 英特磊（IET-KY）| 一致 |
| 股票代號 | 5455.TWO | 英特磊對應代號為 4971（上櫃）| **衝突，未解決** |
| 5455 對應公司 | — | 搜尋找不到 | 未知 |

本報告以下分析全部假設標的為英特磊。若 5455 確為其他公司，本報告所有數據都不適用。建議以櫃買中心（TPEx）或公開資訊觀測站核對代號。

## Analyst consensus（分析師共識）

- `rec_summary`：DATA_UNAVAILABLE（yf 回傳空陣列，Yahoo 端點 403）
- `recommendations`（近期評等變動）：DATA_UNAVAILABLE
- 目標價變動：DATA_UNAVAILABLE
- 台灣本地券商報告：本次未取得可核對的評等資料

結論：無法計算 buy / hold / sell 分布，也無法判斷近期升降評等動向。

## Institutional ownership & flow（機構持股與資金流向）

- `major_holders` 回傳 `insidersPercentHeld` = **70.34%**（內部人持股比例，與 Yahoo 口徑相符，可信度中等）
- `institutionsPercentHeld`、`institutionsCount` 回傳 0.0，屬於資料缺漏而非真實值，不採用
- `inst_holders`：DATA_UNAVAILABLE
- 機構持股趨勢與外資買賣超：本次未取得可靠數據。網路上有外資連買的報導，但來源無法對應到 5455 代號，不納入量化判斷

若內部人持股確實高達約七成，表示流通股比例偏低，個股波動與籌碼集中度會受影響，這一點值得後續追蹤。

## Insider transactions（內部人交易）

- `insider`：DATA_UNAVAILABLE（空陣列）
- 過去 6 個月淨買賣金額：**無法計算**
- 網路上曾有公告提到董事長依董事會授權決定「限制員工權利新股」的增資基準日，屬於員工激勵事項，並非內部人在市場買賣，不列為內部人買賣訊號。

## Retail / social sentiment（散戶與社群情緒）

- **Reddit**（r/wallstreetbets、r/stocks）：無法連線（WebFetch 被拒絕），DATA_UNAVAILABLE
- **StockTwits**：api.stocktwits.com 無法解析網域，DATA_UNAVAILABLE（需在 session 網路設定中允許該網域）
- **X / 新聞與論壇搜尋**：搜尋結果只有 2025 年底前後的新聞，沒有 2026 年 12 月的社群討論。資料時效不足，不足以判斷當前散戶情緒。
- 討論聲量（mention volume）：無法量化

### 可查到的市場氛圍（時效較舊，僅供背景）
- 2025 年底媒體主要報導 AI 與矽光子（CPO）題材帶動的股價新高，以及與光聖的換股結盟，市場關注其從磊晶材料延伸到光通訊元件與模組。
- 同期也有報導提到美國政府關門可能使晶片法案相關機台補助延後 3 至 6 個月。
- 網路上有一則 2026 年 12 月 1 日的股價頁面，顯示單日漲約 10%，但成交量僅 1,500 張，資料不完整，不採用。
- 網路上有一則報導稱第三季 EPS 為 1.26 元、前三季每股賺 3.58 元，與 2025 年底法說會公布的 Q3 EPS 0.75 元不一致，且無法確認是哪一年度的數字。本報告不採用。

### 主要主題（僅限可查到的早期資料）
1. AI / 矽光子與光通訊需求
2. 磷化銦（InP）產品成長
3. 與光聖的換股結盟與產業延伸
4. 晶片法案補助時程風險

## Divergence flags（分歧訊號）

- 分析師 vs 散戶分歧：**無法判定**（兩邊資料皆缺）
- 內部人 vs 股價方向：**無法判定**
- 標的身分衝突：**是**（代號 5455 與英特磊 4971 不一致），此為最需先解決的分歧

## Summary table（摘要）

| 維度 | 狀態 | 數據 / 結論 |
|---|---|---|
| 分析師共識 | DATA_UNAVAILABLE | Yahoo 端點 403 |
| 評等變動 / 目標價 | DATA_UNAVAILABLE | 同上 |
| 機構持股 | DATA_UNAVAILABLE | inst_holders 空；institutionsPercentHeld 為 0（缺漏） |
| 內部人持股比例 | 可用（中等可信度） | 70.34% |
| 內部人買賣（6 個月） | DATA_UNAVAILABLE | insider 空 |
| Reddit | DATA_UNAVAILABLE | 連線被拒 |
| StockTwits | DATA_UNAVAILABLE | DNS 解析失敗 |
| X / 新聞情緒 | 資料過舊 | 僅 2025 年底，無 2026 年 12 月 |
| 標的身分 | **衝突** | 英特磊為 4971，5455 無對應 |
| 綜合情緒分數 | **無法評分** | 信心：低 |

## 綜合情緒判斷

綜合情緒：**無法判定（neutral by default，信心低）**。目前沒有可靠的分析師、內部人、散戶資料可支撐方向性判斷。本報告不提供交易建議。

## 後續需要的資料

1. 確認 5455 的正式公司名稱（TPEx / 公開資訊觀測站）
2. 允許 Yahoo Finance（query1 / query2 / fc / guce）與 api.stocktwits.com 的網路存取，重跑 `rec_summary`、`recommendations`、`insider`、`inst_holders`
3. 補充 2026 年 12 月的 PTT Stock、Dcard 股票版、Reddit 近期討論
4. 取得台灣本地券商評等與目標價

SENTIMENT REPORT COMPLETE
