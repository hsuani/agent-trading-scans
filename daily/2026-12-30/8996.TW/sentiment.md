# Sentiment — 8996.TW (高力) as of 2026-12-30

## Analyst consensus
目前 8 buy（strong buy 2 / buy 6）/ 0 hold / 0 sell（來源：yf rec_summary，快取資料）。
- 近一個月（-1m）為 7 buy / 0 hold / 0 sell；三個月前（-3m）為 7 buy。評等分布為單邊偏多，過去四期無 hold 或 sell。
- 目標價變動：WebSearch 找到多筆互相衝突且日期不完整的報導，無法定案：
  - 里昂證券：目標價由 1,680 元上調至 2,300 元，維持買進（報導未標示日期，無法確認是否為 2026 年 12 月最新）。
  - 同一批報導另有「法人調升目標價逾 60%」的標題，數字與日期同樣不明。
  - 本土法人 2026 年 8 月買進、目標價 1,320 元（以 2027 年預估獲利給 42 倍本益比）。
  - CLSA 較早報告：目標價由 1,234 元調升至 1,630 元。
  - 未取得 yf 的目標價（target mean/high/low）數據，DATA_UNAVAILABLE。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：WebFetch 遭封鎖（Claude Code 無法存取 www.reddit.com），無法取樣，DATA_UNAVAILABLE。
- StockTwits：未取得（本次未重試，英文社群對台股覆蓋度低），DATA_UNAVAILABLE。
- X / 新聞輿情：以 WebSearch 取得的台灣財經媒體與彙整網站為主，非社群原文。新聞語氣偏多，聚焦液冷 CDU 與燃料電池題材，但同時出現「估值偏高」與「營業現金流不足」的質疑。
- 股價短期波動大：nStock 顯示 12 月 18 日盤中 1,360 元、單日大漲 9.23%；Goodinfo 顯示 12 月 11 日收 1,215 元、單日大跌 5.81%（兩來源時間點與收盤口徑不同，僅供參考）。
- 聲量：無法量化與歷史比較，定性為「高於一般台股水準」（新聞列表出現注意股字樣），信心低。

- Themes（新聞面重複出現的議題）：
  1. 液冷 CDU 板式熱交換器：里昂認為 2026–2028 年貢獻營收比重可由 4% 提升至 18%（報導引用）。
  2. 燃料電池需求（Bloom Energy 相關）加速。
  3. 2026 年 11 月營收約 17.66 億元，年增約 158.9%；1–11 月累計年增約 125.9%（來源為公司公告轉載，未經本次獨立驗證）。
  4. 估值與現金流：nStock 12 月初顯示本益比約 75 倍、股價淨值比約 22 倍；同一分析指出前三季營業現金流約 4.65 億元，不到母公司淨利 13.37 億的一半，設備現金支出約 17.52 億。
  - 代表性觀點（節錄，≤15 字）：「能否把成長轉為現金獲利，需要確認」（my-finance 分析文）。

## Insider activity
Net 6mo: DATA_UNAVAILABLE（yf insider 回傳空陣列，無法區分「無交易」與「資料缺漏」，不推論為零）。
- Notable: 無可引用之 CEO / CFO / 其他董監事交易紀錄。

- 股權結構（yf major_holders）：內部人持股比 10.65%；機構持股比 39.13%（流通股口徑 43.79%）；機構家數 100。
- 機構集中度趨勢：未取得歷史期別數據，無法判斷增減，DATA_UNAVAILABLE。

## Net sentiment score
Composite: 偏多（bullish），信心低。
- 分析師面：偏多且一致（8/0/0），但缺少目標價共識與日期可靠的最新評等，權重打折。
- 散戶面：Reddit / StockTwits 皆未取得，無法評估。
- 新聞面：偏多（題材與營收動能），但估值與現金流質疑並存，且股價波動大。
- 內部人面：資料不足，中性處理。

Divergence flag: 無法判定（缺乏可靠的散戶樣本）。若後續取得散戶數據，需檢查是否與分析師偏多相反。

## Data gaps
- Reddit、StockTwits：封鎖 / 未取得。
- yf 目標價（mean/high/low）與 insider 交易：未取得或空值。
- 目標價來源日期不一、數字衝突，不宜作為單一基準。
- 所有金額與股價單位為 TWD（元）；營收以 億 表示。本報告未混用 B 單位。

SENTIMENT REPORT COMPLETE
