# Sentiment — SMCI as of 2026-12-03

**注意事項**
- 今日實際日期為 2026-12-02，DATE 為 2026-12-03，屬未來日期。本報告所用最新資料為 2026 年 11 月中旬前之紀錄，12-03 當日資料無法驗證。
- Reddit（r/wallstreetbets、r/stocks）WebFetch 被拒，無法取得討論串。StockTwits 網域解析失敗（ENOTFOUND）。兩者皆已 soft-fail，零樣本。
- yf 工具的 Cookie/crumb 取得失敗，但數據仍回傳，判定為可用。

## Analyst consensus

截至 0m 期間（yf rec_summary，共 18 位分析師）：**4 buy**（strongBuy 2 + buy 2）/ **11 hold** / **3 sell**（sell 2 + strongSell 1）。

- 近兩期趨勢：-2m 買方（strongBuy + buy）為 5 位，目前為 4 位，減少 1 位；賣方 3 位與持有 11 位未變。整體為小幅轉向保守，但仍屬中性偏持有。
- 近期評等與目標價（網路搜尋摘要，僅供參考，非 yf 原始數據）：
  - Citigroup：Neutral，目標價 $39 → $45（2026-10-08 所載）。
  - Mizuho：Neutral，目標價 $35 → $43（2026-10-06 所載）。另一筆摘要稱 Mizuho 曾調至 $44，日期不明。
  - GF Securities：升至 Buy，目標價 $48（日期不明）。
  - Wedbush：Neutral，目標價由 $24 升至 $40（日期不明）。
  - TipRanks 彙整：Hold 共識（3 Buy / 4 Hold / 2 Sell），與 yf 數字不一致，時點不同。
- 目標價資料日期混雜，且彼此不完全一致，應視為快照而非統一的 12 月共識。

## Retail social

- **Reddit**：無法取得（WebFetch 被拒）。無法評估討論量與多空傾向。
- **StockTwits / X**：StockTwits API 無法連線。改以新聞標題代理：StockTwits 相關報導標題為「Retail Traders Stay Bullish Even As Analyst Flags Growth Doubts」與「Retail Turns Bullish」，日期未註明，多為 Q4 財報不如預期前後的報導。散戶情緒偏多的描述來源有限，可信度低。
- **討論量**：無法量化，無法與常態比較。
- **多空傾向**：無法直接測量。依現有代理訊號判定為「偏多但證據薄弱」。
- **主要主題**（依新聞標題推測）：AI 伺服器需求與成長、Q4 財報不如預期、與同業競爭壓力、股價大幅波動後的估值爭議。

## Insider activity

yf insider 紀錄未標示交易代碼（買入、賣出、授予、稅務代扣等），多數筆數無金額，因此無法可靠判定買賣方向。

- **近 6 個月（2026-06-03 至 12-03）有金額紀錄**：
  - 2026-09-04：CEO Charles Liang 與 10% 以上持股人 Sara Liu（間接持有，同一筆 200,000 股）約 $7.72M。方向未標示，無法判定為買或賣。
  - 2026-11-06：董事 Scott Angel 約 $0.05M（1,715 股）。方向未標示。
- **近 6 個月無金額紀錄**：2026-11-17 有六位高階與董事同日交易（Kenneth Cheung、Charles Liang、Sara Liu、Jin Xiao、Vikranth Malyala、Matthew Thauberger，合計約 29,500 股）；2026-08-17 與 2026-02-17 亦有多人同日交易。同日多人、股數小且接近的模式，較像定期授予或稅務代扣，而非公開市場買賣。此為推測，未經證實。
- **淨額**：無法計算。可確認有金額的僅 $7.72M 與 $0.05M，方向未知，不得直接相加為淨買或淨賣。
- **角色面**：CEO Charles Liang 與 CFO David Weigand 有多筆紀錄；董事 Tuan Sherman、Kao George 等在 2025 年亦有紀錄。整體無法識別明確的公開市場買入或賣出訊號。

## Ownership shifts

- 內部人持股 12.62%，機構持股 67.84%（流通股占比 77.63%），機構家數 1,257。
- 僅為單一時點快照，無法計算機構集中度趨勢。

## Net sentiment score

- **分析師面**：中性偏持有（4 買 / 11 持有 / 3 賣，近期買方減少 1 位）。
- **散戶面**：無法可靠測量，僅有低可信度的偏多新聞代理。
- **內部人面**：方向不明，無法判定。
- **綜合**：**中性（信心：低）**。主要缺口為 Reddit 與 StockTwits 無資料，以及 insider 交易方向未標示。

**Divergence flag：否（無法判定）**。散戶傾向缺乏可靠量測，不能確認與分析師傾向相反。

## Sources
- [Benzinga SMCI sentiment](https://www.benzinga.com/quote/SMCI/sentiment)
- [Stocktwits: Super Micro rally, retail traders stay bullish](https://stocktwits.com/news-articles/markets/equity/super-micro-rally-retail-traders-stay-bullish-even-as-analyst-flags-growth-doubt/chmOSinRR4W)
- [Stocktwits: Wall Street split on Super Micro as Q4 misses](https://stocktwits.com/news-articles/markets/equity/wall-street-split-on-super-micro-as-q4-misses-expectations/chrS3PCRd5V)
- [Yahoo Finance: Mizuho maintains Neutral on SMCI](https://finance.yahoo.com/markets/stocks/articles/mizuho-maintains-neutral-rating-super-195742002.html)
- [Yahoo Finance: Wall Street revamps SMCI price target after earnings](https://finance.yahoo.com/markets/stocks/articles/wall-street-revamps-super-micro-130532723.html)
- [Barchart: Super Micro stock, Wall Street bullish or bearish](https://www.barchart.com/story/news/3632735/super-micro-computer-stock-is-wall-street-bullish-or-bearish)
- [TipRanks: SMCI Mizuho Hold](https://www.tipranks.com/news/smci-stock-alert-mizuho-keeps-a-hold-on-super-micro-computer-with-50-pt)

SENTIMENT REPORT COMPLETE
