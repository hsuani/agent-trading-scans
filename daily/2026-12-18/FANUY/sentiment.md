# Sentiment — FANUY (Fanuc Corp ADR) as of 2026-12-18

資料可信度: 低。分析師覆蓋極薄, 內部交易與持股資料無法取得, 散戶社群來源 (Reddit / StockTwits) 被 proxy 封鎖。以下結論信心有限。

## Analyst consensus

**ADR (yf rec_summary, 0m 期間)**: 1 strong buy / 1 buy / 1 hold / 0 buy 以外 0 sell, 合計 2 家 (n=2, 統計意義極弱)。
- yf `recommendations` 回傳空陣列: 近期評等升降級 DATA_UNAVAILABLE。
- 網路彙整 (Investing.com ADR 頁, 約 2026-08 快照): Neutral, 2 位分析師, 平均 12 個月目標價 USD 21.72 (高 22.81 / 低 20.63)。
- MarketBeat (2026-06 更新): Strong Buy, 但僅 1 位分析師, 無目標價共識。
- PriceTargets.com 數據異常 (平均目標 $0.00、低目標 $10,000,000), 不採用。

**Tokyo 母公司 6954 (網路彙整, 非 ADR 直接數據)**: 約 20 位分析師, 共識 Buy, 平均目標 ¥7,380 (S&P Global, 2026-06 中), 區間 ¥5,600–9,000。
- Goldman Sachs: Sell, 目標 ¥5,600
- Jefferies: Hold, 目標 ¥7,000
- Nomura: Buy, 目標 ¥8,500
- SMBC Nikko、Bank of America: Hold (來源列於 2026-05 後)
- 一份 2026-10 頁面顯示 9 家 buy、1 家 sell, 股價約 ¥6,507。
- 52 週區間約 ¥4,056–8,880。
- 下次財報日 (網路頁面) 2027-01-27。

ADR 目標價 (約 USD 21–22) 是由東京目標價依匯率與 ADR 比率換算, 並非獨立估值。

## Retail social

- **Reddit**: DATA_UNAVAILABLE (proxy 封鎖, 依指示未重試)。
- **StockTwits**: DATA_UNAVAILABLE (同上)。
- **X / 新聞與論壇 (WebSearch, 2 次查詢)**:
  - 2026-12 當月的散戶討論幾乎搜不到, 結果多為無日期頁面或舊文。
  - Moomoo FANUY 討論串內容稀少, 一則貼文推測風電相關股可能輪動, 未見實質多空論述。
  - 舊版 Stockchase 觀點偏正面 (「市場領導者」), 但也批評產業導入機器人速度慢。
  - MarketBeat 頁列出的風險: 競爭與匯率波動。
  - 一篇 Motley Fool 文章將過去的財報重挫描述為買進機會 (無日期)。
  - Robinhood 的評等分布 (2025-12, 18 筆: 61.1% Buy / 33.3% Hold / 5.6% Sell) 已過期一年, 僅作背景參考。
- **聲量估計**: DATA_UNAVAILABLE。無可靠的提及次數基準, 無法判斷相對於平常的熱度。
- **價格線索 (數據衝突, 未調和)**: 一則搜尋摘要稱東京股 2026-12-09 收 ¥5,646, OTC 代碼 FANUF 收 $35.95 (2026-12-03, 週漲約 13%)。此數字與其他來源的 ADR 價位 (2026-08 約 USD 19.02) 及東京價位 (2026-10 約 ¥6,507) 不一致, 僅列為待查, 不作為情緒依據。

**主題 (有限樣本)**: 機器人與工業自動化的長期領導地位; 產業資本支出復甦的預期; 匯率與競爭的風險; 財報波動後的逢低買進觀點。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。yf `insider` 回傳空陣列, 無法區分「無交易」與「資料缺漏」。日本母公司的內部人申報管道與 ADR 不同, 不應直接視為零交易。

## Ownership shifts

yf `major_holders` 回傳: insidersPercentHeld 0.0, institutionsPercentHeld 0.0019, institutionsCount 27。此數值與母公司的實際持股結構不符 (ADR 持股統計口徑不完整), 不可用於判斷集中度趨勢。機構持股變化: DATA_UNAVAILABLE。

## Net sentiment score

- **分析師面**: 偏多 (Tokyo 共識 Buy, 目標均價高於 2026-10 股價), 但 ADR 樣本僅 2 家且評等為 Neutral, 信心低。
- **散戶面**: 無法判斷 (Reddit / StockTwits 缺漏, 網路討論稀少且過期)。
- **內部人面**: 無資料。
- **綜合**: 中性偏多 (信心: 低)。主要依據為東京母公司的分析師共識, 而非 ADR 本身的散戶或內部人訊號。

**Divergence flag**: N/A。散戶傾向無足夠資料, 無法判斷是否與分析師傾向相反。

## 資料缺漏與限制

1. Reddit、StockTwits 被 proxy 封鎖 (403), 依指示未重試。
2. yf `recommendations` 與 `insider` 回傳空陣列。
3. yf `major_holders` 數值與母公司結構不符。
4. yf 的 Yahoo 端點因 proxy 403 而無法取得 cookie / crumb, 本報告分析師數據僅來自 rec_summary 的 2 家樣本。
5. 網路來源日期分散 (2026-06 至 2026-10), 且多為東京 6954 而非 FANUY, 無法對齊到 2026-12-18 當日。
6. 2026-12-18 之後的資料視為未知, 未使用。

SENTIMENT REPORT COMPLETE
