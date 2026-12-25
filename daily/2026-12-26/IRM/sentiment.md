# Sentiment — IRM as of 2026-12-26

> 資料說明：Reddit、StockTwits 依任務範圍未抓取（僅使用 WebSearch 與 yf），標記為 DATA_UNAVAILABLE。yf 的 Yahoo cookie/crumb 取得失敗但仍回傳資料；analyst 與 insider 數據為工具當下回傳值，最新 insider 交易日為 2026-12-01。系統日期為 2026-12-25，報告以指定的 2026-12-26 為 as-of。

## Analyst consensus

目前 (yf rec_summary, 當月快照)：**12 buy**（Strong Buy 4 + Buy 8）/ **1 hold** / **1 sell**，共 14 位分析師。上月快照為 11 buy / 0 hold / 1 sell（共 12 位）。本月新增 1 位 hold 與 1 位 buy，賣方評級整體仍偏多。

| 項目 | 數值 | 來源 |
|---|---|---|
| yf 當月 buy / hold / sell | 12 / 1 / 1 | yf rec_summary |
| yf 上月 buy / hold / sell | 11 / 0 / 1 | yf rec_summary |
| Benzinga 家數與平均目標價 | 11 家（10 buy、1 hold），平均 PT $132.45，較約 $112 股價高約 18.2% | WebSearch（約 12/18 快照） |
| Seeking Alpha | 12 bullish / 1 neutral / 1 bearish | WebSearch |
| Barclays | 12/15 PT 由 $144 上調至 $145，維持 Overweight | WebSearch |
| Gotham 空方觀點 | 認為嚴重高估，合理價值 $22–40；屬舊資料，時效不明 | WebSearch |

- 近期動向：除 Barclays 上調外，yf 工具僅回傳月度彙總，無個別升降評等明細，因此無法完整列出 upgrade/downgrade 事件。
- 價格參照差異：insider 交易價位集中在 $104–107（12 月），WebSearch 提到約 $112（12/18），兩者日期不同，未做統一。

## Retail social

- Reddit：DATA_UNAVAILABLE（本次未抓取）。
- StockTwits：DATA_UNAVAILABLE（本次未抓取）。
- X / 新聞輿情：WebSearch 未找到 IRM 的 Reddit 或 StockTwits 貼文。輿情多來自分析師文章與 Benzinga、Barchart 等彙整頁。可見的語氣偏多，但多為轉述機構評等，不是散戶原聲。
- 做空比例：Trade-Ideas 兩筆快照互相矛盾（一筆顯示空方比例下降，另一筆顯示空方人數月增 23%），日期不明，不納入判斷。
- 討論量 (buzz volume)：DATA_UNAVAILABLE。
- 主題：依可取得的新聞彙整，主要話題為資料中心 (data-center) 需求、Q2 2026 營收超出市場預期、2026 年股價漲幅明顯高於大盤、估值爭議（Gotham 舊報告）。

## Insider activity

Net 6mo（2026-06-26 至 2026-12-26）：**$0 buys / $32.66M sells**（約 285,683 股，全為公開市場 Sale）。

| 內部人 | 職稱 | 6mo 賣出筆數 | 股數 | 金額 (USD M) |
|---|---|---|---|---|
| MEANEY WILLIAM L | CEO | 6（7/1、8/7、9/1、10/1、11/6、12/1） | 230,844 | 26.19 |
| KIDD MARK | Officer | 4（7/1、8/7、9/1、12/1） | 28,000 | 3.25 |
| MCINTOSH GREG W | Officer | 4（8/6、9/1、10/1、11/2） | 26,839 | 3.22 |
| 合計 | | 14 | 285,683 | 32.66 |

- 買進：6 個月內無公開市場 Purchase。最近一筆 Purchase 為 2025-11-19 Director KELLY（33 股，約 $0.003M），已超出窗口。
- 不計入賣出的項目：CEO 每月 38,474 股的 derivative conversion（行權價 $37.00），與當月 Sale 成對出現；Director RAKOWICH 2026-11-12 贈與 5,000 股（Stock Gift，無金額）。
- 解讀：CEO 每月固定股數出售，節奏規律，與 option 行權同步，較像預先排程的獲利了結，而非依價格臨時調整。是否為 10b5-1 計畫無法由本資料確認。

## Ownership shifts

- 機構持股 88.11%（institutionsFloatPercentHeld 88.89%），機構數 1,599 家。
- 內部人持股 0.87%。
- 趨勢：DATA_UNAVAILABLE（僅取得單一時點快照，無歷史序列，無法判斷機構是否增減持）。

## Net sentiment score

**綜合：偏多 (bullish)，信心中低。**

- 分析師面：偏多（12/14 buy，Barclays 近期上調 PT，Benzinga 平均 PT 高於股價約 18%）。
- 內部人面：偏空訊號（6 個月 $32.66M 純賣出、零買進），但 CEO 賣出為固定排程性質，強度需保守解讀。
- 散戶面：DATA_UNAVAILABLE，無法納入評分。
- 信心降低原因：散戶資料缺失；多數 sell-side 目標價與空方估值來源日期不一；Gotham 觀點屬舊資料。

Divergence flag：**無法判定**。散戶 tilt 缺資料，無法與分析師 tilt 比較。若後續補得 Reddit / StockTwits 資料，再重新評估。

SENTIMENT REPORT COMPLETE
