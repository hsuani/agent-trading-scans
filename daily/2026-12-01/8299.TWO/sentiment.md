# Sentiment — 8299.TWO (群聯 Phison Electronics) as of 2026-12-01

**資料來源狀態**
- yf: `ratings` 與 `holders` 不是有效子命令,改用 `rec_summary` / `recommendations` / `insider` / `major_holders` / `inst_holders`。`prices/yf/8299.TWO.json` 快取可用(refreshed 2026-12-01 10:14 UTC)。
- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE,WebFetch 被封鎖。
- StockTwits: DATA_UNAVAILABLE,`api.stocktwits.com` 無法解析(session 網路未放行),不再重試。
- PTT / 論壇: DATA_UNAVAILABLE,搜尋未取得任何散戶貼文內容。
- 以下散戶面僅能以新聞與媒體報導作代理,不等同於散戶情緒。

## Analyst consensus

當前 13 位分析師(yf `rec_summary`,period 0m):**Strong Buy 4 / Buy 7 / Hold 0 / Sell 2 / Strong Sell 0**。買進側 11 家(85%),賣出側 2 家,無持有。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m (當期) | 4 | 7 | 0 | 2 | 0 |
| -1m | 4 | 7 | 1 | 1 | 0 |
| -2m | 4 | 7 | 1 | 1 | 0 |
| -3m | 4 | 7 | 1 | 1 | 0 |

最近一次變動:1 家 Hold 轉為 Sell,與新聞中外資降為「減碼」吻合。

yf 目標價(快取 info):現價 1830 TWD,平均目標 2252.8 TWD(+23%),中位數 2240 TWD,最高 3300、最低 1357 TWD。

2026 年 11 月券商調整(新聞彙整):
- 外資: 由「買進」轉「減碼」,目標價 2588 → 1357 TWD(-48%),表示先前估值模型有計算錯誤,並指出第三季毛利率不如預期。
- 凱基: 目標 2900 → 2700 TWD,維持增加持股。
- 永豐: 目標 2998 → 2070 TWD,維持買進。
- 中信: 目標 2785 → 1800 TWD,維持增加持股。
- 群益: 目標 1710 → 1635 TWD,區間操作。
- 統一投顧: 評等降為中立。

**不一致處:** 統一降為中立,但 yf 當期 Hold 為 0。可能是該家未在 yf 資料源收錄或時點不同,需由上游核對。

Sources: wantrich 2026/11/11、wantrich 2026/11/09

## Retail social

- **Reddit:** DATA_UNAVAILABLE(封鎖,無樣本)。
- **StockTwits / X:** DATA_UNAVAILABLE(StockTwits 無法解析;X 搜尋未取得可用貼文)。
- **PTT / 論壇:** DATA_UNAVAILABLE(未取得可引用貼文)。
- **聲量:** 無法量化,不給聲量相對倍數。
- **媒體面代理 tilt:** 偏多但分歧。多方論點集中在 AI 推論帶動 eSSD 需求與 NAND 供需吃緊將延續數年;空方論點為 PC 市場疲軟、消費型 NAND 價格回落、以及 2027 年下半年可能供過於求的研調預測。
- **Themes(媒體):**
  1. NAND 漲價週期能否延續(多方核心)。
  2. eSSD / cSSD 占營收約 40%,毛利率是否承壓(外資降評主因)。
  3. 第三季毛利率未達預期與估值模型修正。
  4. 存貨與景氣反轉風險。
  5. 11 月 NAND 現貨價下挫約 20%,記憶體族群修正。

Sources: wantrich 2026/11/18、uanalyze 群聯 Q3 獲利

## Insider activity

- yf `insider`: 回傳空陣列(live 與快取皆空)。無法判定 6 個月淨買賣金額,**DATA_UNAVAILABLE**。
- 新聞標題提及「潘健成(執行長)去年 12 月斥逾 4 千萬元 再度加碼自家股票」,但日期不明("去年"不確定),未經 yf 驗證,僅列為未確認線索。

Source: uanalyze 潘健成加碼

## Ownership shifts

- insidersPercentHeld 15.83%,institutionsPercentHeld 20.50%,institutionsFloatPercentHeld 24.35%,institutionsCount 183。
- yf `inst_holders` 空陣列,個別機構清單 DATA_UNAVAILABLE。
- 機構持股時間序列:DATA_UNAVAILABLE,無法判定集中度趨勢。
- 流通股本增加:Ordinary Shares 2025-12-31 為 217.96M,2026-09-30 為 221.44M,約 +1.6%(小幅增發或員工配股,非大規模稀釋)。

## 數值校核

- 市值:1830 TWD × 219.44M 股 ≈ 4,016 億 TWD(yf marketCap 401.57B TWD 吻合)。
- Q3 EPS 123.51 TWD × 221.44M 股 ≈ 273.5 億 TWD 淨利;Q3 營收 860.77 億 TWD(新聞),淨利率約 32%。
- 單位:TWD 以億表示,本報告不混用 B。

## Net sentiment score

**Composite: 偏多 (bullish-leaning), 信心低。**
- 分析師面:偏多(11 買 / 2 賣 / 0 持有,平均目標高於現價約 23%),但 11 月出現外資降評與多家下修目標價,動能轉弱。
- 散戶面:DATA_UNAVAILABLE,無法評分。
- 內部人面:DATA_UNAVAILABLE(有未驗證的 CEO 加碼線索)。
- 媒體面:多空分歧,以 NAND 週期為核心。

信心低的原因:散戶與內部人資料全部缺失,評分僅依分析師與媒體。

**Divergence flag: DATA_UNAVAILABLE(無法判定)。** 因散戶資料缺失,無法確認散戶 tilt 是否與分析師相反。

SENTIMENT REPORT COMPLETE
