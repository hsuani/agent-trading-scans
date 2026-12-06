# Sentiment — ASML as of 2026-12-07

資料說明：yf 工具回傳皆來自 repo cache（沙箱封鎖即時主機，屬預期行為）。`recommendations` 與 `rec_summary` 回傳內容完全相同，因此沒有可用的歷史評等變動序列。`insider` 回傳空陣列。Reddit / StockTwits 於本環境無法直接存取，零售情緒改以 WebSearch 取得，且搜尋結果多為 2025 年底至 2026 年初的內容，找不到 2026 年 12 月的直接資料。

## Analyst consensus

41 家分析師：7 strong buy / 31 buy / 2 hold / 1 sell / 0 strong sell（買進合計 38 家，約 93%）。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 目前 (0m) | 7 | 31 | 2 | 1 | 0 |
| -1m | 7 | 31 | 2 | 1 | 0 |
| -2m | 7 | 31 | 2 | 1 | 0 |
| -3m | 7 | 31 | 3 | 1 | 0 |

近三個月趨勢：買進家數不變，hold 由 3 減為 2，總家數由 42 減為 41。變化幅度小，符合「一家 hold 轉出或被移除」，無法從 cache 判定是升評還是剔除覆蓋。

近期評等變動（WebSearch，日期多不明，未經核實）：
- Arete：據稱由 hold 升為 buy，目標價 879 歐元。來源日期互相矛盾，不列入定論。
- Jefferies：Hold（由 Buy 下調），目標價 690 歐元，認為 2026 年晶圓廠設備（WFE）將年減 1%。
- Barclays：Equal Weight（由 Overweight 下調），目標價由 770 降至 650 歐元。
- UBS：Buy（由 Neutral 上調），目標價 750 歐元。
- Santander：Underperform（由 Outperform 下調），目標價 850 歐元。
- Bernstein：Hold，目標價 800 歐元（2025 年 12 月資料）。

注意：上述個別券商的 hold / sell 評等，與 rec_summary 顯示的「2 hold / 1 sell」存在落差。可能原因是 cache 聚合資料落後，或搜尋到的券商評等日期較舊。兩者無法在本次調查中對齊，需以後續資料再確認。

## Retail social

- Reddit：WebSearch 未找到 2026 年 r/wallstreetbets 或 r/stocks 上有關 ASML 的近期串文。唯一相關結果是一篇 Finviz 文章，把 ASML 列為 Reddit 熱議股之一，日期不明。提及量無法與常態比較，此項標記為資料不足。
- StockTwits / X：StockTwits 相關報導形容零售情緒曾「極度看多」，並提及單週訊息量大增，但報導日期不明。X 端未取得可用資料。
- 第三方情緒指數：AltIndex 給出 ASML 看多分數 76/100（NLP 彙整 Reddit、StockTwits 等），並表示較 30 日均值轉弱。這是聚合站資料，日期與方法不透明，僅作參考。
- Seeking Alpha 留言（2026 年 2 月）：爭論估值偏高，並指出某分析師反覆給出 Sell，但股價卻持續上漲，留言反映多空分歧。

零售語氣：整體偏多（bullish-leaning），信心低。原因是缺乏 2026 年 12 月的直接樣本，而且可取得的來源多屬聚合或過期內容。

主要主題：
1. AI 需求與 EUV 訂單能見度，是看多主軸。
2. 估值偏高，是主要質疑點。
3. 2026 年 WFE 成長預期分歧（Jefferies / Barclays 偏保守，其他機構偏樂觀），是爭議焦點。
4. 地緣政治與出口管制風險，見於 simplywall.st 等敘事內容。

## Insider activity

Net 6mo：無資料（`insider` 回傳空陣列）。
- 結構性解讀：ASML 為荷蘭上市公司，並以 foreign private issuer 身分揭露。依美國 Section 16 規定，此類發行人通常不需要提交 Form 4，因此 yf 無 insider 交易不代表內部人沒有交易，也不代表真的零交易。
- `insidersPercentHeld` 約 0.009%，內部人持股比例極低，信號權重有限。
- Notable：無可用交易紀錄。若需要內部人信號，需改用荷蘭 AFM 或公司公告來源。

## Institutional flow

機構持股合計約 19.96%，機構家數 2,996。以下為 2026-09-30 的 13F 持股變化（即第三季）。

| 機構 | 持股比例 | 股數（M） | 持股市值（USD B） | 季度股數變化 |
|---|---|---|---|---|
| FMR, LLC | 1.54% | 5.98 | 7.92 | +9.2% |
| Fisher Asset Management | 1.25% | 4.84 | 6.40 | +2.1% |
| Capital World Investors | 0.88% | 3.43 | 4.53 | -8.1% |
| Invesco | 0.72% | 2.79 | 3.69 | -11.1% |
| State Farm | 0.71% | 2.74 | 3.63 | -0.5% |
| Capital International | 0.61% | 2.38 | 3.15 | -2.5% |
| Van Eck | 0.59% | 2.29 | 3.03 | -6.9% |
| JPMorgan Chase | 0.54% | 2.10 | 2.78 | -12.2% |
| T. Rowe Price | 0.52% | 2.03 | 2.69 | +5.1% |
| Morgan Stanley | 0.46% | 1.80 | 2.38 | +0.6% |

流向判讀：前十大持股中 4 家增持、6 家減持。依股數粗算，前十大合計淨減少約 47 萬股，佔流通股約 0.12%，幅度很小。增持主力為 FMR（約 +50 萬股），減持主力為 Invesco、JPMorgan、Capital World（合計約 -94 萬股）。整體方向為中性偏弱，沒有明顯的集中撤出或進場。

## Net sentiment score

- 分析師面：偏多（38/41 買進，hold 2、sell 1）。
- 內部人面：無資料，中性，且結構上不宜作為信號。
- 機構面：小幅淨減、結構中性。
- 零售面：偏多，但資料弱、信心低。

Composite：**bullish（信心中低）**。主要依據為分析師高度一致偏多，零售語氣輔助但證據薄弱，機構流向中性。

Divergence flag：**no**。分析師與零售同向偏多。需注意的反向訊號是部分券商的 hold / underperform 評等（Jefferies、Barclays、Santander）與 rec_summary 不一致，這點屬於資料一致性問題，而非市場分歧。

資料缺口與後續建議：
1. `recommendations` 未回傳歷史評等變動，需要另取時間序列以確認近期升降評。
2. `insider` 為空，且 ASML 結構上不適用 Form 4，需改用 AFM 或公司公告。
3. 零售情緒缺 2026 年 12 月的直接樣本，需在可用時補取 StockTwits 或 Reddit 原始資料。
4. 個別券商評等日期不明，需以券商公告或財經新聞核實。

SENTIMENT REPORT COMPLETE
