# Sentiment — 3163.TWO (波若威) as of 2026-12-21

資料可得性總覽: Yahoo 直連被 proxy 拒絕 (403), 改用 `prices/yf/3163.TWO.json` 快取 (refreshed 2026-12-21 14:53 UTC); Reddit 與 StockTwits 無法取得 (DATA_UNAVAILABLE); 其餘以 WebSearch 新聞與 goodinfo 摘要補充。

## Analyst consensus
快取 rec_summary: 1 buy / 0 hold / 0 sell (strongBuy 0, strongSell 0)。樣本僅 1 家, 百分比 100% buy 不具統計意義, 不應解讀為市場一致看多。

- 歷史評等變動 (recommendations): 快取僅含當期一筆, 無歷史升降評等紀錄 — DATA_UNAVAILABLE
- 目標價 (新聞摘要, 來源彼此矛盾, 無法確認最新):
  - 2026/3/12 本土券商 (未具名) 買進, 目標價 1,000 元
  - 2026/5/2 本土法人 (未具名) 買進, 目標價 1,600 元 (報導標註為 2026/7/28 除權息前提出)
  - 另一份較新報告: 維持買進, 2026/2027 EPS 下修至 6.67 元 / 10.18 元, 目標價由 915 元下修 39% 至 560 元; 券商名稱未標明
- 2026/12 評等與目標價: 未能從可取得來源確認 — DATA_UNAVAILABLE
- 研判: 目標價區間 560 至 1,600 元分歧極大, 且與 12/9 收盤 418.5 元的距離差異大。分析師端無可靠共識。

## Retail social
- Reddit: DATA_UNAVAILABLE (WebFetch 無法連線 www.reddit.com; r/wallstreetbets 與 r/stocks 均未取得)
- StockTwits / X: StockTwits DNS 解析失敗 (api.stocktwits.com 不在允許網域), DATA_UNAVAILABLE。X 無可用結果。
- PTT / 其他台灣論壇: 本次搜尋未找到 2026/12 相關討論串。
- 聲量 (buzz volume): DATA_UNAVAILABLE (無法量化提及次數)。
- 新聞面語氣: 偏多 (題材導向)。近期報導主軸為矽光子 / CPO 與 NVIDIA Silicon Photonics Ecosystem 參與, 並有「法人喊價」類標題。注意: 來源指出參與生態系不等於已確認訂單或出貨量。
- 市場監管訊號: 12/3 因 5 日累計漲幅 15.90% 被列為注意股, 屬於過熱警示而非情緒指標, 但反映短期熱度高。
- 價格 (12/9 收盤 418.5 元, 單日 +5.28%; 12/4 為 415.5 元, 單日 -5.78%): 短期波動大。
- 主要主題 (新聞與報導重複出現):
  - 「CPO 量產 / 矽光子出貨放量」 (第 4 季)
  - 「輝達指定夥伴」與「大陸轉單」
  - 「估值偏高」與「短期漲多」的質疑
  - 基本面: 2026/11 營收 3.11 億元, 月增 50.20%, 年增 45.83%; 2026 年累計營收 24.24 億元, 年增 21.05%。Q3 EPS 1.42 元 (去年同期 2.37 元), 稅前獲利含大額業外收益, 來源提醒不宜視為純本業獲利。

## Insider activity
Net 6mo: DATA_UNAVAILABLE. Yahoo insider 交易清單為空陣列 (可能為快取或資料缺漏, 不能視為無交易)。
- 董監持股增減與申報轉讓: 本次搜尋未取得具體數字, 需至公開資訊觀測站或櫃買中心查證。
- Yahoo major_holders 顯示 insidersPercentHeld 11.26% (內部人持股比例, 無變動趨勢)。

## Ownership shifts
- 機構持股比例 (institutionsPercentHeld): 10.34%; 佔流通股 11.66%; 機構數 24 家 (快取, 無歷史比較, 趨勢 DATA_UNAVAILABLE)
- 外資持股約 14,861 張, 佔 15.7% (goodinfo 摘要)
- 近期籌碼 (12/11 單日): 外資 買進 262 張 / 賣出 381 張, 淨賣超 119 張, 外資連續 3 日賣超; 投信當日無買賣; 三大法人合計淨賣超 137 張
- 解讀: 單日與短期籌碼轉向為賣超, 但樣本僅數日, 不足以判斷趨勢。

## Net sentiment score
Composite: **neutral** (信心: 低)

- 分析師端: 樣本極少 (1 家), 目標價分歧大, 可參考度低, 傾向偏多但不可靠。
- 散戶端: 無法量化 (Reddit / StockTwits 均不可得), 新聞語氣偏多, 但伴隨注意股警示與估值質疑。
- 籌碼端: 外資近期淨賣超, 投信無動作, 偏空訊號。
- 綜合: 三方向訊號不一致, 且主要資料缺口 (散戶社群、內部人交易) 會影響結論強度, 因此維持 neutral, 信心低。

Divergence flag: **無法判定 (DATA_UNAVAILABLE)** — 缺乏可靠散戶語氣資料, 無法比較與分析師傾向的差異。

## Data gaps (須補查)
1. Yahoo 直連 (guce / query1 / query2 / fc.yahoo.com) 遭 proxy 403, 本報告分析師與 insider 欄位依快取, 建議於 Actions 排程 refresh-cache 後重跑。
2. Reddit (www.reddit.com) 無法連線, WebFetch 與 proxy 限制; 需 session 網路設定允許才能重試。
3. StockTwits (api.stocktwits.com) DNS 解析失敗, 需允許網域。
4. 董監申報轉讓 (近 6 個月) 需至公開資訊觀測站確認。
5. 2026/12 最新券商評等與目標價未取得。

SENTIMENT REPORT COMPLETE
