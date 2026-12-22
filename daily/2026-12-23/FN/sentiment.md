# Sentiment — FN (Fabrinet) as of 2026-12-23

## Analyst consensus

9 位分析師：7 Buy（3 Strong Buy + 4 Buy）/ 2 Hold / 0 Sell。近三個期間（0m、-1m、-2m）分布完全相同，代表近三個月無評等升降級紀錄。

- 近期動向：yfinance 的 recommendations 資料未附日期與目標價，無法判定 upgrade / downgrade 的具體時點，也無法取得 price target 變動。
- 目標價參考：Benzinga 情緒頁列出平均目標價約 425 USD，但頁面未註明日期，僅作參考，未經核實。
- 外部摘要：Investing.com 的共識頁面同樣顯示 7 Buy / 2 Hold / 0 Sell，數字與 yfinance 一致，但頁面日期不明。
- 歷史註記：Barclays 降目標價的新聞（stocktwits 文章）為 2025 年 2 月舊聞，不代表當前狀態。

## Institutional flow

- institutionsPercentHeld 回傳值為 1.04088（約 104%），超過 100%，明顯為資料來源計算口徑問題，不可直接解讀為機構持股比例。
- institutionsCount = 980，可作為機構覆蓋廣度的參考。
- 無持股季度變化資料，無法判斷機構是加碼或減碼。本節信心低。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks）**：以 WebSearch 檢索，未找到近期 FN 的 WSB 或 r/stocks 熱門討論串。Tradestie 摘要提到 WSB 提及次數很少，並提及交易者希望股價回落至 290 USD 以下再進場，屬於摘要站的 AI 生成內容，非原始貼文。聲量：偏低。
- **StockTwits**：未取得即時情緒讀數（API 未以 WebSearch 取得）。可見的最近一筆為 2025 年 2 月的文章，當時情緒為 88/100 偏多，已過時，不納入當前判斷。
- **X / 新聞與選擇權流**：Quiver Quant 的 AI 摘要描述社群「對 AI 動能熱情強」，並提到選擇權市場有看多下注出現。這些是二手摘要，信心低。
- **Tilt**：偏多（bullish-leaning），但證據品質弱。
- **主要主題**：
  1. AI 光通訊與資料中心需求（最常被引用的多方論點）
  2. 2026 年股價大幅回檔（多份文章稱年內跌幅約 31%），被視為「可能反彈」的理由
  3. 最新季營收約 1.47B USD，年增約 51%，且 December quarter 財測為 1.575B 至 1.625B USD
  4. 估值與現金流轉換能力（空方主要論點，Finimize 指出營運成果尚未穩定轉為現金流）
  5. 股價價格資料衝突（不同站點報價差異大），社群討論中價位參照並不一致

## Insider activity

6 個月區間（2026-06-23 至 2026-12-23）：

| 類別 | 筆數 | 股數 | 金額（USD M） | 主要人員 |
|---|---|---|---|---|
| 公開市場買入 | 0 | 0 | 0.00 | — |
| 公開市場賣出 | 1 | 2,500 | 0.96 | ARCHER EDWARD T（Officer），2026-09-03，價 385.58–386.34 |
| 無償獎勵（Stock Award） | 約 14 筆 | 約 83,000 | 0（非現金） | GRADY SEAMUS（CEO）22,479 + 20,029；CFO SVERHA CSABA 2,698 + 7,559；President GILL HARPAL S. 4,271 + 12,849；ARCHER 2,024 + 6,047；董事 4 人各 676 |

- 淨額：約 -0.96M USD（僅賣出，無買入）。
- 值得注意：6 個月外的 BAHRAMI HOMA（董事）於 2026-05-22 以 711.91 價格賣出 2,500 股，金額約 1.78M USD，因超出區間未計入。
- 資料一致性提醒：Quiver Quant 摘要稱同期有 20 筆賣出、0 筆買入，與 yfinance 列表（區間內僅 1 筆公開賣出）差異很大，可能是計算口徑或來源時間差。本報告以 yfinance 為準。
- 另一個註記：GILL HARPAL S. 於 2025-06-04 的交易職稱標示為 CEO，但其他紀錄標為 President，職稱欄位可能有誤，不影響本區間結論。
- 整體解讀：內部人在區間內無買入，唯一的公開賣出金額不大；多數交易為按計畫的股票獎勵，訊號偏中性。

## Net sentiment score

- **綜合**：偏多（bullish-leaning），信心中低。
- 理由：分析師一致偏多（7 Buy / 0 Sell）；零售端情緒偏多但證據薄弱；內部人無買入，僅一筆小額賣出，構成溫和的負面訊號。
- **Divergence flag**：否。分析師與零售的方向大致同向（都偏多），但兩者的可信度不對等：分析師面為實際評等資料，零售面為二手摘要。

## 資料限制

- yfinance 的 cookie/crumb 取得失敗，部分資料可能來自快取，recommendations 與 rec_summary 也未附日期，時效性無法完全確認。
- 代理伺服器阻擋 query2.finance.yahoo.com 與 guce.yahoo.com（403），但工具仍回傳資料，此處未另行處理。
- Reddit 與 StockTwits 未以直接 JSON 或 API 取得，依任務指示以 WebSearch 替代，因此零售樣本為間接摘要，不是原始貼文。
- 報價在不同來源間衝突（例：Tradestie 393.01、Yahoo 轉載 451.16、Investing.com 522.22），本報告未以任何單一報價做估值判斷。
- 本報告僅描述情緒，不含交易建議。

## 摘要表（分析師 / 機構 / 零售）

| 面向 | 結論 | 信心 |
|---|---|---|
| Analyst consensus | 7 Buy / 2 Hold / 0 Sell（含 3 Strong Buy），評等無變動 | 中 |
| Institutional flow | institutionsPercentHeld 約 104%（資料異常，見註）；機構家數 980；未見近期持股變化資料 | 低 |
| Retail sentiment | 偏多但樣本薄弱；以 AI 摘要站為主，未找到 WSB 大型討論串 | 低 |
| Insider 6mo | 公開市場賣出 1 筆（ARCHER EDWARD T，約 0.96M USD），無買入 | 中 |
| 綜合 | 偏多（bullish-leaning），信心中低 | 中低 |

SENTIMENT REPORT COMPLETE
