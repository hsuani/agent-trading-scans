# Sentiment — 2382.TW (廣達) as of 2026-12-25

資料缺口總覽：Yahoo Finance 連線多次被 proxy 拒絕（403），Reddit JSON 無法存取，StockTwits 依限制未抓取，因此散戶社群部分資料不足。以下標註 DATA_UNAVAILABLE 的欄位不應被解讀為「無訊號」。

## Analyst consensus

目前分布（yf rec_summary，0m）：

| 評等 | 家數 |
|---|---|
| Strong Buy | 6 |
| Buy | 11 |
| Hold | 2 |
| Sell | 0 |
| Strong Sell | 1 |
| 合計 | 20 |

買方比重約 85%（17/20），賣方 1 家（Strong Sell），持有 2 家。

近四期趨勢（yf recommendations）：

| 期間 | Strong Buy + Buy | Hold | Sell + Strong Sell |
|---|---|---|---|
| 0m（現在） | 17 | 2 | 1 |
| -1m | 17 | 2 | 1 |
| -2m | 17 | 1 | 1 |
| -3m | 17 | 1 | 1 |

近期動向：評等結構幾乎持平，持有家數由 1 增至 2，未見明顯評等上調或下調潮。個別券商的升降評等明細 DATA_UNAVAILABLE（yf 僅回傳彙總，無逐家紀錄）。目標價變動：第三方彙整頁提到「2 位分析師上修目標價」，但日期與原始券商不明，僅列為低可信度線索。

資料一致性：WebSearch 另一來源顯示 15 buy / 1 sell / 1 hold，與 yf 的 17 / 1 / 2 存在小幅差異，可能是統計時點或計算口徑不同，以 yf 為主。

## Retail social

- Reddit：DATA_UNAVAILABLE。r/stocks 搜尋的 WebFetch 被存取拒絕，未取得任何貼文，無法判斷樣本與情緒方向。r/wallstreetbets 未嘗試（同一來源限制）。
- StockTwits：DATA_UNAVAILABLE。依任務限制未抓取金融頁面。
- X / 新聞與論壇：WebSearch 未找到 2026 年 12 月的散戶意見調查。Investing.com 看多看空投票的最近一筆紀錄為 2026 年 9 月，樣本過少，不具代表性。
- PTT / Dcard 股票板：未取得可用資料。
- 聲量（buzz volume）：DATA_UNAVAILABLE，無法與常態比較，不做量化推論。

### 主要主題（來自新聞與股價資料，非社群貼文）

1. 基本面動能強：TechNews 報導 11 月合併營收 3,702.44 億元（TWD），月增 4.8%、年增 91.9%，前 11 月累計年增 99.1%。
2. 股價短線轉弱：goodinfo 統計（截至 12/11）顯示 5 日、10 日與月累計漲跌皆為負，季與半年跌幅更大，股價位於各期均線之下。
3. 供應鏈題材：新聞提及 AI 伺服器與黃仁勳相關「背板」供應鏈可能洗牌的評論，影響方向不明確。
4. 估值敘述：Simply Wall St 社群頁認為 P/E 約 15 倍低於台股科技業平均，屬第三方模型輸出，不宜當作共識。

### 價格資料衝突

多個來源的價格區間不一致（約 NT$269 至 NT$336，另一頁 52 週區間 NT$247.5 至 NT$438），且部分頁面日期格式模糊。本報告未採用任何單一價格作為結論依據，實際價位需以當日行情確認。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。yf insider 回傳空陣列，但同時有 Yahoo 連線失敗，無法確認是真的無交易或資料缺漏。台股董監持股申報（公開資訊觀測站）未在本次範圍內取得。

Ownership（yf major_holders）：
- 內部人持股約 29.7%
- 機構持股約 34.4%（佔流通股約 49.0%）
- 機構家數 306
- 歷史時序 DATA_UNAVAILABLE，無法判斷集中度趨勢是增加或減少。

## Net sentiment score

綜合：**中性偏多（confidence：低）**

- 分析師面：偏多。買方約 85%，評等結構近三個月穩定，無降評跡象。
- 散戶面：DATA_UNAVAILABLE，無法判定。
- 價格與資金面：短線偏弱（12 月初至中旬股價走跌），但營收動能強勁，兩者方向不一致。
- 內部人面：DATA_UNAVAILABLE。

信心偏低的原因：散戶社群來源全部缺失，內部人資料無法確認，且價格資料存在衝突。

Divergence flag：**無法判定（缺少散戶資料）**。若後續取得散戶資料，分析師偏多與短線股價偏弱是否構成背離，需以散戶資料補充後再判斷。

SENTIMENT REPORT COMPLETE
