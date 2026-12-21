# Sentiment — ARQQ as of 2026-12-22

> 資料限制: 系統日期為 2026-12-21, 本報告依指定日期 2026-12-22 標示. 最新可取得的內部人申報日為 2026-12-03, 無法確認 12-22 當日狀態. 另有 4 個來源中 3 個無法取得 (見下).

## Analyst consensus
資料狀態: **無法自主要來源取得**. `yf ARQQ recommendations` 與 `rec_summary` 皆回傳空陣列 (Yahoo cookie/crumb 遭 proxy 403 擋下).

次要來源 (WebSearch, Benzinga snapshot, 日期不明, 可信度低): 分析師共識 Buy, 僅 1 位分析師, 平均目標價 $60. 這與 Arqit 近期股價 (2026-04 約 $13, 2026-07 約 $30, 2026-10 約 $16-24) 的落差很大, 需要人工確認.

升降評與目標價變動: 無資料.

## Retail social
- Reddit (r/wallstreetbets, r/stocks): **無法取得**. WebFetch 回報無法連線 www.reddit.com, 未取得任何貼文, 無 tilt 判斷.
- StockTwits: **無法取得**. `api.stocktwits.com` DNS 解析失敗 (需在 session 網路設定中允許此網域), 依規則未重試.
- X / 新聞 (WebSearch, 無 12 月資料):
  - Benzinga 快照 (日期不明): put/call ratio 1.09, 解讀為偏空; short interest 17.8%, 標示為下降.
  - TipRanks 新聞情緒: 本週 50%, 同業平均 62%, 每週約 1.75 篇.
  - Investing.com 留言: 多空混雜, 有人認為超買, 也有人看多 (anecdotal).
- 聲量 (buzz volume): 無法量化. 搜尋結果多為 2026-05 或無日期的模板頁面, 不能代表 12 月聲量.
- Themes: 無法從可用來源歸納. 僅能確認 5 月前後有 "overbought" 與 "support near $12.67" 等技術面討論.
- 引述樣本: 無 (無可用原始貼文).
- Retail tilt: **無法判定**.

## Insider activity
價格區間 (依 Form 4 成交價推算): 2026-06 約 $21-30, 2026-10 約 $16-24, 2026-12-03 約 $25-30.

Net 6mo (2026-06-22 至 2026-12-22, 僅計有價格列):
- 公開市場買入: **$0** (無 Purchase 紀錄).
- 公開市場賣出: 約 **$3.56M** (合計約 127,600 股, 皆為有價列).
- 權證/選擇權行使 (Conversion, $2.50 行使價): 約 **$11.98M** 行使金額, 不屬於買入. 其中 Lefebvre D'Ovidio 於 09-22 行使 4.6M 股 ($11.5M), Ritchie 於 06-05 行使 73,562 股, Calabria 於 06-03 行使 120,000 股.
- 另有多列無價格紀錄 (多為股數-only 的 disposal 或 award), 無法定性, 未計入金額.

| 內部人 | 職位 | 6mo 賣出股數 | 賣出金額 (USD M) | 備註 |
|---|---|---|---|---|
| Lefebvre D'Ovidio Manfredi | Director | 74,746 | 2.25 | 07-01 間接持有賣出 54,444 股 (~$30.1); 12-03 間接賣出 20,302 股 ($30) |
| Leaver Andrew | CEO | 20,217 | 0.48 | 07-02 賣出 9,893 股 ($25.2); 10 月初至 10-13 多筆, 每次約 2,400-2,800 股 |
| Bers Jennifer | Officer | 16,576 | 0.42 | 06-22 與 07-01 各 8,288 股 |
| Willcocks Patrick | General Counsel | 7,709 | 0.21 | 06-30 賣 4,000 股 ($29.5), 其餘為 10 月小額 |
| Feenan Paul | Officer | 3,377 | 0.08 | 07-02 與 10 月 |
| Wilder Ben Simon | COO | 2,641 | 0.07 | 12-03 賣 1,200 股 ($25), 為近期最新一筆 |
| Nilan Nicholas William | Officer | 1,509 | 0.04 | 僅 10 月 |
| Ritchie Garth | Director | 805 | 0.02 | 僅有小額 |
| Calabria Carlo | Director | 0 (有價) | 0 | 僅 06-03 行使 120,000 股 ($2.50) 及無價格列 |

注意: CEO 與 Officer 的 10 月多筆小額賣出, 節奏規律 (每 1-2 個交易日一次, 股數相近), 可能是計畫性或稅務相關出售, 不能單靠此判斷為看空. 最需注意的是 12-03 的 Lefebvre (Director, 間接持有) 賣出 $0.61M 與 COO 賣出, 為最近期訊號.

## Ownership shifts
- 內部人持股 39.74%, 機構持股 59.73%, 機構數 98 家, 機構占流通股 99.12%.
- 機構持股趨勢: **無法判定** (僅單一時點快照, 無歷史季度資料).
- 集中度: 內部人持股高, 且 Director Lefebvre 為大宗持有人, 大宗賣出的影響力需留意.

## Net sentiment score
- 內部人面: **偏空** (無買入, 6mo 約 $3.56M 賣出, 高階與董事皆有賣出, 12-03 仍有新賣單). 信心: 中 (資料完整度高, 但計畫性交易無法從資料判斷).
- 分析師面: **無法判定** (官方資料為空, 次要來源矛盾且無日期). 信心: 低.
- 散戶面: **無法判定** (Reddit 與 StockTwits 無法取得, 新聞與 X 資料不足且過時). 信心: 低.
- 綜合: **中性偏空**, 信心 **低**. 僅有內部人面有可用的方向性訊號, 其餘兩個來源缺漏, 不足以形成完整判斷.

Divergence flag: **無法判定 (資料不足)**. 若 Benzinga 的 Buy 共識屬實, 則分析師偏多與內部人偏空會形成背離, 這個判斷需先確認分析師資料.

## 資料來源狀態
| 來源 | 狀態 |
|---|---|
| yf recommendations / rec_summary | 空陣列 (Yahoo 遭 proxy 403) |
| yf insider | 成功 (2026-04 至 2026-12-03) |
| yf major_holders | 成功 (單一時點) |
| Reddit r/wallstreetbets, r/stocks | 無法連線 |
| StockTwits | DNS 解析失敗, 需允許 api.stocktwits.com |
| WebSearch | 成功, 但結果多過時或無日期, 可信度低 |

SENTIMENT REPORT COMPLETE
