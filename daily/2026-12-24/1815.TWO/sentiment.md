# Sentiment — 1815.TWO 富喬工業 as of 2026-12-24

> 資料狀態：分析師共識 DATA_UNAVAILABLE；內部人交易 DATA_UNAVAILABLE；機構持股部分可用；散戶情緒僅有零星且過時的來源。執行日曆日為 2026-12-23，報告日標示 2026-12-24，依指示照寫。

## Analyst consensus
%BUY：DATA_UNAVAILABLE

`yf 1815.TWO rec_summary` 回傳空陣列，無法取得買進 / 持有 / 賣出家數，因此無法計算 %BUY。
近期評等升降級（recommendations）與目標價變動未取得，本節無法提供。
注意：Yahoo 端點回應 403 (fc.yahoo.com, query2.finance.yahoo.com, guce.yahoo.com)，cookie / crumb 也失敗，空陣列很可能是來源端無覆蓋，而非確定無分析師評等。

## Institutional flow
`yf 1815.TWO inst_holders` 可用的彙總欄位（對應 major_holders 的 institutionsPercentHeld 等）：

| 指標 | 數值 |
|---|---|
| 機構持股占總股本 | 20.66% |
| 機構持股占流通股本 | 27.16% |
| 內部人持股占比 | 23.95% |
| 機構家數 | 28 |

- 機構持股比例偏低（約兩成），籌碼以內部人與散戶為主要結構。
- 無季度變化資料，無法判斷機構是加碼還是減碼，因此「機構流向趨勢」本次無法判定。
- `major_holders` 回傳空陣列，個別大股東明細未取得。

## Retail social
- Reddit：本標的為台股，r/wallstreetbets 與 r/stocks 覆蓋有限，本次未抓取。
- StockTwits：未執行，台股覆蓋很少，判定為不適用。
- PTT / CMoney / Dcard（經 WebSearch 取得的零星內容）：
  - PTT Stock 板一則貼文標題為「1815 富喬 114年Q2 EPS」，原文只有「啥?」，無法判斷多數人看法。
  - CMoney 討論頁有網友提到股價走弱、失守前低，也有人偏向觀望，另有人認為短線籌碼有支撐。樣本數少，無法量化。
  - Dcard 一篇個人文章看好電子級玻纖布與玻纖紗的定位，但這是單一作者觀點。
  - poorstock 討論區留言少，一則認為玻纖競爭激烈、價格偏貴，態度保守。
- 聲量：以搜尋結果判斷，無法與歷史平均做比較，無法給出量化的提及次數。
- 時效性：搜尋結果日期分散（有 2025 年與 2026 年舊文），不能視為當前情緒。

### 主要主題（由零星來源歸納）
1. AI 高速傳輸與高階材料（Low DK / Low CTE）需求帶動的成長題材。
2. 獲利回升與毛利率改善是多頭論點的基礎，但數字來源之間不一致（見下方備註）。
3. 大陸同業競爭與價格壓力，是保守論點的主軸。
4. 股價短期走弱與籌碼面觀望。

### 新聞面（非散戶，僅供背景）
- 媒體報導 AI 題材帶動 CCL 與玻纖布族群走強，富喬曾在漲停族群中列名。
- 媒體報導泰國新廠已動土，屬產能擴張訊號。
- 數據來源之間不一致：一篇報導指上半年 EPS 約 2.24 元，另一篇 PTT 貼文列出的 H1 EPS 為 0.27。兩者可能對應不同年度或口徑，本報告未能核實，不採用其中任何數字做判斷。

## Insider activity
Net 6mo：DATA_UNAVAILABLE

`yf 1815.TWO insider` 回傳空陣列。無法判斷是「期間內無申報交易」還是「來源未覆蓋」，因此不推定內部人方向。
內部人持股占比約 23.95%（見機構持股表），顯示股權集中度不低，但這不等同於近期買賣方向。

## Net sentiment score
Composite：**neutral（信心：低）**

- 分析師面：無法評估（DATA_UNAVAILABLE）。
- 機構面：持股比例偏低，缺乏趨勢資料，無法判斷流向。
- 散戶面：樣本少、日期舊、來源零散，語氣偏分歧，偏向觀望，但不足以定調為看多或看空。
- 內部人面：無資料。

Divergence flag：**無法判定（no，因缺少分析師側資料）**
目前無法比較散戶與分析師的傾向是否相反，待分析師資料補齊後再判定。

缺漏清單：
1. `rec_summary` 與 `recommendations`（分析師評等）
2. `insider`（內部人交易）
3. `major_holders`（大股東明細）
4. 近期 PTT / CMoney 完整討論串（需以瀏覽器或站內搜尋取得，WebSearch 無法覆蓋）

SENTIMENT REPORT COMPLETE
Summary: 1815.TWO 情緒 neutral（低信心）｜%BUY DATA_UNAVAILABLE｜內部人 DATA_UNAVAILABLE｜機構持股占總股本 20.66%、28 家｜散戶語氣分歧且樣本少，無分析師側可比對，divergence 無法判定。
