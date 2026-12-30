# Sentiment — 3231.TW（緯創）as of 2026-12-31

> 資料時效注意：價格與法人動向最新僅到 2026-12-26；Reddit / StockTwits 未取得 12 月資料；`yf insider` 回傳空值。以下結論信心偏低，需搭配其他分析師報告使用。

## Analyst consensus

rec_summary（期間 0m）：17 家，Strong Buy 5 / Buy 11 / Hold 1 / Sell 0 / Strong Sell 0，即 16 buy 類、1 hold、0 sell。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（目前） | 5 | 11 | 1 | 0 | 0 |
| -1m | 5 | 11 | 0 | 0 | 0 |
| -2m | 5 | 11 | 0 | 0 | 0 |
| -3m | 6 | 11 | 0 | 0 | 0 |

- 近期動向：過去三個月評級分布僅一家由 Strong Buy 轉為 Hold（0m 與 -3m 相比），無 Sell 評等。`yf recommendations` 未提供逐筆日期的升降評紀錄，無法確認具體券商名稱。
- 目標價（搜尋結果，來源時點不一，僅供參考）：
  - 一家本土投顧 12 月中首次給予「買進」，目標價 175 元。
  - 一家美系外資將目標價由 210 元上調至 275 元。
  - 投資網站彙整的平均目標價約 217 至 254 元（頁面更新時間不同）。
- 股價約 147 元（12-24 收盤），52 週區間約 122.5 至 206 元。目標價區間明顯高於現價。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：未取得 2026-12 相關討論串。本次未對 Reddit 進行 WebFetch，因此無法計算提及次數。
- StockTwits：DATA_UNAVAILABLE（本次未取得資料）。
- PTT / X / 新聞論壇（WebSearch 補充）：搜尋結果以新聞與券商報告為主，未找到 12 月的散戶集中討論串。
  - 2026-01 財報後的網友反應偏負面，認為獲利成長追不上營收成長，EPS 增幅有限。
  - 2025-09 的 PTT 文章認為毛利率下滑屬短期壓力，長線仍受惠 AI 伺服器需求。
- 聲量：DATA_UNAVAILABLE（無可比較的提及次數基準）。
- Retail tilt：混合（mixed），信心低。依據為舊資料，不是 12 月的實際情緒。
- 主要主題：
  - 毛利率偏低（2026-Q1 毛利率約 5.21%，營業利益率約 3.44%）。
  - 營收大幅成長與 EPS 不成比例的落差。
  - AI 伺服器需求的長期前景。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。`yf insider` 回傳空陣列，WebSearch 也未找到 2026 年董監事持股申報明細。
- 可查來源：公開資訊觀測站（MOPS）董監持股查詢，輸入代號 3231 即可取得申報紀錄。
- 其他法人動向（非董監事）：12-21 至 12-24 投信連續買超（12-21 買超 2,839 張、12-22 買超 1,654 張、12-24 買超 3,615 張）；外資同期連續賣超（12-24 賣超 1,617 張）。兩者方向相反。

## Ownership shifts

- insidersPercentHeld：4.77%
- institutionsPercentHeld：34.84%（float 口徑 36.59%）
- institutionsCount：263
- 趨勢：`major_holders` 只提供單一時點快照，無法判斷機構持股增減方向。DATA_UNAVAILABLE（趨勢）。

## Net sentiment score

- 分析師面：偏多（bullish）。16/17 為 buy 類，0 sell，目標價上修跡象（美系外資 210 升至 275）。
- 散戶面：混合（mixed），信心低，資料不足。
- 內部人面：DATA_UNAVAILABLE。
- 法人資金面：投信買、外資賣，方向分歧。
- 技術面（WebSearch 補充）：部分技術指標顯示 Sell 訊號，與分析師面相反。此項不屬於本報告主要範圍，僅供參考。
- Composite：**偏多（bullish），信心低至中**。分析師共識強，但散戶與內部人資料不足，且法人資金面與技術面分歧。

Divergence flag：**無法判定**。散戶資料不足，無法確認散戶傾向是否與分析師相反。分析師傾向與股價動能之間存在分歧，需留意。

## 來源

- 分析師評等：yf rec_summary / recommendations（2026-12-31 執行）
- 持股結構：yf major_holders
- 內部人：yf insider（空值）
- 新聞與法人：WebSearch 結果（wantrich.chinatimes.com、money.udn.com、ctee.com.tw、kgi.com.hk 報告 2026-08-05、statementdog.com 等）

SENTIMENT REPORT COMPLETE
