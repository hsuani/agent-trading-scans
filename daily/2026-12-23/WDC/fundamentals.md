# Fundamentals — WDC as of 2026-12-23

資料說明：分析基準日 2026-12-23。價格取自 yfinance fast_info 快取（feed=cnyes，cached_at 2026-12-22 13:51 UTC），Yahoo 即時連線在本環境遭 proxy 403 拒絕，屬正常快取回退。財報為 FY（6 月結）年度與季度資料，最新季為 2026-09-30（FY27 Q1）。未發現晚於 2026-12-23 的實際財務數據；2027-01-28 為尚未發生的預定財報日。金額以 USD 表示（B = 十億美元，M = 百萬美元），全文未使用億。

## Executive summary

WDC 在 FY26（2026-06 結束）營收 12.92B USD、年增 35.7%，TTM 營收 14.48B 且最新季年增 55.5%，營業利益率由 FY25 的 22.4% 升至 TTM 40.7%，財務體質由 FY25 淨負債 2.60B 轉為 Sep-26 約 0.53B 淨現金。FY26 GAAP 淨利 9.30B 含約 6.50B 的業務出售收益與約 5% 的異常低稅率，正常化淨利僅 3.78B，故 GAAP 獲利指標不宜直接外推；以 TTM 計 P/E 12.9x、forward P/E 9.2x、EV/EBITDA 21.7x，估值在盈餘高峰期看似不貴，但 P/B 14.7x 與 EV/EBITDA 偏高，且 beta 2.37 與價格較 200 日均線低約 14% 顯示波動與循環風險偏高。

## Revenue & profitability

- **營收趨勢**：FY23 6.26B → FY24 6.32B（+1.0%）→ FY25 9.52B（+50.7%）→ FY26 12.92B（+35.7%）。3 年 CAGR（FY23→FY26）約 27.4%，2 年 CAGR（FY24→FY26）約 43.0%。季度營收依序為 Sep-25 2.82B、Dec-25 3.02B、Mar-26 3.34B、Jun-26 3.75B、Sep-26 4.38B，最新季年增 55.5%，與 info 的 revenueGrowth 0.555 一致。
- **季度加總核對**：FY26 四季營收加總 12.919B、營業利益加總 4.599B、淨利加總 9.298B，與年度數字吻合。
- **產品與分部**：yfinance 未提供分部拆分。longBusinessSummary 顯示業務以 HDD（內接式硬碟、資料中心硬碟與平台、外接與 NAS 等）為主。快閃記憶體業務已不在 WDC 本體內（依使用者提示之 SanDisk 分拆背景），歷史收入是否已追溯調整為續營口徑工具未明示；FY26 現金流量表中 Net Income Discontinuous Operations 於 FY23–FY25 有非零值，顯示歷史數字可能含已停業/出售業務的拆分影響，比較 FY23–FY25 時需留意可比性。
- **毛利率**：FY23 22.2%、FY24 28.1%、FY25 38.8%、FY26 48.8%；TTM 52.6%（與 info grossMargins 0.526 一致），Sep-26 單季 57.8%。
- **營業利益率**：FY23 −6.4%、FY24 1.5%、FY25 22.4%、FY26 35.6%；TTM 40.7%（info operatingMargins 0.409）；Sep-26 單季 47.7%。
- **淨利率**：GAAP FY26 72.0%（9.298B ÷ 12.919B），受一次性收益扭曲；正常化 FY26 29.3%（3.781B ÷ 12.919B）；正常化 FY25 22.2%。TTM 淨利率 69.2%（info profitMargins 0.692）。
- **ROE / ROIC / ROA**：info ROE 129.6%、ROA 25.9%（Yahoo 口徑，含一次性收益與低權益基數）。以 FY26 平均權益（5.54B 與 8.86B 平均約 7.2B）估算，正常化 ROE 約 52%（3.781 ÷ 7.2，自算）。ROIC 工具未提供，自算 TTM 約 50%（TTM 營業利益 5.89B × (1 − 25% 假設稅率) ÷ Sep-26 投入資本約 8.82B，投入資本 = 權益 9.35B + 債務 0.79B − 現金 1.31B），稅率 25% 為假設值。
- **研發**：Sep-26 單季研發 283M，約占營收 6.5%，近四季研發維持約 283–294M，絕對金額穩定、占比隨營收放大而下降。

## Cashflow & balance sheet

**現金流品質**
- 營運現金流：FY24 −0.29B、FY25 1.69B、FY26 3.93B；TTM 4.86B（與 info operatingCashflow 4.861B 一致）。
- 資本支出：FY23 0.82B、FY24 0.49B、FY25 0.41B、FY26 0.42B（占營收 3.2%）；TTM 0.57B（占營收 4.0%）；Sep-26 單季 227M（占營收 5.2%），支出明顯回升。
- 自由現金流（OCF − Capex）：FY24 −0.78B、FY25 1.28B、FY26 3.51B；FY26 FCF 利潤率 27.2%，TTM 由季度加總約 4.29B，FCF 利潤率約 29.6%。
- **FCF / NI**：FY26 GAAP 0.38（受收益扭曲）；FY26 FCF ÷ 正常化淨利 0.93，達 0.9 健康門檻；FY25 FCF ÷ GAAP 淨利 0.69。
- **FCF 定義差異**：info freeCashflow 為 2.73B，與季度 OCF − Capex 加總的 4.29B 不一致，本報告以自算值為主。

**資產負債表（USD B）**

| 科目 | Jun-25 | Jun-26 | Sep-26 |
|---|---|---|---|
| 現金及約當現金 | 2.11 | 1.58 | 1.31 |
| 總債務 | 4.71 | 1.05 | 0.79 |
| 淨負債（負值為淨現金） | 2.60 | −0.53（自算） | −0.53（自算） |
| 股東權益 | 5.54 | 8.86 | 9.35 |
| 總資產 | 14.00 | 13.86 | 14.24 |
| 流動比率 | 1.08（5.86 ÷ 5.42） | 1.33（5.63 ÷ 4.24） | 1.43（5.87 ÷ 4.09） |

- **負債權益比**：Jun-25 85%，Sep-26 約 8.4%（總債務 0.79B ÷ 權益 9.35B）。info debtToEquity 9.86% 與之接近。
- **利息負擔**：利息費用 FY24 0.41B、FY25 0.36B、FY26 0.17B，隨債務下降而減少。
- **存貨**：Dec-25 1.35B → Mar-26 1.36B → Jun-26 1.51B → Sep-26 1.78B，Sep-26 季增約 18%，與營收季增（約 17%）同步，需觀察後續去化。
- **快速比率**：info quickRatio 0.867。

## Capital allocation & insider signal

**資本配置**
- **買回**：FY25 0.15B、FY26 2.59B；TTM 買回 3.04B（Dec-25 0.62B、Mar-26 0.75B、Jun-26 0.67B、Sep-26 1.00B），買回節奏加速。
- **股利**：每股股利 0.70 USD（info dividendRate），殖利率 0.18%，payout ratio 1.9%。TTM 現金股利約 0.20B，以 TTM FCF 4.29B 計股利保障倍數約 21 倍。除息日（exDividendDate 2026-12-04，由 epoch 換算）已過。
- **TTM 股東回報**：買回 + 股利約 3.24B，約為 TTM FCF 的 76%。
- **股本變化**：流通股數 FY23 322M → FY24 343M → FY25 347M → FY26 361M → Sep-26 374M；Dec-25 340M 至 Sep-26 374M 約增 10%，同期仍有大量買回。工具未說明增加原因（股權激勵、發行或分拆相關調整），需由 10-Q 查證。SBC TTM 約 0.23B。
- **債務**：FY26 償還債務 2.88B、新增 1.95B，淨償還約 0.94B。

**內部人交易（最近 6 個月，2026-06-23 起）**
- 賣出：14 筆、約 57.7K 股，估計金額約 22.8M USD（部分交易為價格區間，以區間中點估算）。主要賣方：CEO Tan Irving 約 40K 股（約 15.1M USD）、CLO Tregillis 約 6.3K 股（約 2.6M USD）、Streeter 5.6K 股（約 2.5M USD）、Cole 4K 股（約 1.8M USD）、Gubbi 1.8K 股（約 0.8M USD）。
- 買進：無公開市場買入紀錄。
- 其他：2026-12-01 CEO 有 209K 股贈與（ownership I，間接持有）；另有少量授予（約 52K 股）與贈與/稅務相關交易。
- 規模：估計賣出金額約占市值 137.2B 的 0.017%，相對市值屬小額；但全部為賣出、無買進，屬偏中性偏謹慎的訊號。內部人直接持股 heldPercentInsiders 僅 0.37%。
- 注意：工具輸出的 Insider 列表涵蓋約 13 個月，本段僅統計 6 個月視窗。

**機構持股**：機構持股 89.2%（2,433 家）。前五大（Sep-30 13F）：BlackRock 9.09%（34.0M 股，季增 3.3%）、FMR 8.43%（31.6M 股，季增 21.5%）、Vanguard Capital Management 6.16%、Capital World Investors 5.75%（季增 29.7%）、State Street 4.47%。空單：shortPercentOfFloat 3.24%（12.1M 股），前月 19.4M 股，月減約 37.5%，short ratio 1.48 天。

## Valuation

以 USD 366.45（fast_info 快取價）與市值 137.17B USD（366.45 × 374.3M 股，已核對）計算：

- **P/E**：trailing 12.9x（366.45 ÷ EPS 28.43）；forward 9.2x（forwardEps 39.70）。PEG 0.31（info）。
- **EV/EBITDA**：21.7x（EV 136.78B ÷ TTM EBITDA 6.31B，info 數字已核對）。FY26 正常化 EBITDA 4.64B 口徑下約 29.5x。
- **P/S**：TTM 9.5x（137.17B ÷ TTM 營收 14.48B）。
- **P/FCF**：自算 TTM 約 32.0x（137.17B ÷ 4.29B）；info 口徑 freeCashflow 2.73B 下為 50.3x。
- **P/B**：14.7x（bookValue 24.995 USD/股）。
- **與同業中位數比較**：工具未提供同業資料。以下為估計值，非工具輸出：IT 硬體/儲存同業 trailing P/E 約 25–30x、EV/EBITDA 約 15–20x、P/S 約 3–5x、P/B 約 3–5x。依此估計，WDC 的 P/E 與 forward P/E 低於同業，EV/EBITDA 與 P/B 高於同業，反映市場對盈餘循環高點的折價與對 HDD 需求成長的溢價並存。
- **分析師共識**：24 位，recommendationMean 1.54（偏買進），目標價均值 569.5 USD（較現價 +55%），高 900 / 低 300 USD。
- **價格位置**：現價 366.45；50 日均線 326.46（現價高約 12%）；200 日均線 426.60（現價低約 14%）；52 週區間 171.26–799.87 USD，波動極大。beta 2.37。當日區間 357.24–367.67。

## Key catalysts

- **下次財報**：2027-01-28（yfinance earnings_dates，尚未公布），EPS 預估 5.87 USD。
- **上次財報**：2026-10-22，EPS 4.64 USD，優於預估 4.10（+13.2%）。近 12 季（2023-10 起）的 EPS surprise 皆為正向，但 2024-04 曾出現 +311.6% 的極端偏離，顯示預估誤差大、盈餘可見度仍偏低。
- **盈餘動能**：trailing EPS 28.43 → forward EPS 39.70，隱含約 40% 盈餘成長預期；季度 EPS 預估由 Oct-26 的 4.10 上升至 Jan-27 的 5.87。
- **業務結構**：快閃業務剝離後，業務集中於 HDD，資料中心需求為主要驅動；Sep-26 季毛利率 57.8% 為近期高點，後續能否維持是關鍵。
- **資本配置**：買回節奏加速（Sep-26 單季 1.00B），是否持續將影響股本變動方向。
- **非核心項目**：business summary 提及與 Open Quantum Design 合作量子糾錯技術，對財務影響未在工具資料中體現。

## Metrics table

單位：USD B（除非另標），比率為百分比或倍數。YoY 欄位以最新可比期計算。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Revenue（FY26, USD B） | 12.92 | +35.7%（FY25 +50.7%） | n/a（估計成長中位數不適用） | 高成長 |
| 季營收（Sep-26, USD B） | 4.38 | +55.5% | n/a | 強勁 |
| 毛利率 Gross margin（TTM） | 52.6% | FY25 38.8%，+13.8pt | 約 40–50%（估計） | 優於同業（估計） |
| 營業利益率 Operating margin（TTM） | 40.7% | FY25 22.4%，+18.3pt | 約 15–25%（估計） | 優 |
| 淨利率 Net margin（正常化 FY26） | 29.3% | FY25 22.2%，+7.1pt | 約 10–15%（估計） | 優（GAAP 72.0% 不可用） |
| ROE（info，Yahoo 口徑） | 129.6% | n/a | 約 15–20%（估計） | 失真，參考正常化 ROE 約 52% |
| ROIC（自算，TTM，假設稅率 25%） | 約 50% | n/a | 約 10–15%（估計） | 優（估算） |
| 營運現金流 OCF（FY26, USD B） | 3.93 | FY25 1.69，+132% | n/a | 改善 |
| FCF 利潤率 FCF margin（FY26） | 27.2% | FY25 13.4% | 約 10–20%（估計） | 優 |
| FCF / 正常化淨利（FY26） | 0.93 | FY25 0.61 | 約 0.8–1.0（估計） | 健康 |
| 流動比率 Current ratio（Sep-26） | 1.43 | Sep-25 1.21 | 約 1.5–2.0（估計） | 中性 |
| 負債權益比 Debt/Equity（Sep-26） | 約 8.4% | Sep-25 約 77% | 約 30–60%（估計） | 優 |
| 淨負債 Net debt（Sep-26, USD B） | −0.53（淨現金，自算） | Sep-25 +2.64 | n/a | 改善 |
| 資本支出占營收 Capex/Revenue（FY26） | 3.2% | FY25 4.3% | 約 5–8%（估計） | 低資本需求 |
| 買回 Buyback（TTM, USD B） | 3.04 | FY25 0.15（FY26 2.59） | n/a | 積極 |
| 股利保障 Dividend coverage（TTM FCF ÷ 股利） | 約 21x | n/a | n/a | 極高保障 |
| 股利殖利率 Dividend yield | 0.18% | n/a | 約 1–2%（估計） | 低 |
| 內部人 6 個月淨交易（估計, USD M） | 約 −22.8（賣出，無買進） | n/a | n/a | 偏謹慎 |
| 內部人淨賣出占市值 | 約 0.017% | n/a | n/a | 規模小 |
| P/E（trailing） | 12.9x | n/a | 約 25–30x（估計） | 低於同業 |
| P/E（forward） | 9.2x | n/a | 約 20–25x（估計） | 低於同業 |
| EV/EBITDA（TTM） | 21.7x | n/a | 約 15–20x（估計） | 略高於同業 |
| P/FCF（自算 TTM） | 約 32.0x | n/a | 約 20–25x（估計） | 偏高 |
| P/S（TTM） | 9.5x | n/a | 約 3–5x（估計） | 偏高 |
| P/B | 14.7x | n/a | 約 3–5x（估計） | 偏高 |
| 分析師目標價均值 vs 現價 | 569.5 vs 366.45（+55%） | n/a | n/a | 共識偏多 |
| Beta | 2.37 | n/a | 約 1.0–1.5（估計） | 高波動 |
| 價格 vs 200 日均線 | −14% | n/a | n/a | 弱於長期均線 |
| 機構持股 Institutional ownership | 89.2% | n/a | n/a | 高 |
| 股本 Shares outstanding（Sep-26, M） | 374 | Dec-25 340（+10%） | n/a | 股本擴張需查證 |
| 下次財報 Next earnings | 2027-01-28（EPS 預估 5.87） | n/a | n/a | 待公布 |

## Red flags

- **一次性收益扭曲獲利**：FY26 GAAP 淨利 9.30B 含 Gain On Sale Of Business 約 6.50B，稅率僅約 4.9%（稅費 0.48B ÷ 稅前 9.91B）。正常化淨利 3.78B。GAAP ROE、淨利率、P/E 均被扭曲，不宜直接外推。
- **股本擴張**：流通股數 Dec-25 340M → Sep-26 374M（約 +10%），同期 TTM 買回 3.04B，淨增資需查 10-Q 確認來源（SBC、發行或分拆相關調整）。
- **季度資料一致性**：quarterly_fin 的 Normalized Income 於 Jun-26 季為 −3.28B，與同季淨利 3.07B 矛盾，且四季加總（約 3.56B）與年度正常化 3.78B 不一致，正常化季度數據不可用。
- **FCF 定義不一**：info freeCashflow 2.73B 與自算 TTM 4.29B 差距約 1.6B，估值倍數（P/FCF 32x 或 50x）因口徑而異。
- **價格資料不一致**：fast_info last_price 366.45（快取），info fulldayPrice 345.99 且 fulldayChange −5.58%，bid 375 高於 ask 340（不合理）。本報告以 366.45 計算，使用前應以即時行情複核。
- **循環與盈餘高點風險**：毛利率由 22% 升至 53%、營業利益率由 −6% 升至 41%，屬 HDD 需求與價格循環高點的典型特徵，後續若景氣反轉，獲利下修幅度可能極大；歷史 EPS surprise 亦有 −225% 等極端值。
- **估值分歧**：P/E 9.2x forward 偏低，但 P/B 14.7x、P/S 9.5x、EV/EBITDA 21.7x 偏高，市場是否認定當前獲利可持續，決定估值判斷。
- **內部人全數為賣出**：6 個月內無公開市場買入，CEO 亦有賣出，儘管金額相對市值小。
- **存貨增速**：Sep-26 存貨季增約 18%、較 Dec-25 增約 32%，需留意需求是否跟上。
- **治理風險分數**：Yahoo 治理評分 auditRisk 5、shareholderRightsRisk 5（overallRisk 2，boardRisk 3、compensationRisk 2）。
- **歷史可比性**：FY23–FY25 有 discontinued operations 項目，歷史收入與利潤率可能已依續營口徑調整；Total Debt 在 info（0.92B）與 Sep-26 季報（0.79B）之間亦有差異。
- **資料缺口**：FY22 所有欄位為 null；FY26 Net Debt 為 null（本報告以現金減總債務自算）；Jun-25 季度資料為 null；ROIC 與同業中位數工具未提供，已以估算或估計值標示。

FUNDAMENTALS REPORT COMPLETE
