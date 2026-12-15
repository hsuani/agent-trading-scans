# Sentiment — 000660.KS (SK hynix) as of 2026-12-16

資料說明：yfinance live feed 部分失敗（fc.yahoo.com / query1、query2 回 403），`rec_summary`、`major_holders` 取自 live 回應，`ratings`（recommendations）、`insider`、`inst_holders` 與 `info` 以 repo cache `prices/yf/000660.KS.json`（refreshed 2026-12-15 15:44 UTC）為準。Reddit / StockTwits 依指示略過。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| Strong Buy | 12 | 近 3 個月由 11 增至 12（一家上調至 Strong Buy） |
| Buy | 28 | 近 4 期持平 |
| Hold | 1 | 持平 |
| Sell / Strong Sell | 0 / 0 | |
| 合計 | 41（rec_summary）| `info.numberOfAnalystOpinions` 為 39，兩來源計數不一致 |

- 結論：41 家中 40 家為買進評級（佔 約 98%），1 家持有，0 家賣出。
- 目標價（KRW/股，cache info）：平均 2,728,306；最高 4,300,000；最低 1,350,000。最高與最低價差約 3.2 倍，分歧度高。
- Recommendation key：`strong_buy`。
- 近期升降評等：yfinance 只提供彙總計數，無個別券商升降評明細，無法逐家列出上調與下調。外部搜尋僅找到 2026 年 7 月底的券商報告（買進、目標價 310 萬韓元維持），找不到 12 月的個別券商調整，此項資料不足。
- 市值（cache info，單位換算）：814,475,183,652,864 KRW ≈ 814.5 兆韓元（約 8,144,752 億 KRW）。一致性檢查未通過：市值除以目標價均價 2,728,306 KRW，隱含股數約 2.99 億股，與公司普通股股數（約 7 億餘股，依一般認知、未由本次工具驗證）不符，故 marketCap 與 info 其他欄位的口徑可能不一致，本段市值僅作單位標示，不作估值依據。

## Retail social

- Reddit：依指示略過（r/wallstreetbets、r/stocks 不查）。
- StockTwits：依指示略過。
- X / 新聞評論（WebSearch，非 Reddit 社群）：
  - 偏多聲音：IDC 預測全球記憶體短缺將持續至 2027 年，帶動 SK hynix 單週反彈約 20%（一則報導指 美股 SKHY 近一週漲幅）；另有分析師認為 2026 至 2028 年標準化 EPS 將近乎翻倍。
  - 偏空聲音：Goldman Sachs 預估 2028 年傳統 DRAM 價格下跌 19%；一位先前看空的韓國分析師再度警告「It will fall further」（Kyunghyang，11 月 23 日報導）。
  - 估值爭議：一則報導指股價較 12 個月盤中高點回檔約 58.7%，多方認為是低估機會，空方質疑 AI 記憶體景氣的資金面。
  - 資料可信度注意：多數英文來源報導的是美股 SKHY（ADR）而非 Korea 上市 000660，且不同來源價格口徑不一致，不宜直接換算為 000660 的走勢數字。
- 聲量（buzz volume）：無可量化的提及數，定性判斷為中等，主要集中在記憶體報價與 Micron 財報前後。
- 主要話題（Themes）：
  1. HBM 與 AI 記憶體供需（短缺延續至 2027 年是多方核心論點）
  2. 2028 年 DRAM 價格下行風險（空方核心論點）
  3. 估值：回檔後偏低，但分析師對 2027 年以後獲利的能見度有分歧
  4. 股東回饋：CEO 承諾「提高回報」，公司加倍自家股票回購（來源：TIKR 報導）
  5. 近期催化劑：Micron 於 12 月 17 日公布財報，其定價評論將是記憶體需求的首個實測；SK hynix 第四季財報預計 1 月下旬公布

- 散戶語氣：整體偏多但分歧明顯，多方與空方論述量接近，無明顯單邊情緒。

## Insider activity

Net 6mo：無法判定。live 與 cache 的 `insider` 皆回傳空陣列，無任何交易紀錄，不可視為「零交易」。

- 注意：yfinance 對韓股的內部人申報資料通常不完整。韓國的內部人與大股東持股變動應以 DART（金融監督院電子公示）為準，本次未查詢。
- `major_holders` 顯示內部人合計持股 20.85%，其中大股東（一般認為為 SK Square）占比較高，但屬持股結構而非買賣訊號。

## Ownership shifts

- 機構持股比例 40.07%（佔流通股 50.62%），機構家數 750。
- 持股趨勢：`inst_holders` 為空陣列，無法判斷近期機構集中度是增加還是減少，此項無資料。
- 結論：無法評估所有權變化方向。

## Net sentiment score

- 分析師面：偏多（強）。41 家中 40 家買進，無賣出評等。
- 新聞與散戶面：偏多但分歧（中性偏多）。多方以 HBM 短缺為主軸，空方以 2028 年 DRAM 降價為主軸。
- 內部人與機構面：無可用資料，不計入評分。
- 綜合：**偏多（bullish），信心度中低**。主要扣分來自內部人資料缺漏、機構趨勢缺漏、以及新聞來源多為美股 ADR 而非 000660 本身，無法驗證價格口徑。

Divergence flag：**部分分歧（partial）**。分析師評等為明確偏多，外部新聞與評論區中的空方聲音（Goldman 2028 年 DRAM 降價預測、看空者的「further decline」警告）與之相反，但散戶面整體並非看空，因此不算完全相反的方向性分歧。

## 來源

- yfinance cache：`/home/user/agent-trading-scans/prices/yf/000660.KS.json`
- 外部搜尋（英文）：[TIKR, SK hynix 20% weekly rebound and buyback](https://www.tikr.com/blog/sk-hynix-soars-20-in-a-week-as-memory-stocks-rebound-and-it-doubles-its-buyback)、[TIKR, IDC memory shortage through 2027](https://www.tikr.com/blog/sk-hynix-soars-8-as-idc-sees-memory-shortage-through-2027-goldman-upgrades-micron)、[IBTimes, SK hynix down nearly 60% from peak](https://www.ibtimes.com.au/sk-hynix-shares-fall-despite-record-profits-1880406)
- 外部搜尋（韓文）：2026 年 7 月底券商報告（目標價 310 萬韓元，買進）為最近一筆可確認的個別券商資料，來源為 pstatic 券商研究報告索引。

SENTIMENT REPORT COMPLETE
