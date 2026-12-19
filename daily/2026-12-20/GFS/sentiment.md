# Sentiment — GFS as of 2026-12-20

資料時間截點: 2026-12-20。截點後的資料一律視為未知。本報告的最新可用資料為 2026-12-02 (WebSearch 所見 Earnings Whispers 分析師彙整) 與 2026-11-27 (最新內部人交易)。

## Analyst consensus

yf `rec_summary` 當期 (0m) 分布: 13 buy (strongBuy 3 + buy 10) / 9 hold / 1 sell (strongSell 1)，共 23 家。
- 三個月前 (-3m): 14 buy (strongBuy 4 + buy 10) / 8 hold / 1 sell。近三個月淨變化為 1 家由 buy 轉為 hold，未見 sell 端變動。
- buy 端占比約 57%，hold 約 39%，sell 約 4%。偏多但非一面倒。
- Earnings Whispers (2026-12-02) 彙整為 12 buy / 10 hold / 1 sell (23 家)，與 yf 略有分類差異，但總家數與賣方評等一致。
- Investing.com 版本為 12 buy / 9 hold / 1 sell (21 家)，頁面無日期，僅供參考。

近期評等動作 (WebSearch 所見，日期可信度有限):
- Susquehanna 於 2026-05-06 由 Neutral 升為 Positive。
- Evercore ISI 於 2026-05-19 維持 outperform，目標價 85 USD。
- Cantor Fitzgerald 有升評相關頁面，但未取得日期與目標價細節。
- UBS 有 initiated neutral 頁面，未取得日期。
- 搜尋結果中另有一筆 Susquehanna 降評標示為 2024-03，屬過期資料，本報告不採計。

目標價: Fintel 中位數目標價約 73.44 USD (投影日期標示為 2027-10-23，時點不明)。Investing.com 52 週區間 31.51 至 92.55 USD (頁面無日期)。目標價逐筆變動歷史 yf 工具未提供，無法確認近期調整方向。

限制: `recommendations` 指令回傳的是與 `rec_summary` 相同的期別彙整，未提供逐筆評等變動與券商名稱，因此無法列出具名的升降評清單。

## Retail social

- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 search.json 端點皆回報 WebFetch 無法存取 (reddit.com 不可達)，依規則軟性略過。本節無樣本討論串，無法判斷散戶語氣與討論量。
- StockTwits / X: StockTwits 端點 api.stocktwits.com 解析失敗 (DNS 無法解析，疑為本 session 網路設定未開放該網域)，依規則略過，需由使用者於 session 網路設定中允許後才能重試。X 端僅有 WebSearch 結果，皆為分析師彙整與評等聚合頁，未取得個人貼文，無法估計散戶語氣。
- 討論量: 無法量化，與「典型水準」的比較無從下筆。
- Themes: 目前只能從公開聚合頁與內部人交易推得以下議題。
  - 估值與股價回檔: 內部人賣出價格從 2026-06-25 約 87 USD 一路下滑至 2026-11-27 約 37 USD，市場關注點可能在回檔幅度。
  - 分析師仍偏多，但 hold 家數有增加的跡象。
  - Benzinga 一則 2026-07 的頁面指出選擇權交易情緒偏空，但時效性與樣本量皆有限。

## Insider activity

Net 6mo (2026-06-20 至 2026-12-20，USD M): 買入 $0.38M / 賣出 $1.39M / 淨賣出 約 $1.01M。
- 買入僅 1 筆: Director LAZAR JACK R，2026-11-06，10,000 股 @ 38.00，約 $0.38M，為本期唯一公開市場買入。
- 賣出共 20 筆，約 $1.39M，主要來自以下人員:
  - Officer AZAR SAMAK L: 14 筆，多為每筆 335 股的規律小額賣出，合計約 $0.26M。規律性強，可能為預定交易計畫，但資料內未標示，無法確認。
  - Officer HOGAN MICHAEL JAMES: 3 筆 (2026-06-24 @ 約 83.53、2026-07-09 @ 約 65.90–70.90、2026-07-22 @ 約 57.81)，合計約 $0.46M。
  - Officer RAMAN PRADHEEPA: 2 筆 (2026-08-18 @ 51.12，6,760 股，約 $0.35M；2026-09-28 @ 48.83，2,145 股，約 $0.10M)，合計約 $0.45M。
  - Director DORCHAK GLENDA MARY: 1 筆 (2026-07-20 @ 58.22，4,000 股，約 $0.23M)。
- 股權獎勵 (Stock Award) 與股票贈與 (Stock Gift) 不計入買賣。2026-07-28 有五位董事的例行股權授予，屬薪酬性質，非情緒訊號。
- 窗口外參考: 2026-05-11 Officer VICARI SAMUEL 賣出約 $0.66M，不計入本期。

Notable: 本期最大的非例行賣出是 RAMAN PRADHEEPA 2026-08-18 之 6,760 股，約 $0.35M。唯一買入是董事 LAZAR JACK R 於 2026-11-06 以 38.00 買入，時點接近近期低點。

## Ownership

- 內部人持股比例: 0.118%，屬低持股。
- 機構持股比例: 97.2%，機構家數 609 家，float 內機構占比 97.3%。
- 機構持股趨勢: yf 工具僅提供單一時點快照，無時間序列，趨勢判定無法完成。機構集中度高屬事實，但是否增減不可判定。

## Net sentiment score

Composite: **neutral** (信心: 低)。
- 分析師端: 偏多 (13 buy / 9 hold / 1 sell，近三個月小幅降溫)。
- 內部人端: 偏空 (6 個月淨賣出約 $1.01M，賣出集中於 2026-06 至 2026-09，近期僅 1 筆董事買入與 1 筆 Officer 小額賣出)。
- 散戶端: 無資料 (Reddit 與 StockTwits 皆不可達，X 端無個人貼文)。
- 綜合: 分析師偏多與內部人淨賣出相互抵消，且缺乏散戶資料，故判為中性，信心低。

Divergence flag: **無法判定**。散戶端資料缺失，無法比較散戶語氣與分析師語氣是否相反。若單看分析師與內部人，兩者方向不同，但這是 analyst 與 insider 的比較，不是 retail 與 analyst 的比較，不符合本欄定義，故不作為背離訊號。

## 資料缺口與來源狀態

- Reddit (r/wallstreetbets, r/stocks): 無法存取，未取得樣本。
- StockTwits (api.stocktwits.com): DNS 無法解析，未取得樣本。需於 session 網路設定允許該網域後重試。
- X / 新聞: 僅有 WebSearch 聚合頁，缺個人貼文與日期明確的新聞。
- 評等逐筆歷史: yf `recommendations` 未提供逐筆券商變動。
- 目標價逐筆歷史: 未取得。

SENTIMENT REPORT COMPLETE
