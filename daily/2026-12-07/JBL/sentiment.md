# Sentiment — JBL as of 2026-12-07

資料來源與可信度說明: 分析師評等與目標價來自 yf 快取 (rec_summary / info)。內部人交易最新一筆為 2026-10-22，機構持股為 2026-09-30 (13F)。Reddit 與 StockTwits 直接存取於本環境受阻，零售情緒以 WebSearch 取得，多數結果為 2024–2026 年初舊文，無 2026-12 月的可驗證零售貼文。快取現價 245.68 USD 與網路來源 (AAII, 2026-12-03) 的 257.75 USD 不一致，判讀時以區間看待。

## Analyst consensus

- 目前分布 (rec_summary, period 0m): 2 strong buy / 7 buy / 1 hold / 0 sell / 0 strong sell，合計 10 家。
- info 欄位 numberOfAnalystOpinions 為 9，與 rec_summary 合計 10 不一致，屬快取欄位差異，記為 9–10 家。
- 過去三個月 (0m / -1m / -2m) 分布完全相同，代表評等分布近三個月無變化；yf recommendations 端點只回傳彙總，沒有逐筆升降評紀錄。
- 目標價 (info): mean 406.11 USD / high 475.00 USD / low 270.00 USD，相對快取現價 245.68 USD 隱含約 +65% 上行空間。
- 網路來源另有不同數字: Barchart (日期不明) 提及平均目標 313.20 USD；Fintel (2025-12) 平均目標 251.66 USD。上述數字時間點不同，不建議直接採用。
- 近期動態 (網路，日期多不明確): UBS 由 Neutral 升至 Buy；Goldman Sachs 目標價 255→282 USD (2026-01)；BofA 目標價 265→280 USD (2026-01)；AAII 稱過去一個月 1 家上調、0 家下調 (截至 2026-12-02，未交叉驗證)。
- 結論: 分析師傾向明確偏多 (9–10 家中至少 9 家 Buy 以上)，評等分布穩定，目標價差距大 (270–475 USD)。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 本環境直接存取受阻，WebSearch 未找到 2026-11 至 2026-12 的相關討論串，無法判定近期語氣。標記為資料缺口。
- StockTwits / X / 新聞: StockTwits 直接存取受阻。WebSearch 找到的 StockTwits 文章多為 2024–2025 年財報當週的「retail bullish」報導，時效性不足，不納入評分。
- LunarCrush 快照: 41 則貼文、100% 正向 (24 小時)。樣本極小，且快照價格 (約 301 USD) 與現價不符，判定為過時資料，權重低。
- 選擇權情緒: Benzinga 頁面 (日期不明) 稱 JBL 近期選擇權成交偏負面。
- 零售聲量: 無法取得可靠的提及次數，記為「不可判定」。
- 主要主題 (依網路新聞與分析文章歸納):
  1. AI 資料中心需求與 hyperscaler 客戶 (Amazon, Meta, Google) 的成長敘事，為最普遍的多方論點。
  2. 估值與預期過高: 多篇文章指出股價已高於平均目標價，獲利了結壓力是空方論點。
  3. 下一個催化劑: 財報預計 2026-12-17 盤前公布 (AAII/網路來源，未與公司公告交叉驗證)。
  4. 產能擴張: 美國南部 500M USD 投資 AI 資料中心製造，多為正面解讀。
- 零售 tilt 判定: 不可判定 (低信心)。若以 options 與舊文推斷，偏混合至略偏空；若以 AI 敘事熱度推斷，偏多。

## Insider activity

6 個月窗口 (2026-06-07 至 2026-12-07) 實際交易:
- 買入: 1 筆，約 0.15M USD (Director TYAGARAJAN NALLICHERI VYDIANATHAN，2026-07-17，500 股，約 299.63 USD/股，目前價位低於其買價)。
- 賣出: 3 筆，合計約 0.63M USD: SCHICK GARY K. (Officer) 2026-07-15 約 0.32M USD、2026-10-20 約 0.28M USD；CROWLEY MATTHEW (Officer) 2026-07-06 約 0.03M USD。
- 淨額: 約 -0.48M USD (淨賣出)，金額小，佔市值極低比例。
- 無 CEO / CFO 的公開市場交易於此窗口內。CEO DASTOOR MICHAEL 與 CFO HEBARD GREGORY 的 2026-10-22 紀錄為股票授予 (Stock Award)，不計入買賣。

Notable:
- 2025-06 至 2026-01 期間，MONDELLO MARK T (Officer and Director) 持續大量賣出，約 92M USD (含 2025-06-17 一筆約 29M USD)。最後一筆為 2026-01-16，之後無紀錄。
- CEO DASTOOR MICHAEL 最後一筆市場賣出為 2026-04-08 (約 2.71M USD)，2026-01-22 亦有約 3.70M USD 賣出。
- 整體解讀: 12 個月內以高層賣出為主，但 6 個月內的金額明顯縮小，賣出頻率下降。director 在 2026-07 的小額買入為少數正向信號，但買價高於現價，參考意義有限。

## Ownership shifts

- 機構持股 (2026-09-30 13F): institutionsCount 約 1,500 家；top 10 持股合計約 47.4%。
- 前十大變動 (pctChange):
  - 增持: BlackRock +4.8% (約 +0.49M 股)、Vanguard Portfolio Management +2.9%、UBS +3.1%、Geode +1.0%、State Street +0.5%。
  - 減持: Wellington -37.5% (約 -1.61M 股，為 top 10 中最大變動)、JPMorgan -7.5%、Vanguard Capital -0.4%、Primecap -0.2%。
  - 持平: Texas Yale Capital 0.0%。
- 前十大淨股數變動約 -1.0M 股 (約佔 103M 流通股的 1%)，主要由 Wellington 退出抵消被動基金增持。方向為中性偏弱，無明顯集中加碼。
- 資料異常: institutionsPercentHeld 回傳 100.1%，超過 100%，應為重複計算或來源錯誤，不採用此數值。insidersPercentHeld 約 1.3%。
- 無逐季時間序列，趨勢判定僅能依單一季度。

## Net sentiment score

- 分析師 (bullish, 信心高): 9–10 家中約 9 家 Buy 以上，評等三個月無變化，目標價中位顯著高於現價。
- 內部人 (neutral 偏 bearish, 信心中): 6 個月淨賣出約 0.48M USD，金額小；12 個月內大股東賣出較多，但近 6 個月已明顯收斂；director 小額買入。
- 機構 (neutral, 信心中低): top 10 合計小幅淨減，被動增持與 Wellington 大幅減持相互抵消。
- 零售 (不可判定, 信心低): 缺乏可驗證的 2026-12 社群貼文；選擇權情緒偏負面 (低信心)。
- 綜合: **偏多 (bullish)，信心中等**。主要來自分析師共識，內部人與機構訊號為中性，零售面無法可靠判讀。

Divergence flag: **是 (弱，低信心)**。分析師偏多，選擇權成交偏負面，兩者方向相反。但零售面缺乏可靠資料，無法確認零售 tilt 是否與分析師相反，此旗標僅供參考。

## 資料缺口與待確認事項

1. Reddit / StockTwits 無 2026-12 的直接資料，零售情緒需在可連線環境重新檢查。
2. yf recommendations 無逐筆評等升降紀錄，近期升降評僅能依網路來源判斷，未經驗證。
3. 現價差異: 快取 245.68 USD 與網路 257.75 USD (2026-12-03) 不一致，目標價距離需以即時報價重算。
4. 財報日 2026-12-17 僅來自網路來源，需與公司公告核對。
5. 機構持股 institutionsPercentHeld 超過 100%，屬資料品質問題。

SENTIMENT REPORT COMPLETE
