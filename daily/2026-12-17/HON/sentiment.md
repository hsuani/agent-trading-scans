# Sentiment — HON as of 2026-12-17

資料來源說明：分析師評等、內部人交易與機構持股取自 repo 快取 `prices/yf/HON.json`（刷新時間 2026-12-17 12:52 UTC；即時 Yahoo 端點被 proxy 擋下，屬預期情況）。`yf.py` 沒有 `ratings` 與 `holders` 子命令，實際使用的是 `recommendations` / `rec_summary` / `insider` / `major_holders`。Reddit 與 StockTwits 主機依指示未重試，改以 WebSearch 取得零散的社群資訊。

## Analyst consensus

快取內共 24 位分析師（`info.numberOfAnalystOpinions` 顯示 23，兩者差一位，以評等分布表為準）。最新月（0m）分布為 Strong Buy 3 / Buy 10 / Hold 10 / Sell 0 / Strong Sell 1，即 Buy 類 13 家（54.2%）、Hold 10 家（41.7%）、Sell 1 家（4.2%）。前一個月（-1m）為 Buy 類 14 家、Hold 9 家，Sell 維持 1 家。-2m 與 -3m 的分布與 -1m 相同，因此近四個月只有一次可見的評等移動，即 Buy 類淨減 1、Hold 淨增 1。快取只提供彙總計數，不含券商名稱與日期，無法確認是哪一家券商調整，也無法判定是升評或降評。

目標價方面，共識平均目標價 USD 255.83，最高 USD 290.00，最低 USD 186.00。以快取的現價 USD 215.94 計算，平均目標價隱含約 +18.5% 上行空間。`recommendationKey` 為 buy。

WebSearch 摘要提到的 Barchart 數字是 23 家（14 Strong Buy / 1 Moderate Buy / 7 Hold / 1 Strong Sell），與快取的分布不同，且該頁面日期不明，因此本報告以快取為準，不採用該數字。另外，Trefis 2026-12-04 的文章提到股價約 USD 237，與快取 12-17 現價 USD 215.94 有明顯落差，屬於不同日期的價格，本報告以快取為準。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks）**：直接搜尋主機被 proxy 擋下，未重試。改以 AltIndex 聚合頁估計，HON 在主要投資版的提及量約每日 2 則，較其近期均值低約 53%，聚合頁資料止於 2026-07，已過時。聚合頁給出的 Reddit-only 情緒分數為 76/100（偏多），而 AltIndex 的混合來源情緒分數為 98/100，兩者口徑不同，不可混用。未找到任何針對 HON 的 WSB 熱門串文。
- **StockTwits**：主機被擋，DATA_UNAVAILABLE。
- **X / 新聞聊天**：WebSearch 未找到 2026-12 的 X 貼文摘要，DATA_UNAVAILABLE（僅有零散新聞標題）。
- **散戶語氣**：整體偏多但樣本極薄。可見的看多論述多集中在企業拆分（2025-10 材料業務分拆、2026 年規劃中的 Aerospace 分拆），並提到 HON 持有 Quantinuum 多數股權（約 54%）。看空或質疑的論述則來自估值角度（Simply Wall St 12 月文章主張股價高估約 36%，Trefis 提到約 28 倍調整後 2026 年獲利），以及中國政策風險（Liberated Stock Trader 2026-12-03 的文章）。另有一則標題提到「空方關注度上升」，但內容未能驗證。

Themes（依出現頻率排序，皆為摘要層級，非逐篇閱讀）：
1. 拆分與價值重估（看多）
2. Quantinuum 股權與 IPO 進度（看多，但 IPO 最新狀態未確認）
3. 估值偏高（看空）
4. 中國政策與關稅風險（看空）

## Insider activity

6 個月窗口為 2026-06-17 至 2026-12-17。以交易文字判定：

- 公開市場賣出（Sale）：4 筆，合計 USD 6.31M。
- 公開市場買入（Purchase）：0 筆，合計 USD 0。
- 選擇權行使轉換（Conversion of Exercise）：3 筆，合計 USD 4.76M，多與同日賣出配對，不應視為買進。
- 無金額紀錄列（多為 Form 4 的代碼 F 或授予）：14 筆，合計約 15,219 股，無法計算美元金額，標為 DATA_UNAVAILABLE。

Notable：
- Kenneth J. West（Officer）2026-07-27 賣出約 USD 4.15M（約 17,032 股，單價約 USD 243.77）；2026-08-03 再賣 USD 0.08M。合計 USD 4.23M，為窗口內最大賣方。
- Vimal M. Kapur（CEO）2026-10-26 賣出約 USD 1.43M（6,459 股，單價約 USD 220.99），並同日行使選擇權。
- Su Ping Lu（General Counsel）2026-10-26 賣出約 USD 0.65M。

Net 6mo：USD 0 買入，USD 6.31M 賣出（未計入選擇權轉換）。賣出金額相對市值 USD 68.53B 約為 0.009%，規模小。賣方多為管理層，且多筆賣出伴隨選擇權行使，較像例行的薪酬變現，而非看空訊號。

資料品質注意：快取中的職稱欄位不一致，例如 James E. Currier 在 2025-02-11 與 2026-02-12 被標為 CEO，但 Kapur 同期也是 CEO。本報告只採用交易金額與交易人姓名，不採用職稱判斷層級。

## Ownership shifts

- 機構持股比例 82.5%（機構數 2,863 家）；內部人持股比例僅 0.058%。
- 以 2026-09-30 為最新申報期，前 20 大機構中，股數增加 5 家、減少 5 家。依 pctChange 推算，前 20 大合計淨減約 0.73M 股，方向接近持平、略偏減碼。
- 前十大：BlackRock 7.91%（股數變動 +10.2%）、Vanguard Capital Management 6.54%（+0.2%）、State Street 6.07%（+2.8%）、Vanguard Portfolio Management 3.99%（+61.2%，可能為申報口徑調整）、Invesco 3.33%（-6.0%）、Morgan Stanley 3.26%（+7.6%）、Geode 2.50%（-3.4%）、Newport Trust 2.03%（-50.0%）、Franklin Templeton 1.61%（-21.5%）、MFS 1.48%（-7.3%）。
- 空單占浮動股數約 2.59%，屬低水位。

## Net sentiment score

- 分析師：偏多（高信心）。Buy 類占 54%，平均目標價隱含約 +18.5%，近四個月結構穩定，僅有一次 Buy 轉 Hold。
- 散戶：輕度偏多（低信心）。聲量低，且可取得的情緒數字來自過時的聚合資料，不足以作為獨立判斷依據。
- 內部人：輕度偏空或中性（低資訊權重）。6 個月內僅有賣出、無買進，但金額小，且多伴隨選擇權行使。
- 機構：方向接近持平（中信心）。

Composite：偏多（信心中等）。分析師與散戶的傾向方向一致，都偏多，但散戶端證據薄弱。

Divergence flag：否。散戶傾向（偏多，低信心）與分析師傾向（偏多，高信心）同向。需注意的是，內部人淨賣出與分析師偏多之間存在分歧，但內部人的賣出規模與性質不足以構成強烈的背離訊號。

## Metrics table

| 指標 | 數值 | 說明 |
|---|---|---|
| 分析師共識（Buy 類 / Hold / Sell） | 54.2% / 41.7% / 4.2%（24 家，0m） | 前一月為 58.3% / 37.5% / 4.2%，Buy 淨減 1 |
| 平均目標價 / 現價 / 隱含上行 | USD 255.83 / USD 215.94 / +18.5% | 高 USD 290.00，低 USD 186.00 |
| 機構資金流向 | 持平略偏減（前 20 大淨減約 0.73M 股） | 機構持股 82.5%，截至 2026-09-30 |
| 6 個月內部人淨額 | 買入 USD 0 / 賣出 USD 6.31M | 未計選擇權轉換；14 筆無金額紀錄 |
| 散戶情緒（Reddit 聚合） | 偏多，76/100（AltIndex，資料止於 2026-07） | 提及量約每日 2 則，低於均值；信心低 |
| 散戶情緒（StockTwits / X） | DATA_UNAVAILABLE | 主機被擋，搜尋無 2026-12 資料 |
| 綜合情緒 | 偏多（信心中等） | 背離旗標：否 |

SENTIMENT REPORT COMPLETE
