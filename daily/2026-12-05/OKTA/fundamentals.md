# Fundamentals — OKTA as of 2026-12-05

## Executive summary
Okta (OKTA, Nasdaq) 已從 FY23 的大幅虧損轉為 FY26 GAAP 淨利 235M 美元、FCF 863M 美元的獲利結構，財務體質穩健（最新季淨現金約 2.25B 美元、總債務約 53M 美元）。獲利品質仍有疑慮：GAAP 淨利有相當部分來自利息收入（FY26 利息收入 110M 美元），營業利益率僅 5.2%，且 SBC 占營收 18.6%，扣除 SBC 後 FCF 僅約 319M 美元。估值方面，收盤價 228.41 美元對應 forward P/E 52.1x、EV/EBITDA（TTM）約 96x，已大幅反映成長預期；分析師平均目標價 224.83 美元幾乎等於現價，估值吸引力偏低。

資料時點說明：所有工具資料時間戳皆不晚於 2026-12-05（最新收盤為 2026-12-04）。快取資料標記 `source: cache`，屬本環境正常情況，非錯誤。

## Revenue & profitability

**營收成長**（單位：USD，M = 百萬美元，B = 十億美元）

| 財年 (FYE 1/31) | 營收 | YoY |
|---|---|---|
| FY23 | 1.858B | n/a |
| FY24 | 2.263B | +21.8% |
| FY25 | 2.610B | +15.3% |
| FY26 | 2.919B | +11.8% |

- 3 年 CAGR（FY23 至 FY26）為 **16.3%**，但成長率逐年放緩（21.8% → 15.3% → 11.8%）。
- 季度營收序列（2025-04 季缺漏）：2025-07 季 728M、2025-10 季 742M、2026-01 季 761M、2026-04 季 765M、2026-07 季 805M，逐季上升。
- 業務組成：yfinance 未提供分部資料；`longBusinessSummary` 顯示產品線涵蓋 Single Sign-on、Adaptive MFA、Universal Directory、Identity Governance（Lifecycle Management、Okta Workflows、Okta Identity Governance）、Privileged Access、Auth0 for AI Agents 等。**分部營收與各產品線占比：DATA_UNAVAILABLE**。

**獲利能力（FY 數據，GAAP 口徑）**

| 指標 | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|
| Gross margin | 70.6% | 74.3% | 76.3% | 77.4% |
| Operating margin | -42.1% | -20.3% | -2.4% | 5.2% |
| Net margin | -43.9% | -15.7% | 1.1% | 8.1% |
| FCF margin | 3.4% | 21.6% | 28.0% | 29.6% |
| SBC / 營收 | 36.4% | 30.2% | 21.6% | 18.6% |

- 毛利率持續擴張。FY26 毛利 2,258M 美元，毛利率 77.4%（info 的 TTM grossMargins 為 78.9%）。
- FY26 營業費用 2,105M 美元（R&D 639M、SG&A 1,466M），SG&A 占營收 50.2%，是獲利改善的主要空間。
- FY26 營業利益 153M 美元（yfinance 計算值；as-reported 為 149M 美元）。
- FY26 淨利 235M 美元中，利息收入 110M 美元、稅前利潤 255M 美元、所得稅僅 20M 美元（稅率 7.9%）。**GAAP 獲利的核心驅動是利息收入與低稅率，而非本業**。
- ROE：yfinance info 為 5.4%；以 FY26 淨利與平均股東權益（6,702M）粗估為 3.5%。
- ROIC：以 EBIT × (1 − 7.9%) / 平均 Invested Capital（7,306M）粗估約 **3.3%**（僅用營業利益則約 1.9%），低於一般資本成本假設，屬估算值。
- TTM 口徑不一致：info totalRevenue 為 3.165B 美元、profitMargins 11.8%、netIncomeToCommon 374M 美元；季度加總的 TTM 營收為 3.073B 美元、淨利為 296M 美元（見紅旗）。

## Cashflow & balance sheet

**現金流量（USD）**

| 指標 | FY23 | FY24 | FY25 | FY26 | TTM 季度加總 (2025-10 至 2026-07) |
|---|---|---|---|---|---|
| Operating CF | 86M | 512M | 750M | 884M | 987M |
| Free Cash Flow | 63M | 488M | 730M | 863M | 959M |
| FCF − SBC | -614M | -196M | 165M | 319M | n/a |
| FCF / NI | n/m | n/m | 26.1x | 3.67x | n/m |

- FCF margin 由 FY23 的 3.4% 提升至 FY26 的 29.6%，成長趨勢明確。
- **FCF / NI 為 3.67x（FY26），遠高於 0.9 的健康標準，但比率失真**：分母淨利受利息收入與低稅率支撐，FCF 亦受遞延收入增加與 SBC 非現金費用影響。較可信的品質指標為 FCF − SBC（FY26 約 319M 美元，占營收約 10.9%）。
- FY26 營運資金變動為 −173M 美元（應收帳款 −70M、預付 −33M、其他 −58M 等）。但遞延收入（current deferred revenue）升至 1,875M 美元，年增 10.9%，為訂閱業務的正向訊號。
- Capex 極低（FY26 為 21M 美元，占營收 0.7%），屬輕資產模式。

**資產負債表（USD）**

| 指標 | FY26 (2026-01-31) | 最新季 (2026-07) | info (最新) |
|---|---|---|---|
| Cash & ST investments | 2,553M | 2,299M | totalCash 2,251M |
| Total debt | 422M | 53M | totalDebt 51M |
| Net cash (cash − debt) | 2,131M | 2,246M | 2,200M |
| Current ratio | 1.43x | 1.53x | 1.49x |
| Debt / Equity（計算） | 6.0% | 0.8% | yfinance debtToEquity 0.721（無法與 debt 對帳，見紅旗） |
| Goodwill | 5,487M | n/a | n/a |
| Stockholders' equity | 6,999M | 6,973M | bookValue/share 39.89 |
| Tangible book value | 1,421M | n/a | n/a |
| Retained earnings | −2,567M | n/a | n/a |

- 債務大幅去化：總債務由 FY23 的 2,367M 美元降至 FY26 的 422M 美元；FY26 償還 510M 美元，2025-10 季償還 510M 美元，2026-07 季總債務僅剩 53M 美元。
- 淨現金約 2.2B 美元，相當於市值約 5.5%（以 39.96B 美元市值計算）。
- 商譽 5,487M 美元占股東權益約 78%，有形淨值僅 1,421M 美元，若發生減損將大幅侵蝕權益。
- 累積虧損（Retained earnings）仍為 −2,567M 美元，獲利尚未完全抵銷歷史虧損。

## Capital allocation & insider signal

**資本配置**
- **Buyback**：FY26 回購 73M 美元（FY24、FY25 為 0）。季度資料顯示 2026-04 季回購 248M 美元、2026-07 季回購 124M 美元，FY27 上半年合計 372M 美元。季度與年度數字的口徑可能不同，年度值可能未涵蓋全部回購。
- **股數變化**：流通股數由 FY23 的 161.3M 股增至 FY26 的 177.4M 股（CAGR +3.2%，主要為 SBC 稀釋）；2026-07 季降至 174.8M 股（較 FY26 年末 −1.4%），顯示近期回購已超過 SBC 稀釋。
- **Dividend**：無配息（dividendYield 0、payoutRatio 0），不適用 dividend coverage。
- **Debt repayment**：FY24 償還 937M 美元、FY25 償還 280M 美元、FY26 償還 510M 美元，為去槓桿主軸。
- **Capex / M&A**：Capex 極低；FY26 收購支出 56M 美元。
- **SBC**：FY26 為 544M 美元，逐年下降（FY24 684M → FY26 544M），仍是實質成本。

**內部人交易（過去 6 個月，2026-06-05 至 2026-12-05）**
- 工具回傳全部 150 筆交易，期間內 28 筆；**全部為賣出，無買入紀錄**。
- 賣出股數合計約 278,142 股，金額合計約 **42.4M 美元**（yfinance Value 加總；部分列 Value 為空，未納入）。
- 主要賣出人：
  - Brett Tighe（CFO）：145,000 股，約 20.5M 美元
  - Todd McKinnon（CEO、Co-Founder、Chairman）：117,758 股，約 19.6M 美元（含 2026-09-22 單筆 48,822 股，約 9.4M 美元）
  - Eric Kelleher（President & COO）：12,921 股，約 2.1M 美元
  - Larissa Schwartz（Senior Advisor）：2,463 股，約 0.3M 美元
- 規模：賣出金額約為市值（39.96B 美元）的 **0.11%**；內部人持股僅 0.53%（heldPercentInsiders）。
- 解讀：賣出多數為例行變現性質，但交易文字未註明是否為 10b5-1 計畫，無法確認。以金額與持股比例看，對基本面的訊號強度低。部分賣出價格區間為 182–198 美元，低於目前 228.41 美元。
- 另有 Stock Award、Conversion、Stock Gift 等非市場交易紀錄，未計入上述賣出統計。

**機構持股**
- 機構持股 96.99%（1,373 家）。BlackRock 持有 12.4%（2026-09-30 持股 20.7M 股，季增 +10.9%）；FMR 持有 7.96%（季減 −18.2%）；Vanguard 兩個實體合計約 9.5%。
- 空單：sharesShort 6.75M 股，占流通股 4.5%，short ratio 1.4 天（資料日期 2026-11-13）。

## Valuation

以現價 228.41 美元（2026-12-04 收盤，regularMarketPrice）計算；市值 39.96B 美元、EV 37.76B 美元。

| 估值指標 | 數值 | 計算基礎 |
|---|---|---|
| Trailing P/E | 137.6x | 228.41 / trailingEps 1.66 |
| Forward P/E | 52.1x | 228.41 / forwardEps 4.38 |
| Current-year P/E (FY27E) | 57.3x | 228.41 / epsCurrentYear 3.99 |
| PEG (yfinance) | 1.12 | info pegRatio |
| EV / Revenue (TTM) | 11.9x | info enterpriseToRevenue |
| EV / EBITDA (TTM, info) | 96.3x | 37.76B / 392M |
| EV / EBITDA (TTM, 季度加總) | 91.7x | 37.76B / 412M（2025-10 至 2026-07） |
| P / FCF (TTM, info) | 38.6x | 39.96B / 1.035B |
| P / FCF (TTM, 季度加總) | 41.7x | 39.96B / 959M |
| P / S (TTM) | 12.6x | info priceToSalesTrailing12Months |
| P / B | 5.7x | info priceToBook |

- **EPS 一致性核對**：FY27 季度 EPS（yfinance Reported EPS）0.91（2026-05-28）+ 1.05（2026-08-26）+ 1.04（2026-12-01）+ 下季一致預期 0.98 = 3.98，與 epsCurrentYear 3.99 吻合。上述季度 EPS 口徑未由工具明示，推測為 non-GAAP；trailingEps 1.66 則為 GAAP 基礎，兩者不宜直接比較。
- **Sector median（估計，非工具資料）**：security / identity 軟體同業的 forward P/E 約 35–45x、EV/EBITDA 約 35–50x、P/S 約 8–10x、P/FCF 約 25–35x。OKTA 各項倍數皆高於估計中位數，其中 EV/EBITDA 溢價最顯著（GAAP EBITDA 基礎偏低，倍數被放大）。
- **分析師共識**：42 位分析師，recommendationMean 1.67（Buy）；strongBuy 9、buy 24、hold 10、sell 0、strongSell 0。目標價高 250 / 中位 227.9 / 平均 224.83 / 低 177 美元。平均目標價相對現價約 −1.6%，上行空間有限。
- **價格位置**：52 週區間 62.66–244.99 美元，現價距 52 週高點 −6.8%；50 日均線 203.02、200 日均線 136.63 美元，價格位於兩條均線之上。52 週漲幅 +170%。Beta 0.702。

## Key catalysts
- **最近已公布財報（2026-12-01，FY27 Q3）**：EPS 1.04 美元，對比一致預期 0.93 美元，超預期 +11.25%。前幾季超預期幅度：FY27 Q2（2026-08-26）+8.9%、FY27 Q1（2026-05-28）+6.7%、FY26 Q4（2026-03-04）+6.3%。近 3 年（至 2024 年起）的財報皆超過一致預期。
- **下次財報**：yfinance 標示 2027-03-03（**isEarningsDateEstimate = true，為估計日期**），一致預期 EPS 0.98 美元（FY27 Q4）。FY27 財年結束日為 2027-01-31。
- **FY27 全年指引（revenue / EPS guidance）**：工具未提供，**DATA_UNAVAILABLE**。無法判定最新指引相對前次是否上修。
- **FY27 Q3 詳細財報**：季度損益表與資產負債表快取僅至 2026-07 季，2026-10 季的營收、淨利、現金流量無法直接取得，僅能由 info 聚合值間接推估，**DATA_UNAVAILABLE**。
- **分部／產品線營收**：DATA_UNAVAILABLE。
- 潛在催化劑（定性，依 longBusinessSummary）：AI agent 身分管理（Okta for AI Agents、Auth0 for AI Agents）、Identity Governance 產品擴張、持續執行的回購計畫。

## Metrics table

單位：USD（B = 十億美元，M = 百萬美元）；比率以 % 或 x 表示；股數以 M 股表示。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (FY26, USD B) | 2.919B | +11.8% | n/a（估計成長約 10–15%） | 持續成長但減速 |
| 營收 3Y CAGR (FY23–26) | 16.3% | n/a | n/a | 穩健 |
| Gross margin (FY26) | 77.4% | +1.1 pt | 約 75% | 優於中位 |
| Operating margin (FY26, GAAP) | 5.2% | +7.6 pt | 約 10–15%（non-GAAP 口徑較高） | 改善中，仍偏低 |
| Net margin (FY26, GAAP) | 8.1% | +7.0 pt | n/a | 受利息收入支撐，品質存疑 |
| FCF margin (FY26) | 29.6% | +1.6 pt | 約 25% | 優於中位 |
| FCF / NI (FY26) | 3.67x | n/m | 約 1.0x | 比率失真，參考性低 |
| FCF − SBC (FY26, USD M) | 319M | +154M | n/a | 正值，但占營收僅約 11% |
| SBC / 營收 (FY26) | 18.6% | −3.0 pt | 約 10–15% | 偏高 |
| ROE (info) | 5.4% | n/a | 約 10% | 偏低 |
| ROIC (粗估) | 約 3.3% | n/a | 約 8–10% | 低於資本成本假設 |
| Net cash (2026-07 季, USD B) | 2.25B | n/a | n/a | 強 |
| Total debt (2026-07 季, USD M) | 53M | −899M vs FY25 年末 952M | n/a | 幾乎無債 |
| Current ratio (2026-07 季) | 1.53x | n/a | 約 1.5–2.0x | 中性 |
| Debt / Equity (FY26) | 6.0% | n/a | n/a | 低槓桿 |
| Goodwill / Equity (FY26) | 約 78% | n/a | n/a | 有減損風險 |
| Shares outstanding (2026-07 季, M 股) | 174.8M | −1.4% vs FY26 年末 177.4M | n/a | 近期淨縮股 |
| Buyback (FY27 H1, USD M) | 372M | 前期為 0 | n/a | 正向 |
| Dividend yield | 0% | n/a | 約 0–1% | 不適用 |
| Insider net sale (6M, USD M) | 42.4M（全為賣出） | n/a | n/a | 占市值 0.11%，訊號弱 |
| Insider ownership | 0.53% | n/a | n/a | 持股低 |
| Trailing P/E | 137.6x | n/a | 約 30–40x（估計） | 偏貴 |
| Forward P/E | 52.1x | n/a | 約 35–45x（估計） | 偏貴 |
| EV / EBITDA (TTM) | 96.3x | n/a | 約 35–50x（估計） | 明顯偏貴 |
| P / FCF (TTM) | 38.6x | n/a | 約 25–35x（估計） | 偏貴 |
| P / S (TTM) | 12.6x | n/a | 約 8–10x（估計） | 偏貴 |
| Analyst mean target vs price | −1.6% | n/a | n/a | 上行空間有限 |
| Short interest / float | 4.5% | n/a | n/a | 低 |
| Beta | 0.70 | n/a | 約 1.0–1.2（估計） | 低波動 |

## Red flags
- **GAAP 獲利品質**：FY26 淨利 235M 美元中，利息收入 110M 美元約占 47%；營業利益僅 153M 美元，營業利益率 5.2%，本業獲利薄。
- **SBC 負擔重**：SBC 544M 美元，占營收 18.6%；扣除 SBC 後 FCF 僅約 319M 美元。
- **估值極高**：forward P/E 52.1x、EV/EBITDA 約 96x，市場定價已反映相當的成長與利潤擴張假設；分析師平均目標價 224.83 美元低於現價。
- **商譽占權益約 78%**：有形淨值僅 1,421M 美元，若未來收購表現不佳可能出現減損。
- **資料一致性問題**：
  - info.totalRevenue（3.165B）與季度加總 TTM（3.073B）差約 92M 美元。推測 info 可能已含 2026-10 季（FY27 Q3）營收，但季度表未收錄，無法驗證。
  - info.netIncomeToCommon（374M）與季度加總淨利（296M）不一致；trailingEps 1.66 乘以約 175M 股約為 290M 美元，較接近季度加總值。
  - yfinance debtToEquity 0.721 與 info totalDebt 51M 美元、股東權益約 7.0B 美元（比率約 0.7%）無法對帳。本報告採計算值 6.0%（FY26）與 0.8%（2026-07 季）。
  - marketCap 39.96B 美元對應 impliedSharesOutstanding 175.0M 股，而 sharesOutstanding 為 167.3M 股；若以 167.3M 股計算市值約為 38.2B 美元。本報告採用 yfinance marketCap 39.96B 美元。
- **EPS 口徑混用**：季度與 forward EPS 為非 GAAP 口徑，trailingEps 為 GAAP，直接比較 P/E 會有偏差。
- **內部人持續變現**：6 個月內 CEO、CFO、COO 均有賣出，雖金額占市值比重很小，但全部為賣出、無買入。
- **缺失資料**：FY27 全年指引、FY27 Q3 詳細財報、分部營收、sector median 實際數據（以上為 DATA_UNAVAILABLE 或估計值）。
- **財報日期為估計**：下次財報日 2027-03-03 為 yfinance 估計值，實際日期需以公司公告為準。
- **工具限制**：pipeline/tools/yf.py 未提供 `ratings`、`holders` 指令（對應為 `rec_summary`、`major_holders`、`inst_holders`），本報告已改用可用指令。

FUNDAMENTALS REPORT COMPLETE
