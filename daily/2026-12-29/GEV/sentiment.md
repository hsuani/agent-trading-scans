# Sentiment — GEV as of 2026-12-29

## Analyst consensus
37 家分析師（yf rec_summary，當期）：30 buy（5 strongBuy + 25 buy）/ 6 hold / 1 sell / 0 strongSell，買進佔比約 81%。

近四期快照（單位：家數）

| 期間 | Strong Buy | Buy | Hold | Sell | Buy 合計 | 合計 |
|---|---|---|---|---|---|---|
| 0m（當期） | 5 | 25 | 6 | 1 | 30 | 37 |
| -1m | 7 | 25 | 5 | 0 | 32 | 37 |
| -2m | 6 | 26 | 6 | 0 | 32 | 38 |
| -3m | 6 | 24 | 7 | 0 | 30 | 37 |

趨勢重點：買進家數較前期略減（32 → 30），Hold 由 5 升至 6，且當期首次出現 1 家 sell。

個別券商評等變動：yf recommendations 只回傳彙總，個別券商變動 DATA_UNAVAILABLE。以下來自 WebSearch 聚合報導，未經一手來源驗證，日期與評等部分互相矛盾：
- 12/04：Redburn 下修目標價至 $590，股價當日跌近 6%。
- 近期：Huatai 由 add 降為 sell，目標價 $498（MarketBeat 轉述）。
- 12/14：Citi 由 neutral 升為 buy，股價開盤漲約 6%；另一來源仍列為 Hold，評等需再確認。
- 12/23：BMO 重申 outperform，目標價 $1,075（MarketBeat 轉述）。
- 目標價區間 $498–$1,075，離散度極大。

價格來源亦有衝突：Stockchase 列 12/14 收盤 $706.41，MarketBeat 列 12/23 約 $813。本報告不採用任一價格作為基準。

## Retail social
- Reddit：DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 搜尋端點皆無法連線（WebFetch 回報無法存取 www.reddit.com），無法取得貼文樣本、分數與傾向。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（session 網路未允許該網域），未重試。
- X / 新聞聊天：僅能取得媒體與聚合站報導，無法量化提及次數，buzz 量相對基準 DATA_UNAVAILABLE。
- 傾向（僅依媒體層面推估，非散戶原始資料）：混合。有媒體以「評等遭降後，散戶視為買點」的角度報導，但此為二手描述，不能當作散戶實際情緒。聚合站稱近期選擇權成交偏負面，來源品質偏低。
- 主要題材（來自媒體報導）：
  - 電網與電力設備的結構性需求，對比估值壓縮（P/E 多重倍數下修為主要跌幅來源）。
  - 第三季營收、訂單與現金流優於預期，財務展望上修，並擴大股票回購授權。
  - 大型電網設備收購案。
  - 12/04 Redburn 下修報告質疑電力設備景氣的核心假設，成為主要空方論點。

## Insider activity
窗口：2026-06-29 至 2026-12-29（yf insider）。

Net 6mo：$1.04M 買進 / $4.57M 賣出，淨賣出約 $3.53M。

| 日期 | 人員 | 職位 | 交易 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-12-11 | ANGEL STEPHEN F | Director | 買進，價格 $690.56–$696.25 | 1,500 | 1.04 |
| 2026-06-01 | ABATE VICTOR | Officer | 賣出，價格 $948.08 | 4,819 | 4.57 |
| 2026-12-01 | PARKS KENNETH SCOTT | CFO | 未標示價格，性質待確認（可能為獎勵或授予） | 17,730 | DATA_UNAVAILABLE |
| 2026-12-01 | KOZINER PABLO M. | Officer | 未標示價格，性質待確認 | 3,547 | DATA_UNAVAILABLE |

重點觀察：
- 本窗口唯一明確的現金買進來自董事 Stephen F. Angel（約 $1.04M）。
- 唯一明確的現金賣出為 Officer Victor Abate（約 $4.57M）。
- CEO Scott Strazik 在窗口內無已標示金額的公開市場交易。2026-04-27 的衍生性證券轉換（44,496 股）位於窗口外，未計入。
- 內部人持股比例僅 0.14%，內部人訊號的整體權重有限。

## Ownership shifts
- 機構持股比例 80.17%（流通股口徑 80.28%），機構家數 4,238。
- 內部人持股 0.14%。
- 季度間集中度變化：DATA_UNAVAILABLE（工具僅回傳當期快照，無歷史期間比較）。

## Net sentiment score
Composite：**中性偏多**（信心：低）。

依據：
- 分析師（權重最高）：81% 買進，偏多；但買進家數近期略減，且當期首次出現 sell。
- 內部人：窗口內淨賣約 $3.5M，偏空；但規模相對機構持股與市值有限，且董事買進為獨立正向訊號。
- 媒體與聚合站：評等與目標價分歧極大（$498 至 $1,075），情緒混合。
- 散戶（Reddit、StockTwits、X）：DATA_UNAVAILABLE，整體信心因此降低。

Divergence flag：無法判定。散戶 tilt 資料缺失，無法與分析師傾向比對。媒體層面的混合情緒與分析師偏多並不構成明確反向訊號。

## 資料缺口與限制
- yf：query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com 遭 proxy 403，cookie/crumb 取得失敗。工具仍回傳可用資料，但無法確認是否為即時資料。
- Reddit、StockTwits：不可用（見上）。
- WebSearch 來源多為聚合站與促銷頁，部分日期為 2025 年 12 月，數字互相衝突，僅作為方向性參考。
- 報告日期 2026-12-29 晚於系統日期 2026-12-28，本報告以可取得的最新資料為準。

SENTIMENT REPORT COMPLETE
