# Sentiment — 8021.TW 尖點 as of 2026-12-28

資料來源限制：本次依指示只使用 `pipeline/tools/yf` 與 WebSearch。Reddit、StockTwits 未查詢（超出指定來源）。`yf` 的 recommendations / rec_summary / insider 回傳空值，且 proxy 回報 Yahoo 相關主機 403，判定為 DATA_UNAVAILABLE。

## Analyst consensus
DATA_UNAVAILABLE（rec_summary 與 recommendations 皆為空，無法取得 buy / hold / sell 分布與目標價變動）。

## Retail social
- Reddit: 未查詢（不在本次指定來源內）。
- StockTwits / X: 未查詢 StockTwits。WebSearch 未找到 2026 年 12 月的散戶討論串或 X 貼文，無法評估聲量與語氣。
- Themes（僅依新聞報導，非散戶原文）：
  - 高本益比：報導提到 2025 年底本益比約 93 倍，為市場討論焦點。
  - 現金增資稀釋：2026 年現增以每股 388 元發行新股，11/6 上市後一度跌停，部分新股投資人出現帳面虧損。
  - 獲利成長：前 3 季稅後純益約 8.99 億元，年增約 2.75 倍，EPS 6.18 元。
  - 法人進出分歧：近期外資與投信買賣方向不一致。
- 聲量：無法量化，判定為資料不足。

## Insider activity
DATA_UNAVAILABLE（yf insider 回傳空值，無法計算 6 個月淨買賣金額，也無法確認 CEO / CFO 交易）。

## Ownership shifts
快照（日期未標示，無法判斷趨勢）：
- 內部人持股比例：約 9.84%
- 機構持股比例：約 16.25%（占流通股約 18.03%）
- 機構家數：28

趨勢：DATA_UNAVAILABLE（僅單一時點，無歷史比較）。

## 資料一致性提醒
WebSearch 結果之間有時間與價格不一致：
- 一則報導提到 12/23 盤中跌停報 192.0 元，並提到 2025 年底收盤 190.00 元。
- 另一則搜尋結果提到 2026 年 8/10 收盤 434.5 元，7/27 收盤 390.5 元。

兩者價位落差大，且來源多為聚合頁面與搜尋摘要，未逐一核對原始公告。以上價格與日期請在下游使用前先以交易所或券商資料驗證。另外，Money Link 頁面的法人與融資資料為 2025 年 9 月舊資料，不應當作現況。

## Net sentiment score
Composite: neutral（信心：低）。

理由：
- 基本面新聞（獲利成長、營收創高、擴產計畫）偏多。
- 高估值、現增稀釋、12 月跌停與法人買賣超分歧偏空。
- 分析師與內部人資料缺失，無法形成有效的機構或內部人方向判斷。

Divergence flag: 無法判定。分析師端無資料，散戶端無直接原文，兩端皆無法比較，故不標示背離。
