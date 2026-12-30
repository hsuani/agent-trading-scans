# Sentiment — 3260.TW (威剛) as of 2026-12-31

> 資料限制：本次執行日為 2026-12-30，早於指定的 as-of 日期 2026-12-31，所有資料只能截至約 2026-12-26 為止。yf 工具因代理端 403 無法連線（query2.finance.yahoo.com、fc.yahoo.com 被擋），Reddit 與 StockTwits 亦無法存取，故本報告以 WebSearch 新聞摘要為主，信心偏低。

## Analyst consensus
DATA_UNAVAILABLE：yf recommendations / rec_summary 皆無回傳，無法取得正式 buy / hold / sell 家數。

外部搜尋的零星線索（非完整統計，來源與時點不一）：
- Investing.com 共識顯示 Buy，但僅根據過去三個月內單一分析師，且平均目標價 455 TWD 同樣僅有一家券商來源，代表性不足。
- 另有報導指某法人調升至買進、目標空間約 70%，時點不明。
- 一則較早報導指 2025 年 11 月被降評、目標價 200 元，已明顯過時，不宜作為現況依據。
- 本土投顧報告預估明年 EPS 由今年 132.12 元降至 89.79 元（降幅約 32%），毛利率由 39.16% 降至 27.55%，屬於獲利端偏保守的看法。

Recent moves: 無法確認 2026 年 12 月內的評等或目標價調整。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE，WebFetch 遭拒（無法連線 www.reddit.com）。
- StockTwits：DATA_UNAVAILABLE，api.stocktwits.com 無法解析（主機不在允許網域內）。
- X / 新聞與論壇（WebSearch）：未找到可用的散戶發文樣本，無法量化提及次數。以下為新聞與產業論述，非散戶情緒：
  - 董事長陳立白表示明年 DRAM 價格與需求都會大幅成長，公司積極吸貨爭取大型原廠供貨。
  - 公司在 11 月法說會預期 2027 年 DRAM 缺貨將比今年更嚴重。
  - 短期偏保守：因年底客戶庫存結算，預估 Q4 營收將略低於 Q3。
  - 12 日台股大跌時，股價盤中一度衝上 316.5 元，收 293.5 元、跌 3.45%，記憶體族群同步承壓。
- Retail tilt（依有限資料推估）：偏多但波動大，無法確定散戶真實情緒。
- Themes（新聞層面）：DRAM 缺貨與漲價、HBM 排擠效應、企業級 SSD 與 DDR5 RDIMM 布局（CES 2027）、Q4 營收季減、2027 獲利是否因進貨成本上升而受壓。

## Insider activity
DATA_UNAVAILABLE：yf insider 無回傳，無法計算 6 個月內董監 / 經理人淨買賣金額。

## Ownership shifts
DATA_UNAVAILABLE：yf major_holders 無回傳，無法判斷機構持股集中度趨勢。

## 營收與估值參考（來自 WebSearch，未經 yf 核對）
| 指標 | 數值 | 來源時點 | 備註 |
|---|---|---|---|
| 2026-10 月營收 | 約 171 億 TWD（年增約 282%） | 2026 年 12 月前後 | 單位為億 TWD |
| 2026-11 月營收 | 約 157 億 TWD（年增約 180%） | 2026 年 12 月前後 | 單位為億 TWD |
| 今年 EPS（估） | 132.12 TWD | 投顧報告 | 明年預估 89.79 TWD |
| 收盤價 | 318.00 TWD（12-18）；276.50 TWD（12-06，另一來源）；293.50 TWD（12 日） | 各來源不一致 | 價格資料互相矛盾，需以即時報價核對 |

## Net sentiment score
Composite: **neutral（偏多，信心低）**

依據：
- 正面：月營收大幅年增、產業端 DRAM 缺貨預期延續、單一分析師維持 Buy。
- 負面：Q4 營收季減、明年獲利預估大幅下修、股價盤中與收盤落差大顯示追價意願不穩。
- 缺口：分析師家數、內部人交易、散戶社群三大訊號全部缺失，綜合分數主要依賴新聞論述。

Confidence: 低（約 2 / 5），因核心資料源皆不可用，且 as-of 日期超出實際可取得資料的範圍。

Divergence flag: **無法判定**。因缺乏可靠的分析師家數與散戶樣本，無法確認散戶傾向是否與分析師傾向相反。

## 後續補查建議
- 允許 query2.finance.yahoo.com 與 api.stocktwits.com 網域後重跑 yf 與 StockTwits。
- 允許 www.reddit.com 後重跑 r/wallstreetbets 與 r/stocks 搜尋。
- 以 2026-12-31 當日收盤後的資料重新確認價格與營收。

## 參考來源（WebSearch）
- https://wantrich.chinatimes.com/news/20261113900009-420101
- https://www.ctee.com.tw/news/20261226700570-430201
- https://uanalyze.com.tw/articles/3527858570
- https://udn.com/news/story/7254/9248167
- https://goinsider.kr/en/stock/tw/3260
- https://www.investing.com/equities/adata-technology-co-ltd-consensus-estimates

SENTIMENT REPORT COMPLETE
