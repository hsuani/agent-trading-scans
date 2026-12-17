# Sentiment — ZS as of 2026-12-18

資料說明: Reddit 與 StockTwits 代理端封鎖 (403), 未重試, 社群面僅以 WebSearch 間接資料替代。所有 yf 資料日期不晚於 2026-12-18。第三方網頁摘要日期多不明確, 下文已標註。

## Analyst consensus

yf rec_summary (主要來源, USD 不適用, 家數):

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|------|-----------|-----|------|------|-------------|------|
| 當月 (0m) | 3 | 16 | 24 | 0 | 0 | 43 |
| 前 1 個月 (-1m) | 4 | 17 | 22 | 0 | 0 | 43 |
| 前 2 個月 (-2m) | 7 | 29 | 11 | 0 | 0 | 47 |
| 前 3 個月 (-3m) | 7 | 29 | 10 | 0 | 0 | 46 |

- 當前分布: 19 buy 類 (Strong Buy + Buy) / 24 hold / 0 sell, Buy 類占比約 44%。
- 趨勢: 相較 2 個月前, Buy 類由 36 家降至 19 家, Hold 由 11 家升至 24 家。分析師評級正在明顯降溫, 但尚未出現 Sell 評等。
- 近期評等變動 (WebSearch 摘要, 日期多為推估, 需與券商原文核對):
  - Morgan Stanley: 4 月降為 Equal Weight; 目標價由 $155 降至 $145 (日期不明)。
  - BTIG: 由 Buy 降為 Neutral, 並移除目標價。
  - Evercore ISI: 5/27 降為 In-Line, 目標價由 $225 降至 $155。
  - Guggenheim: 由 Neutral 升為 Buy, 目標價 $214 (摘要標示 2026/06/01 前後)。
  - B. Riley: 升為 Buy, 目標價由 $275 降至 $225。
  - Bernstein: 2 月升為 Outperform, 目標價 $228。
  - Barclays: 8/25 目標價由 $170 升至 $192。
  - Mizuho: 2 月目標價由 $310 降至 $265, 維持 Outperform。
- 目標價共識: 第三方頁面給出的平均目標價分歧大 (約 $191.7 至 $212), 來源日期不一致, 不採用為單一數字。
- 注意: `yf recommendations` 只回傳上述四期彙總, 無逐家評等歷史, 故逐家升降級僅能靠 WebSearch 補充。

## Retail social

- Reddit: DATA_UNAVAILABLE (代理封鎖, 未重試)。WebSearch 找不到近期 r/wallstreetbets 或 r/stocks 的 ZS 主題帖。AltIndex 第三方頁面估計每日約 2 則提及 (量低, 日期不明), 並提到 Reddit 情緒分數有兩個互相矛盾的數字 (73/100 Neutral 與 85/100 Bullish), 來源不同, 不可直接比較。
- StockTwits: DATA_UNAVAILABLE (代理封鎖, 未重試)。WebSearch 摘要顯示過去的 StockTwits 頁面為 "Neutral Sentiment", 日期不明。另有幾篇 StockTwits 新聞摘要描述財報後散戶出現 "buy the dip" 與 "beat-and-raise" 的反應, 但文章日期多在 2025 年, 不代表 2026-12 的情緒。
- X: 未取得可用的 2026-12 近期貼文摘要。
- 整體聲量: 低於同業 (摘要引用 AltIndex 說明 ZS 社群提及量少於 Cloudflare), 且聲量集中在財報前後。以 2026-12 而言無法確認 spike。
- 主要主題 (依 WebSearch 摘要, 歷史性質):
  - 財報後的大幅波動與 "overreaction" 論點: 散戶傾向認為股價下跌過度。
  - AI 安全與 zero trust 作為長期成長驅動, 但 AI 威脅也被視為傳統業務風險。
  - 估值: 股價自高點大幅回落後, 多數評論認為估值已反映部分利空。
  - 代表性散戶觀點 (引述 ≤15 字, 日期不明): 「buy the dip」類型的逢低買進論調。
- 散戶傾向: 中性偏混合, 信心低 (樣本以歷史頁面為主)。

## Insider activity

window: 2026-06-18 至 2026-12-18 (yf insider, 共 18 筆公開市場賣出, 0 筆公開市場買進)

- Net 6mo: $0.00M 買進, $13.28M 賣出 (USD M)。淨額 −$13.28M。
- 依職位: CEO (Jagtar Singh Chaudhry) 賣出約 $0.55M (2026-09-16 一筆); CFO (Kevin E. Rubin) 賣出約 $2.03M (6/25, 7/27, 8/25, 9/16, 9/25, 10/26, 11/25 多筆)。
- 最大單筆: Adam Geller (Officer) 2026-10-12 賣出 25,000 股, 約 $5.65M, 價格 $225.00–235.95 (同日另有 derivative conversion 紀錄)。
- 其他值得注意: Robert S. Schlossman (Officer) 2026-09-21 賣出約 $1.08M; Michael J. Rich (Officer) 2026-09-16 賣出約 $0.79M。Director James Alexander Beer 有小額定期性賣出。
- 解讀: 6 個月內無任何公開市場買進, 賣出集中在 9 月 (股價約 $192) 與 10 月 (約 $225–262) 區間。賣出多為高階主管, 常見於 RSU 歸屬後的出售, 單獨看不必然代表看壞, 但「零買進」本身是偏空訊號。
- 最近一筆紀錄: 2026-11-25 CFO Rubin 賣出 514 股, 價格 $215.65–229.88。資料截止 2026-12-18, 之後未知。

## Ownership shifts

- insidersPercentHeld: 34.5% (yf major_holders, 單一快照)
- institutionsPercentHeld: 54.8%; institutionsFloatPercentHeld: 83.6%
- institutionsCount: 1,291
- 趨勢: yf 只提供單一快照, 無法判斷機構持股的季度變化。insiderPercentHeld 數字偏高, 可能包含 10% 以上大股東 (例如 Ajay Mangal 於 2025 年有大額賣出紀錄), 需以 SEC 13F/13D 核對。

## Net sentiment score

- 分析師面: 中性偏弱。Buy 類由 36 降至 19, Hold 升至 24, 無 Sell。
- 內部人面: 偏空。6 個月零買進、約 $13.3M 賣出。
- 散戶面: 中性, 信心低 (Reddit/StockTwits 無法取得近期資料, WebSearch 樣本不足)。
- 綜合: 中性偏空 (neutral-to-bearish), 信心 低-中。主要依據為分析師評級降溫與內部人零買進。

Divergence flag: 否 (低信心)。
- 分析師傾向為中性偏弱, 散戶傾向為中性, 兩者方向大致一致 (都不偏多), 不構成明顯反向。
- 若後續取得 2026-12 的 Reddit/StockTwits 實際資料而顯示明顯偏多, 則需重新評估是否出現分歧。

## 資料缺口與注意事項

- Reddit / StockTwits: DATA_UNAVAILABLE (代理封鎖)。
- 逐家評等歷史: DATA_UNAVAILABLE 於 yf (只有彙總); 僅能由 WebSearch 摘要補充, 日期多不可靠。
- 股價基準: 本報告未取得 2026-12-18 的收盤價。WebSearch 摘要中的目標價隱含股價 (約 $127) 與 2026 年 9–11 月內部人成交價 ($190–260) 明顯衝突, 判斷為舊頁面快照, 不作為估值依據。
- yf 的 Yahoo 端點 (query1/query2/fc) 被代理 403, 但本地快取仍有回傳, 本報告使用快取資料。

SENTIMENT REPORT COMPLETE
