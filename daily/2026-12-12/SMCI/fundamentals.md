# Fundamentals — SMCI (Super Micro Computer) as of 2026-12-12

## Executive summary
SMCI 營收爆發式成長（FY26 營收 39.06B USD，季營收 Sep-26 達 19.95B USD、YoY +297.5%），但毛利率（TTM 11.7%）與營業利益率（TTM 8.6%）偏低，且 FY26 自由現金流為 -6.97B USD（FCF/NI 約 -3.2x），主因存貨與應收帳款大幅膨脹。資產負債表仍可應付短期：Sep-26 現金 6.90B USD、淨負債 1.75B USD、流動比率 3.02，但總債務在 FY26 由 4.78B USD 升至 8.76B USD，且 FY26 股本增加 10.6%。估值表面極低（trailing P/E 4.6x、forward P/E 3.1x、P/S 0.26x），反映市場對現金轉換、融資依賴與股權稀釋的疑慮；分析師評級以 Hold 為主（11/18），平均目標價 43.6 USD 明顯高於現價 21.58 USD，兩者分歧大，需由下游研究員釐清。

資料時點說明：本報告以 2026-12-12 為 as-of。工具資料實際由快取（repo cache，cached_at 2026-12-12T11:36Z）提供，最新市場時間戳為 2026-12-11。最新已揭露財報為 2026-09-30 季（2026-11-03 公布）。Next earnings 2027-02-02 為預定日（EPS 預估 1.78），尚未實現，未作為實際數據使用。12-12 以後之資料未納入。

## Revenue & profitability

**營收趨勢（財年 FYE 6 月，USD B）**

| 年度 | 營收 | YoY | 毛利 | 營業利益 | 淨利（Net Income） |
|---|---|---|---|---|---|
| FY23（2023-06） | 7.12 | n/a | 1.28 | 0.76 | 0.64 |
| FY24（2024-06） | 14.99 | +110.4% | 2.06 | 1.21 | 1.15 |
| FY25（2025-06） | 21.97 | +46.6% | 2.43 | 1.25 | 1.05 |
| FY26（2026-06） | 39.06 | +77.8% | 4.23 | 2.77 | 2.23 |

- FY23 至 FY26 三年營收 CAGR 約 76.3%。FY26 營收較 FY25 增加約 17.1B USD，增速仍高，但 FY25 增速已自 FY24 的 110% 放緩，FY26 再度加速。
- 季度營收波動極大：Sep-25 5.02B、Dec-25 12.68B、Mar-26 10.24B、Jun-26 11.12B、Sep-26 19.95B USD。TTM 營收 53.99B USD（與 info totalRevenue 一致）。
- Sep-26 季 YoY 成長 297.5%（工具 revenueGrowth 2.975 與季度數字吻合）。

**利潤率趨勢**

| 年度 | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|
| FY23 | 18.0% | 10.7% | 9.0% |
| FY24 | 13.8% | 8.1% | 7.7% |
| FY25 | 11.1% | 5.7% | 4.8% |
| FY26 | 10.8% | 7.1% | 5.7% |
| TTM（至 Sep-26） | 11.7% | 8.6% | 6.7% |

- 毛利率自 FY23 的 18.0% 持續下滑至 FY26 的 10.8%，規模擴張與毛利率下滑同時發生，原因（價格競爭、產品組合或成本）工具資料無法確認。
- 單季毛利率波動大：Sep-25 9.3%、Dec-25 6.3%、Mar-26 9.9%、Jun-26 17.5%、Sep-26 12.7%。Jun-26 之高點無法從工具資料確認原因。
- 營業利益率 Sep-26 季為 10.4%，僅次於 Jun-26 季的 13.4%；仍略低於 FY23 全年營業利益率 10.7%。
- ROE：工具 info 為 32.4%（TTM 口徑）。以 FY26 淨利 2.23B 計算，ROE 為 15.2%（期末權益 14.48B）或 21.1%（平均權益）。兩者差距主要來自權益於 FY26 大幅擴增（股本發行 5.64B USD）。
- ROIC：FY26 NOPAT 約 2.39B（EBIT 2.98B × (1 − 稅率 19.9%)），對平均投入資本 15.02B 之 ROIC 約 15.9%，對期末投入資本 18.97B 之 ROIC 約 12.6%。

**Segment mix**：工具未提供分部營收，info 僅描述產品線（液冷/氣冷 AI 伺服器、儲存、嵌入式、機櫃級服務等）。分部營收：DATA_UNAVAILABLE。

## Cashflow & balance sheet

**現金流（USD B）**

| 年度 | 營運現金流 OCF | 資本支出 Capex | FCF | FCF 利潤率 | FCF / NI |
|---|---|---|---|---|---|
| FY23 | 0.66 | 0.04 | 0.63 | 8.8% | 0.98x |
| FY24 | -2.49 | 0.12 | -2.61 | -17.4% | -2.26x |
| FY25 | 1.66 | 0.13 | 1.53 | 7.0% | 1.46x |
| FY26 | -6.81 | 0.16 | -6.97 | -17.8% | -3.18x |
| TTM（至 Sep-26） | -6.33 | -0.17 | -6.50 | -12.0% | -1.78x |

- FY26 OCF 為負主因營運資金變動 -9.65B USD。存貨由 4.68B 增至 12.90B（+176%），應收帳款由 2.22B 增至 6.13B（+176%），應付帳款僅增加約 1.25B。
- DIO 由 FY25 的 87 天升至 FY26 的 135 天；DSO 由 37 天升至 57 天。
- Sep-26 季存貨 15.05B USD，持續上升。
- FY26 股份基礎報酬（SBC）412.1M USD，約佔營收 1.1%。
- 單季 FCF：Sep-25 -0.95B、Dec-25 -0.05B、Mar-26 -6.70B、Jun-26 +0.72B、Sep-26 -0.48B USD。FY26 季度加總與年度 FCF -6.97B 相符。
- 工具 info 的 freeCashflow 為 -8.19B USD，與季度加總 TTM -6.50B 不一致，需下游留意口徑差異。

**資產負債表（USD B）**

| 項目 | FY25（2025-06） | FY26（2026-06） | Sep-26 季 |
|---|---|---|---|
| 現金及約當現金 | 5.17 | 7.52 | 6.90 |
| 總債務 Total Debt | 4.78 | 8.76 | 8.69 |
| 淨負債（工具 Net Debt） | n/a | 1.20 | 1.75 |
| 股東權益 | 6.30 | 14.48 | 16.07 |
| 流動資產 | 12.30 | 27.73 | 約 33.42（由 Working Capital 反推） |
| 流動負債 | 2.34 | 7.16 | 11.05 |
| 流動比率 | 5.25x | 3.87x | 3.02x（info 3.024 一致） |
| 總債務 / 股東權益 | 75.8% | 60.5% | 54.1%（info debtToEquity 57.12，口徑未明） |

- 淨負債 / 正規化 EBITDA（FY26）：1.20B / 3.07B = 0.39x。Sep-26 TTM info EBITDA 4.55B，淨負債/EBITDA 約 0.38x。
- 利息保障倍數：FY26 EBIT 2.98B / 利息費用 0.19B = 15.3x；Sep-26 單季 25.6x。
- 流動負債於 Dec-25 為 15.40B USD，Sep-25 僅 2.35B，季度間跳動劇烈；Mar-26 季淨負債（工具 Net Debt）一度達 7.48B USD，隨後回落。此季度波動需下游確認債務分類與到期結構，工具未提供債務到期表。
- 資產負債表 FY26 列出 Preferred Stock Equity 4.23B USD（FY25 無此項）。info 未反映此項；此為需確認的資本結構項目。
- 有形帳面價值（FY26）10.25B USD；info bookValue 17.97 USD/股。

## Capital allocation & insider signal

**資本配置**
- 股利：無（dividendRate 為 None，殖利率 0%）。
- 買回：FY23 150M USD、FY24 0、FY25 200M、FY26 約 1M USD（微乎其微）。
- 股權發行：FY24 2.31B USD、FY26 5.64B USD，FY26 是主要融資來源之一；FY26 總融資現金流 +9.48B USD（其中債務發行 4.47B、股權發行 5.64B）。
- 股數：FY25 594.1M → FY26 656.9M（+10.6%），Sep-26 為 659.2M。股本稀釋為實質事實。
- 資本支出極低：FY26 Capex 0.16B USD，約佔營收 0.41%。資金消耗主要來自營運資金，而非資本投資。
- 資本配置判斷：近期資金主要用於支撐營運資金（存貨與應收），透過債務與股權籌資，而非回購或股利。

**內部人交易（回溯 6 個月：2026-06-12 至 2026-12-12，僅計公開市場交易）**

| 日期 | 人員 | 類型 | 股數 | 金額（USD） |
|---|---|---|---|---|
| 2026-09-04 | CEO Charles Liang（及配偶 Chiu-Chu Liu Liang 同一筆申報） | 賣出 @36.60–40.00 | 200,000 | 約 7.72M |
| 2026-11-06 | 董事 Scott Angel | 買進 @29.12 | 1,715 | 約 0.05M |

- 6 個月公開市場淨賣出約 7.67M USD，占市值（14.23B USD）約 0.05%，規模極小。同一筆 200,000 股交易在工具中同時列於 CEO 與配偶名下，已只計一次。
- 期間另有約 14.7 萬股無價格紀錄之小額申報（多筆於 2026-06-30 至 2026-11-17，合計約 147,160 股），性質（歸屬、代扣、董事股票等）工具無法確認，未計入淨買賣判斷。
- 脈絡：2026-05-26 有 CEO 與配偶之 340,000 股贈與（價格 0，不計入賣出）。2025 年 CEO 陸續以 44.56–60.00 USD 之價格賣出數筆 200,000–300,000 股，2025-07 單筆 12.0M USD。FY25 內部人賣出價格遠高於現價 21.58 USD。
- 解讀：內部人近期賣出金額低、且以 36–40 USD 區間出售；少量買進（董事）與大股東之賣出併存，未見大規模同向買進。

**機構與股權結構**（2026-09-30）
- 機構持股 67.9%（1,261 家）；內部人持股 12.6%。
- 前幾大：BlackRock 7.89%（52.0M 股）、Vanguard（兩實體合計約 10.5%）、State Street 3.77%、Two Sigma 2.79%（季增 87.9%）。

## Valuation

**估值倍數（工具 info，價格 21.58 USD，市值 14.23B USD）**

- Trailing P/E：4.55x（21.58 / trailing EPS 4.74）；Forward P/E：3.11x（forward EPS 6.95）。
- P/S（TTM）：0.26x（14.23B / TTM 營收 53.99B）。
- EV/Revenue：0.39x（info）；EV/EBITDA：4.67x（info，EV 21.24B / EBITDA 4.55B）。
- P/B：1.20x（info，價格 / 每股淨值 17.97）。以 Sep-26 權益 16.07B 計算約 0.89x。
- P/FCF：不適用（TTM FCF 為負）。
- 價格位置：現價 21.58 USD，52 週區間 19.48–51.40 USD（較高點 -58%，較低點 +11%）；50 日均線 30.79 USD（現價低 29.9%）；200 日均線 31.86 USD（現價低 32.3%）；beta 2.27。

**與同業比較**：工具未提供 sector median，全欄位以 DATA_UNAVAILABLE 處理；僅能就絕對數字判斷 P/E 與 P/S 處於低位。

**口徑差異（下游需知）**
- EV：info 之 EV 21.24B USD 高於以市值加 Sep-26 總債務、減現金計算之約 16.0B USD；差額約 5.2B USD，可能涉及 Preferred Stock Equity（FY26 為 4.23B）等項目，工具未明示，未能完全調和。以 16.0B 計算 EV/EBITDA 約 3.5x。
- EPS 與淨利：TTM 淨利約 3.66B USD（Net Income 四季合計）除以 trailing EPS 4.74 USD，隱含攤薄股數約 764M，高於基本股數 659M，可能含可轉換債券攤薄。Sep-26 季淨利 1.59B 除以季 EPS 1.81 隱含約 881M 股。攤薄口徑未能由工具完全確認。
- ROE：info 32.4% 與依財報計算之 15.2%（期末）存在明顯差異。

## Key catalysts

- **下一次財報**：2027-02-02（工具預定日，預估 EPS 1.78；為未來事件，未實現）。
- **上一次財報（2026-11-03，Sep-26 季）**：EPS 1.81 對比預估 1.23，超出 +46.6%。
- **近幾季 EPS 超預期紀錄**：Jun-26 1.70 vs 0.96（+77.6%）；Mar-26 0.84 vs 0.62（+34.5%）；Dec-25 0.69 vs 0.49（+41.4%）；Sep-25 0.35 vs 0.39（-10.1%）。
- **前瞻 EPS**：forward EPS 6.95 USD，較 trailing 4.74 USD 高約 46%，代表市場共識預期獲利續升。
- **分析師評級**（rec_summary 0m）：Strong Buy 2、Buy 2、Hold 11、Sell 2、Strong Sell 1，合計 18 筆（info 顯示 numberOfAnalystOpinions 為 15，口徑不一）。目標價 平均 43.6 / 最高 65.0 / 最低 18.0 USD。近三個月 Buy 評級由 3 降至 2，其餘評級數目未變。
- **最新指引（guidance）**：DATA_UNAVAILABLE（工具未提供管理層指引文字）。
- **新聞**：DATA_UNAVAILABLE（news 工具本次回傳空值）。
- **分部與產品轉換**：分部營收 DATA_UNAVAILABLE；info 描述之產品線包括液冷 AI 伺服器、機櫃級服務等，無量化資料。

## Metrics table

以 USD 計價，單位：營收、利潤、現金流、市值為 B（十億 USD）或 M（百萬 USD）。Sector median 工具未提供，全部標示 DATA_UNAVAILABLE。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Revenue（FY26，B USD） | 39.06 | +77.8% | DATA_UNAVAILABLE | 高成長 |
| 營收 TTM（B USD） | 53.99 | n/a（Sep-26 季 YoY +297.5%） | DATA_UNAVAILABLE | 高成長 |
| 毛利率（FY26） | 10.8% | -0.2pt（FY25 11.1%） | DATA_UNAVAILABLE | 偏弱，長期下滑 |
| 營業利益率（FY26） | 7.1% | +1.4pt（FY25 5.7%） | DATA_UNAVAILABLE | 修復中但偏低 |
| 淨利率 TTM | 6.7% | n/a | DATA_UNAVAILABLE | 偏低 |
| ROE（info TTM） | 32.4% | n/a | DATA_UNAVAILABLE | 數字高，但權益擴增 |
| ROE（FY26 期末權益計算） | 15.2% | n/a | DATA_UNAVAILABLE | 中等 |
| ROIC（FY26，平均 IC） | 15.9% | n/a | DATA_UNAVAILABLE | 尚可 |
| FCF（FY26，B USD） | -6.97 | 前年 +1.53 | DATA_UNAVAILABLE | 惡化 |
| FCF 利潤率（FY26） | -17.8% | 前年 +7.0% | DATA_UNAVAILABLE | 差 |
| FCF / NI（FY26） | -3.18x | 前年 +1.46x | >0.9 為健康 | 不健康 |
| FCF / NI（TTM） | -1.78x | n/a | >0.9 為健康 | 不健康 |
| 營運資金變動（FY26，B USD） | -9.65 | 前年 +0.16 | DATA_UNAVAILABLE | 主要現金流出來源 |
| 現金（Sep-26，B USD） | 6.90 | FY25 5.17（期末） | DATA_UNAVAILABLE | 充足但波動 |
| 總債務（Sep-26，B USD） | 8.69 | FY25 4.78（期末） | DATA_UNAVAILABLE | 上升顯著 |
| 淨負債（Sep-26，B USD） | 1.75 | n/a | DATA_UNAVAILABLE | 可控 |
| 淨負債 / EBITDA（FY26） | 0.39x | n/a | DATA_UNAVAILABLE | 可控 |
| 流動比率（Sep-26） | 3.02x | FY25 5.25x | DATA_UNAVAILABLE | 尚佳，但下降 |
| 總債務 / 股東權益（Sep-26） | 54.1%（info 57.1%） | FY25 期末 75.8% | DATA_UNAVAILABLE | 偏高，但較 FY26 期末回落 |
| 利息保障倍數（FY26） | 15.3x | n/a | DATA_UNAVAILABLE | 足夠 |
| DIO（FY26，天） | 135 | FY25 87 | DATA_UNAVAILABLE | 惡化 |
| DSO（FY26，天） | 57 | FY25 37 | DATA_UNAVAILABLE | 惡化 |
| 股數（Sep-26，M） | 659.2 | FY26 +10.6% | DATA_UNAVAILABLE | 稀釋 |
| 股權發行（FY26，B USD） | 5.64 | 前年 0.00 | DATA_UNAVAILABLE | 融資依賴 |
| 股利殖利率 | 0% | n/a | DATA_UNAVAILABLE | 無股利 |
| 6 個月內部人淨交易（USD M） | -7.67（公開市場） | n/a | DATA_UNAVAILABLE | 規模極小 |
| 市值（B USD） | 14.23 | n/a | DATA_UNAVAILABLE | 中型 |
| Trailing P/E | 4.55x | n/a | DATA_UNAVAILABLE | 表面極低 |
| Forward P/E | 3.11x | n/a | DATA_UNAVAILABLE | 表面極低 |
| P/S（TTM） | 0.26x | n/a | DATA_UNAVAILABLE | 低 |
| EV/EBITDA（info） | 4.67x | n/a | DATA_UNAVAILABLE | 低（口徑待確認） |
| P/FCF | n/a（FCF 為負） | n/a | DATA_UNAVAILABLE | 不適用 |
| P/B | 1.20x | n/a | DATA_UNAVAILABLE | 接近帳面 |
| 分析師平均目標價（USD） | 43.6（現價 +102%） | n/a | DATA_UNAVAILABLE | 分歧大 |
| Beta | 2.27 | n/a | DATA_UNAVAILABLE | 波動高 |

## Red flags
- **現金流嚴重為負**：FY26 OCF -6.81B、FCF -6.97B USD，TTM FCF -6.50B USD；FCF/NI 遠低於 0.9 健康門檻。
- **營運資金快速膨脹**：存貨 12.90B（FY26，+176%）、應收 6.13B（+176%），DIO 由 87 天升至 135 天，DSO 由 37 天升至 57 天；Sep-26 存貨續升至 15.05B USD。
- **負債與股權快速擴張**：總債務由 4.78B 升至 8.76B（FY26），季度間淨負債跳動（Mar-26 一度 7.48B）；FY26 股數增 10.6%，股權發行 5.64B USD。
- **毛利率長期下滑**：由 FY23 的 18.0% 降至 FY26 的 10.8%；單季毛利率在 6.3%–17.5% 間大幅波動，獲利品質不穩定。
- **流動負債季度大幅波動**：Dec-25 15.40B、Sep-25 2.35B、Sep-26 11.05B USD，需確認債務分類、到期與融資條款；工具無債務到期表。
- **Preferred Stock Equity 4.23B USD（FY26）**：資本結構中出現之優先股權益，info 未反映，需確認。
- **公司治理風險分數偏高**：info 欄位 overallRisk、auditRisk、boardRisk 皆為 10（數值越高風險越高），compensationRisk 與 shareholderRightsRisk 為 9。此為工具欄位，非本報告之獨立判斷。
- **內部人與高層大額賣出歷史**：2025 年 CEO 與配偶多次以 44–60 USD 價格賣出；2026-09 再以 36.6–40 USD 賣出 200,000 股。現價 21.58 USD 遠低於當時售價。
- **市場定價與分析師目標分歧**：P/E 4.6x、P/B 1.2x，但平均目標價 43.6 USD（+102%），現價低於 50 日與 200 日均線約 30%；評級以 Hold 為主，Sell 系 3 筆。
- **資料口徑不一致（需下游留意）**：info freeCashflow（-8.19B）與季度加總（-6.50B）不符；info ROE（32.4%）與財報推算（15.2%）不符；EV 21.24B 與計算值約 16.0B 不符；隱含攤薄股數（764M）與基本股數（659M）不符；分析師人數 15 與 rec_summary 合計 18 不符。
- **資料缺口**：分部營收、管理層指引、新聞、sector median 均為 DATA_UNAVAILABLE。

FUNDAMENTALS REPORT COMPLETE
