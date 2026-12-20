# Fundamentals — AMT as of 2026-12-20

> 資料說明:金額單位為 USD(B = 十億美元,M = 百萬美元)。Yahoo 年度資料截至 FY2025(2025-12-31);TTM / 季度資料截至 Q3 2026(2026-09-30,Q3 財報於 2026-10-27 公布)。股價為快取快照(cnyes 來源,cached_at 2026-12-20T11:57 UTC),現價 198.26。未發現晚於 DATE 的資料。
> 資料缺口:yfinance 無 FFO / AFFO(Nareit 定義)、無 occupancy(出租率)、無 churn、無 tenant 集中度、無 segment 營收。REIT 核心指標缺失,以下 FFO 僅為自算近似值。

## Executive summary
AMT 財務體質屬「現金流穩定、槓桿偏高、成長緩慢」:TTM 營收 11.01B USD(YoY +2.5%),TTM OCF 減 capex 得 FCF 3.96B USD,對股息覆蓋約 1.21x;但 net debt 35.7B USD、net debt / TTM normalized EBITDA 約 4.9x,普通股權益僅 3.5B USD(tangible book 為負)。估值面 trailing P/E 27.6x、EV/EBITDA 約 19–20x、P/FCF 約 23–31x,相對於 Q3 營收 YoY +2.5%、淨利 YoY -10.2% 與 forward EPS 略低於 trailing 的盈餘走勢,估值偏完整;若無 AFFO 與出租率數據,無法完成 REIT 標準的估值判斷。

## Revenue & profitability
**營收趨勢(USD B)**

| 年度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|---|---|
| FY2022 | 9.65 | n/a | 73.4% | 30.3% | 18.3% |
| FY2023 | 10.01 | +3.8% | 74.4% | 35.3% | 14.8% |
| FY2024 | 10.13 | +1.2% | 74.6% | 45.5% | 22.3% |
| FY2025 | 10.65 | +5.1% | 74.2% | 46.3% | 23.8% |
| TTM(至 Q3 2026) | 11.01 | — | — | — | — |

- 3 年 CAGR(FY2022 → FY2025):**+3.3%**。yfinance 無 FY2021 有效數據,無法做 3–5 年 CAGR,僅能給 3 年。
- 季度 YoY:Q3 2026 營收 2.785B,對比 Q3 2025 2.717B,**+2.5%**,與 info 的 revenueGrowth 0.025 一致。
- 營業利益率 FY2022 → FY2025 由 30.3% 升至 46.3%,但 FY2023 的 operating income 受資產減損與 gain/loss 影響較大,營業利益率的改善不宜直接外推。
- 淨利:FY2025 Net Income 2.53B(FY2024 2.255B),TTM 普通股淨利 3.315B(= Q4'25 0.821 + Q1'26 0.860 + Q2'26 0.868 + Q3'26 0.766)。FY2025 淨利被 H1 2025 的 gain/loss on sale of security(-0.81B)與 other income(-0.66B)壓低。
- Q3 2026 淨利 0.766B,YoY **-10.2%**;normalized EBITDA 1.757B,YoY **-2.5%**。季度 normalized income 由 Q1 0.801B、Q2 0.833B 降至 Q3 0.742B,為近兩季下滑。
- **ROE**(Yahoo 33.0%):分母為普通股權益 3.65B(FY2025),權益極薄,ROE 數字參考價值低。
- **ROIC(自算,近似)**:FY2025 營業利益 4.93B × (1 - 13.7% 稅率) ÷ invested capital 40.87B ≈ **10.4%**。
- **REIT 近似 FFO(自算,非官方)**:FY2025 淨利 2.53B + D&A 2.04B ≈ 4.57B,約 **9.86 USD / 股**(以 463.8M 股計)。此數字含無形資產攤提與非房地產項目,僅供粗估,不得作為 Nareit FFO 或 AFFO 使用。
- 出租率、租約續約、Colocation 與 DAS 分部營收:yfinance 無數據,n/a。Business summary 僅描述約 147,000 座通訊站點與美國資料中心,未給分部數字。

## Cashflow & balance sheet
**現金流(USD B)**

| 指標 | FY2025 | TTM(至 Q3 2026) | 備註 |
|---|---|---|---|
| OCF | 5.46 | 5.71 | TTM 由季度加總,與 info.operatingCashflow 5.71 一致 |
| Capex(Purchase of PPE) | 1.68 | 1.75 | 2022 為 1.87,2023 1.80,2024 1.59 |
| FCF(OCF - capex,自算) | 3.78 | 3.96 | — |
| FCF(yfinance freeCashflow) | n/a | 3.02 | **與自算值差 0.94B,需確認定義** |
| FCF margin(OCF-capex / 營收) | 35.5% | 36.0% | 以 TTM 營收 11.01 計 |
| FCF / 淨利 | 1.50 | 1.20 | 健康(>0.9) |

- FCF / NI 在 FY2025 為 1.50,TTM 為 1.20,皆高於 0.9 門檻;淨利的 GAAP 波動大於現金流。
- Stock-based comp FY2025 0.17B,非現金項目小。

**資產負債表(USD B)**

| 指標 | Q3 2026 | FY2025 | 備註 |
|---|---|---|---|
| Total debt | 45.29 | 44.96 | 2025 Q2 為 45.01,總量長期持平 |
| Cash | 1.87 | 1.48 | — |
| Net debt | 35.71 | 35.75 | — |
| Net debt / TTM normalized EBITDA | 4.9x | — | TTM EBITDA 7.32B(quarterly 加總) |
| Interest expense TTM | 1.41 | 1.36(FY) | — |
| 營業利益 / 利息 (TTM) | 3.6x | — | 5.02B ÷ 1.41B |
| Current ratio | 0.35 | 0.40 | Current liabilities 由 6.91B 升至 8.94B |
| Total equity(含 MI) | n/a | 10.36 | 其中 minority interest 6.70B |
| Common equity | 3.52 | 3.65 | — |
| Goodwill + intangibles | n/a | 26.79 | — |
| Tangible book value | n/a | -23.13 | 有形權益為負 |
| Debt / equity(Yahoo) | 463.8% | — | 以含 MI 的 total equity 計 |

- Current liabilities 在 Q3 2026 升至 8.94B(FY2025 為 6.91B),current ratio 由 0.40 降至 0.35。data 未拆出 current debt 到期細項,無法判斷是否為債務重分類或即將到期的再融資壓力,需看 10-Q。
- Net debt 自 FY2022 的 36.64B 降至 FY2025 的 35.75B,Q3 2026 為 35.71B,去槓桿速度慢;debt 規模大致持平。
- Minority interest 6.70B(FY2025),EV 計算需一併計入(Yahoo EV 141.62B 與「market cap + debt - cash」的 135.37B 差距約 6.2B,與 MI 規模相符,為推測,未經官方驗證)。

## Capital allocation & insider signal
**資本配置**

| 項目(USD B) | FY2022 | FY2023 | FY2024 | FY2025 | TTM |
|---|---|---|---|---|---|
| Dividends paid | 2.63 | 2.95 | 3.08 | 3.16 | 3.27 |
| Share buyback | 0.02 | 0 | 0 | 0.37 | 0.50(2026 YTD) |
| Capex | 1.87 | 1.80 | 1.59 | 1.68 | 1.75 |
| 股息 / FCF(OCF-capex) | 1.44x | 1.01x | 0.83x | 0.83x | 0.83x |

- 股息覆蓋:以 OCF-capex 計 FY2025 股息覆蓋 **1.20x**、TTM **1.21x**。若採用 yfinance freeCashflow 3.02B,TTM 覆蓋降至 **0.92x**(不足)。兩者差異是本報告最需確認的數據問題。
- Dividend rate 7.16 USD / 股,yield 3.65%;Yahoo payout ratio 99.6% 以 GAAP / Yahoo EPS 計,REIT 應以 AFFO 計,yfinance 無 AFFO,此數字參考價值低。
- Buyback:2026 YTD(Q1–Q3)合計 0.50B(Q1 0.176、Q2 0.027、Q3 0.300),為 FY2025 全年的 1.4 倍;流通股數由 Q2 2025 的 468M 降至 Q3 2026 的 464M。
- Capex 自 FY2022 的 1.87B 降至 FY2024 的 1.59B,FY2025 回升至 1.68B,TTM 1.75B,呈回升趨勢。

**內部人交易(6 個月:2026-06-20 至 2026-12-20,yfinance insider 資料)**
- 公開市場買入:1 筆,Kalathur Rajesh(Director)2026-08-21 買入 2,829 股,約 0.50M USD(@177.00)。
- 公開市場賣出:3 筆,合計約 1.32M USD:
  - Font Juan Hernandez(Officer)2026-10-30,592 股,約 0.11M USD(@189.63)
  - Meyer Robert Joseph Jr(Officer)2026-07-29,5,000 股,約 0.89M USD(@178.89)
  - Dowling Ruth T(General Counsel)2026-07-29,1,791 股,約 0.31M USD(@169.54–174.96)
- 淨值:**-0.82M USD**;占市值 91.9B USD 約 **0.001%**,量級極小,不具方向性訊號。
- 另有 1 筆 award(獎勵股)未計入買賣。
- 內部人持股比例 0.1%(Yahoo insidersPercentHeld 0.001)。
- 6 個月窗口外的脈絡:2026-03-04 CEO Vondran 行權(conversion at 94.71)後賣出 33,482 股,金額約 6.31M USD;COO Noel 2026-03-02 賣出約 7.87M USD。此為窗口外資料,僅作背景參考。
- 機構持股:98.0%,機構數 2,421 家;short % of float 1.65%。

## Valuation
**估值倍數(以 USD 計,價格 198.26)**

| 指標 | 數值 | 說明 |
|---|---|---|
| Market cap | 91.95B | Yahoo info;與 198.26 × 463.8M 股一致 |
| EV | 141.62B | Yahoo info |
| Trailing P/E | 27.6x | trailingEps 7.18 |
| Forward P/E | 28.3x | forwardEps 7.00(低於 trailing,分析師預期 EPS 小幅下降) |
| EV / EBITDA | 20.0x(Yahoo EBITDA 7.08B);19.4x(TTM normalized EBITDA 7.32B) | 兩種定義 |
| P / S(trailing) | 8.35x | — |
| P / FCF | 30.5x(yfinance FCF 3.02B);23.2x(OCF-capex TTM 3.96B) | 定義差異 |
| P / B | 26.2x | 普通股權益極薄,參考價值低 |
| Proxy P / FFO | 約 20x(198.26 ÷ 9.86) | 自算近似,非 Nareit FFO |
| Dividend yield | 3.65% | 年化 7.16 USD |

- 行情位置:現價 198.26 距 52 週高 202.50 約 -2.1%;距 52 週低 160.06 約 +23.9%;50 日均 186.57、200 日均 178.36,現價位於兩均線之上。
- 分析師:24 位,key 為 strong_buy,mean target 217.83(較現價 +9.9%)。此為市場共識參考,不構成本報告結論。
- 與 sector median 比較:yfinance 不提供同業中位數。下表以「估計」標示之數字屬作者依一般 REIT / 通訊塔產業慣例的粗估,非工具輸出,實際使用前需以同業資料校正。

## Key catalysts
- 下次財報:**2027-02-23**(Yahoo earnings_dates,13:00Z),EPS 一致預期 1.64。上一次財報為 2026-10-27(Q3 2026,EPS 實際 1.64 vs 預估 1.63,+0.5%)。
- 近五次財報 EPS 皆超過一致預期(2025-10 至 2026-10),但超預期幅度由 Q2 2026 的 +20.7% 收斂至 Q3 2026 的 +0.5%。注意 Yahoo EPS 序列口徑混雜(部分季度呈現 GAAP 式的 -1.47、0.25 等數字),超預期比例不宜直接比較。
- 近期指引:yfinance 無 guidance 資料,n/a。需讀取公司 Q3 2026 新聞稿與 10-Q,確認全年 AFFO / 營收指引與出租率變化。
- 分部變化:yfinance 無分部數據,n/a。資料中心(US data center)與海外(亞洲、非洲、拉美)占比及其 FX 敏感度,需另行取得。
- Q3 2026 公布後,營收仍增 2.5%,但淨利與 normalized EBITDA 雙雙下滑,為下一季需追蹤的重點。

## Metrics table
數值單位:金額 USD B;比率為 % 或 x;每股為 USD。「Sector median」欄標示「估計」者為作者粗估,非工具輸出。

| Metric | Latest | YoY | Sector median(估計) | Verdict |
|---|---|---|---|---|
| 營收 TTM(USD B) | 11.01 | +2.5%(Q3) | 約 +4–6% | 偏弱 |
| 營收 3Y CAGR(USD B) | 3.3% | — | 約 4–6% | 偏弱 |
| 毛利率 FY2025 | 74.2% | -0.4pp | 約 60–75% | 強 |
| 營業利益率 FY2025 | 46.3% | +0.8pp | 約 30–40% | 強 |
| 淨利率 FY2025 | 23.8% | +1.5pp | 約 15–25% | 中性 |
| 淨利 TTM(USD B) | 3.32 | -10.2%(Q3 單季) | — | 轉弱 |
| ROE(Yahoo) | 33.0% | — | 不具比較意義 | 不適用(權益過薄) |
| ROIC(自算) | 10.4% | — | 約 6–8% | 中性偏強 |
| FFO 近似(USD/股,自算) | 9.86 | — | 無 | 缺資料 |
| AFFO / 出租率 | n/a | n/a | — | 缺資料 |
| FCF margin(TTM,OCF-capex) | 36.0% | — | 約 25–35% | 強 |
| FCF / NI(TTM) | 1.20 | FY25 1.50 | >0.9 健康 | 健康 |
| Net debt(USD B) | 35.71 | +1.2%(對 Q3 2025 35.29) | — | 高 |
| Net debt / TTM EBITDA | 4.9x | — | 約 5–6x | 可接受 |
| 營業利益 / 利息(TTM) | 3.6x | — | 約 3–4x | 中性 |
| Current ratio | 0.35 | 由 0.40 降 | 約 0.5–1.0 | 偏低,需看到期表 |
| Debt / equity(Yahoo) | 463.8% | — | 不具比較意義 | 高槓桿 |
| Tangible BV(USD B) | -23.13 | — | — | 紅旗 |
| 股息覆蓋(OCF-capex,TTM) | 1.21x | — | 約 1.0–1.3x | 健康 |
| 股息覆蓋(yf FCF,TTM) | 0.92x | — | — | 不足,待確認 |
| Dividend yield | 3.65% | — | 約 3.5–4.5% | 中性 |
| 買回(2026 YTD,USD B) | 0.50 | 高於 FY25 全年 0.37 | — | 中性 |
| Trailing P/E | 27.6x | — | 約 35x(GAAP 因折舊而偏高) | 中性 |
| Forward P/E | 28.3x | — | 約 30x | 中性 |
| EV / EBITDA | 19.4–20.0x | — | 約 18–20x | 中性偏貴 |
| P / FCF(TTM) | 23.2–30.5x | — | 約 20x | 偏貴 |
| P / S | 8.35x | — | 約 6–8x | 偏貴 |
| 內部人 6M 淨交易(USD M) | -0.82 | — | — | 中性(量級極小) |

## Red flags
- **REIT 核心指標缺失**:yfinance 無 AFFO、無 Nareit FFO、無 occupancy、無 churn。以標準 EPS 與 P/E 評估 REIT 的結論可信度有限。
- **FCF 定義不一致**:yfinance freeCashflow 3.02B 與 OCF-capex TTM 3.96B 差 0.94B。若以前者計,股息覆蓋不足 1.0x。須確認是否扣除了其他項目(如 lease 相關或其他 investing 支出)。
- **槓桿高、權益薄**:net debt 35.7B,net debt / EBITDA 約 4.9x;普通股權益僅 3.5B,tangible BV -23.1B。
- **流動性指標偏弱**:current ratio 0.35,Q3 2026 current liabilities 升至 8.94B(FY2025 為 6.91B),需確認到期債務與再融資計畫。
- **盈餘動能轉弱**:Q3 2026 淨利 YoY -10.2%、normalized EBITDA YoY -2.5%、forward EPS 6.997 低於 trailing 7.18。營收雖增 2.5%,但未傳導至獲利。
- **股息派付率偏高**:Yahoo payout ratio 99.6%(以 EPS 計),以 FCF 計覆蓋約 1.2x,安全邊際有限。
- **營收成長低於資產規模**:3 年 CAGR 3.3%,估值 P/S 8.35x 與 P/FCF 23–31x 對應的成長假設需由 AFFO 或出租率驗證。
- **EPS 口徑混雜**:Yahoo 季度 EPS 序列同時包含 GAAP 式與調整式數字,超預期比例不可直接比較。
- **資料時效**:價格為快取快照(cnyes,cached_at 2026-12-20T11:57 UTC),yfinance 部分 Yahoo 端點於本次執行中遭代理拒絕(403),fast_info 無法即時取得,需於交易前以即時行情複核。

FUNDAMENTALS REPORT COMPLETE
