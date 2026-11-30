# Fundamentals — IBM as of 2026-12-01

## Executive summary
IBM 財務體質穩健但成長緩慢：TTM 營收 $69.9B、營業利益率 18.3%、TTM FCF $14.0B（FCF/NI 1.25，高於 0.9 健康線），但 Q3'26 營收僅年增 4.7%，且有形淨值為負（Tangible Book -$53.0B）、負債權益比 185%。估值方面，trailing P/E 20.7x、forward P/E 18.6x、EV/EBITDA 17.5x，相對資訊科技服務同業估計中位數（估計值，非工具資料）處於偏高至中性區間；分析師平均目標價 $260.52 僅較現價 $246.93 高約 5.5%，評價吸引力有限。（資料截止 2026-11-30 收盤快取價；2026-12-01 為分析基準日，未見超過基準日之財務數據。）

## Revenue & profitability

**營收趨勢（USD，B）**

| 年度 | Total Revenue | YoY | Gross Margin | Operating Margin | Net Margin |
|---|---|---|---|---|---|
| FY2022 | $60.53B | n/a | 54.0% | 13.5% | 2.7% |
| FY2023 | $61.86B | +2.2% | 55.4% | 15.2% | 12.1% |
| FY2024 | $62.75B | +1.4% | 56.7% | 16.1% | 9.6% |
| FY2025 | $67.54B | +7.6% | 58.2% | 18.5% | 15.7% |

- 3 年營收 CAGR（FY2022 → FY2025）約 3.7%。工具回傳的 FY2021 欄位為 null，無法計算 5 年 CAGR。
- 最新季度（Q3'26，2026-09-30）：營收 $17.10B，年增 +4.7%（Q3'25 為 $16.33B）；info 的 revenueGrowth 亦為 0.047，與季度數據吻合。
- TTM（Q4'25 至 Q3'26）營收 $69.87B，與 info totalRevenue $69.87B 一致。
- 毛利率 TTM 約 58.0%（gross profit $40.50B），營業利益率 TTM 18.3%（營業利益 $12.81B），淨利率 TTM 16.0%（淨利 $11.17B）。毛利率與營益率連續三年擴張，是本期最明確的正面訊號。
- 季度 Q3'26 diluted EPS $2.30，年增 +25%（Q3'25 $1.84）；FY2025 diluted EPS $11.17。
- ROE 34.8%（info returnOnEquity），但分母為低權益基數（股東權益 $35.5B，且 AOCI 約 -$15.0B），高 ROE 主要反映權益被壓低而非獲利超群。
- ROIC 估算約 9.6%：TTM 營業利益 $12.81B × (1 - 25.57% FY25 有效稅率) ÷ Q3'26 Invested Capital $99.35B。此為本報告自行推算值，非工具直接回傳。
- 分部營收占比：工具僅回傳 longBusinessSummary 的分部名稱（Software、Consulting、Infrastructure、Financing），無分部營收數字，分部占比為 DATA_UNAVAILABLE。

**Q4'25 盈餘品質注意**：Q4'25 淨利 $5.60B 含稅務利益（Tax Provision -$1.435B，pretax 僅 $4.14B），該季 diluted EPS $5.88 明顯被一次性稅務項目拉高。FY2025 vendor normalized income 為 $11.34B，GAAP 淨利 $10.59B。

## Cashflow & balance sheet

**現金流（USD，B）**

| 期間 | Operating CF | Capex（PPE + Intangibles） | FCF（OCF − Capex） | FCF / NI | FCF Margin |
|---|---|---|---|---|---|
| FY2023 | $13.93B | $2.37B | $12.12B | 1.62x | 19.6% |
| FY2024 | $13.45B | $2.32B | $11.76B | 1.95x | 18.7% |
| FY2025 | $13.19B | $1.74B | $11.46B | 1.08x | 17.0% |
| TTM（Q3'26） | $15.83B | $1.81B | $14.02B | 1.25x | 20.1% |

- FCF 定義說明：本表 FCF 採 OCF 減 Purchase of PPE 與 Purchase of Intangibles，與 cashflow 工具 Free Cash Flow 欄位（FY2025 $11.455B）一致。info 的 freeCashflow 為 $12.35B（vendor 定義不同），本報告以 $14.02B（自算 TTM）為主，兩者並列供參。
- FCF / NI 在 FY2025 僅 1.08x，主因 2025 年應收帳款大增（Change In Receivables -$4.28B，Q4'25 Receivables $16.51B，Q3'25 為 $11.86B），工作資本拖累 OCF。TTM 已回升至 1.25x。
- Stock-based compensation FY2025 為 $1.72B，約占 OCF 13%。

**資產負債表（Q3'26，2026-09-30，USD，B）**

| 項目 | Q3'26 | Q3'25 | 說明 |
|---|---|---|---|
| Total Debt | $67.14B | $66.57B | 含 Long Term Debt $56.80B、Current Debt $7.01B、Capital Lease $3.32B |
| Cash & Equivalents | $9.23B | $11.57B | 另有 Other ST Investments $1.83B（Q3'25 為 $3.29B） |
| Net Debt（工具值） | $54.58B | $51.55B | 工具 vendor 定義，與 Total Debt − Cash − STI 略有差異 |
| Total Assets | $155.01B | $146.31B | |
| Goodwill + Intangibles | $88.52B | $79.13B | 占總資產 57.1%，2026 年收購使其上升約 $9.4B |
| Stockholders' Equity | $35.54B | $27.91B | |
| Tangible Book Value | -$52.98B | -$51.22B | 有形淨值為負 |
| Working Capital | -$5.29B | -$2.40B | 主要因 Current Deferred Revenue $15.16B |
| Current Ratio | 0.855 | n/a | info 值；Q3'26 流動資產 $31.19B / 流動負債 $36.49B 亦為 0.855 |
| Quick Ratio | 0.681 | n/a | info 值 |
| Debt / Equity | 185.4% | n/a | info 值；Total Debt $67.14B / Total Equity（含少數股東權益）$36.21B 約 185% |

- 槓桿：TTM EBITDA 約 $16.63B（info ebitda），Net Debt / EBITDA 約 3.3x；2025 EBIT $12.26B / Interest Expense $1.94B 約 6.3x 利息保障倍數。
- 流動性偏緊但屬結構性：流動比率低於 1，主因遞延收入（客戶預付）佔流動負債大宗，非短期償債壓力之直接訊號；現金與短期投資合計 $11.06B。
- 退休金及其他退休福利負債 Q3'26 為 $8.45B（Employee Benefits）。

## Capital allocation & insider signal

**資本配置**
- 股利：每股年化股利 $6.76，殖利率 2.72%（dividendYield），payout ratio（盈餘）57.5%。TTM 現金股利支付 $6.34B，占 TTM FCF $14.02B 約 45%，股利由 FCF 覆蓋良好（FY2025 為 $6.26B / $11.46B ≈ 55%）。
- 最近股利：除息日 2026-11-10，派息日 2026-12-10（已於 vendor 日程內，屬排程值）。
- 買回：FY2025 Repurchase of Capital Stock $1.02B（FY2024 $0.65B）；2026 年前三季合計 $0.82B（Q1 $0.35B、Q2 $0.12B、Q3 $0.35B）。
- 稀釋：Ordinary Shares 由 Q3'25 的 935M 增至 Q3'26 的 945M（+1.1%）；Diluted Average Shares FY2025 948.7M，Q3'26 為 954M。買回金額尚不足以抵銷 SBC 與股權發放造成的稀釋。
- 併購：FY2025 Purchase of Business $8.30B；2026 前三季 Purchase of Business 合計約 $11.36B（Q1 $10.47B，主要由 Q1'26 Issuance of Debt $7.44B 支應），Goodwill 由 Q4'25 的 $67.72B 升至 Q3'26 的 $74.92B。工具未具名收購標的，此點為資本配置的主要變化。
- 資本支出：Capex（PPE）FY2023 $1.25B、FY2024 $1.05B、FY2025 $1.09B，維持約占營收 1.6% 的輕資產水準；Capex 趨勢平穩。

**內部人交易（最近 6 個月，2026-06-01 至 2026-11-30）**
- 公開市場賣出：2026-08-26，THOMAS ROBERT DAVID（Officer），賣出 25,000 股，@ $230.32，金額約 $5.76M。
- 公開市場買入：6 個月內無紀錄。
- 其他：2026-06-04 FEHRING NICOLAS A. 贈與 400 股（0 價）；2026-07-01 ROBINSON ANNE 7,295 股（Text 欄位空白，性質未明，可能為股權歸屬，DATA_UNAVAILABLE 為確切交易類型）。
- 淨額：約 -$5.8M（僅賣出）。占市值 $233.38B 約 0.0025%，規模極小；insider 持股占比 0.16%（heldPercentInsiders）。
- 6 個月窗口之外（僅供參考）：2026-02-25 兩位董事小額買入（HOWARD MICHELLE J. 50 股、MIEBACH MICHAEL 434 股，合計約 $0.11M）；2026-01-30 FARR DAVID N 董事買入 1,000 股 @ $304.00（約 $0.30M）。2025-03-03 THOMAS 賣出 26,543 股 @ $253.01（約 $6.7M）。
- 解讀：內部人近期以小額賣出為主，屬例行性質；買入 @ $304 的董事交易價位高於現價，其 6 個月內無新增買入。整體內部人訊號中性偏弱，不構成強烈警訊。

**機構持股（Q3'26 13F）**
- 機構持股占比 64.6%（institutionsCount 4,295）。前五大：BlackRock 8.04%（-1.03% 季變動）、Vanguard Capital Management 6.52%、State Street 5.91%、Vanguard Portfolio Management 3.01%、Geode 2.53%。
- Capital World Investors 季減 -32.5%（持股 10.94M 股），為近期最顯著減持方。

## Valuation

**價格與市值（USD）**
- 現價 $246.93（info currentPrice，regularMarketTime 2026-11-30 收盤；快取來源）。日內區間 $245.55–$248.71。
- 52 週區間 $199.19–$332.46；現價距 52 週高點 -25.7%、距低點 +24.0%。52 週漲跌幅 -18.8%（S&P 500 同期 +7.1%）。
- 50 日均線 $237.10，200 日均線 $243.97，現價位於兩者之上。Beta 0.764。
- 市值 $233.38B，企業價值 EV $291.22B。流通股數 945.1M。

**估值倍數**

| 指標 | IBM 數值 | 計算依據 | 同業中位數（估計，非工具資料） |
|---|---|---|---|
| Trailing P/E | 20.7x | info trailingPE（EPS $11.94） | ~22x（估計） |
| Forward P/E | 18.6x | info forwardPE（forwardEps $13.24） | ~18x（估計） |
| EV/EBITDA | 17.5x | info enterpriseToEbitda | ~14x（估計） |
| P/FCF | 16.6x | 市值 $233.38B ÷ TTM FCF $14.02B | ~18x（估計） |
| P/S | 3.3x | info priceToSalesTrailing12Months | ~2.5x（估計） |
| P/B | 6.6x | info priceToBook（Book Value $37.60） | n/a（有形淨值為負，P/B 參考性低） |
| PEG | 0.82 | info pegRatio | n/a |

- 預估 EPS 成長：forward EPS $13.24 相對 trailing $11.94 約 +10.9%；EPS 季度年增 Q3'26 為 +25%。
- 分析師共 24 家：recommendationKey = buy（mean 2.23，1 為強買到 5 為強賣）；strongBuy 3、buy 10、hold 11、sell 1、strongSell 1。
- 目標價：平均 $260.52（+5.5%）、中位數 $267.00（+8.1%）、最高 $300.00（+21.5%）、最低 $174.00（-29.5%）。
- 結論：估值不算便宜，forward P/E 與 EV/EBITDA 位於高於估計同業中位數的區間，但低於 IBM 過去高點估值；未來一年上行空間主要依賴盈餘成長兌現。

## Key catalysts
- 下次財報：2027-01-27（Q4 / FY2026 財報，vendor 標示為 isEarningsDateEstimate = true，屬估計日期）。Q4'26 EPS 一致預估 $4.63。
- 近期財報表現：過去 8 季中 7 季 EPS 超標，最近三季分別為 Q3'26 $2.95（超標 +2.71%）、Q2'26 $2.93（與預估持平，-0.10%）、Q1'26 $1.91（超標 +5.45%）；2025 年全年超標幅度多在 +4% 至 +12% 之間。
- FY2026 EPS 一致預估（epsCurrentYear）為 $12.42，FY2026 年底結束前需留意 Q4 能否延續超標趨勢。
- 併購整合：2026 年已完成大型收購（Goodwill 增加約 $7.2B），後續整合綜效、Software 與 Consulting 的成長率是否回升，為核心觀察點。工具未提供收購標的細節與管理層指引（guidance），相關內容為 DATA_UNAVAILABLE。
- 量子 / Qiskit 生態：工具資料僅有 longBusinessSummary 提及 Arm 合作與 AI 相關夥伴，無量子業務營收拆分；量子業務對財務之貢獻為 DATA_UNAVAILABLE，本報告不評估其營收影響。
- 股利：派息日 2026-12-10，為排程事件。

## Metrics table
單位說明：營收與獲利以 USD B 表示；內部人交易以 USD M 表示；市值與 EV 以 USD B 表示。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| Revenue（FY2025，USD B） | 67.54 | +7.6% | n/a | 營收成長穩定但偏低，3 年 CAGR 3.7% |
| Revenue TTM（USD B） | 69.87 | n/a | n/a | 與 info 一致 |
| Q3'26 Revenue YoY | 17.10（USD B） | +4.7% | n/a | 成長放緩，低於 2025 全年速率 |
| Gross Margin（TTM） | 58.0% | 2025 年 58.2%，較 2022 年 54.0% 擴張 | ~55%（估計） | 正面，毛利率持續擴張 |
| Operating Margin（TTM） | 18.3% | 2025 年 18.5%，較 2022 年 13.5% 擴張 | ~15%（估計） | 正面 |
| Net Margin（TTM） | 16.0% | FY2025 15.7% | ~10%（估計） | 正面，但 Q4'25 含稅務利益 |
| ROE | 34.8% | n/a | ~15%（估計） | 偏高，受低權益基數影響 |
| ROIC（估算） | ~9.6% | n/a | ~10%（估計） | 中性，略低於資本成本估計 |
| FCF（TTM，USD B） | 14.02 | 2025 FCF 11.46 | n/a | 正面 |
| FCF Margin（TTM） | 20.1% | 2025 17.0% | ~12%（估計） | 正面，明顯高於同業估計 |
| FCF / NI（TTM） | 1.25x | 2025 為 1.08x | ~0.9x（估計） | 健康（>0.9） |
| Current Ratio | 0.855 | n/a | ~1.2（估計） | 偏弱，但主因遞延收入結構性 |
| Debt / Equity | 185.4% | n/a | ~60%（估計） | 高槓桿，需留意 |
| Net Debt / EBITDA | ~3.3x | n/a | ~1.5x（估計） | 偏高 |
| Tangible Book Value（USD B） | -52.98 | 較 Q3'25 的 -51.22 惡化 | n/a | 紅旗 |
| Goodwill + Intangibles / Total Assets | 57.1% | Q3'25 為 54.1% | ~30%（估計） | 高，收購後減值風險上升 |
| Dividend Yield | 2.72% | 5Y 平均 3.43% | ~2.5%（估計） | 中性，目前低於 5 年平均 |
| Dividend / FCF（TTM） | 45% | FY2025 55% | n/a | 覆蓋良好 |
| Share count（Ordinary, M） | 945 | Q3'25 935（+1.1%） | n/a | 輕度稀釋 |
| Insider 6M net（USD M） | -5.8（僅賣出） | n/a | n/a | 中性偏弱，規模極小 |
| Trailing P/E | 20.7x | n/a | ~22x（估計） | 中性 |
| Forward P/E | 18.6x | n/a | ~18x（估計） | 中性偏貴 |
| EV/EBITDA | 17.5x | n/a | ~14x（估計） | 偏貴 |
| P/FCF（TTM） | 16.6x | n/a | ~18x（估計） | 合理 |
| P/S | 3.3x | n/a | ~2.5x（估計） | 偏貴 |
| Analyst mean target upside | +5.5% | n/a | n/a | 上行空間有限 |
| 52W change | -18.8% | S&P 500 +7.1% | n/a | 相對弱勢 |

## Red flags
- 有形淨值為負：Tangible Book Value -$52.98B（Q3'26），且 Goodwill + Intangibles 占總資產 57.1%，2026 年大型收購使該比率持續上升，未來若出現商譽減損將直接衝擊淨值。
- 槓桿偏高：Total Debt $67.14B、Debt/Equity 185%、Net Debt / EBITDA 約 3.3x；2026 年為收購而新增 $7.44B 負債，利息支出（FY2025 $1.94B）持續吃掉部分獲利。
- 成長放緩：Q3'26 營收年增僅 +4.7%，3 年 CAGR 3.7%；獲利能力改善主要來自毛利與費用管控，營收動能不足。
- 盈餘品質：Q4'25 淨利受稅務利益支撐（Tax Provision -$1.435B），GAAP EPS 短期數字可能高估可持續獲利；FY2025 應收帳款大增拖累 OCF。
- 股東稀釋：2025 年買回 $1.02B 低於 SBC $1.72B，流通股數仍上升 1.1%。
- 股利負擔：股利 $6.34B（TTM）占 FCF 約 45%，覆蓋尚可，但若併購持續以債務融資，股利與償債同時承壓。
- 估值與分析師態度：forward P/E 18.6x、EV/EBITDA 17.5x 偏高；分析師 11 家持有、2 家賣出；平均目標價僅較現價高 5.5%。
- 資料缺口：分部營收占比、收購標的細節、量子業務營收、管理層 guidance 均為 DATA_UNAVAILABLE；Sector median 為估計值，非工具資料。

FUNDAMENTALS REPORT COMPLETE
