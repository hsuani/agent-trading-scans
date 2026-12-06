# Sentiment — SH as of 2026-12-06

> 標的性質：ProShares Short S&P 500 (SH)，為 -1x 反向 S&P 500 ETF。無分析師評級、無內部人交易、無股東結構資料，故略過 insider 與 major_holders 分析。本報告改以「市場恐慌 / 貪婪情緒」與「反向 ETF 持有者情緒」為主軸。

## Analyst consensus
不適用。yfinance 工具回傳空值（Yahoo cookie/crumb 取得失敗），且 SH 為 ETF，本身不會有分析師評級。

## Retail social
- Reddit (r/wallstreetbets, r/stocks)：資料無法取得。WebFetch 回傳「unable to fetch from www.reddit.com」，本次未取得任何貼文樣本與情緒傾向。
- StockTwits：資料無法取得。api.stocktwits.com DNS 解析失敗（session 網路白名單未放行），依規定軟失敗，未重試。
- X / 新聞搜尋（WebSearch）：未找到 2026 年 12 月針對 SH 的具體散戶觀點。Investing.com 情緒投票頁面只顯示「投票」提示，無可用數據。
- 可用替代訊號（市場層級，非 SH 專屬）：
  - VIX 自 11 月 20 日盤中高點約 40 後快速回落，12 月 1 日收於 19.26（單日下跌 12.3%），12 月 2 日約 18，多家媒體以「恐慌快速消退」描述。
  - CNN Fear & Greed 指數於 11 月 20 日降至 9.7（極度恐慌），之後明顯回升。
  - 部分來源提到 VIX 若收在 30 以上，代表恐慌仍在累積。
  - 注意：部分搜尋結果描述「VIX 近 14、一年低點」，判斷屬 2025 年 12 月資料，已排除。
- 散戶聲量（buzz volume）：無法量化。
- 主要主題（由新聞層推估，非散戶貼文直接統計）：
  - 恐慌快速消退，市場由防禦轉向風險偏好回升，反向部位承壓。
  - 部分分析認為 VIX 急速反轉屬偏多訊號，歷史上 VIX 觸及 40 後股市多半反彈。
  - 另一派提醒消費者信心偏低（密大消費者信心指數 10 月為 48.0），景氣面風險未除。

## 基金流量與持倉（ETF 替代數據）
數據來源彼此衝突，以下全部列為低信心：

| 項目 | 數值 | 來源 | 備註 |
|---|---|---|---|
| 股價 | 33.54 美元（12/1）；36.27 美元（12/2 收盤） | Massive；Yahoo | 兩者相差約 8%，日期或來源不一致 |
| 淨資產 (AUM) | 約 $874M | TradingView | 與 Yahoo 數據衝突 |
| 淨資產 | 約 $1.04B | Yahoo | 與 TradingView 衝突 |
| 一年基金淨流入 | +$186.4M（TradingView，日期不明）；另一來源 +$96.45M 與 -$62.89M 互相矛盾 | 多來源 | 正負號不一致，無法採信 |
| 放空股數 (short interest) | 128 萬股，days to cover 約 1.0 天（截至 2026-11-13） | Massive | FINRA 資料有延遲 |

換算：SH 淨資產介於 $874M 至 $1.04B 之間，兩者差距約 19%，無法確定正確值。

## Insider activity
不適用（ETF，無內部人申報）。

## Ownership shifts
不適用（依任務指示略過 major_holders；ETF 持有者結構不納入本報告）。

## Net sentiment score
Composite：**neutral**（信心：低）

依據：
- 市場情緒由極度恐慌（11/20，F&G 9.7）快速回升，VIX 回落至約 18–19。對 SH 這類 -1x 反向 ETF 而言，情緒面不利於做空 S&P 500 的方向（恐慌消退 = 指數反彈）。
- 散戶端與 SH 專屬資料全部缺失，無法判斷反向 ETF 持有者的實際情緒。
- 基金流量與價格數據自相矛盾，無法作為可靠的流向訊號。

Divergence flag：**no / 不適用**。SH 無分析師評級，無法與散戶傾向比較。

資料缺口與後續建議：
1. Reddit 與 StockTwits 被封鎖，需在 session 網路設定中放行 www.reddit.com 與 api.stocktwits.com 後重跑。
2. yfinance 的 recommendations、rec_summary 與 insider 因 Yahoo cookie/crumb 失敗而回傳空值，需修復 pipeline/tools/yf 的認證流程。
3. 基金流量應改以 ProShares 官網或 Trackinsight 的原始流量表為準，並確認日期。
4. 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
