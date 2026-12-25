# Sentiment — EQIX as of 2026-12-25

## Analyst consensus
快取資料（rec_summary，本期 0m）：33 家評等 = 7 strongBuy / 22 buy / 4 hold / 0 sell / 0 strongSell，即 29 買進（含 strongBuy）、4 持有、0 賣出。
近 3 個月趨勢：strongBuy 5 → 6 → 6 → 7；hold 6 → 5 → 5 → 4；buy 23 → 24 → 23 → 22。買進合計約 28 → 29，持有家數減少，評等微幅上修，但幅度小。
近期升降評等：recommendations 工具只回傳彙總期別，無個別券商日期級別的升降評等紀錄，DATA_UNAVAILABLE。
目標價：工具未提供，DATA_UNAVAILABLE。網路搜尋結果數字互相矛盾（平均目標價約 1,029 與 1,220 USD 皆出現，且日期不明），不採用。
網路搜尋另有一家學生機構給出 DO NOT BUY（2026-04，目標價 1,019 USD），屬單一且較舊的少數意見。

## Retail social
- Reddit：r/wallstreetbets 與 r/stocks 的 JSON 端點 WebFetch 遭擋（Claude Code 無法抓取 reddit.com），本次無法取得當期貼文樣本，soft-fail。
- 網路搜尋提到的 Reddit 提及追蹤站（ChartExchange）快照日期為 2025-05，已過時，不採用。另見一篇 r/AIPortfolios 的多方論點（發文者與日期不明）。
- StockTwits：api.stocktwits.com DNS 解析失敗（sandbox 網路未允許），soft-fail，本次無資料。
- X / 新聞輿情：網路搜尋未找到 2026-12 當週的討論。最近可查到的週度摘要（Longbridge，標示 2026-W29，約 2026-07）指出股價收 1,020 USD、週漲約 1.1%，並提到高階主管異動與 AI 基礎設施合作，但此為半年前的資料。
- 聲量：無法與基準比較，DATA_UNAVAILABLE。
- 主題（僅來自網路搜尋的舊資料，可信度低）：AI 資料中心與推論（inference）合作題材偏多方；論點集中在 AI 工作負載需求。
- 散戶傾向：無當期資料，無法判斷，標示 DATA_UNAVAILABLE。

## Insider activity
Net 6mo（2026-06-25 至 2026-12-25，僅計公開市場 Sale 交易，不含無金額之授予、行權與 Stock Gift）：$0 buys，約 $5.5M sells（9 筆）。
Notable：
- Director Christopher B. Paisley：2026-08-03 賣出 4,000 股，約 $4.08M（@ 1,019.28）；2026-08-18 再賣 125 股，約 $0.14M。為視窗內最大單筆。
- Officer Kurt Pletcher：2026-08-20、11-06、11-16、12-02 共 4 筆賣出，合計約 $0.57M。
- Officer Michael Shane Paladin：2026-09-02、09-04 賣出，合計約 $0.52M。
- Officer F. Abdel Raouf：2026-12-02 賣出，約 $0.16M。
- CEO Adaire Fox-Martin：視窗內無公開市場交易（最近一筆賣出為 2026-06-02，約 $3.10M，已在視窗外）。
- CFO Keith David Taylor：視窗內無公開市場交易（最近一筆為 2026-03-12）。
- 成交價區間：2026-08-18 至 08-20 約 1,075–1,104 USD，2026-12-01/02 約 1,002–1,021 USD。
- 2026-06-08 Officer Brandi Galvin Morandi 賣出約 $4.01M，位於視窗外（6 月上旬）。
- 整體：全部為賣出，無買進，內部人為淨賣方。

## Ownership shifts
- insidersPercentHeld = 0.29%。
- institutionsPercentHeld = 101.04%，超過 100%，明顯為資料異常，不採用。
- institutionsCount = 1,998（單一時點，無趨勢資料）。
- 機構持股集中度趨勢：DATA_UNAVAILABLE（無歷史快照，且持股比例欄位異常）。

## Net sentiment score
Composite：分析師面偏多（29 買進 / 0 賣出），內部人面偏空（6 個月全為賣出、無買進），散戶面無資料。綜合判斷 neutral，信心 low-medium：分析師偏多且近期評等微升，但內部人持續減持且集中在 2026-08 與 12 月初，抵消部分多方訊號；散戶端缺資料，無法完整驗證。
Divergence flag: yes（有限）— 分析師偏多與內部人淨賣出方向相反。散戶 tilt 無資料，無法判定是否背離。

SENTIMENT REPORT COMPLETE
