# Sentiment — POET as of 2026-12-22

資料狀態: 部分 DATA_UNAVAILABLE。yfinance 評級端點 (rec_summary / recommendations) 回傳全 0 (Yahoo 連線遭 proxy 403，無 crumb)，分析師分布無法由工具取得，僅能以 WebSearch 聚合站資料替代，時效不一。Reddit 與 StockTwits 無法直接讀取 (proxy 封鎖)，零售面僅能依 WebSearch 摘要判讀，最新可辨識來源約為 2026 年 5 月，部分為 2026 年 8–10 月。

## Analyst consensus
- 評級分布: DATA_UNAVAILABLE (yf rec_summary 全 0；不可據以推算 N buy / N hold / N sell)。
- 覆蓋度極薄: 一個聚合站稱過去 12 個月無分析師目標價；TipRanks 曾列 1 位分析師 Hold、目標價 8.00 USD (快照時間不明，偏舊)；Investing.com 曾顯示 "Strong Buy"，依據僅 1 位分析師 (日期不明)。
- 近期目標價 (2026 年 8–10 月的二手報導):
  - 一篇 2026 年 8 月文章提到一位分析師給予 Buy、目標價 20.25 USD。
  - Koyfin 資料引用之 12 個月平均目標價 17.50 USD。
  - 2026 年 10 月 24/7 Wall St. 報導之平均目標價 14.75 USD (文中標示 +157%，對應股價約 5.73 USD)。
- 模型型評等 (非 sell-side，僅作參考): 24/7 Wall St. 模型曾給 Buy (21.14、22.23 USD，2026 年中)，目前改為 Sell、目標價 10.38 USD，理由為證券訴訟 (稅務身分爭議) 與疑似違反 NDA。
- 近期調整: 無法從工具確認 2026 年 11–12 月的評級變動。Yahoo Finance 的一篇模型文章在股價觸及約 14 美元後下修看法，認為漲幅已超前基本面。
- 目標價跨來源落差大，且多數無法對應同一日期，不宜直接併用。

## Retail social
- Reddit: 無法直接存取 (proxy 封鎖 reddit.com)。WebSearch 摘要顯示:
  - 2025 年 10 月的 r/wallstreetbets 熱潮，相關文章提及 POET 為當時熱門低價 AI 股，成交量創高。
  - 2026 年 4 月股價大跌後，情緒一度轉極度悲觀；Lumilens 聯合開發協議宣布後多頭回流。
  - 2026 年 5 月 19 日一則 WSB 貼文主張年底目標 40 美元，屬多頭樣本。
  - 2026 年 5 月的 Quiver Quant AI 摘要將 Reddit 情緒歸為「以多頭為主，但受稀釋與營收不足疑慮拖累」，討論焦點為 2026 年底 800G 量產出貨。
  - 上述均為 2026 年 5 月前後的快照，無法判定 12 月當前的情緒。
- StockTwits / X: StockTwits 相關文章顯示，零售情緒在 24 小時內由 bearish 翻為 bullish，訊息量較前期增加約 58%，文章日期為 2026 年 (確切日期不明)。X 端無可靠可引用資料。
- Themes (依摘要歸納，非原文統計):
  - 多頭: AI 光子 / 光互連題材、800G 出貨預期、合作夥伴公告、目標價上修。
  - 空頭: 證券集體訴訟、Marvell 取消 Celestial AI 採購訂單 (2026 年 4 月披露)、Wolfpack 做空報告對營收的質疑、稀釋疑慮、營收與獲利偏弱、Yahoo 模型文章認為股價領先基本面。
  - 中性偏多: 股價波動大，短線情緒轉換快。
- Retail tilt: 混合 (mixed)。近期 (2026 年 5 月前) 偏多，但 2026 年 4 月至 6 月曾急劇轉空，且無 2026 年 12 月的直接樣本，信心低。

## Insider activity
資料來源: pipeline/tools/yf.py POET insider (Yahoo 內部交易端點，部分資料來自 cache)。時間窗: 2026-06-22 至 2026-12-22。

以下只計入有明確價格的公開市場處分 (Disposition)。option exercise 與無價格列 (多為 grant / 轉移) 不計入金額。

| 日期 | 申報人 | 職稱 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-19 | Glen Riley | Director | 公開市場賣出 @ 9.45 | 10,892 | 0.10 |
| 2026-08-10 | Kevin Barnes | Senior Officer | 公開市場賣出 @ 8.93 | 14,655 | 0.13 |
| 2026-08-07 | Venkata Rama Raju Kankipati | Senior Officer | 公開市場賣出 @ 8.93 | 23,241 | 0.21 |
| 2026-08-07 | Thomas R. Mika | Senior Officer | 公開市場賣出 @ 8.93 | 45,799 | 0.41 |
| 2026-07-08 | Sohail A. Khan | Director | 公開市場賣出 @ 5.84 | 9,924 | 0.06 |
| 2026-06-30 | Theresa Lan Ende | Director | 公開市場賣出 @ 6.71 | 7,085 | 0.05 |
| 2026-06-30 | Glen Riley | Director | 公開市場賣出 @ 6.71 | 7,024 | 0.05 |
| 2026-06-30 | Robert Linas Tirva | Director | 公開市場賣出 @ 6.71 | 6,307 | 0.04 |

- 淨額 6 個月: 約 1.05M USD 賣出，買入 0 USD，淨 約 -1.05M USD。
- 單位換算核對: 例如 Mika 45,799 股 × 8.93 USD ≈ 409,000 USD，與表內 0.41M 一致。
- 角色: 本窗內的賣出以董事與資深職員為主，未見 CEO 或 CFO 的公開市場交易記錄。交易多集中在 2026 年 6–8 月，且股價區間 5.84–9.45 USD。
- 注意: 6 月初至 6 月中另有一批較大規模的賣出 (Barnes、James Lee、Jinyu Mo 等，單筆金額約 0.4–0.7M USD，價格約 10.8–14.7 USD)，但落在 6 個月窗之外 (2026-06-22 之前)，未計入上表。
- 無買入紀錄: 窗內未出現公開市場買入。
- 第三方聚合站提及的 90 日淨賣約 2.6M USD，與本表口徑不同，且價格資料互相矛盾，僅供參考，應以 SEDI 申報為準。

## Ownership shifts
- 內部人持股 (insidersPercentHeld): 0.072%。
- 機構持股 (institutionsPercentHeld): 16.48%，機構數 185 家。
- 趨勢: 無法取得歷史季度比較，無法判定機構集中度是升或降。
- POET 為外國私人發行人 (FPI)，部分 Form 4 申報資料可能不完整。

## Net sentiment score
- Composite: **neutral 偏空 (neutral-to-bearish)**，信心 **低 (low)**。
  - 分析師面: 覆蓋極薄，且 2026 年 8–10 月的目標價 (約 10–20 USD) 與近期股價落差大，無法確定方向；模型型評等由 Buy 轉 Sell，偏空。
  - 零售面: 混合，近期資料偏舊，最新可辨識的 2026 年 12 月樣本為 0。
  - 內部人面: 6 個月內賣出約 1.05M USD、零買入，屬偏空訊號，但規模相對小，且多為董事與資深職員的例行性處分，非 CEO / CFO 大額出清。
- Divergence flag: **DATA_UNAVAILABLE / 無法判定**。分析師分布缺失，無法與零售傾向做可靠比較。若以 2026 年中的資料看，零售 (5 月前) 偏多、內部人與部分模型偏空，兩者方向相反，但時間點不一致，不能直接視為確認的背離訊號。

## 資料限制摘要
1. yf rec_summary / recommendations 回傳全 0 (Yahoo 403)，分析師分布為 DATA_UNAVAILABLE。
2. Reddit / StockTwits 直接存取被封鎖，零售面依 WebSearch 摘要，最新樣本約 2026 年 5 月，缺 12 月當前資料。
3. 目標價與股價來自多個聚合站，日期與數值互相矛盾，未能確認 2026-12-22 收盤價。
4. 內部人交易價格在部分聚合站有明顯錯誤 (例如 Barnes 一筆記為 321.64 USD)，本表以 yf 原始欄位為準。

SENTIMENT REPORT COMPLETE
