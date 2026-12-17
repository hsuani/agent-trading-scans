# Sentiment — LAES (SEALSQ Corp) as of 2026-12-17

資料說明：yf.py 的子指令為 `recommendations` / `rec_summary` / `insider` / `major_holders` / `inst_holders`，沒有 `ratings` 與 `holders`，因此以前三者與 `major_holders`、`inst_holders` 取代。Yahoo 端點在 sandbox proxy 下被擋（403），工具輸出未附 source 欄位，無法確認是否全數來自 repo cache，以下數字應視為「工具回傳值」而非已驗證的即時資料。Reddit 與 StockTwits 主機依指示未重試，零售端資料以 WebSearch 取得，且時間多落在 2025 至 2026 年中，未找到 2026-12 當月的討論串。

## Analyst consensus
目前 rec_summary 顯示 2 位分析師：1 strongBuy、1 buy、0 hold、0 sell，即 100% 偏多，但樣本只有 2 位，代表性很低。recommendations 歷史三個期間（0m、-1m、-2m）分佈完全相同，近三個月沒有評等升降級紀錄。目標價變動資料本次工具未提供，DATA_UNAVAILABLE。

另一個需注意的是，WebSearch 抓到的未標日期頁面（疑為較早期）寫 0 buy / 1 sell，與本次 yf 結果方向相反，兩者日期無法對齊，不採用其中任一作為當前結論。

## Retail social
- Reddit: r/wallstreetbets 與 r/stocks 的 JSON 端點在 sandbox 被擋，本次未取得任何 Reddit 討論串。DATA_UNAVAILABLE。
- StockTwits / X: StockTwits 的 symbol stream 同樣無法存取。WebSearch 透過新聞聚合站找到的摘要顯示：
  - Stocktwits 報導指 2025 年 Davos 示範後有散戶認為股價「parabolic」可期；後續有文章指股價當年跌幅超過一半，散戶情緒轉差。
  - 另一則摘要提到 SpaceX 發射量子就緒衛星後股價跳漲，但散戶情緒「tepid」（不熱絡）。
  - Quiver Quantitative 摘要 X 上的貼文，多數談防務相關消息與高波動，也有人質疑股價反覆被賣壓打回。
  - Stocktwits 報導指關注人數在過去一年約增 350%，討論量增約 240%，但這些是媒體引用的平台數據，無法驗證。
- 整體量能：相對於過去，散戶關注度屬高檔且波動大；本次沒有 2026-12 當月的量化提及數，標 DATA_UNAVAILABLE。
- 散戶論調：偏向多空混合。多方拿 LAES 與 IonQ 比較，認為量子題材仍有想像空間；空方強調估值、稀釋與股價大起大落。
- 主要題材：後量子密碼（PQC）晶片、防務與政府合作、量子就緒硬體與衛星、以及「量子概念股」的板塊情緒連動。

## Insider activity
資料窗口為 2026-06-17 至 2026-12-17，共 45 筆申報中落在窗口內者的公開市場交易統計如下：

- 公開市場賣出（Sale）：6 筆，合計約 0.35M USD（349,194 USD），全部由 Jean-Pierre Enguent（Officer）執行，單筆約 0.04M 至 0.10M USD，最近一筆為 2026-12-11，30,000 股、約 3.33 USD/股。
- 公開市場買入（Purchase）：0 筆，合計 0 USD。
- 其他：窗口內多筆為衍生性證券轉換（Conversion of Exercise of derivative security，行權價 0.01 USD），包括 CEO Carlos Creus Moreira 於 2026-11-13 行權 1,606,226 股，以及 CFO John Charles O'Hara 於 2026-11-16 行權 160,624 股。行權後並未見對應賣出紀錄。行權本身不是市場買入，但有助於解釋 CEO 與 CFO 的持股量，不應視為看多訊號。
- 3 月至 4 月另有 O'Hara 多筆賣出（約 2.1 至 3.0 USD），但落在 6 個月窗口之外，未計入。

淨額：6 個月內約 0.35M USD 公開市場賣出、0 USD 買入，淨賣出。CEO 與 CFO 在窗口內未見公開市場賣出，主要動作是行權。

## Ownership shifts
- insidersPercentHeld：約 3.8%。
- institutionsPercentHeld：約 7.4%，institutionsCount 約 120 家。機構持股比例偏低，屬於散戶與內部人持股為主的結構。
- 前十大機構（13F 日期 2026-09-30）：
  - 增持：Susquehanna（+91.7%，持股約 270 萬股）、Millennium（+11.1%）、Jane Street（約 +100%，持股約 58 萬股）、Man Group（約 +98%）、Canada Life（+100%）、BNY Mellon（+0.2%）。
  - 減持：UBS（-11.6%）、Kessler（-9.2%）、Two Sigma（-23.0%）、HRT（-62.5%）。
  - 十大中 6 家增持、4 家減持，但單一機構持股比例皆在 1.5% 以下，集中度低，方向只能視為弱訊號。
- 依 Susquehanna 持股數與比例反推，流通股本約 1.9 億股；以 2026-09-30 的成交均價推算約 3.00 USD，市值約 0.57B USD。

## Net sentiment score
Composite：**中性（neutral），信心低**。

- 分析師端偏多（2 位全數買進），但樣本過少，權重打折。
- 內部人端偏空：6 個月內約 0.35M USD 公開市場賣出，且無買入。
- 機構端方向偏多但持股比例低、變化不一致，屬弱訊號。
- 零售端：2025 至 2026 年資料顯示情緒高度波動、多空混合，2026-12 當月無法確認，標 DATA_UNAVAILABLE。

Divergence flag：**無法確定**。若以分析師（偏多）對比內部人賣出（偏空），兩者方向相反，但這不是零售與分析師的背離。零售方向在本日期無可靠資料，因此不做背離判定。

## Metrics table

| 指標 | 數值 | 單位 / 窗口 | 來源與備註 |
|---|---|---|---|
| 分析師共識（買進比例） | 100%（2 位，strongBuy 1 / buy 1） | 位數 / 當前 | rec_summary，樣本過少 |
| 分析師共識（持有 / 賣出比例） | 0% / 0% | 位數 / 當前 | rec_summary |
| 近 3 個月評等升降級 | 無 | 次 / 3 個月 | recommendations，各期分佈相同 |
| 目標價變動 | DATA_UNAVAILABLE | — | 本次工具未提供 |
| 機構持股方向 | 前十大 6 增 / 4 減，整體持股約 7.4% | % / 13F 2026-09-30 | inst_holders、major_holders |
| 內部人淨交易（公開市場） | 買入 0 USD、賣出約 0.35M USD | USD M / 6 個月 | insider，僅計 Sale 與 Purchase |
| 內部人持股 | 約 3.8% | % | major_holders |
| 零售情緒 | 混合偏波動，中性 | 定性 | WebSearch 媒體摘要，非 2026-12 當月 |
| 零售聲量 | DATA_UNAVAILABLE（相對過去為高檔，定性） | — | Reddit / StockTwits 無法存取 |
| 綜合情緒 | 中性，信心低 | — | 本報告 |

SENTIMENT REPORT COMPLETE
