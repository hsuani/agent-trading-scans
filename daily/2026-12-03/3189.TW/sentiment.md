# Sentiment — 3189.TW (景碩科技) as of 2026-12-03

注意事項:
- 系統日期為 2026-12-02,使用者指定 2026-12-03 為 as-of 日期。本報告只採用 2026-12-03 以前的資料。
- 本次可取得的最新資料為 2026 年 10 月中旬。未找到 11 月至 12 月的分析師評等或新聞。
- 本報告不含交易建議。

## 資料來源狀態
- Reddit (r/wallstreetbets、r/stocks): 無法存取 (WebFetch 被擋)。
- StockTwits: 無法解析 api.stocktwits.com (DNS 失敗)。需在 session 網路設定中允許此網域。
- PTT / X: 搜尋未找到相關討論,只得到新聞與券商報導。
- yfinance `recommendations` 與 `insider`: 回傳空陣列。
- yfinance `rec_summary` 與 `major_holders`: 有回傳資料。

## Analyst consensus
Yahoo rec_summary (0m / -1m / -2m 三個期間數字完全相同,疑為未更新的快照): 2 strongBuy / 11 buy / 0 hold / 0 sell / 0 strongSell,共 13 家,全為買進方向。

歷史升降評等 (recommendations) 無資料,無法判斷近期 upgrade / downgrade 的趨勢。

券商與目標價 (網路搜尋彙整,日期不同,價格與目標價差距大,需逐一核對):
| 日期 | 機構 | 評等 | 目標價 (元) | 備註 |
|---|---|---|---|---|
| 2026-03-20 | 本國投顧 | 未註明 | 450 | 估 2026 EPS 9.13、2027 EPS 19.46,以 23x 本益比 |
| 2026-08-04 | 高盛 | 買進 | 1,125 | 當日股價 767 元,認為 2027-28 ABF 載板可能供給吃緊 |
| 2026 年 Q3 前後 | 數家法人 | 上調 | 未列 | 上調獲利預估,預估 2027、2028 營收年增至少 30% |
| 2026-10-14 前後 | 兩家本國券商 | 維持正面 | 1,280 / 1,270 | 股價已突破 1,000 元;兩家 2028 EPS 預估相差 44% |

衝突資料: Investing.com 頁面顯示 Hold / Sell 評等,目標價區間 153-400 元。另一份 FactSet 彙整引用股價 96.3 元,目標價中位數 115 元。這些數字與 2026 年 8 月後的股價 (767 元以上) 明顯不一致,判定為過時或日期不符的資料,本報告不採用。

Consensus 判讀: 近期券商評等為偏多,目標價隨獲利上修而提高。yfinance 的 13 買進 / 0 持有 / 0 賣出 為整體分布,但與部分網站的 Hold / Sell 不一致,可信度中等。

## Retail social
- Reddit: 無資料 (存取被擋)。
- StockTwits / X: StockTwits 無資料。X 無相關資料。
- PTT / 台股社群: 搜尋未找到近期討論串,無法判斷散戶情緒。
- 聲量 (buzz volume): 無法量化。以新聞量推估,2026 年 3 月與 10 月前後媒體報導密集,股價在 3 月有單九日漲幅 51.62% 的紀錄 (來源為媒體報導),顯示個股波動大,散戶關注度可能偏高,但此為推論,不是實測。
- 主要話題 (從新聞與券商報告推得,非散戶原文):
  - ABF 載板需求與 AI 伺服器 (GPU / CPU) 關聯
  - BT 載板受記憶體需求帶動,消費性電子需求不確定
  - 上游 T-glass 材料供應短缺為主要風險
  - 資本支出: 董事會通過約 196 億元新增專案資本支出額度,公司表示這是額度,不代表當年全數投入
  - 股價高波動 (Simply Wall St 估平均週波動 9.9%,高於半導體產業平均 6.1%)

Retail 判讀: 無法判定。

## Insider activity
Net 6mo: 無可用資料 (yfinance insider 為空,網路搜尋未找到 2026 年董監申報)。

- cnyes 董監持股頁面資料停在 2023 年 8 月,不能代表現況。
- 若要確認 2026 年內部人買賣,請查 公開資訊觀測站 (MOPS) 的董監持股與內部人持股異動。
- 無法列出 CEO / CFO 或其他人的買賣紀錄,也無法換算金額。

## Ownership shifts
yfinance major_holders (單一快照,無時間序列):
- insidersPercentHeld: 37.28%
- institutionsPercentHeld: 21.55%
- institutionsFloatPercentHeld: 34.36%
- institutionsCount: 115

無法判斷機構持股的增減趨勢。37% 的內部人持股比例偏高,可能包含大股東或關係人持股,但未能核實持股身分。

## 財務數字核對 (單位: TWD)
- 2026 上半年歸屬母公司稅後淨利: 18.59 億元
- 2026 上半年 EPS: 3.74 元
- 反推股數: 18.59 億 ÷ 3.74 ≈ 4.97 億股,與台股同類型公司股本範圍相符,單位換算通過檢查。
- 2025 全年自結 EPS 3.5 元 (媒體報導)。
- 資本支出 196 億元 (新增專案額度,單位為億 TWD)。

## Net sentiment score
Composite: **偏多 (bullish),信心: 低-中**。
- 分析師面 (偏多,信心中): 13 家買進、目標價隨獲利上修,但 Yahoo 快照未更新,且存在 Hold / Sell 與低目標價的衝突資料。
- 散戶面 (無資料,信心低): Reddit / StockTwits / PTT 皆無可用資料。
- 內部人面 (無資料): 無 2026 年申報資料,無法判斷。
- 綜合結論只能依賴分析師面,整體信心不高。

Divergence flag: **無法判定 (no)**。因缺少散戶資料,無法判斷散戶與分析師是否反向。

SENTIMENT REPORT COMPLETE

Sources:
- [財報及展望佳 法人調高景碩獲利預估值及目標價 (udn)](https://money.udn.com/money/amp/story/5607/9856792)
- [不是南電! 高盛點讚ABF大廠的它目標價曝 (setn)](https://www.setn.com/news/1883648)
- [ABF 載板需求能見度高 法人調升景碩投資評等及獲利預估 (udn)](https://money.udn.com/money/amp/story/5607/9459664)
- [獲利超標、本季續旺 法人調升景碩獲利預估值及目標價 (udn)](https://money.udn.com/money/amp/story/5607/9676971)
- [景碩自結2025年 EPS 3.5元 今年有望翻倍成長 (udn)](https://money.udn.com/money/amp/story/5607/9315350)
- [景碩 3189 董監持股 (cnyes)](https://www.cnyes.com/twstock/directorholder.aspx?code=3189)
- [景碩 3189 (wantrich)](https://wantrich.chinatimes.com/tw-market/listed/stock/3189)
- [Kinsus consensus estimates (Investing.com)](https://www.investing.com/equities/kinsus-consensus-estimates)
- [Kinsus Interconnect Technology Corp forecast (TradingView)](https://in.tradingview.com/symbols/TWSE-3189/forecast)
- [kinsus interconnect technology shares (Simply Wall St)](https://simplywall.st/stocks/tw/semiconductors/twse-3189/kinsus-interconnect-technology-shares)
