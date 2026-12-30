# Sentiment — 2356.TW (英業達) as of 2026-12-31

資料狀態: 部分可用。yf insider 因 Yahoo 端點被代理阻擋 (HTTP 403) 無法取得, 回傳空陣列, 不等同於「零交易」。Reddit、StockTwits 未直接抓取 (依指示不抓取受阻社群頁面), 改以 WebSearch 補充, 結果幾乎無可用的散戶討論內容。

## Analyst consensus

yf rec_summary (單位: 家數): 2 strongBuy / 1 buy / 7 hold / 0 sell / 0 strongSell, 合計 10 家。
WebSearch (Investing.com 聚合頁, 日期不明) 另列 8 家: 3 buy / 5 hold / 1 sell, 或 3 buy / 1 sell / 4 hold 等不同版本。兩來源家數與分布不一致, 以 yf 為主, 但標示為待核對。
- 近 4 個月 (0m 至 -3m) yf 評等分布完全相同, 疑為快照未更新, 不能據此判斷評等趨勢。
- 個別券商動態 (WebSearch 聚合頁, 未逐一核對原文): Goldman Sachs 維持 Hold, 目標價 61 TWD (2026-09-30); Macquarie 升至 Hold, 目標價 63 TWD (2026-08-13); JPMorgan Hold, 目標價 46 TWD (2026-08-12)。
- 平均傾向: 中性偏保守 (hold 為主)。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 未直接抓取。WebSearch 未找到相關討論串, 無樣本可引用, 無法判斷 tilt。
- PTT 股板: WebSearch 未回傳該板實際討論串, 同樣無樣本。
- StockTwits / X: 未取得。X 端 WebSearch 僅見投資網站與新聞, 非社群發文。
- 討論量: 無法量化, 定性判定為「資料不足」, 不推論為低或高。
- 新聞面主題 (可視為市場關注焦點, 非散戶發言):
  - AI 伺服器出貨 (B200 轉 B300 / GB300 機櫃放量) 為主要多方論點。
  - 獲利品質與現金流疑慮: 報導提及前三季營業現金流為負, 前三季 EPS 年減 (來源為個股分析文, 數字未核對)。
  - 泰國廠擴產 (新產能預計 2027 年第一季底啟用)。
  - 股價位階: WebSearch 聚合頁顯示 2026-12-22 約 40.75 TWD, 52 週區間 37.40–88.60 TWD, 接近區間低點; 但同批搜尋中其他頁面顯示較早期價位 (約 60–63 TWD), 日期不一致, 未確認。

## Insider activity

Net 6mo: 無法確認 (yf insider 因連線被阻擋回傳空值, DATA_UNAVAILABLE)。
- WebSearch 找到的相關事件: 2026-05 公司處分 AMD 股票 (78,573 股, 約 USD 35.36M), 屬公司投資部位處分, 非董監個人交易。
- 2026-05-27 股東會改選董事, 原因註明為任期屆滿, 未顯示董監持股變動。
- 持股快照 (goinsider.kr, 2026-11 數據, 點時資料, 非交易紀錄): 主要董事持股人為葉國一、葉力誠、李詩欽; 所列人員質押股數為零。
- 未能確認 CEO/CFO 的買賣方向。需以 MOPS 公開資訊觀測站董監持股異動申報核對。

## Ownership shifts

- 內部人持股比例: 28.54% (yf major_holders)
- 機構持股比例: 24.78%; 流通股中機構占比 34.68%; 機構家數 176
- 趨勢: 單一時點快照, 無歷史序列, 無法判斷集中度增減方向。

## Net sentiment score

Composite: **中性 (neutral)**, 信心度 **低**。
- 分析師面: 中性偏保守 (hold 為主, 買賣家數來源不一)。
- 散戶面: 資料不足, 無有效樣本。
- 內部人面: 資料不足, 無法判定。
- 持股面: 機構持股穩定但無趨勢資料。

Divergence flag: **無法判定 (NA)**。散戶 tilt 無可靠資料, 無法比較與分析師 tilt 是否相反。若後續取得 PTT / Reddit 討論樣本, 應重新評估。

## 資料缺口與後續核對

1. yf insider 與 Yahoo 端點 (guce / query2 / fc.yahoo.com) 遭代理阻擋, 需修復後重抓。
2. rec_summary 各期數字相同, 與 WebSearch 分布不一致, 需核對 Yahoo 或 TWSE 公告。
3. 股價區間 (40.75 TWD 與 60+ TWD 並存) 日期混雜, 需以當日行情確認。
4. 散戶情緒 (PTT 股板、Reddit、StockTwits) 完全缺漏。

SENTIMENT REPORT COMPLETE
