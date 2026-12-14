# Sentiment — RGTI as of 2026-12-15

> 資料時效說明：yf 工具的 Yahoo 即時連線遭 proxy 403 阻擋，資料來自 `prices/yf/RGTI.json` 快取（_refreshed_at 2026-12-14 09:47 UTC，misses 為空）。價格快取值 $10.27，市值約 $3.52B（342.78M 股 × $10.27 ≈ $3.52B，已交叉核對）。Reddit / StockTwits 直接 JSON 不在本次使用範圍，改以 WebSearch 取得可見的散戶討論摘要，多數結果日期不明或屬於 2025 年，散戶部分信心偏低。本報告 as-of 日期 2026-12-15 晚於系統當日 2026-12-14，所有社群資料均為 as-of 之前的最新可得資訊。

## Analyst consensus

目前 rec_summary（0m）為 **1 Strong Buy / 8 Buy / 4 Hold / 1 Sell / 0 Strong Sell**，共 14 家；Buy 含 Strong Buy 合計 9 家，**%BUY ≈ 64%（9/14）**，Hold 29%，Sell 7%。上月（-1m）為 1 SB / 8 B / 4 H / 0 S，代表 1 個月內 Sell 評等減少 1 家，其餘不變。

- yf 的 info 欄位：recommendationKey = buy，numberOfAnalystOpinions = 13，targetMeanPrice = $18.99（相對快取價 $10.27 約 +85%）。與 rec_summary 的 14 家差 1 家，屬於不同來源的樣本數差異。
- yf `recommendations` 工具回傳內容與 rec_summary 相同，**並未提供歷史評等變動明細**，因此無法從 yf 確認逐筆升降評。
- WebSearch 可見的近期動作（日期多數未能完全核實）：
  - Wedbush 首次覆蓋，Buy，目標價 $40（Investing.com 列示日期 2026-08-03）。
  - Alliance Global 目標價由 $37 下調至 $22，維持 Buy（TIKR 報導，日期未確認）。
  - B. Riley 目標價由 $25 下調至 $23，維持 Buy（日期未確認）；另有 Fintel 記載 2026-01-22 由 Neutral 升 Buy。
  - Mizuho 目標價下調至 $27，理由為估值偏高，儘管營收成長快於預期。
- 共識目標價各來源不一：$18.99（yf info）、$26（TIKR，13 家）、$26.69（Simply Wall St），趨勢為逐步下修（TIKR 指出約一年前為 $34、去年 12 月近 $42）。

結論：分析師傾向偏多（評等面），但目標價持續下修，評等與目標價出現背離。

## Retail social

- **Reddit**：WebSearch 未取得 r/wallstreetbets 或 r/stocks 當期 threads 清單。可見內容包括一篇於 r/wallstreetbets 發表的看空論點（作者 dnr41418，由 Yahoo Finance / Finviz 轉載摘要），以及多篇日期不明的「What Reddit Is Saying」類自動生成頁面，後者可信度低，僅作參考。
  - 整體傾向：**偏空 / 分歧**。看空論點（估值過高、營收極少）被反覆引用。
  - 討論量：無法取得精確次數，定性判斷為「高於平常但非極端」。
- **StockTwits**：可見最近期的 StockTwits 文章為 Q3 財報後情緒由 bullish 轉 neutral，訊息量單日上升約 444%；另一篇報導指股價創高後情緒滑向 extremely bearish。近期即時 sentiment meter 無法由 WebSearch 取得，**標示為未取得**。
  - 情緒在 bullish 與 bearish 之間快速切換，且訊息量常見暴增，與股價波動高度同步。
- **X / 新聞聊天**：一篇報導指空方 short seller 批評（Citron）後股價下跌，但散戶反而加碼「更興奮」，顯示部分散戶採取逆勢支持立場。
- **Options 情緒**：有報導指單一散戶在股價創高後下大量 bearish 選擇權部位。

Themes（重複出現的主題）：
1. **量子時程與里程碑**：100+ qubit chiplet 系統交付延遲，為最常被引用的看空理由。
2. **估值**：Value Score F、P/B 偏高、營收基數極小，為看空論點核心。
3. **內部人賣出**：CEO / CFO / CTO 持續賣出，被散戶與分析者視為負面訊號。
4. **同業相對強弱**：IonQ 2026 營收指引約 $505–515M，遠高於 RGTI 同年估計，被拿來作比較，散戶「還有更好的量子股」論調常見。
5. **短期反彈與逆勢買進**：在 Dec 1 科技與量子股反彈中，部分散戶視為買點。

Retail tilt：**mixed，偏空**。看空論述較完整、引用率高；多頭論述集中於技術突破與量子主題熱度，但缺乏近期有力事件支撐。

## Insider activity

Window：2026-06-15 至 2026-12-15（6 個月）。

| 項目 | 數值 |
|---|---|
| 公開市場買進（Open-market purchase） | 0 筆，$0 |
| 公開市場賣出（Sale） | 7 筆，約 $4.32M |
| 選擇權 / 衍生性證券行使（Conversion，非現金買進） | 2 筆，約 $0.16M（Kulkarni 行使 $0.14M，Bertelsen 行使 $0.02M）|
| 股票獎勵（Grant） | 期間內僅 2026-06-09 董事會 grant，無金額 |
| 淨額（買 − 賣） | 約 **-$4.32M（淨賣出）** |

重要交易（均為 Ownership D，直接持有）：
- **Subodh Kulkarni（CEO）**：2026-09-09 賣出 120,000 股，@ $15.68，約 $1.88M，同日行使 150,000 股衍生性證券（@ $0.96）。
- **Ray O. Johnson（Director）**：2026-06-22 賣出 84,944 股，@ $20.55，約 $1.75M。
- **David Rivas（CTO，表內標示 Chief Operating Officer 與 Chief Technology Officer 兩種職稱）**：2026-08-20 賣出 9,038 股，@ $16.79，約 $0.15M；2026-11-20 賣出 9,277 股，@ $7.78，約 $0.07M。
- **Jeffrey Bertelsen（CFO）**：2026-09-03 賣出 25,000 股，@ $15.00，約 $0.38M；2026-08-20 與 2026-11-20 亦有小額賣出（合計約 $0.10M）。

觀察：
- 6 個月窗口內**無任何公開市場買進**。
- 最近一次大額賣出（CEO，2026-09-09，@ $15.68）價位高於目前快取價 $10.27，屬於高點減持型態；11-20 CFO / CTO 的賣出價為 $7.78–$7.79，接近目前價位區間，屬於低價位賣出。
- 窗口前（2026-06 以前）仍有 CEO 與 CTO 大額賣出，但不在本次統計範圍。
- 董事方面，Michael Clifton、Helene Sandford 等在 2025 年有多筆賣出，不在本次窗口內。

## Ownership shifts

- insidersPercentHeld：**1.68%**（內部人持股比例低）。
- institutionsPercentHeld：**50.69%**，institutionsFloatPercentHeld 51.55%，機構家數 **636**。
- 前十大機構（13F，截至 2026-09-30）合計約 104.6M 股，較前一季淨增約 2.3M 股（約 +2.2%）；10 家中 5 家加碼、4 家減碼、1 家持平。
- 主要持股變化：
  - BlackRock 27.24M 股，-4.5%（減碼）。
  - Vanguard Portfolio Management 20.51M 股，+3.1%；Vanguard Capital Management 15.00M 股，+4.0%。
  - State Street 12.82M 股，+8.4%。
  - Morgan Stanley 6.03M 股，+27.5%。
  - D.E. Shaw 4.02M 股，**-25.0%**（大幅減碼，與 WebSearch 摘要中 Q1 增持至 13.9M 股的資料需以 13F 原文核對，兩者口徑可能不同）。
  - Van Eck 3.41M 股，+80.5%。
- WebSearch 的 Fintel 摘要包括 Squarepoint 與 Creative Planning 於 2026 Q1 加碼，Quantbot 與 Simplex 減碼，且 Truist 於 2026 Q2 增持 23%（小型部位）。

機構流向判定：**略偏淨增持（top-10 +2.2%），但大型對沖基金 D.E. Shaw 減碼，方向為中性偏多，信心中等**。

## Net sentiment score

- **Analyst（評等面）**：偏多（%BUY ≈ 64%，目標價大幅高於現價）。但目標價持續下修，信心中等。
- **Retail（散戶）**：偏空至分歧，情緒快速切換，訊息量高，信心低（資料為 WebSearch 摘要，非原始貼文）。
- **Insider（內部人）**：偏空（6 個月淨賣 ≈ $4.32M，零公開買進）。
- **Institutional（機構）**：中性偏多（top-10 淨增 +2.2%，個別大戶分歧）。

**Composite：neutral（略偏空），信心：中低（low-to-medium）。**
理由：分析師評等與機構淨增持偏多，但內部人零買進與持續減持、散戶論述以看空為主、目標價下修趨勢，三者拉低綜合分數。

**Divergence flag：yes。** 分析師評等（偏多）與散戶論述（偏空）方向相反。此種背離可能反映分析師評等偏重長期量子商業化前景，而散戶更在意里程碑延遲與估值；兩者時間框架不同，本報告未驗證此解釋。此訊號僅作為情緒結構描述，不構成交易建議。

## 指標摘要表

| 指標 | 數值 | 來源 / 備註 |
|---|---|---|
| Analyst consensus % BUY | **約 64%**（9 Buy-含 Strong Buy / 14 家） | yf rec_summary 0m |
| Analyst Hold / Sell | 4 / 1 家（29% / 7%） | yf rec_summary 0m |
| 共識目標價（yf info） | $18.99（較快取現價 $10.27 約 +85%） | yf info，各來源 $18.99–$26.69 |
| 目標價趨勢 | 下修（Alliance Global 37→22，Riley 25→23，Mizuho 27） | WebSearch，日期未完全核實 |
| Insider 6mo 淨額（USD） | 約 -$4.32M（0 買進，約 $4.32M 賣出） | yf insider，窗口 2026-06-15 至 2026-12-15 |
| Institutional flow direction（USD 計） | 中性偏多；top-10 股數 +2.2%（5 增 / 4 減 / 1 平） | yf inst_holders 2026-09-30，pctChange 推算 |
| Institutional ownership | 50.69%（636 家） | yf major_holders |
| Insider ownership | 1.68% | yf major_holders |
| 市值（USD） | 約 $3.52B（342.78M 股 × $10.27） | yf info 快取，已手算核對 |
| Retail tilt | 偏空 / 分歧 | WebSearch 摘要，信心低 |
| Divergence flag | yes（評等偏多 vs 散戶偏空） | 本報告判定 |
| 綜合情緒 | neutral，略偏空，信心中低 | 本報告判定 |

SENTIMENT REPORT COMPLETE
