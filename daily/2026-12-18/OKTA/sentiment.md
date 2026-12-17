# Sentiment — OKTA as of 2026-12-18

資料說明：Reddit 與 StockTwits 直接 API 因 proxy 封鎖，依指示未重試，以 WebSearch 摘要替代。Yahoo 相關端點（fc / query1 / query2 / guce）經 proxy 回 403，yf 的 rec_summary、insider、major_holders 使用快取資料，快取快照時間未知。2026-12-18 之後的資料視為未知。

## Analyst consensus

rec_summary（快取，當期 0m）：42 家覆蓋，**33 Buy（強力買進 9 + 買進 24）/ 9 Hold / 0 Sell**，Buy 佔比約 79%。
趨勢（快取）：0m 與 -1m 相比，Hold 由 10 降為 9，Buy 持平 24，總家數由 43 降為 42；-2m 為 44 家（Buy 34、Hold 10）。近三個月看不出評等大幅轉向，屬偏多穩定。

近期評等變動（WebSearch 摘要，日期與數字來源之間有衝突，請以原始紀錄複核）：

| 日期（2026） | 券商 | 動作 | 目標價（USD） | 備註 |
|---|---|---|---|---|
| 01-14 | Stephens & Co. | 升 Overweight | — | 摘要引用 |
| 03-06 | BMO Capital | 升 Outperform | — | 摘要引用 |
| 04-16 | Raymond James | 升 Outperform | 85 | 摘要引用 |
| 04-20 | Barclays | 升 Overweight | 90（後續另有 215 的說法） | 數字互相衝突 |
| 06-02 | Mizuho | 降 Neutral | — | 估值疑慮 |
| 07-06 | Scotiabank | 升評等 | 165 | 摘要引用 |
| 08 月 | Wells Fargo | 升評等 | 180（由 150 上調） | 摘要引用 |
| 09-26 | Wall Street Zen | 降 Hold | — | 量化評級服務，非傳統券商 |
| 近期 | Citizens | 維持 Outperform | 225（由 180 上調） | 摘要引用 |
| 近期 | KeyBanc | Overweight | 240 | 摘要引用 |
| 近期 | Jefferies | 目標上調 | 250（由 240 上調） | 另一來源稱 Hold / 90，疑為舊資料 |
| 近期 | BofA、RBC、DA Davidson、Guggenheim | 目標上調 | 未取得確切數字 | 摘要僅提及 |

- 目標價共識：MarketBeat 摘要顯示平均目標價約 198.41 USD，評等為 Moderate Buy；日期不明。
- 2026 年初平均目標價約 100 USD 上下，全年大幅上修。
- 12-01 季報後（Q3 FY2026）股價盤後下跌約 8%，市場反應為 Q4 指引弱於預期，且公司未提供 FY2027 展望。分析師（Stifel、Citi）評論重點為「市場期待過高」與「營收拐點需更可見、更持久」。
- 近期股價約 195 USD 上下（Citizens 文章收盤價與 12-10 內部人成交區間 195.19–212.82 USD 吻合）；2026 年至今漲幅摘要提及約 128%–140%。

## Retail social

- Reddit：DATA_UNAVAILABLE（proxy 封鎖，未重試）。
- StockTwits：DATA_UNAVAILABLE（直連封鎖）。僅見第三方 WebSearch 摘要轉述「散戶情緒偏 bullish、討論熱度由 high 升至 extremely high」，屬二手且未經驗證，僅供參考。
- X / 新聞討論：摘要顯示散戶對估值意見分歧；未取得可引用的原始貼文。
- 聲量（mention count）：DATA_UNAVAILABLE（無定量資料，不推估）。
- 散戶傾向：混合偏多（信心低）。
- 主要主題（依摘要歸納）：
  1. 季報後指引疑慮與 FY2027 展望缺席，是否要為此付出估值溢價。
  2. 股價 2026 年大幅上漲後的估值是否過高（「炒作與恐慌」與基本面的爭論）。
  3. AI 安全與身分識別（identity security）是否帶動成長再加速的敘事。
  4. 內部人在高檔賣出的解讀。

## Insider activity

6 個月窗口（2026-06-18 至 2026-12-18）共 15 筆申報：
- 有揭露金額的賣出共 8 筆，合計約 **38.1M USD**；公開市場買進 **0 筆**（0 USD）。
- 另有 5 筆金額欄位為空（DATA_UNAVAILABLE，多為稅務代扣或贈與性質，無法確認），以及 2 筆 0 USD 贈與（Kerrest）。
- 淨額：**買進 0M USD / 賣出約 38.1M USD**，淨賣出。

Notable：
- CEO Todd McKinnon：2026-07-08 賣出 68,936 股，約 10.1M USD（145.63–148.16）；2026-09-22 賣出 48,822 股，約 9.4M USD（189.04–197.79）。
- CFO Brett Tighe：2026-09-02 賣出 80,000 股，約 12.9M USD（158.51–167.09）。為期間最大單筆。
- President Eric Kelleher：多筆賣出，合計約 2.1M USD（含 09-11、09-18、06-18）。
- Officer Jonathan Addison：2026-12-10 賣出 16,624 股，約 3.3M USD（195.19–212.82），為最近一筆。
- 其他：Larissa Schwartz 06-22 賣出約 0.3M USD；董事 Kerrest 為贈與。
- 是否屬 10b5-1 預定計畫：DATA_UNAVAILABLE（資料未揭露）。

## Ownership shifts

- 內部人持股：約 0.52%（快取）。
- 機構持股：約 96.99%（float 口徑 97.50%），機構數 1,399 家（快取）。
- 機構持股趨勢（季度增減）：DATA_UNAVAILABLE（僅單一快照，無歷史序列）。
- 集中度判讀：機構高度持有、內部人持股低，賣壓主要來自內部人的獲利了結，而非股東結構變化。

## Net sentiment score

- 分析師：**偏多**（信心高）。33/42 Buy，無 Sell，目標價上修，但需注意數字來源衝突。
- 散戶：**混合偏多**（信心低）。僅有二手摘要，無定量資料。
- 內部人：**偏空**（信心中）。6 個月 0 買進、約 38.1M 賣出，含 CEO 與 CFO 大額賣出；是否為預定計畫不明。
- 綜合：**中性偏多**（信心中低）。分析師面與散戶面偏多，內部人面偏空，季報後指引疑慮尚未消退。

Divergence flag：**否**（散戶與分析師方向大致同向偏多，信心低）。
需注意的分歧是「分析師偏多 vs 內部人淨賣出」，此為內部人訊號，不屬散戶與分析師的背離，但值得後續追蹤。

主要來源（WebSearch 摘要）：
- https://www.nasdaq.com/articles/jefferies-upgrades-okta-okta
- https://stockanalysis.com/stocks/okta/ratings/
- https://www.marketbeat.com/instant-alerts/analyst-wall-street-zen-downgrades-okta-nasdaq-okta-to-hold-2026-09-26/
- https://stocktwits.com/news-articles/markets/equity/okta-s-ai-security-role-can-drive-durable-growth-re-acceleration-says-citizens-lifts-target-to-225/cZMSq8vRBQe
- https://seekingalpha.com/news/4528018-okta-dips-despite-solid-q3-analysts-mull-investor-concern-over-fiscal-2027-outlook-not-being-provided

SENTIMENT REPORT COMPLETE
