# Sentiment — 3231.TW (緯創 Wistron) as of 2026-12-03

**注意事項**
- 系統當日為 2026-12-02，DATE 為 2026-12-03，屬於未來日期。所有資料以 2026-12-03 為截止，超出者視為未知。
- Reddit 兩個端點皆無法連線（"unable to fetch"），StockTwits 因 DNS 解析失敗（api.stocktwits.com 不在允許網域內）。本報告的散戶面資料僅來自 WebSearch，樣本不足。
- 目前找不到 2026 年 12 月的任何即時散戶討論。最新可用的相關報導約停在 2026 年 7 月。

## Analyst consensus

Yahoo 聚合（`rec_summary` / `recommendations`，同一組數字）：**16 buy（5 strongBuy + 11 buy）/ 0 hold / 0 sell**。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 當期 (0m) | 5 | 11 | 0 | 0 | 0 |
| -1m | 5 | 11 | 0 | 0 | 0 |
| -2m | 6 | 11 | 0 | 0 | 0 |

- 近兩個月 strongBuy 由 6 降為 5，其餘評等沒有變化。`recommendations` 工具只回傳聚合計數，沒有個別券商的升降評等紀錄，因此無法判斷具體是哪家券商調整。
- WebSearch 找到的 Investing.com 快照顯示 13–14 buy、2 hold、0 sell，與 Yahoo 聚合略有出入。各來源的分析師覆蓋範圍不同，應視為同向，不宜精確比對。
- 目標價（Investing.com 快照）：低點約 NT$145、高點約 NT$249，平均約 NT$191–193。另有 Nasdaq 標題「Price Target Increased by 12.89% to 200.94」，日期不明。另一頁顯示區間 NT$165–400，代表覆蓋券商不同。
- 無法確認目前股價，各頁面快照價格分散於約 NT$127–186，來源日期不一，本報告不採用。
- 下次財報日期有衝突（一處為 2027-03-16，另一處為 2026-11-18）。12-03 時點若 11-18 已過，應以公司投資人關係網站為準。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**：無資料。端點無法連線，且 WebFetch 無法存取 www.reddit.com。
- **StockTwits**：無資料。api.stocktwits.com 解析失敗，須於 session 網路設定中允許該網域後才能重試。
- **X / 新聞聲量（WebSearch）**：
  - 2026-07 一篇存股文章偏多，認為緯創被低估，理由包括 2026 年 EPS 預估普遍超過 NT$13、ROE 近幾季明顯回升，並提到其在 NVIDIA AI 伺服器供應鏈中的角色。文章提及 2026 年每股配息 NT$5.5（7/8 除息，股價約 NT$158）。
  - 2025 年 12 月的報導指出，11 月營收超越廣達、成為電子代工第二大，但股價未同步上漲，市場出現「利多不漲」的討論。
  - 法人預期 2026 年 AI 伺服器營收年增率為雙位數，網通運算出貨量大幅成長。
- **聲量相對水準**：無法量化，WebSearch 找不到 2026 年 12 月的即時討論。
- **Themes（僅依新聞/存股文）**：AI 伺服器供應鏈地位、NVIDIA 相關訂單、營收創高、EPS 與 ROE 回升、高股息、估值偏低、利多後股價反應偏弱。

## Insider activity

`insider` 回傳空陣列。這更可能是資料源不支援台股內部人交易，並非「零交易」。**無法判定** 6 個月內的淨買賣金額與對象（CEO/CFO 或其他人員）。本欄位須標記為資料缺口。

## Ownership shifts

- 內部人持股：約 4.77%
- 機構持股：約 34.3%（float 口徑約 36.1%）
- 機構家數：253
- 僅有單一時點快照，無法判斷機構集中度趨勢。

## Net sentiment score

- **Composite：偏多（bullish），信心中低。** 分析師面向一致偏多（16 buy / 0 hold / 0 sell），目標價區間均值在 NT$190 上下。散戶面與內部人面皆無可靠資料，因此綜合分數主要依賴分析師面。
- **Divergence flag：無法判定。** 散戶傾向缺乏 2026 年 12 月的樣本，無法與分析師傾向比較。現有新聞面與分析師面同為偏多，但「利多不漲」的討論顯示市場反應可能弱於基本面評價。

## Data gaps summary
1. Reddit / StockTwits 全部失敗，散戶情緒缺失。
2. 內部人交易無資料，不可解讀為零交易。
3. 分析師評等分布在不同來源間有 2–3 檔差異，個別券商升降評等不可得。
4. 股價快照日期不一，目標價與現價的隱含空間無法精確計算。
5. 財報日期來源衝突。

SENTIMENT REPORT COMPLETE
