# Fundamentals — HPE as of 2026-12-12

資料來源：pipeline/tools/yf（yfinance 快取，cached_at 2026-12-12T11:35:44Z；live 來源受阻為本沙盒常態）。財年為 10 月底結束（FY25 = 2025-10-31）。金額單位：USD B（十億美元）/ USD M（百萬美元），表頭已標註。未採用任何 daily/ 舊報告數字。

## Executive summary
HPE 財務體質屬「中等偏弱、但 TTM 明顯改善」：FY25 GAAP 淨利僅 -$59M（非經常性項目合計 -$1.833B），但 2026 年 Q1–Q3 營收、毛利率與 FCF 均明顯回升（TTM 至 2026-07-31：營收 $41.87B、毛利率 36.7%、FCF $4.16B）。負債仍偏高（淨債務 / 標準化 EBITDA 約 2.0x，流動比率 1.11x），估值以 forward P/E 7.1x、EV/EBITDA 8.4x（yfinance info）看偏低，但以 GAAP TTM 淨利計 P/E 約 20.7x，吸引力取決於盈餘品質與 non-GAAP 調整口徑。6 個月內部人無公開市場買進、淨賣出約 $38.5M（佔市值約 0.07%），其中 CEO 兩筆大額賣出價位為 $60.44 與 $68.31，高於現價 $42.14。

## Revenue & profitability

**年度趨勢（FY, USD B）**

| 財年 | 營收 | YoY | 毛利率 | 營業利益率（正規化 / GAAP） | 淨利（歸普通股, USD M） | 淨利率 |
|---|---|---|---|---|---|---|
| FY22 | 28.496 | n/a | 33.4% | 7.8% / 2.7% | 868 | 3.0% |
| FY23 | 29.135 | +2.2% | 35.1% | 8.4% / 7.2% | 2,025 | 7.0% |
| FY24 | 30.127 | +3.4% | 32.8% | 8.3% / 7.3% | 2,554 | 8.5% |
| FY25 | 34.296 | +13.8% | 30.3% | 4.8% / -1.3% | -59 | -0.2% |

- 3 年營收 CAGR（FY22→FY25）：約 6.4%。FY25 YoY +13.8% 為近年最高。
- 正規化營收口徑為 yfinance `Operating Revenue`；損益表中 FY25 毛利 $10.377B、營業成本 $23.919B（核對：營收 − 營業成本 = 毛利，一致）。
- 毛利率自 FY23 的 35.1% 下滑至 FY25 的 30.3%，FY25 營業利益（正規化）由 FY24 的 $2.494B 降至 $1.644B。GAAP 營業利益 FY25 為 -$437M（`Total Operating Income As Reported`），與正規化口徑差異來自非經常性項目合計 -$1.833B。

**季度趨勢（USD B）**

| 季度（FQ 結束） | 營收 | YoY | 毛利率 | GAAP 營業利益 | 淨利（歸普通股） |
|---|---|---|---|---|---|
| FQ4 FY25（2025-10） | 9.679 | n/a | 33.5% | -$8M | $146M |
| FQ1 FY26（2026-01） | 9.301 | n/a | 35.9% | $470M | $423M |
| FQ2 FY26（2026-04） | 10.678 | n/a | 36.5% | $747M | $595M |
| FQ3 FY26（2026-07） | 12.213 | +33.7%（對 9.136） | 40.1% | $1,393M | $1,511M |

- FY25 上半年（2025-04-30 季）與部分同季比較欄位為 null，只能算出 FQ3 的 YoY。
- 毛利率由 FQ3 FY25 的 29.2% 升至 FQ3 FY26 的 40.1%，為本期最強的正向訊號。

**TTM（四季加總，至 2026-07-31）**
- 營收 $41.871B；毛利 $15.380B（毛利率 36.7%）；正規化營業利益 $3.284B（7.8%）；正規化 EBITDA $7.009B（16.7%）；淨利（歸普通股）$2.675B（6.4%）。

**獲利能力**
- ROE：FY24 11.1%；FY25 -0.2%（-$59M / 平均權益 $24.75B）；TTM 10.5%（$2.675B / 平均權益 $25.46B，自算）。yfinance info `returnOnEquity` 為 16.9%，與報表口徑不一致（見資料備註）。
- ROIC（自算，稅前，TTM）：約 8.1%（正規化營業利益 $3.284B / 投入資本約 $40.54B = 總債務 $20.24B + 權益 $26.51B − 現金 $6.22B）。yfinance 未提供 ROIC。
- 非經常性項目：FY25 合計 -$1.833B，FQ4 FY25 合計 -$413M、FQ1 FY26 -$117M、FQ2 FY26 -$78M、FQ3 FY26 +$373M。
- 分部營收占比：`longBusinessSummary` 列出五大分部（Server、Hybrid Cloud、Networking、Financial Services、Corporate Investments and Other），但工具未提供分部營收數字 — DATA_UNAVAILABLE。

## Cashflow & balance sheet

**現金流（USD B）**

| 財年 | 營業現金流 (OCF) | 資本支出 | FCF | FCF 利潤率 | FCF / 淨利 | 資本支出 / 營收 |
|---|---|---|---|---|---|---|
| FY22 | 4.593 | 3.122 | 1.471 | 5.2% | 1.69x | 11.0% |
| FY23 | 4.428 | 2.828 | 1.600 | 5.5% | 0.79x | 9.7% |
| FY24 | 4.341 | 2.367 | 1.974 | 6.6% | 0.77x | 7.9% |
| FY25 | 2.919 | 2.292 | 0.627 | 1.8% | n/m（淨利近零） | 6.7% |
| TTM（至 2026-07） | 6.694 | 2.538 | 4.156 | 9.9% | 1.55x | 6.1% |

- FY25 OCF 較 FY24 下降 32.8%，是本期最主要的現金流警訊；TTM 已回升至 $6.69B。
- FCF / 淨利：FY23–FY24 低於 0.9 的健康門檻（0.77–0.79x）；TTM 為 1.55x，但淨利基數偏低，需保留判讀。
- SBC（股權激勵）：FY25 $643M，TTM $795M，為盈餘品質需扣除的項目。

**資產負債表（USD B）**

| 期間 | 總債務 | 現金 | 淨債務 | 股東權益 | 負債 / 權益 | 流動比率 | 淨債務 / EBITDA |
|---|---|---|---|---|---|---|---|
| FY22 | 13.484 | 4.163 | 8.302 | 19.864 | 68% | 0.88x | n/a |
| FY23 | 13.515 | 4.270 | 8.085 | 21.182 | 64% | 0.87x | n/a |
| FY24 | 19.816 | 14.846 | 3.400 | 24.816 | 80% | 1.29x | 0.73x |
| FY25 | 24.077 | 5.773 | 16.592 | 24.688 | 98% | 1.01x | 2.67x |
| 2026-07（季） | 20.244 | 6.216 | 14.028 | 26.514 | 76% | 1.11x | 2.00x（TTM EBITDA $7.009B） |

- 總債務自 FY23 的 $13.5B 增至 FY25 的 $24.1B，其後 FQ3 FY26 降至 $20.2B（相較 FY25 年底 −$3.8B）。
- 現金 FY24 $14.8B 於 FY25 降至 $5.8B；2026-07 為 $6.2B。
- 長期債務 2026-07 為 $17.34B，流動負債中 current debt 為 $2.90B。
- 淨債務定義：FY25 yfinance 淨債務 $16.59B = 總債務 $24.08B − 租賃負債 $1.71B − 現金 $5.77B；2026-07 季報淨債務 $14.03B 為總債務扣現金，未扣租賃。兩者口徑不同，比較時需留意。
- 流動比率 1.11x（2026-07），屬緊縮但已高於 FY25 的 1.01x；yfinance info 快速比率 0.46x。
- 利息：FY25 現金利息支付 $1.018B，但損益表淨利息僅 -$175M（TTM 淨利息 -$463M）。兩者差距大，需 10-K 附註核對；若以現金利息計，FY25 EBIT 對利息覆蓋約 1.6x。DATA_UNAVAILABLE：TTM 現金利息支付。

## Capital allocation & insider signal

**資本配置**
- 股利：季度 $0.17，年化 $0.68（yfinance `dividendRate`）；殖利率 1.61%；yfinance 股利支付率 28.7%。
- 股利現金支出：FY25 $796M（普通股 $684M + 優先股 $112M）；TTM 約 $855M（季度加總）。
- 股利 FCF 覆蓋：FY25 0.79x（FCF $627M 不足以覆蓋股利）；TTM 4.9x。
- 買回：FY22 $512M、FY23 $421M、FY24 $150M、FY25 $202M，TTM 約 $547M。
- 股本：1.281B（FY22）→ 1.318B（FY25）→ 1.328B（2026-07），2026-07 較 2025-07 增加 0.7%。買回金額小於 SBC，淨稀釋仍存在。
- 資本支出：由 FY22 $3.12B 降至 FY25 $2.29B；FY25 折舊攤提 $2.74B，資本支出 / 折舊 0.84x；TTM 0.73x。
- 優先股：FY24 發行 $1.462B；FY25 優先股股利 $112M（yfinance）。優先股分配先於普通股，會壓低歸普通股淨利。

**內部人交易（6 個月視窗：2026-06-22 至 2026-12-12，公開市場交易）**

| 交易日 | 內部人 | 職位 | 動作 | 股數 | 價格 (USD) | 金額 (USD M) |
|---|---|---|---|---|---|---|
| 2026-06-22 | KARROS KIRT P | Officer & Treasurer | 賣出 | 18,785 | 48.50 | 0.91 |
| 2026-07-22 | KARROS KIRT P | Officer & Treasurer | 賣出 | 23,675 | 47.02 | 1.11 |
| 2026-09-11 | NERI ANTONIO F | CEO | 賣出 | 250,000 | 60.44 | 15.11 |
| 2026-09-14 | REINER GARY M | 董事 | 賣出 | 17,000 | 56.91 | 0.97 |
| 2026-09-29 | RAHIM RAMI | Officer（間接持有） | 賣出 | 34,456 | 61.42 | 2.12 |
| 2026-10-05 | NERI ANTONIO F | CEO | 賣出 | 250,000 | 68.31 | 17.08 |
| 2026-11-16 | RAHIM RAMI | Officer（間接持有） | 賣出 | 25,555 | 46.34 | 1.18 |

- 公開市場賣出合計：619,471 股，約 $38.48M。公開市場買進：0 筆。
- 佔市值：$38.48M / 市值 $55.46B ≈ 0.07%。
- CEO 兩筆大額賣出價 $60.44 與 $68.31，較現價 $42.14 分別低 30% 與 38%。
- 同視窗非市場交易：2026-07-02 RAHIM 期權轉換 1,122,365 股（行權價 $41.23，帳面 $46.28M，屬行權非買入）；2026-07-07 RAHIM 贈與 655,427 股；2026-07-20 KARROS 期權轉換 40,282 股；2026-09-30 等董事股票授與合計約 $0.19M。
- 2026-12-07 有 7 位內部人（含 CEO、CFO、COO）共約 47.9 萬股的紀錄，交易代碼與金額皆空白，無法判定為買賣，未計入上述統計。
- 內部人持股比例 0.29%（yfinance）；機構持股 89.96%，機構數 2,208。

## Valuation

價格：$42.14（2026-12-12 收盤，yfinance `regularMarketPrice`；單日 −3.70%）；52 週區間 $19.84–$73.56；50 日均線 $53.59；200 日均線 $44.20。

| 指標 | 數值 | 來源 / 計算 |
|---|---|---|
| 市值 | $55.46B | yfinance `marketCap`；核對：$42.14 × 1.316B 股 = $55.45B，一致 |
| 企業價值 EV | $70.55B | yfinance `enterpriseValue` |
| P/E（trailing，info EPS $3.07） | 13.7x | yfinance `trailingPE` |
| P/E（trailing，GAAP 淨利 TTM $2.675B） | 20.7x | 自算：$55.46B / $2.675B |
| P/E（forward，EPS $5.94） | 7.1x | yfinance `forwardPE` |
| P/E（current FY，EPS $5.24） | 8.0x | yfinance `priceEpsCurrentYear` |
| EV / EBITDA | 8.4x | yfinance（EBITDA $8.4B） |
| EV / EBITDA（季報 TTM $7.009B） | 10.1x | 自算：$70.55B / $7.009B |
| P/S（TTM 營收 $41.87B） | 1.32x | 自算（yfinance info 為 1.19x，營收口徑不同） |
| P/B（2026-07 權益 $26.51B） | 2.09x | 自算（yfinance 2.01x） |
| P/FCF（TTM FCF $4.16B） | 13.3x | 自算；FCF 殖利率 7.5% |
| PEG | 4.34 | yfinance `pegRatio` |
| 同業中位數（sector median） | DATA_UNAVAILABLE | 工具未提供同業估值 |

- 分析師共識：21 位，平均目標價 $64.39（較現價 +52.8%）、中位數 $65、區間 $50–$88；推薦均值 1.96（yfinance 標示 Buy）。
- 估值判讀：forward 口徑（7–8x）與 GAAP 口徑（約 21x）差距大，主要來自 non-GAAP EPS 與 GAAP 淨利之間的調整差異，以及 FY25 非經常性項目。PEG 4.34 反映市場對成長的定價已不便宜。

## Key catalysts

- **最近財報（已公布）**：2026-11-23（FQ4 FY26）non-GAAP EPS $1.43，預估 $1.29，超預期 +11.0%。前一季 2026-06-01（FQ2）$0.79 對 $0.53，超預期 +48.0%。
- **2026-09-02 季（FQ3）**：預估 $0.93，`Reported EPS` 欄位為 null（資料缺口）。報表端同季 GAAP 淨利 $1.511B 已確認。
- **下一財報（yfinance 估計）**：2027-03-02，EPS 預估 $1.36（未來事件，`isEarningsDateEstimate` = True）。
- **股利**：除息日 2026-12-10（已過，$0.17）；股利發放日欄位換算約 2027-01-08（未來排程）。
- **指引（guidance）**：DATA_UNAVAILABLE（工具未提供管理層最新指引）。
- **空單**：空單股數 50.36M（前月 46.41M，增加 8.5%），佔流通股 4.36%，回補天數 2.57 日（yfinance）。
- **治理**：yfinance 薪酬風險分數 9（滿分 10）、整體治理風險 6。

## Metrics table

金額單位：USD B / USD M（表頭標註）。「Sector median」欄位工具未提供，全部 DATA_UNAVAILABLE。

| Metric | Latest | YoY / 對照 | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 FY25（USD B） | 34.30 | +13.8%（FY24） | DATA_UNAVAILABLE | 成長加速 |
| 營收 TTM 至 2026-07（USD B） | 41.87 | FQ3 YoY +33.7% | DATA_UNAVAILABLE | 偏強 |
| 毛利率 TTM | 36.7% | FY25 30.3%，回升 +6.4pp | DATA_UNAVAILABLE | 偏強 |
| 正規化營業利益率 TTM | 7.8% | FY25 4.8% | DATA_UNAVAILABLE | 中性 |
| GAAP 營業利益率 FY25 | -1.3% | FY24 7.3% | DATA_UNAVAILABLE | 偏弱 |
| 淨利率 TTM（歸普通股） | 6.4% | FY25 -0.2% | DATA_UNAVAILABLE | 中性 |
| ROE TTM（自算） | 10.5% | FY25 -0.2%、FY24 11.1% | DATA_UNAVAILABLE | 中性 |
| ROIC TTM（稅前，自算） | 8.1% | n/a | DATA_UNAVAILABLE | 中性 |
| FCF 利潤率 TTM | 9.9% | FY25 1.8% | DATA_UNAVAILABLE | 偏強 |
| FCF / 淨利 TTM | 1.55x | FY24 0.77x | DATA_UNAVAILABLE | 良好（淨利基數偏低） |
| OCF FY25（USD B） | 2.92 | YoY −32.8%（FY24 4.34） | DATA_UNAVAILABLE | 偏弱 |
| 淨債務 / EBITDA | 2.00x（2026-07 TTM） | FY24 0.73x | DATA_UNAVAILABLE | 偏高 |
| 負債 / 權益（2026-07） | 76% | FY25 98% | DATA_UNAVAILABLE | 偏高但改善 |
| 流動比率（2026-07） | 1.11x | FY25 1.01x | DATA_UNAVAILABLE | 偏緊 |
| 現金（2026-07，USD B） | 6.22 | FY25 5.77 | DATA_UNAVAILABLE | 中性 |
| 股利 FCF 覆蓋 TTM | 4.9x | FY25 0.79x | DATA_UNAVAILABLE | 良好 |
| 股本（2026-07，B 股） | 1.328 | 較 2025-07 +0.7% | DATA_UNAVAILABLE | 輕度稀釋 |
| 內部人淨買賣（6 個月，USD M） | −38.48（買進 0） | 佔市值 0.07% | DATA_UNAVAILABLE | 偏弱（淨賣出） |
| P/E forward（non-GAAP） | 7.1x | current FY 8.0x | DATA_UNAVAILABLE | 偏低 |
| P/E trailing（GAAP 淨利） | 20.7x | info 13.7x | DATA_UNAVAILABLE | 偏高 |
| EV / EBITDA | 8.4x（info）/ 10.1x（報表 TTM） | — | DATA_UNAVAILABLE | 中性 |
| P/FCF TTM | 13.3x | FCF 殖利率 7.5% | DATA_UNAVAILABLE | 中性 |
| 分析師平均目標價 | $64.39（+52.8%） | 區間 $50–$88 | DATA_UNAVAILABLE | 共識偏多 |

## Red flags
- FY25 GAAP 獲利幾乎歸零：淨利（歸普通股）-$59M、GAAP 營業利益 -$437M，非經常性項目 -$1.833B。
- FY25 OCF 下滑 32.8% 至 $2.92B，FCF 僅 $627M，同年股利 $796M 超過 FCF。
- 負債仍高：FY25 負債/權益 98%；淨債務 / EBITDA 由 FY24 的 0.73x 升至 FY25 的 2.67x，2026-07 仍為 2.00x。
- 流動比率 1.01x（FY25）至 1.11x（2026-07），營運資金緩衝薄。
- 利息覆蓋偏弱：以現金利息支付 $1.018B 計，FY25 EBIT 覆蓋約 1.6x；損益表淨利息與現金利息差距需核對。
- 股本持續微增（TTM +0.7%），SBC（TTM $795M）高於買回（TTM $547M）。
- 內部人 6 個月淨賣出 $38.48M，無公開市場買進；CEO 大額賣出價 $60–68，高於現價 $42.14。
- 空單比例提升：50.36M 股（+8.5% MoM），佔流通股 4.36%。
- 治理：yfinance 薪酬風險 9/10。
- 估值口徑分歧：forward P/E 7.1x 與 GAAP trailing P/E 20.7x 差距大，估值結論高度依賴 non-GAAP 調整。
- 優先股（FY24 發行 $1.462B）優先分配，壓低歸普通股淨利。

## 資料備註（數據一致性與缺口）
1. yfinance `info` 的 TTM 欄位與季度報表不一致：totalRevenue $46.74B vs 報表四季加總 $41.87B（至 2026-07）；netIncomeToCommon $4.32B vs $2.68B；totalDebt $18.65B vs 2026-07 季報 $20.24B；ebitda $8.4B vs 報表正規化 EBITDA $7.01B。推測 info TTM 含 FQ4 FY26（2026-10-31）但季報快取未更新，無法驗證。本報告以季度報表為主，info 值僅供對照。FCF（info $4.29B vs 報表 $4.16B）與 OCF 大致接近。
2. `epsCurrentYear` $5.24 與季度 non-GAAP EPS（FQ1 $0.65、FQ2 $0.79、FQ4 $1.43，FQ3 缺值）難以對齊，請視為待核對。
3. 淨債務定義：FY25 年度口徑扣除租賃負債 $1.71B；2026-07 季報口徑未扣，見 Cashflow & balance sheet 段。
4. 利息：FY25 現金利息支付 $1.018B 與損益表淨利息 −$175M 差距大，未能於工具資料內解釋。
5. DATA_UNAVAILABLE 項目：同業中位數估值、分部營收占比、管理層指引、FY26 全年實際數（報表僅至 2026-07 季）、TTM 現金利息支付。
6. 執行中 scratchpad 內 balance_sheet.json 曾被其他程序覆寫（內容為非 HPE 的 6 月年度資料，股數約 6.57 億）。本報告資產負債表數字均已改以直接重抓的 HPE balance_sheet（10 月年度，FY25 股數 1.318B）與 quarterly_bs 為準，未採用被覆寫版本。
7. 本次未發現 as-of（2026-12-12）之後的已發生數據；2027-03-02 財報與 2027-01-08 股利發放為未來排程。

FUNDAMENTALS REPORT COMPLETE
