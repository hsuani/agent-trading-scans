# Sentiment — PANW as of 2026-12-25

資料來源註記：yf 即時端點被 proxy 阻擋（Yahoo cookie/crumb 403），數據為工具快取輸出；Reddit / StockTwits 直連遭網路封鎖，僅以 WebSearch 取得第三方彙整頁。超過 2026-12-25 的資訊一律視為未知。

## Analyst consensus

Yahoo 口徑（rec_summary，0m）：**45 buy**（10 strongBuy + 35 buy）/ **10 hold** / **2 sell**（1 sell + 1 strongSell），共 57 家。

MarketBeat 口徑（2026-12-21 摘要）：1 Strong Buy / 42 Buy / 8 Hold，平均目標價 $420.63，低於當時股價。兩來源家數與分布略有差異，屬不同時點與不同統計口徑，不混用。

近四個月分布趨勢（yf recommendations 月度序列）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| -3m | 10 | 32 | 11 | 1 | 1 | 55 |
| -2m | 10 | 32 | 12 | 1 | 0 | 55 |
| -1m | 10 | 34 | 10 | 1 | 0 | 55 |
| 0m | 10 | 35 | 10 | 1 | 1 | 57 |

- 買進側（strongBuy + buy）由 42 增至 45，持有由 11 降至 10，賣出維持 2 家，評級趨勢小幅向上。
- 逐筆評級升降級（upgrade / downgrade 明細）：DATA_UNAVAILABLE（yf recommendations 僅回傳月度彙總，無逐筆紀錄）。
- 近期目標價與評等動態（WebSearch 所見）：
  - Wells Fargo（2026-12-18）：目標價由 $510 調至 $540，列為 2027 年軟體贏家之一。
  - Citizens JMP：目標價調至 $525，維持 Market Outperform。
  - MarketBeat 標題（2026-12-21）：股價因分析師升評而大漲約 12%（升評機構名稱未取得）。
  - Citi：重申 Buy，目標價 $400（日期未明確）。
  - JP Morgan：重申 Overweight（日期未明確）。
  - Berenberg：首次評級 Buy，文中引用 $215 目標價，日期不明且數字明顯低於當前股價區間，判定為舊資料，不採信。
- 目標價分布：舊資料（$215–$265）與近期（$400–$540）差距極大，以 2026-12 近期目標價為準。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks、r/investing）**：直連封鎖（DATA_UNAVAILABLE 於 2026-12 期間）。WebSearch 唯一可得數據為 AltIndex 快照（標示約 2026-08，約四個月前）：日均約 20 則提及，Reddit 情緒分數 65/100（Neutral）。未能取得 2026-12 的代表性討論串與發文傾向。
- **StockTwits**：直連封鎖。第三方快照（AltIndex，日期不明，子項中訂閱數表僅到 2026-06）：日均約 298 則提及，較三個月前下降約 70%；情緒分數 75/100（Neutral）。
- **X / 新聞**：WebSearch 所見 2026-12 內容以機構評等與目標價為主（Wells Fargo、MarketBeat、Citizens JMP），偏多。未見 2026-12 的散戶貼文摘錄，不引用具體貼文。
- **聲量相對基準**：無 2026-12 的可比提及量數據。最近的快照顯示提及量相較前幾個月下滑（StockTwits 約 -70%），定性判斷為「低於近期高峰、處於平靜期」，信心低。
- **歷史聲量峰值（僅作背景）**：2025 年多次因財報與併購傳聞出現數千%單日聲量暴增，屬 2025 年事件，與 2026-12 無直接關聯。

- **主要主題（以所得資料整理）**：
  1. 2027 年網路安全族群受青睞，PANW 被視為類股領頭（Wells Fargo 觀點）。
  2. AI 安全（AI security）為主要成長敘事。
  3. 併購策略積極，部分看法認為是拖累因素（Barchart 相關評論，日期未明）。
  4. 內部人大量賣出，市場是否解讀為負面信號，來源內未有一致結論。

- **散戶整體傾向**：DATA_UNAVAILABLE（2026-12 無可引用的直接社群數據）。以第三方快照推論為「中性偏多」，信心低。

## Insider activity

統計區間：2026-06-25 至 2026-12-25（6 個月）。已排除 Award / Grant 與 Gift（無現金交易）。

- **買入（open market Purchase）**：6 個月內 0 筆，金額 $0.0M。
  - 最近一筆公開市場買入：ARORA NIKESH（CEO），2026-03-27，68,085 股，約 $10.0M（超出 6 個月區間，僅作背景）。
- **賣出（Sale）**：18 筆，合計約 **$101.9M**。
  - 主要賣方與金額：
    - GOETZ JAMES JOSEPH（Director）：2026-12-01 賣出 95,000 股，約 $38.2M；2026-09-17 賣出 20,000 股，約 $7.5M。
    - KLARICH LEE（CTO）：2026-12-15 賣出 47,197 股，約 $20.7M。
    - JENKINS WILLIAM D JR（President）：2026-11-04 賣出 37,992 股，約 $13.4M；2026-11-02 賣出 18,222 股，約 $6.5M。
    - GOLECHHA DIPAK（CFO）：2026-09-24 賣出 27,500 股，約 $10.8M。
    - 其餘為 PAUL JOSHUA D.、BAWA APARNA、KEY JOHN PHILLIP、THORNING SCHMIDT HELLE 的小額賣出（各約 $0.1M–$0.9M）。
  - CEO ARORA NIKESH：6 個月內無賣出紀錄（前一次大額賣出為 2025 年）。
- **淨額**：約 $0.0M 買入 vs. 約 $101.9M 賣出，淨賣出約 $101.9M。
- **解讀限制**：工具未標示是否為 10b5-1 計畫交易，無法判斷賣出動機，DATA_UNAVAILABLE。
- **與 MarketBeat 數字差異**：MarketBeat（2026-12-21）稱 90 天內內部人賣出約 $70.8M，本表以 6 個月口徑加總約 $91.3M 於 90 天以內（自 2026-09-24 起算），口徑不同，此處以 yf 原始交易逐筆加總為準。

## Ownership shifts

- 機構持股比例：84.35%（institutionsPercentHeld），以浮動股數計 84.90%。
- 機構家數：4,115 家。
- 內部人持股比例：0.64%。
- 歷史季度變化（趨勢）：DATA_UNAVAILABLE（工具僅回傳單一時點快照）。

## Net sentiment score

**綜合傾向：偏多（bullish），信心中低。**

- 分析師面：偏多，信心中高。約 79%（45/57）評級為買進，目標價近期上修（$525–$540），買進家數連續四個月微升。
- 散戶面：中性（neutral）偏多，信心低。近期社群數據皆為第三方快照且日期偏舊（Reddit / StockTwits 最新約 2026-06 至 2026-08），無法確認 2026-12 的實際情緒。
- 內部人面：偏空訊號，信心中。6 個月無公開市場買入，合計約 $101.9M 賣出，集中於董事與 CTO / CFO / President；CEO 無賣出，但亦無買入。
- 綜合：分析師與目標價動能偏多，內部人賣出為主要反向因素，散戶面資料不足。

**Divergence flag：無法判定（DATA_UNAVAILABLE）。** 散戶傾向於 2026-12 無可靠資料，無法確認是否與分析師傾向相反。若以第三方快照推論（散戶中性偏多）與分析師（偏多）方向一致，不構成背離；但此推論可靠度低，不應作為決策依據。

## Data gaps

- Reddit 直連與 StockTwits 直連封鎖：2026-12 社群數據 DATA_UNAVAILABLE。
- 逐筆分析師升降評明細：DATA_UNAVAILABLE。
- 機構持股季度變化：DATA_UNAVAILABLE。
- 股價本身未取得精確收盤價，僅能由 2026-12 內部人交易價格（約 $393–$457）與 MarketBeat 所稱「目標價低於股價」推估股價落在約 $400 以上區間。

SENTIMENT REPORT COMPLETE
