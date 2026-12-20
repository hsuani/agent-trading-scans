# Sentiment — TLT as of 2026-12-20

> 資料缺口總覽：Yahoo Finance（analyst / insider / holders）、Reddit、StockTwits 均因網路權限被擋，無法取得即時數據。以下以 WebSearch 結果與 CFTC 部位資料為主，信心度偏低。TLT 為 ETF，analyst rating 原則上不適用，insider / holders 依指示略過。

## Analyst consensus
- 無法取得。`yf TLT rec_summary` 與 `yf TLT recommendations` 皆回傳空陣列（Yahoo 連線遭 403 拒絕）。
- ETF 不具個股式分析師評級，此欄位不適用，僅作資料缺口紀錄。
- 替代參考：WebSearch 找到的文章多為獨立評論（Seeking Alpha、247wallst 等），並非券商評級，不列為 consensus。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：WebFetch 遭拒，無法取樣，無法判斷討論量或多空傾向。
- StockTwits：`api.stocktwits.com` DNS 無法解析（session 網路未開放），無法取得。
- X / 新聞輿情（WebSearch 替代）：近期 TLT 相關報導偏空，主軸為 Fed 升息預期與高長端殖利率。例如 247wallst 2026-09-27 文章「TLT Is Down More Than Half From Its Peak. Is It a Bargain or a Trap?」，標題即呈現多空分歧。Invezz 2026-09-15 報導 TLT 跌破 80.93 支撐，RSI 約 37，當時技術面偏弱。
- Themes（由搜尋標題與摘要歸納，非社群原文）：
  - 殖利率高位與 Fed 升息：主要空方邏輯。
  - 「是否為抄底機會或價值陷阱」：多空分歧焦點。
  - 2023 年 10 月低點為關鍵支撐：部分分析師視為多方防線，尚未被跌破。
  - 長債拍賣與 Fedspeak 為短期波動催化劑（Forex.com 報導標題）。
- Buzz volume：無法量化。

## Insider activity
不適用（ETF，依指示略過）。

## Positioning 補充（rates / bonds 專項）
- CFTC 長債期貨（30-year）：MeltValue 整理之 12/16 報告顯示 leveraged funds 淨空約 140,211 口，較前期減少 4,150 口。下次公布日為 12/23。
- 中期券（2-, 5-, 10-year）：多份報導描述投機客維持大幅淨空；一篇 Hedgeweek 報導指 leveraged funds 連續三週縮減 5 年期淨空，但文中年份不明，可信度待確認。
- Asset managers 在 5 年期淨多頭降至六週低點（同上來源，年份不明）。
- 年初至今：Convextrade 資料顯示 ZB 投機淨部位年初約 -6,832 口，年底約 -179,056 口，5 月低點約 -199,251 口。此為期貨合約數據，與 TLT ETF 股價無直接換算關係。
- 解讀：長端與中端普遍為淨空，代表市場偏向「利率續升」押注。若利率轉向，空單回補可能推升債價，屬於擁擠交易風險，但這是結構性觀察，不構成方向判斷。

## Macro event 資料衝突（重要）
- 12/9 FOMC 結果來源互相矛盾：
  - Truist（12/9 評論）與 Newsquawk、investingLive 報導：25bp 升息，12-0 全票，dot plot 偏鷹；殖利率先跌後於決議前後反彈，會後 10 年期殖利率領跌，曲線趨平至約 0.15%，為 2024 年 12 月以來最窄。
  - EY 頁面稱聯準會降息 25bp 至 3.50%–3.75%，該區間與 2025 年 12 月降息吻合，疑為年份混淆。
  - 其餘多數搜尋結果為 2025 年 12 月會議，應排除。
- 目前傾向採信「12/9 升息」版本，但未經 Fed 官方聲明驗證，須註記為待確認。
- 價格面：WebSearch 未取得 12/20 當日報價。可得最近價位為 11/27 收盤約 81.27 美元，12/9 約 80.86 美元（Trefis），皆非 12/20 數據，應以行情資料源確認。

## Net sentiment score
- Composite：**中性偏空（信心度：低）**
  - 偏空依據：媒體敘事以 Fed 升息與高殖利率為主，CFTC 長端與中端皆為淨空，反映市場以利率上行為主要押注。
  - 中性或反向依據：2023 年低點支撐尚存，空單擁擠可能造成反彈風險，FOMC 後殖利率回落訊號（若屬實）。
  - 信心度低的原因：缺少 analyst、Reddit、StockTwits 三大來源，唯一量化資料為期貨部位且日期與年份存在不確定性。
- Divergence flag：**無法判定**。散戶端無資料，無法與分析師端比較。ETF 不適用分析師評級，故無法構成分析師 vs 散戶的背離判斷。
- 待補項目（需權限開放後補抓）：
  1. `yf TLT rec_summary`（若 Yahoo 網域開放）
  2. Reddit r/wallstreetbets、r/stocks 搜尋 `TLT`
  3. `api.stocktwits.com` 串流
  4. CFTC Traders in Financial Futures 官方報告（12/8 與 12/15 週）原始數據，確認 long bond 與 5 年期淨部位方向
  5. Fed 官方 12/9 FOMC statement，確認利率決議

SENTIMENT REPORT COMPLETE
