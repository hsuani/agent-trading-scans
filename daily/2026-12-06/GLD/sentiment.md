# Sentiment — GLD as of 2026-12-06

> 資料限制: GLD 為 ETF, 不適用 insider 與 major_holders 分析 (依任務指示跳過)。Reddit 與 StockTwits 無法取得, 本報告的散戶面向主要依賴新聞搜尋的二手摘要, 可信度偏低。

## Analyst consensus
0 buy / 0 hold / 0 sell (不適用)。`yf GLD rec_summary` 與 `yf GLD recommendations` 皆回傳空值 (Yahoo cookie/crumb 取得失敗, 且 ETF 通常無個別分析師評等)。Seeking Alpha 頁面顯示 "We currently have no Wall St. Ratings on this stock", 證實此檔 ETF 無賣方評等可用。

Recent moves: 無可用的升降評、目標價變動。改以法人與機構對黃金的整體觀點作替代參考:
- Kitco 2026-01 調查: 散戶多數預期金價在 2026 年創新高 (超過 5000 美元/盎司), 屬早期偏多。
- 高盛 (Goldman Sachs) 當時將黃金列為大宗商品中最佳選擇; 世界黃金協會 (WGC) 觀點較保守, 認為 2026 年可能為底部, 全年偏平。
- WGC 2026 年中更新 (資料截至 2026-06-26): 黃金年內下跌, 但過去一年仍為表現最佳資產之一。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 搜尋皆回傳 "Claude Code is unable to fetch from www.reddit.com", 本次未能評估討論量與情緒。
- StockTwits / X: StockTwits API 因主機無法解析 (api.stocktwits.com 不在允許的網路範圍) 而失敗, 需由使用者在 session 網路設定中允許該主機後才能重試。搜尋摘要顯示 StockTwits 頁面情緒標示不一致 (一次為 Bullish, 另一次為 Neutral), 且時間戳不明, 不作為計分依據。AltIndex 情緒分數 78/100 (偏多), 但同樣未註明時間, 僅供參考。
- 資金流 (flow) 代理指標: 未找到 GLD 本週逐週資金流資料。最近可得的是 World Gold Council 月報: 2026-10 全球黃金 ETF 淨流入約 2.7B 美元 (美國基金在 10 月最後一週僅小幅流入); 2026-09 全球黃金 ETF 流入約 10B 美元, 帶動 Q3 流入創紀錄約 31B 美元 (以上為 WGC 月報數字, 單位為 USD B)。
- 價格背景 (單一來源, 未經交叉驗證): GLD 約 330 美元, 近一個月下跌約 7%, 年初至今下跌約 17%, 52 週區間約 314–510 美元。
- Buzz volume: 無法量化提及次數 (Reddit/StockTwits 皆失敗)。定性判斷: 搜尋結果中近期 (2026-11 至 12) 的黃金相關新聞與觀點討論量屬中等, 但未見 GLD 專屬的熱門散戶討論串。
- Themes:
  - 聯準會 (Fed) 緊縮與升息機率: Zacks 文章引用 CME FedWatch 指出 12 月升息機率約 98.4% (該文章撰寫時點不明), 認為對無息資產不利。
  - 長線配置論: 另一篇 Zacks 標題主張 Fed 降息預期與多頭預測下, 黃金 ETF 仍是長期首選 (該標題無日期, 可能早於升息情境)。
  - 資金回流: 文章指 11 月 27 日前後投資人重新買進黃金, AI 行情反彈後清算壓力減緩 (單一來源)。
  - 地緣政治與情緒波動: WGC 指出黃金對地緣風險與投資人情緒快速轉變敏感。
- Retail tilt: 混合 (mixed)。價格動能與總經 (升息) 面偏空, 散戶情緒指標 (AltIndex, 部分 StockTwits 快照) 偏多, 但資料時間不明、來源單薄。

## Insider activity
不適用 (ETF, 依任務指示跳過)。

## Ownership shifts
不適用 (依任務指示跳過 major_holders)。替代指標為 ETF 淨流入/流出, 見上方 Retail social 段落, 但 GLD 專屬逐週資料缺失。

## Net sentiment score
Composite: neutral (信心度: 低)。
- 分析師面: 無 GLD 專屬評等, 無法計分。機構對黃金的整體觀點偏中性至偏多, 但 WGC 中性偏保守。
- 散戶面: 混合, 來源品質差 (Reddit/StockTwits 缺失, 其餘為時間不明的聚合站點)。
- 價格與總經面: 偏空 (近月下跌, 升息預期)。
- 結論: 在無足夠資料的情況下, 整體判定為中性, 信心度低。

Divergence flag: no (無法判定)。分析師端無 GLD 評等, 無 analyst tilt 可與散戶比較。若日後 Reddit/StockTwits 可用, 再重新評估是否出現散戶偏多 vs 總經偏空的背離。

## 資料來源與缺漏
- 失敗: Reddit r/wallstreetbets 與 r/stocks (WebFetch 遭拒), StockTwits API (DNS 無法解析, 需使用者允許 api.stocktwits.com)。
- 無資料: yf rec_summary / recommendations (空值), insider 與 major_holders (依指示跳過)。
- 來源: WebSearch 搜尋結果 (Zacks, AltIndex, StockChase, Seeking Alpha, Kitco, WGC gold.org 月報, Morningstar, Yahoo Finance)。多數為二手或未註明日期, 數字需以即時資料源驗證。

SENTIMENT REPORT COMPLETE
