# Sentiment — ANT (Anthropic, Nasdaq) as of 2026-11-30

注意事項: 任務指定 DATE=2026-11-30，但環境日期為 2026-11-29，本報告以工具與搜尋可取得的最新資料為準。Reddit 與 StockTwits 直接抓取皆失敗（Reddit 被擋；api.stocktwits.com 無法解析 DNS，需在 session 網路設定中允許該網域）。Yahoo cookie/crumb 也失敗，但 yf 仍回傳部分資料。

## Analyst consensus
rec_summary（期間 0m）: 3 Strong Buy / 10 Buy / 2 Hold / 0 Sell / 0 Strong Sell，共 15 家（yf info 顯示 14 家，差 1 家屬來源口徑差異）。recommendationKey = strong_buy。
- 目標價（USD）: 平均 136.33、最高 300、最低 92。
- 上市週（2026-11-19 前後）首批覆蓋: Melius Buy 目標 155；Needham Buy 目標 150；Citizens 目標 125；Wolfe Research 目標 135（單一來源，與 Citizens 同日資料，尚待核實）；New Street Research Buy 目標 105；KGI Securities 買進／Outperform，目標 100–105（來源互相不一致）。
- Morningstar 公允價值估計 92，屬基本面估值，不是 12 個月目標價。
- 尚未找到任何 upgrade／downgrade 紀錄，歷史評等變化資料不足（yf recommendations 僅回傳當期快照，-1m 為零）。
- 價格參考: IPO 定價 83 USD（2026-11-18，來源對定價日期有出入）；yf currentPrice 91.88，previousClose 82.79，52 週區間 73.85–115.10 USD。Gate.com 另有 11-20 報價 95.26，兩者時點不同，不應混用。

## Retail social
- Reddit: 直接查詢失敗（WebFetch 被拒）。WebSearch 找不到 r/wallstreetbets 或 r/stocks 的 ANT 專屬討論串，無法給出 Reddit 語氣判斷。
- StockTwits / X 與新聞: StockTwits 文章引述盤後快照顯示零售情緒短暫轉為「極度看多」，討論量「極高」，但快照日期不一（有文章指 11-11，屬上市前）。同一系列報導也指出上市前情緒曾為看空。
- 零售參與度: StockTwits 相關民調顯示多數受訪者表示會觀望、不參與 IPO，顯示「熱度高但實際參與低」。IPO 超額認購約 6 倍，零售配售目標 15–20%，媒體報導約 15% 最終由散戶取得。
- 懷疑論: 部分投資人表態不碰，基金經理（Orbis 的 Ben Preston）表示不會在 IPO 買進。
- 討論量（定性）: 以新聞與媒體覆蓋推估屬「極高」，但未取得可量化的 Reddit／StockTwits 提及數，此項信心低。
- 主題（來自新聞，非原始貼文）: AI 成長故事與估值是否合理；IPO 熱潮是否重演 AI 泡沫；上市首週價格震盪；Q2 營業利益轉為 Q3 虧損的爭議；可能的 Russell 1000 納入（報導指 12 月 11 日收盤後）帶來的指數買盤預期。
- 樣本引述（僅作語氣參考，非原文）: 媒體摘要的懷疑派語氣是「不比房子穩定」一類的說法。

## Insider activity
yf insider 回傳空陣列，無法確認是否真的零交易或是資料缺漏。
- 6 個月淨額: 無可用資料，不可解讀為零買零賣。
- 持股結構: insidersPercentHeld 約 22.1%（major_holders），顯示內部人持股集中。
- 上市後鎖定期（lock-up）若存在，內部人大規模賣出的風險在近期偏低，但需以 SEC Form 4 核實。

## Ownership shifts
- institutionsPercentHeld、institutionsCount 皆為 0，屬資料缺口（新上市股票常見），無法判斷機構集中度趨勢。
- 目前僅知 insider 持股約 22%，float 約 2.46 億股（floatShares 246,424,249）。

## 資料品質警示（請下游勿直接採用）
- 市值: yf marketCap 為 1,228.1B USD（約 1.23T），但 currentPrice 91.88 × sharesOutstanding 7.730B ≈ 710B USD，兩者不一致（隱含股數約 13.4B）。可能是多類股份口徑差異，需核實後才能用於估值。
- 上市募資: 約 81.3B USD（來源一致）。
- 新聞價格與 yf 價格時點不同，請以同一時點報價為準。

## Net sentiment score
- 分析師面: 偏多（3 Strong Buy + 10 Buy，0 Sell，目標價中位數高於現價約 48%，以平均目標 136 對 91.88 計）。
- 零售面: 中性偏多，但缺乏原始社群數據，且有明顯參與意願低與懷疑論並存。
- 綜合: **偏多（信心低）**。主因是分析師一致看多，但零售與機構資料缺口大，且股價在上市後區間震盪。
- 分歧旗標: **否**。分析師與零售大致同向偏多，但零售熱度來自媒體報導，而非原生社群，故其訊號強度存疑。

## 缺口與後續
1. 補 StockTwits（需網域放行）與 Reddit（需替代來源）後再更新零售面。
2. 核實 Wolfe／Citizens 目標價與 KGI 評等的正確版本。
3. 核實市值與流通股數（對照 SEC 申報）。
4. 追蹤 Form 4 與鎖定期到期日。
5. 追蹤 12 月 Russell 納入公告與首批 upgrade／downgrade。

SENTIMENT REPORT COMPLETE
