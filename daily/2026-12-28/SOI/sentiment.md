# Sentiment — SOI (Soitec, EPA:SOI) as of 2026-12-28

> 資料說明: 本次 pipeline/tools/yf 全部失敗 (Yahoo 端點遭 agent proxy 403), Reddit 與 StockTwits 無法連線, 以下多數量化欄位標示 DATA_UNAVAILABLE。質化資訊來自 WebSearch 摘要, 數字互相矛盾處已標註, 未經 AMF / Euronext 原始申報核對。日期注意: 今日系統日期為 2026-12-27, 本報告依指定 DATE=2026-12-28 命名, 內容資料截至 2026-12-27 前後。

## Analyst consensus
- 買進 / 持有 / 賣出 分布: DATA_UNAVAILABLE (yf rec_summary 無法取得)
- 近期評等動向 (WebSearch 摘要, 日期為 2026 年): Exane BNP Paribas 於 12/01 將目標價由 €150 下調至 €115, 維持 Neutral。Jefferies 與 UBS 於 2026 年中評為 Sell。
- 目標價變動: 一則 Simply Wall St 摘要指出 15 家分析師曾下調目標價 (原 €48 區間相關敘述), 時間點不明。
- 共識彙總互相矛盾: 一個來源顯示 Moderate Buy (平均目標 €46.83), 另一個顯示 Hold (平均目標 €91.82, 截至 2026 年 5 月)。兩者皆可能過時, 不採信為現況共識。
- 歷史 recommendations 明細: DATA_UNAVAILABLE

## Retail social
- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE (WebFetch 無法連線 reddit.com, 未取得樣本貼文)
- StockTwits: DATA_UNAVAILABLE (api.stocktwits.com 無法解析, 網路設定未放行)
- X / 新聞輿情 (WebSearch): 偏混合偏保守。12/24 有文章描述 12 月走勢震盪 (12/17 大漲、12/22 下跌), 一個月仍上漲約 7.5%, 但遠低於秋季水準, RSI 約 51 屬中性。
- 散戶持倉比例 (Capital.com 快照, 2026 年 4 月): 買方 70.6% / 賣方 29.4%, 資料早於本期間, 僅供參考。
- Serenity (@aleabitoreddit) 相關訊號 (serenity/serenity.json): SOI 近期提及 3 次, 最後提及 2026-12-23, 最新情緒標記 bull, 時間序列 [1, 0, 1]。此為 KOL 而非一般散戶, 樣本量小。
- 主要主題 (由有限新聞摘要歸納):
  - RF-SOI 與汽車相關業務疲弱是既有疑慮
  - AI 題材與股價修復 (部分評論認為目前股價反映過度悲觀)
  - 股價波動大, 短線走勢分歧
  - 空方部位: 一份持倉揭露列表顯示多家對沖基金為淨空頭 (未驗證)

## Insider activity
資料來源 yf insider 失敗, 以下取自 WebSearch 摘要, 金額與股數在不同來源間不一致:
- 2026-06-09 董事買入: InsiderScreener 列為 32,417 股 (約 €2.8M); AbcBourse 列為 Chairman Frédéric Lissalde 買入 1,000 股 (約 €0.15M, 單價約 €152.64)。兩者數量與價格衝突, 需以 AMF 申報為準。
- 2026-04-20 大額賣出: 關係人股東 (Fonds Stratégique de Participations, 其代表任董事) 賣出約 46,279 股 (約 €4.7M)。
- 2026-05-29 小額賣出: 員工代表董事 Didier Landru 賣出 406 股 (約 €0.08M)。
- 2025-11 買入 (較舊, 超出 6 個月): Christophe Gégout、Laurence Delpy、前 CEO Pierre Barnabé。
- InsiderScreener 顯示過去 90 天內 4 筆內部人交易, 淨額約 -€36.7M, 但與上列個別交易金額無法對帳, 不採用。

Net 6mo: 無法可靠加總 (DATA_UNAVAILABLE)。以上列示項目中, 大額賣出 (€4.7M 級) 明顯多於已知買入 (€0.15M 至 €2.8M 級, 視來源而定)。
- 管理層變動: Laurent Rémont 自 2026-04-01 起接任 CEO, 承接 Pierre Barnabé。

## Ownership shifts
- major_holders: DATA_UNAVAILABLE (yf 失敗)
- 定性線索: 關係人股東 (Fonds Stratégique de Participations) 於 2026 年 4 月有減持跡象, 與機構淨空頭揭露並存, 顯示籌碼面偏弱, 但數據來源未驗證。
- 公司 2026 年 1 月於 Euronext 公告半年度聲明與流動性合約執行, 並有庫藏股回購計畫更新 (taiwannews 摘要), 細節未核對。

## Net sentiment score
Composite: **neutral 偏 bearish** (信心: 低)
- 分析師端偏保守: Neutral / Hold / Sell 為主, 近期有目標價下調 (Exane 至 €115)。
- 內部人端偏賣: 已知大額賣出多於買入, 但董事 6 月買入與 KOL 偏多提醒需平衡。
- 散戶端無可靠量化資料, 新聞輿情中性偏保守, 價格技術面 RSI 約 51 中性。
- 資料缺口大 (analyst 計數、Reddit、StockTwits、持股、內部人淨額), 信心降為低。

Divergence flag: **部分是 (low confidence)** — KOL (Serenity) 標記偏多, 與分析師 Hold / Sell 傾向相反。一般散戶傾向無法評估, 因此不能判定零售與分析師方向是否背離。

Caveats:
- 公司名稱確認為 Soitec (EPA:SOI), 依 WebSearch 結果, 未直接比對 serenity 來源中的公司全名。
- 本報告不含交易建議。
- 下一次財報 (摘要稱 2026-11-18) 已過, 本次搜尋未涵蓋其結果, 此為重大資訊缺口。

Sources (WebSearch 摘要, 未逐頁核對):
- https://www.ideal-investisseur.fr/en/stock-news/soitec-shares-hold-7-5-gain-over-one-month-despite-a-choppy-december/32410.html
- https://simplywall.st/community/narratives/fr/semiconductors/epa-soi/soitec-shares/gph94c1n-soi-future-ai-momentum-will-drive-share-recovery-amid-sector-uncertainty/updates/15-analysts-have-lowered-their-price-target-for-soitec-from-euro48
- https://www.insiderscreener.com/en/company/soitec-sa
- https://www.abcbourse.com/marches/transactions_dirigeants/FR0013227113p
- https://www.globalcapital.com/article/28msrwf3i64sdccvbg4fr/equity/abbs-block-trades/soitec-managers-cash-in-on-growth-with-98m-block
- https://www.ideal-investisseur.fr/actions/soitec-FR0013227113-transparence.html

SENTIMENT REPORT COMPLETE
