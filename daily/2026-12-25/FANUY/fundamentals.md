# Fundamentals — FANUY (Fanuc Corp ADR) as of 2026-12-25

> **資料說明**：行情與財報來自 `pipeline/tools/yf` 本地快取（`source: cache`，cached_at 2026-12-24 13:44 UTC），屬預期行為。最新報價時間戳 (regularMarketTime) 推算約為 2026-12-23 收盤。未發現 2026-12-25 之後的資料。
> **單位**：ADR 市值與價格以 USD 表示（B = 十億 USD）。財報原幣為 JPY（financialCurrency = JPY），統一以 **兆 JPY** 表示，全文不混用「億」與「B」。
> **匯率**：工具未直接提供 JPY/USD 匯率。下文凡涉及 JPY 與 USD 混算之衍生指標（市值 JPY、EV、P/S、EV/EBITDA、P/FCF），均以「由 TTM 淨利 ÷ ADR 股數 ÷ TTM EPS 0.67 反推」之隱含匯率約 161 JPY/USD 計算，標註為「推算」。

## Executive summary
FANUC 財務體質極為穩健：無有息負債、現金與短期投資約 0.787 兆 JPY（淨現金），流動比率約 6.5x，TTM 營業利益率約 23.2%、毛利率 39.7%，且 FY3/2026 FCF (0.230 兆 JPY) 高於淨利 (FCF/NI 1.38x)。估值方面，trailing P/E 28.2x、推算 EV/EBITDA 約 18.4x、推算 P/S 約 6.1x，相對一般工業機械同業估計偏貴，且 3 年營收 CAGR 僅約 0.2%，近一季 +14.9% 的成長屬週期性回升，需以後續財報驗證。資料缺口明顯（內部人交易、分部資訊、分析師前瞻 EPS、季度現金流皆無），且 yfinance 的 EV、P/S、EV/EBITDA、trailing dividend 欄位有幣別混用錯誤，本報告已捨棄該些欄位並改以推算值呈現。

## Revenue & profitability

**營收趨勢（FY 結束於 3/31，單位：兆 JPY）**

| 年度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 | 淨利 |
|---|---|---|---|---|---|---|
| FY3/2023 | 0.852 | — | 38.2% | 22.5% | 20.0% | 0.171 |
| FY3/2024 | 0.795 | −6.7% | 34.7% | 17.8% | 16.7% | 0.133 |
| FY3/2025 | 0.797 | +0.2% | 37.0% | 19.9% | 18.5% | 0.148 |
| FY3/2026 | 0.858 | +7.6% | 38.3% | 21.4% | 19.4% | 0.167 |

- 3 年 CAGR（FY23→FY26）約 **+0.2%**；工具無 FY22 數據（null），無法計算 4–5 年 CAGR。
- FY26 營業利益 0.184 兆 JPY，YoY +15.7%；淨利 0.167 兆 JPY，YoY +12.9%。獲利成長快於營收，代表利潤率改善。
- **季度趨勢**：最近一季 (2026-09-30 季) 營收 0.243 兆 JPY，YoY +14.9%（與 info revenueGrowth 0.149 吻合）；營業利益 0.063 兆 JPY，YoY +45.1%，營業利益率 26.0%（前一年同季 20.6%）；淨利 0.062 兆 JPY，YoY +46.7%（與 info earningsQuarterlyGrowth 0.467 吻合）。
- **TTM（2025-12 季至 2026-09 季）**：營收 0.924 兆 JPY、營業利益 0.214 兆 JPY（營業利益率 23.2%）、淨利 0.199 兆 JPY（淨利率 21.6%）、毛利 0.367 兆 JPY（毛利率 39.7%）。
- **EBITDA**：TTM 0.263 兆 JPY（info ebitda），EBITDA margin 28.4%。
- **ROE**：info 報 10.97%（TTM 口徑）；以 FY3/2026 年末權益 1.865 兆 JPY 估算為 8.9%。
- **ROIC（推算）**：FY26 NOPAT = 營業利益 0.184 × (1 − 稅率 25.5%) ≈ 0.137 兆 JPY；以營運資本口徑（權益 1.865 − 現金及短期投資 0.754）≈ 1.111 兆 JPY 計算，ROIC ≈ **12.3%**。若不扣除現金，ROIC 約 7.3%。此為推算值。
- **分部資訊**：info.longBusinessSummary 僅提及 CNC、機器人、robomachine、伺服馬達、雷射等產品線，工具未提供分部營收與利潤，**分部營收結構 = DATA_UNAVAILABLE**。

## Cashflow & balance sheet

**現金流（兆 JPY）**

| 年度 | 營業現金流 OCF | 資本支出 | FCF | FCF 利潤率 | FCF / NI | 資本支出 / D&A |
|---|---|---|---|---|---|---|
| FY3/2023 | 0.100 | 0.047 | 0.052 | 6.2% | 0.31x | 0.96x |
| FY3/2024 | 0.172 | 0.054 | 0.118 | 14.8% | 0.89x | 1.10x |
| FY3/2025 | 0.255 | 0.041 | 0.214 | 26.9% | 1.45x | 0.88x |
| FY3/2026 | 0.251 | 0.021 | 0.230 | 26.8% | 1.38x | 0.44x |

- FCF 由 FY23 的 0.052 兆 JPY 增至 FY26 的 0.230 兆 JPY，FCF 利潤率穩定於 27% 左右。
- **FCF 品質**：FY26 FCF/NI = 1.38x，高於 0.9 健康門檻。但 FY26 OCF 的貢獻中，存貨減少 (Change In Inventory +0.028 兆 JPY) 與應付帳款增加 (+0.005 兆 JPY) 占比不小，FCF 超過淨利部分有相當程度來自營運資本釋放，非純粹獲利轉換。
- **TTM 口徑**：info freeCashflow 0.183 兆 JPY、operatingCashflow 0.279 兆 JPY，TTM FCF/NI = **0.92x**，已接近健康門檻下緣。TTM 隱含資本支出約 0.096 兆 JPY，遠高於 FY26 全年 0.021 兆 JPY，顯示近期投資可能明顯回升，但季度現金流表 (quarterly_cf) 為空，**無法逐季驗證 = DATA_UNAVAILABLE**。
- **資本支出 vs 折舊**：FY26 資本支出/D&A 僅 0.44x（FY25 0.88x），Net PPE 由 FY23 的 0.589 兆 JPY 降至 FY26 的 0.591 兆 JPY（同期 2025-03 為 0.604 兆 JPY，2026-09 為 0.585 兆 JPY），設備投資在 FY26 明顯收縮，是需追蹤的風險點。

**資產負債表（兆 JPY）**

| 項目 | FY3/2026 (2026-03-31) | 最新 2026-09-30 |
|---|---|---|
| 現金及約當現金 | 0.718 | 0.746 |
| 現金 + 短期投資 | 0.754 | 0.787 |
| 投資性金融資產 (AFS) | 0.223 | 0.243 |
| 總資產 | 2.091 | 2.135 |
| 總負債 | 0.208 | 0.223 |
| 股東權益 (不含少數股權) | 1.865 | 1.893 |
| 流動資產 / 流動負債 | 1.237 / 0.179 | 1.274 / 0.196 |
| 存貨 | 0.292 | 0.301 |
| 應收帳款 | 0.171 | 0.145 |
| 商譽與無形資產 | 0.009 | 0.008 |
| 淨 PPE | 0.591 | 0.585 |

- **有息負債**：資產負債表與 info 皆顯示 totalDebt = 0，**無有息負債**；debt/equity = 0。
- **淨現金**：現金 + 短期投資 0.787 兆 JPY；若計入投資性金融資產，流動性資產約 1.030 兆 JPY。
- **流動比率**：FY26 年末 6.89x（推算）；info currentRatio 6.5x（最新季），quickRatio 4.83x。
- **應收與存貨**：應收帳款由 0.171 降至 0.145 兆 JPY（2026-06 為 0.167），FY26 存貨週轉天數約 201 天（FY25 約 223 天），營運資本效率改善。
- **退休金負債**：非流動退休金負債由 2025-12 的 0.033 兆 JPY 降至 2026-09 的 0.019 兆 JPY。
- **留存盈餘與庫藏股**：留存盈餘由 1.621 兆 JPY (2026-03) 增至 1.682 兆 JPY (2026-09)；庫藏股由 0.138 增至 0.187 兆 JPY。

## Capital allocation & insider signal

**資本配置**
- **股利**：現金股利支付 FY26 為 0.094 兆 JPY（FY25 0.083、FY24 0.090、FY23 0.096）。以 FY26 FCF 0.230 兆 JPY 計算，股利覆蓋倍數 **2.43x**；以淨利計算 payout ratio 約 **56.7%**。
- **股息殖利率**：info dividendYield 2.09%（dividendRate 0.40 USD/ADR，依 18.87 USD 價格換算約 2.1%，吻合）。info payoutRatio 0.249 與 trailingAnnualDividendRate 128.3、trailingAnnualDividendYield 6.74 的口徑與幣別不一致，**已捨棄**。
- **除息日**：info exDividendDate 約為 2026-09-30（以 Unix 時間戳推算）。
- **庫藏股 / 回購**：現金流表之股票回購金額為 FY23 24,436 百萬 JPY、FY24 28,391 百萬 JPY、FY25 49,555 百萬 JPY、FY26 553 百萬 JPY（以百萬 JPY 表示，避免與兆 JPY 混用）。FY26 回購金額幾乎停頓，但 2026 年 3 月至 9 月資產負債表顯示庫藏股金額由 0.138 兆 JPY 增至 0.187 兆 JPY（增加約 0.050 兆 JPY，推算），庫藏股股數由 49.2M 增至 57.4M，普通股流通股數由 933.2M 降至 924.9M（約 −0.9%）。現金流表與資產負債表時間軸不同，且 FY3/2027 上半年回購現金流無法由季度現金流表驗證（quarterly_cf 為空），需以後續財報核對。
  - 註：FY25 股票回購現金流為 49,555 百萬 JPY (約 0.050 兆 JPY)，FY24 為 0.028 兆 JPY，FY23 為 0.024 兆 JPY；FY26 現金流表僅 0.0006 兆 JPY，但 2026 下半年資產負債表顯示回購恢復，兩者時間軸不同，需以後續財報核對。
- **資本支出**：FY23–FY26 逐年降低（0.047 → 0.054 → 0.041 → 0.021 兆 JPY），FY26 為近四年低點。

**內部人交易 (最近 6 個月)**
- yfinance insider 回傳空陣列，**內部人交易明細 = DATA_UNAVAILABLE**。
- info heldPercentInsiders = 0.0%，無法判斷內部人淨買賣方向；info companyOfficers 僅列出 4 名主要高管（CEO Kenji Yamaguchi，totalPay 2,314,218；CFO Ryuji Sasuga 等），exercisedValue 與 unexercisedValue 皆為 0。
- **機構持股**：info heldPercentInstitutions = 0.19%，institutionsCount = 27。Top holder 為 Aristotle Capital Management（2026-09-30 持股 2.716M ADR，較前期 −23.7%），其餘前十大持股皆在 0.5M ADR 以下，持股高度分散且機構覆蓋薄。
- 結論：內部人交易與市值相關比率無法計算，**無法判斷內部人訊號**。

## Valuation

**基礎數據**（USD，來自 info / fast_info 快取）
- 價格：18.87 USD（2026-12-23 收盤推算；previousClose 19.04、day range 18.58–18.87）
- 市值：34.81B USD（shares outstanding 1,844.46M ADR；1 ADR ≈ 0.5 普通股，依 933M 普通股 ÷ 2 ≈ 1.84B ADR 推算吻合）
- 52 週區間：15.18–27.54 USD；50 日均線 17.56，200 日均線 19.92；價格位於 52 週區間約 30% 位置（偏低檔）、低於 200 日均線。
- 平均日成交量：3 個月 791,458 股，10 日 440,230 股；交易所為 OTC Markets OTCPK (PNK)，流動性偏薄。

**倍數**

| 指標 | 數值 | 來源 | 說明 |
|---|---|---|---|
| Trailing P/E | 28.2x | info trailingPE | 以 EPS 0.67 USD 計算（與 18.87/0.67 吻合）|
| Trailing P/E（季 EPS 加總） | 29.5x | earnings_dates 4 季 Reported EPS 0.09+0.17+0.17+0.21 = 0.64 | 與 info EPS 0.67 有 0.03 差異 |
| Forward P/E | 28.2x | info forwardPE | forwardEps 與 trailingEps 相同，**非獨立前瞻估計**，參考價值低 |
| P/B | 2.92x | info priceToBook | |
| PEG | 3.89 | info pegRatio | 以 info 成長率計算，偏高 |
| EV/EBITDA | 約 18.4x | 推算 | EV = 市值 5.61 兆 JPY − 現金及短期投資 0.787 兆 JPY = 4.83 兆 JPY；÷ TTM EBITDA 0.263 兆 JPY |
| P/S | 約 6.1x | 推算 | 市值 5.61 兆 JPY ÷ TTM 營收 0.924 兆 JPY |
| P/FCF | 約 30.7x (TTM) / 24.4x (FY26) | 推算 | 市值 5.61 兆 JPY ÷ FCF |
| 分析師目標價 | 均價 22.70 USD（2 位分析師），區間 22.58–22.81 | info targetMeanPrice | 隱含上行空間約 +20%，但樣本僅 2 位，recommendationKey = none |

**與 sector 比較**
- info 提供的 EV-based 欄位 enterpriseValue (−733.5B)、enterpriseToEbitda (−2.79)、priceToSalesTrailing12Months (0.038) 皆因市值 (USD) 與現金 (JPY) 幣別混用而失真，**不採用**。
- 與 Industrials / Specialty Industrial Machinery 同業估計區間（模型估計，非工具資料）：P/E 約 18–25x、EV/EBITDA 約 12–16x、P/S 約 1.5–3x、P/B 約 1.5–3x、股息殖利率約 2–3%。FANUC 的 P/E、EV/EBITDA、P/S 均位於或高於估計區間上緣，**估值相對同業偏貴**；但其淨現金佔市值約 14%、利潤率高於估計同業水準，溢價有一定基本面支撐。

## Key catalysts
- **下次財報**：info earningsTimestampStart 推算 **2027-01-25**（isEarningsDateEstimate = true，屬估計日期，為 FY3/2027 第三季 (2026-12 季) 結果）。earnings_dates 的一致估計 EPS 為 0.14 USD/ADR，對照前一年同季 Reported EPS 0.09，隱含 YoY 約 +56%。
- **最近一季 (2026-10-23 公布，2026-09 季)**：Reported EPS 0.21 vs 估計 0.16，超預期 +30.9%；最近 7 個已公布季度中 5 季超預期、2 季不及（2026-01 季 −33.9%、2026-07 季 −1.0%）；2025-04 季 +473% 屬低基期異常。
- **FY3/2027 全年結束日**：2027-03-31。
- **管理層指引**：工具未提供 guidance，**DATA_UNAVAILABLE**。
- **分部轉變**：工具未提供分部資料，**DATA_UNAVAILABLE**。
- **股利**：2026-09-30 除息（推算）；下次股利金額與時點 DATA_UNAVAILABLE。
- **回購動能**：2026 上半年庫藏股增加約 0.050 兆 JPY，若持續，將支撐每股盈餘成長（需財報確認）。

## Metrics table

金額單位：JPY 以 **兆 JPY** 表示；USD 以 **B / USD** 表示；比率以 % 或 x 表示。「Sector median (estimate)」為模型估計，非工具資料。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 股價 (USD/ADR) | 18.87 | 52 週 −1.2% | n/a | 中性 |
| 市值 (B USD) | 34.81 | — | n/a | 中性 |
| 營收 TTM (兆 JPY) | 0.924 | 最近季 +14.9% | 約 +3% ~ +6% (成長) | 正向 |
| 營收 FY3/2026 (兆 JPY) | 0.858 | +7.6% | 約 +3% ~ +6% | 正向 |
| 營收 3Y CAGR (FY23–26) | +0.2% | — | 約 +3% ~ +5% | 偏弱 |
| 毛利率 TTM | 39.7% | FY26 38.3% (FY25 37.0%) | 約 30%–35% | 優 |
| 營業利益率 TTM | 23.2% | FY26 21.4% (FY25 19.9%) | 約 10%–15% | 優 |
| 淨利率 TTM | 21.6% | FY26 19.4% (FY25 18.5%) | 約 8%–12% | 優 |
| ROE (info TTM) | 11.0% | FY26 推算 8.9% | 約 10%–12% | 中性 |
| ROIC (推算, 扣除現金) | 12.3% | — | 約 9%–10% | 中性偏優 |
| OCF FY3/2026 (兆 JPY) | 0.251 | −1.7% | n/a | 中性 |
| FCF FY3/2026 (兆 JPY) | 0.230 | +7.1% | n/a | 優 |
| FCF 利潤率 FY26 | 26.8% | 與 FY25 26.9% 持平 | 約 8%–12% | 優 |
| FCF / NI (FY26 / TTM) | 1.38x / 0.92x | FY25 1.45x | > 0.9 為健康 | 優 (TTM 接近門檻) |
| 資本支出 / D&A (FY26) | 0.44x | FY25 0.88x | 約 1.0x | 紅旗 |
| 有息負債 (兆 JPY) | 0 | — | n/a | 優 |
| 淨現金 (現金+短期投資, 兆 JPY) | 0.787 | 2026-03 為 0.754 | n/a | 優 |
| 流動比率 | 6.5x (2026-09) | FY26 年末 6.89x | 約 1.5x–2.5x | 優 |
| 負債 / 權益 | 0.0x | — | 約 0.3x–0.6x | 優 |
| 股息殖利率 | 2.09% | 5Y 平均 2.11% | 約 2%–3% | 中性 |
| 股利 payout (淨利, FY26) | 56.7% | FY25 56.3% | 約 30%–50% | 中性偏高 |
| 股利覆蓋倍數 (FCF / 股利, FY26) | 2.43x | — | > 1.5x 為佳 | 優 |
| 內部人持股 / 內部人交易 | 0.0% / DATA_UNAVAILABLE | — | 約 1%–5% | DATA_UNAVAILABLE |
| 機構持股 | 0.19% (27 家) | — | n/a | 紅旗 (覆蓋薄) |
| P/E (trailing, info) | 28.2x | — | 約 18x–25x | 偏貴 |
| P/E (季 EPS 加總) | 29.5x | — | 約 18x–25x | 偏貴 |
| Forward P/E | 28.2x (與 trailing 相同) | — | 約 16x–22x | DATA_UNAVAILABLE (無獨立前瞻) |
| P/B (info) | 2.92x | — | 約 1.5x–3x | 中性偏貴 |
| EV/EBITDA (推算) | 約 18.4x | info −2.79 (失真) | 約 12x–16x | 偏貴 |
| P/S (推算) | 約 6.1x | info 0.04 (失真) | 約 1.5x–3x | 偏貴 |
| P/FCF (TTM / FY26, 推算) | 30.7x / 24.4x | — | 約 15x–25x | 偏貴 |
| 分析師目標價均價 (USD) | 22.70 | 隱含 +20.3% | n/a | 中性 (樣本僅 2) |
| 下次財報日 | 2027-01-25 (估計) | 估計 EPS 0.14 USD | n/a | 中性 |

## Red flags
- **資料品質**：info 的 enterpriseValue、enterpriseToEbitda、priceToSalesTrailing12Months、trailingAnnualDividendRate/Yield 存在幣別混用或口徑錯誤，已捨棄，改用推算值；推算值依賴隱含匯率 161 JPY/USD，匯率偏移會直接影響 EV/EBITDA、P/S 與 P/FCF。
- **前瞻估計缺失**：forwardEps 等於 trailingEps (0.67)，分析師僅 2 位、recommendationKey = none，無法建立可信的前瞻 P/E。
- **TTM EPS 不一致**：info trailingEps 0.67 vs 四季 Reported EPS 加總 0.64，差異約 4.7%，需以正式財報核對。
- **資本支出明顯收縮**：FY26 資本支出/D&A 0.44x，淨 PPE 幾乎持平，若 TTM 實際資本支出回升（隱含約 0.096 兆 JPY），FCF 可能承壓。
- **營收成長基礎弱**：3 年 CAGR 約 0.2%，FY24 營收 YoY −6.7%；最近一季 +14.9% 的成長是否延續，需等待下次財報。
- **營運資本貢獻**：FY26 FCF 中營運資本釋放占比不小（存貨 +0.028 兆 JPY），FCF/NI 1.38x 可能含一次性因素。
- **估值偏高**：P/E ~28x、推算 EV/EBITDA ~18x、P/S ~6x，相對估計同業溢價明顯，對業績不及預期的容忍度低。
- **流動性與揭露**：ADR 於 OTC Pink 交易，3 個月平均成交量約 79 萬股（約 1,500 萬 USD/日，以 18.87 USD 估算），機構持股 0.19%，覆蓋薄，價格波動與資訊不對稱風險較高。
- **內部人與分部資料缺口**：insider 交易、分部營收、管理層指引皆為 DATA_UNAVAILABLE，無法驗證管理層行為與業務組合轉變。
- **季度現金流缺失**：quarterly_cf 回傳空陣列，無法逐季驗證 FCF 趨勢。

FUNDAMENTALS REPORT COMPLETE
