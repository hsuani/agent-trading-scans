# Sentiment — FN (Fabrinet) as of 2026-12-16

資料說明：本次 Reddit、StockTwits 與 X 無法直接取得（沙箱封鎖金融站與社群站），僅以 WebSearch 摘要替代；yf 工具的網路 cookie/crumb 取得失敗，回傳為快取資料（cache fallback）。2026-12-16 之後的資訊一律視為未知。

## Analyst consensus

9 位分析師：7 buy（3 strong buy + 4 buy）/ 2 hold / 0 sell（yf rec_summary，0m、-1m、-2m 三期數字完全相同，判定為快取值，非當期更新）。

近期動向（WebSearch，來源日期不一，需以原始頁面為準）：
- 2026-08-18：Barclays 目標價 $702 升至 $739，維持 Overweight；JPMorgan 目標價 $680 升至 $695，維持 Neutral；Needham 重申 Buy，目標 $650；Rosenblatt 重申 Buy，目標 $750。
- 2026-08-19：Fox Advisors 由 equal weight 升至 overweight。
- 2026-07-22：Needham 目標價由 $800 降至 $650。
- 2026-07-20：Wall Street Zen 由 buy 降至 hold（量化評級，非賣方分析師）。
- 2026-04：JPMorgan 由 overweight 降至 neutral，目標價 $700（早期資料）。
- 2026-12-04：Zacks 評級升至 Zacks Rank #1（Strong Buy），依據為盈餘預估上修。
- 共識目標價：Benzinga（2026-09-25 更新）區間 $650–$750，平均約 $705.67；Investing.com 平均約 $734（日期不明）。
- 衝突：一則摘要稱 Barclays 於 2026-11 將目標價由 $739 降至 $496，另一則稱 Barclays 維持 Overweight。無法交叉確認，此項不採信。

## Retail social

- Reddit：WebSearch 未找到 2026-12 的 r/wallstreetbets 或 r/stocks 串文。唯一可見的 ChartExchange 快照為 2025-08 的 r/wallstreetbets 串文（情緒分數 0.44），已過時，不納入判斷。無法評估當期散戶語氣。
- StockTwits / X：無法直接存取。Quiver Quantitative 以 AI 摘要社群討論，描述為「預期近期將上漲，與科技大型股並列」，並指出 AI 資料中心光學元件供應商的定位。此為二手 AI 摘要，可信度低。
- 討論量（buzz volume）：無法量化。沒有可取得的提及數與歷史基準，只能判定為「資料不足」。
- 語氣傾向：摘要層面偏多（AI 光學題材），但股價表現偏弱，兩者並不一致。

### 主要題材（依 WebSearch 摘要整理）
1. AI 資料中心與 co-packaged optics：Fabrinet 於台灣的策略性投資，支撐成長敘事。
2. 2026-12-04 WSJ 報導 OpenAI 營收，引發 AI 供應鏈族群拋售，FN 被波及。
3. 估值疑慮：Seeking Alpha 於 2026-07 給出 Sell 評級，認為估值在 AI 供應鏈交易中已偏高。
4. 選擇權波動：有報導指出 2027-01-15 行權價 $220 的 call 隱含波動偏高，顯示市場預期價格波動大（日期與細節未確認）。

### 價格脈絡（供判讀情緒用）
- 52 週高點 $748.89（2026-05-14）；12-16 前一週約 $307–$313（12-07 收 $312.71；疑為 12-14 週一的收盤 $307.40，日期未確認）。自高點回落約 59%。

## Insider activity

窗口：2026-06-16 至 2026-12-16（6 個月）。USD（以 M 表示）。

| 日期 | 人員 | 職稱 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-09-03 | ARCHER EDWARD T | Officer | 公開市場賣出（$385.58–386.34） | 2,500 | 0.96 |
| 2026-08-20 | GRADY SEAMUS | CEO | 獎勵授予（grant） | 22,479 | 0 |
| 2026-08-11 | GRADY SEAMUS | CEO | 獎勵授予（grant） | 20,029 | 0 |
| 2026-08-20 / 08-11 | SVERHA CSABA | CFO | 獎勵授予（grant） | 2,698 / 7,559 | 0 |
| 2026-08-20 / 08-11 | GILL HARPAL S. | President | 獎勵授予（grant） | 4,271 / 12,849 | 0 |
| 2026-08-20 / 08-11 | ARCHER EDWARD T | Officer | 獎勵授予（grant） | 2,024 / 6,047 | 0 |

- 6 個月淨額：公開市場買進 $0；公開市場賣出 約 $0.96M（僅 1 筆，Archer）。
- 驗算：2,500 股 × 約 $385.96 ≈ $0.96M，與 yf 金額相符。
- CEO Grady 與 CFO Sverha 在窗口內僅有獎勵授予，無公開市場買賣。
- 窗口外的參考：BAHRAMI HOMA（Director）2026-05-22 賣出 2,500 股，$1.78M（約 $711.91）；KELLY THOMAS F.（Director）2026-02-25 賣出 1,850 股，$1.15M。這些都不在 6 個月內。
- 衝突：Zacks 相關摘要稱「過去六個月 4 筆賣出、0 筆買進」，與 yf 顯示的 1 筆不符，可能含 grant 或已過時資料，以 yf 為準。

## Ownership

- insidersPercentHeld：0.26%（內部人持股極低）。
- institutionsCount：983。
- institutionsPercentHeld：1.04117（即 104%，超過 100%，不合理，判定為資料格式異常，不採信）。
- 機構持股變化趨勢：yf 無歷史序列，無法判斷集中度是增是減。

## Net sentiment score

**Composite：偏多（分析師）/ 資料不足（散戶）/ 價格動能偏弱。整體判斷為中性偏多，信心低。**

- 分析師：偏多，信心中高（7 buy / 2 hold / 0 sell，目標價區間仍在 $650–$750，遠高於現價約 $307）。但共識數字可能為快取值。
- 散戶：無法可靠判定。唯一可得的 Quiver AI 摘要偏多，但來源薄弱，不足以定調。
- 內部人：偏中性。窗口內無公開市場買進，僅一筆 $0.96M 賣出，CEO 與 CFO 僅有例行獎勵。
- 價格：自 5 月高點回落約 59%，短期情緒偏空。

**Divergence flag：不確定（資料不足）。** 若以 Quiver 摘要為準，散戶與分析師同向偏多，無背離；但價格走勢與分析師評級明顯背離。此背離本身是需注意的訊號，而非散戶情緒的直接證據。

## 資料品質備註

1. yf 的 recommendations / rec_summary 三期數字相同，判定為快取，非當期分析師資料。
2. yf major_holders 的 institutionsPercentHeld 為 1.04（超過 100%），不可用於判斷持股集中度。
3. Reddit、StockTwits、X 皆無當期直接資料，散戶部分的結論可信度低。
4. 多個 WebSearch 來源日期不一、部分為 2025 或 2026 年初的舊資料，已排除或標示。
5. 目標價與股價數字需以即時來源再次核對。

## 來源（WebSearch 摘要所引用）

- https://finance.yahoo.com/news/fabrinet-fn-bull-case-theory-181212491.html
- https://benzinga.com/z/23830720
- https://jp.benzinga.com/quote/FN/sentiment
- https://weissratings.com/en/instant-news-alerts/fabrinet-fn-down-4-9-time-to-divest-this-position
- https://swingtradebot.com/news-articles/23224887-fabrinet-fn-upgraded-strong-buy-heres
- https://seekingalpha.com/article/4926226-fabrinet-i-would-sell
- https://www.marketbeat.com/instant-alerts/fabrinet-nysefn-rating-lowered-to-neutral-at-jpmorgan-chase-co-2026-04-16/
- https://www.quiverquant.com/news/Fabrinet+Stock+(FN)+Opinions+on+AI+Optics+Revenue+Surge
- https://www.quiverquant.com/news/Fabrinet+rises+as+investors+lean+back+into+AI+networking+names
- https://chartexchange.com/symbol/nyse-fn/trends/reddit
- https://www.webull.com/news/16006497002923008
- https://finance.yahoo.com/markets/stocks/articles/fabrinet-fn-bets-co-packaged-121702218.html

SENTIMENT REPORT COMPLETE
