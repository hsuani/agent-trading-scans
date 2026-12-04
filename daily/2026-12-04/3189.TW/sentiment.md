# Sentiment — 3189.TW (景碩科技 Kinsus Interconnect) as of 2026-12-04

Sector: tw_ic_substrate (ABF 載板)

## Analyst consensus
Yahoo rec_summary (0m): 2 strong buy / 11 buy / 0 hold / 0 sell / 0 strong sell (共 13 家)。-1m 與 -2m 快照相同，表示近兩個月評等分布未變。
Recent moves: 歷史評等變動 DATA_UNAVAILABLE。`recommendations` 指令回傳的內容與 rec_summary 相同（同樣的三期快照），沒有逐筆升降評紀錄，因此無法確認近期升級或降級事件。

新聞可查到的目標價變化（非 yf 來源，日期與估值基準不一）:
- 8 月：單一法人續給「買進」，目標價 800 元。
- 10 月中：兩家本土投顧維持正向，目標價約 1,270 元與 1,280 元；永豐「買進」、玉山「增加持股」。
- 11 月 3 日（最新可查）：凱基維持「增加持股」，目標價上修至 1,340 元，理由為第三季毛利率與淨利優於預期、第四季漲價延續。
- 另有 Investing.com 約 7 月資料顯示 12 位分析師買入、平均目標價約 891.75 元（已過時）。
- 某聚合網站顯示平均目標價 134 元、下跌空間 57%，日期不明，數值與其他來源明顯衝突，視為不可靠，不採用。

注意：2026-12-04 當日與 11 月下旬的目標價更新未找到，最新的目標價資料距離 as-of 日約 4 週。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。Reddit 直接連線遭拒（Claude Code 無法存取 www.reddit.com），本次未取得討論串與情緒傾向。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（不在 session 允許網域內），需由使用者於 session 網路設定中放行後再查。
- PTT 股票板 / Dcard 理財版：搜尋未找到 2026 年 12 月相關討論串，DATA_UNAVAILABLE。
- 聲量（mention volume）：DATA_UNAVAILABLE，無法與平常量做比較。
- 新聞面語氣（非散戶，僅作替代參考）：11 月中的新聞多以「股價自 10 月高點回檔約 25%–33%」為主題，部分報導形容相關股「腰斬」，同時報導也強調基本面漲價與 Nvidia 供應鏈受惠。語氣混合偏謹慎。
- Themes（自新聞推斷）:
  - ABF 報價調漲（第三季約高個位數、第四季延續）
  - 毛利率改善（第三季 33.9%，優於預期）
  - 產能擴增約 25%，稼動率維持九成以上
  - 估值爭議：部分報導認為法人評價「非常便宜」，也有人提醒本益比站上歷史高檔
  - 三雄（欣興、景碩、南電）同步回檔的族群性波動

Retail tilt: DATA_UNAVAILABLE（無直接散戶來源，無法定性為 bullish / bearish / mixed）。

## Insider activity
Net 6mo: DATA_UNAVAILABLE。`insider` 指令回傳空陣列 `[]`，無法區分「6 個月內確實無內部人交易」與「資料源缺漏」，因此不以 0 計入。
Notable: 無可確認的 CEO / CFO / 其他董監事交易紀錄。

## Ownership shifts
- insidersPercentHeld: 37.3%
- institutionsPercentHeld: 21.5%（float 口徑 34.4%）
- institutionsCount: 115
- 歷史季度變化 DATA_UNAVAILABLE（major_holders 僅提供當期快照，無時間序列）。
- 投信面（新聞引述）：2026 年以來投信買超景碩約 349 億元，低於欣興（約 778 億元）與南電（約 650 億元）；景碩在投信 ETF 的持有檔數與比重也較低。（來源為新聞報導，非交易所原始資料。）

## Data quality notes
- Yahoo cookie/crumb 取得失敗（ConnectionError），以無 crumb 模式回傳；rec_summary 與 insider/major_holders 資料來源是否為 cache fallback 未於輸出中標示，請視為待驗證。
- 股價數字在不同來源之間不一致（例如 828 元、1,050 元、151 元等，日期跨度大），本報告不以任何單一股價作為計算基準。
- 市值與 P/E 數字於來源間差異大（P/E 約 67.7 倍至 186.7 倍），未納入綜合評分。

## Net sentiment score
Composite: **neutral**（信心：低）

- 分析師面：偏多（13 家中 13 家買進 / 增加持股，0 家持有或賣出；最新目標價 1,340 元上修）。
- 散戶面：DATA_UNAVAILABLE，無法評分。
- 新聞 / 股價面：近期回檔約 25%–33%，語氣偏謹慎，但基本面報導（漲價、毛利率）偏多。
- 內部人：DATA_UNAVAILABLE，無法評分。

Divergence flag: **無法判定**。散戶來源全數不可得，無法確認散戶傾向是否與分析師傾向相反。若日後取得 Reddit / StockTwits / PTT 資料，再比對是否出現「分析師偏多、散戶偏空」的背離。

Sources (news, for reference):
- [Kinsus 11 月法人報導（wantrich）](https://wantrich.chinatimes.com/news/20261103900163-420101)
- [法人調升景碩獲利預估與目標價（udn）](https://money.udn.com/money/amp/story/5607/9856792)
- [ABF 三雄回檔與投信買超（wantrich）](https://wantrich.chinatimes.com/news/20261116900273-420101)

SENTIMENT REPORT COMPLETE
