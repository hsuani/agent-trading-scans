# Sentiment — 3163.TWO (波若威) as of 2026-12-06

資料可信度低（見下方），多項來源失敗或過舊。

## Analyst consensus
資料缺失。`yf 3163.TWO recommendations / rec_summary / insider` 三項皆回傳空值（Yahoo cookie/crumb 取得失敗），無法得出買進/持有/賣出分布，也無近期評等或目標價變動的工具數據。

網路搜尋補充（非正式券商報告，時點不明）:
- 一篇聯合新聞網報導提到法人大幅調高今年獲利預估、本益比與目標價，理由為 CPO 與光通訊規格升級。報導未列出具體目標價與券商名稱，發布日期不明。
- Investing.com 頁面顯示本益比約 81.6x，同業中位數約 65.6x；分析師目標價升幅顯示 0.0%。頁面時點不明。
- 無法取得 2026 年 12 月的正式評等。

## Retail social
- Reddit (r/wallstreetbets、r/stocks): 無法存取（WebFetch 被拒，回報 "unable to fetch"）。Soft-fail，未取得樣本。
- StockTwits: 無法解析 api.stocktwits.com（DNS 失敗）。需在 session 網路設定中允許該網域後才能重試。Soft-fail。
- X / 新聞討論: 搜尋結果多為 2025 年底至 2026 年中的文章，未見 2026 年 12 月的討論。
- 聲量: 無法量化。以新聞標題與媒體數量來看，屬中等偏低，且集中於財經媒體而非散戶社群。
- 媒體主要論調: 偏正面，焦點為 AI 與 CPO 題材，例如標題「AI+CPO雙題材，這檔光通訊營運逐季走揚」。同時有「短期漲多估值偏高了嗎？」一類文章，顯示估值疑慮存在。
- 主要主題:
  1. CPO（共封裝光學）小量試產，計畫 2026 年第三季展開，並與輝達生態系有合作。
  2. 2026 年首季營收 6.56億 TWD，年增 25.2%，EPS 3.02 TWD，為單季新高。
  3. 法人預估 2026 年營收約 30.7億 TWD（年增約 37.9%），EPS 約 7.5 TWD；2027 年 CPO 放量後營收有望挑戰 44.5億 TWD。
  4. 估值偏高與股價波動劇烈，為主要反方疑慮。
- 股價數據不一致: 不同來源的股價在約 622 至 705 TWD 之間，無法確定時點，本報告不採用具體股價。

## Insider activity
資料缺失。`yf 3163.TWO insider` 回傳空值，無法計算近 6 個月淨買賣金額，也無法判斷 CEO/CFO 或其他人員的交易。
- 搜尋未找到 2026 年董事持股申報或轉讓的直接資料。
- 公司近期公告包括: 2026 年 6 月股東常會董事（含獨立董事）當選公告；除權息基準日決議，每股配發 1.75 元現金股利與 1.75 元股票股利，除權息交易日為 115 年 7 月 28 日，現金股利發放日為 115 年 8 月 31 日。
- 查詢建議: 公開資訊觀測站（mops.twse.com.tw）依代號 3163 查詢董監持股申報。

## Ownership shifts
- 內部人持股比例 (insidersPercentHeld): 11.26%
- 機構持股比例 (institutionsPercentHeld): 10.33%；浮動股數口徑 11.64%
- 機構家數 (institutionsCount): 25
- 歷史趨勢: 無資料，無法判斷集中度變化方向。目前機構持股比例偏低，籌碼以散戶與內部人為主。

## Net sentiment score
Composite: 中性偏正面 (confidence: 低)
- 正面依據: 媒體論調偏多，營運動能（營收、EPS 年增）與 CPO 題材受關注，法人獲利預估上修。
- 負面依據: 估值倍數偏高（本益比約 81.6x 相對同業中位數約 65.6x），股價波動劇烈，有「漲多」疑慮。
- 缺口: 分析師分布、內部人交易、散戶社群三大來源皆缺失，綜合分數主要依媒體新聞推定，信心低。

Divergence flag: 無法判定 (no). 缺少分析師分布與散戶資料，無法比較兩者方向。若後續取得資料，可用媒體與法人偏多、散戶未知來比對。

## 資料來源狀態
- yf recommendations / rec_summary / insider: 空值（Yahoo cookie 取得失敗）
- yf major_holders: 成功
- Reddit (wallstreetbets, stocks): 失敗（無法存取）
- StockTwits: 失敗（DNS 無法解析）
- WebSearch: 成功，但結果多為 2025 年底至 2026 年中，未涵蓋 2026 年 12 月

SENTIMENT REPORT COMPLETE
