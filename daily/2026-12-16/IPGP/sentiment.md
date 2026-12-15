# Sentiment — IPGP (IPG Photonics) as of 2026-12-16

注意事項:
- 晚於 2026-12-16 的資料一律視為未知，本報告未採用。
- yf 工具的 Yahoo cookie/crumb 取得失敗 (proxy 403)，數據可能來自快取，屬預期情況。
- Reddit 與 StockTwits 依指示未直接抓取 (WebFetch 禁用)，僅透過 WebSearch 取得間接資訊。

## Analyst consensus

yf `rec_summary` (0m 期): **6 buy / 2 hold / 1 sell** (9 家，其中 strong buy 2、buy 4、hold 2、strong sell 1)。過去三期 (0m、-1m、-2m) 分布完全相同，代表評等分布近期沒有變化。

評等與目標價變動 (WebSearch，來源彼此有出入，已標註):

| 日期 | 券商 | 動作 | 目標價 (USD) | 備註 |
|---|---|---|---|---|
| 2026-11-04 | Needham | Buy 維持 | 120 → 105 | 最新可確認的下修 |
| 2026-11-05 | Bernstein | Outperform 維持 | 92 | 來源對前一目標價說法不一，未確認是否為下修 |
| 2026-11-09 | Citigroup | Buy 維持 | 137 → 135 | 小幅下修 |
| 日期不明 | BofA | Underperform 維持 | 64 → 52 | 目前最悲觀的目標價，日期無法確認 |
| 2026-05-06 | Stifel | Buy 維持 | 165 → 125 | 另一來源標題寫 85，日期不明，需核對 |
| 2026-05-06 | Zacks Research | Strong-buy → Hold | — | Zacks 估值面同時下修 FY2027 EPS 2.21 → 2.11、FY2028 EPS 3.70 → 3.10 |
| 2026-05-06 | Needham | Hold → Buy | 110 | 上調評等 (與上方 11 月 Needham 為不同時點) |

- 目標價共識各家差異大: Bullstory 7 家平均 105.14 (2026-12-05 查詢)、Benzinga 9 家平均 121、MarketBeat 約 131.33、Investing.com 約 106，區間從 BofA 52 到 Raymond James 180 (2026-02-13 前後的資料)。
- 11 月 Q3 財報後的趨勢是 **目標價普遍下修、評等仍以 Buy 為主**。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**: WebSearch 未找到任何 IPGP 相關 Reddit 討論串，無法判定 tilt 或樣本。**資料缺口**。
- **StockTwits**: 兩個快照都顯示偏空。其中一個 Bearish Sentiment 讀數為 34、股價約 92.53，日期不明，較舊；另一個標示 bearish，但價格與日期都不清楚，且引用 8/4 財報日，應視為過時資料。11 月以後沒有可靠的散戶情緒讀數。
- **Benzinga 情緒頁 (日期不明)**: put/call 0.44 (標示偏多)，short interest 約 21.9% (標示偏空且上升)。這是選擇權與空方部位的資料，不是散戶貼文。
- **X / 新聞聲量**: 找到的標題包括「創下一年新低」(thecerbatgem，2026-11-17) 與 Stockchase 的「weak Chinese sales crushed the stock」。新聞主要集中在中國需求與股價走弱。
- **聲量 (定性)**: 無法量化提及次數。以 WebSearch 結果判斷，IPGP 的散戶討論量屬於 **低於一般水準**，主要是媒體與財經站的轉述。

Themes (高頻主題，依來源出現頻率排序):
1. 中國市場疲弱與電池產能擴張放緩 (Q4 指引的主因)
2. Q4 指引偏弱 (營收中點 280M 低於預期約 4.8%)
3. 股價跌破前低，逼近一年低點
4. 大股東 (Gaponstev 信託 / IP Fibre Devices) 持續賣出
5. 空方部位偏高 (short interest 約 22%)

## Insider activity

以 2026-06-16 至 2026-12-16 為 6 個月窗口，yf `insider` 的交易紀錄最晚只到 **2026-11-03**，11 月中之後無紀錄。

**Net 6mo: 買入約 USD 0.20M，賣出約 USD 23.56M，淨賣出約 USD 23.4M**。

| 人員 | 身分 | 交易 | 金額 (USD M) | 備註 |
|---|---|---|---|---|
| IP FIBRE DEVICES LTD | 10% 以上持股人 | 賣出 | 13.34 | 6 月起多次賣出，最近價格約 85–98 |
| VALENTIN GAPONTSEV TRUST I | 10% 以上持股人 | 賣出 | 9.38 | 7/21 價約 100–103；11/3 價約 75 |
| SCHERBAKOV EUGENE A | 董事、10% 以上持股人 | 賣出 | 0.55 | 6 月起小額定期賣出 |
| PEELER JOHN R | 董事 | **買入** | 0.20 | 2026-08-26，約 72.84–74.57，唯一的窗口內公開市場買入 |
| AGNES TANG | 董事 | 賣出 | 0.18 | 6/22，約 117–119 |
| LOPRESTI ANGELO P | 總法律顧問 | 賣出 | 0.11 | 6/29，約 110 |

- 窗口外的主要交易: CFO Mammen 2026-05-22 賣出約 USD 1.20M (價 119.6–120.4)。
- 2 月與 5 月的 Stock Award 屬於例行授予，不計入情緒。
- 主要賣方為 10% 以上持股人，且是持續、分批的賣出。執行長 Gitin 與 CFO 在窗口內沒有公開市場交易。

## Ownership shifts

- 內部人持股 38.96%；機構持股 79.58%；機構數 486 家。
- `institutionsFloatPercentHeld` 為 130.37%，超過 100%，屬於資料異常，不採用。
- 只有單期快照，無法判斷機構集中度的趨勢。

## Net sentiment score

- **分析師面: 偏多 (中等信心)**。6/9 為 buy，但 11 月目標價普遍下修，且 Zacks 下修 EPS 估值，動能偏弱。
- **散戶面: 偏空 (低信心)**。資料稀少且日期混雜，無法確認 11 月後的讀數。
- **內部人面: 偏空 (中等信心)**。窗口內淨賣出約 USD 23.4M，主要來自 10% 以上持股人，唯一的公開市場買入為董事小額買進。
- **綜合: 中性偏空 (信心: 低到中)**。

**Divergence flag: 是**。分析師仍以多數 Buy 為主，但散戶 (間接資料)、內部人賣出與股價走勢都偏空，兩者方向相反。這類背離通常值得留意，但本報告不提供交易建議。

## 基本面背景 (供參考)

- Q3 2026 營收 USD 287.5M，年增 14.6%；調整後 EPS 0.61，高於市場預期 0.49 (Earnings Whispers 數據)。
- Advanced Solutions 年增 33%，Industrial Solutions 年增 12%。部分利潤受一次性退款影響。
- Q4 2026 指引: 營收 USD 265M–295M，調整後 EPS 0.30–0.60，未含 Lumibird Medical 併購。
- 股價: 2026-11-17 前後創一年新低，某一快照顯示開盤 USD 60.55 (日期不明)。內部人賣出價區間由 6 月的約 120 下降到 11 月初的約 75。

SENTIMENT REPORT COMPLETE
