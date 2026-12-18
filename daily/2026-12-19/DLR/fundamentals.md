# Fundamentals — DLR as of 2026-12-19

資料說明：本報告以 `pipeline/tools/yf` 輸出為準（data source 多為 `cache`，cached_at 2026-12-18，屬正常情況）。貨幣單位為 USD，統一以 B（十億美元）/ M（百萬美元）標示，未使用 億。年度數字為 FY（12/31 結束），季度數字取自 yfinance quarterly 欄位。報表中有 2026-06-30 季度在 quarterly_fin / quarterly_bs 欄位缺漏（只有 cashflow 欄位有空值），TTM 數字以 yfinance `info` 為準。

## Executive summary

Digital Realty（DLR）營收維持雙位數成長（FY2025 營收 6.11B，YoY +10.0%；2026 年 Q3 營收 1.90B，YoY +20.6%），以資料中心 REIT 而言營運面仍強，分析師共識為 Strong Buy（mean 1.38，33 位）。然而財務體質承受明顯壓力：淨負債/EBITDA 約 5.5x、流動比率 0.43x、2026 年 Q3 流通股數較 YE2025 增加 9.1%（大量股權增資以支應 acquisition 與開發），且 GAAP 獲利大部分來自資產處分收益，正常化 ROE 僅約 2.8%。估值方面，以 trailing GAAP P/E 70.8x、forward P/E 57.6x、EV/EBITDA 26.1x 看，市場價格已反映高成長預期；以估算 FFO 計算 P/FFO 約 26.5x，屬偏貴區間但仍低於多數高成長 data center 同業（同業數字未於資料中取得，此處僅為估計）。整體財務健康度為「營收成長強、槓桿與股權稀釋偏高、獲利品質需留意」，估值吸引力中性偏貴。

## Revenue & profitability

**營收與成長**

| 指標 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| Operating Revenue（B USD） | 4.69 | 5.48 | 5.56 | 6.11 |
| YoY | n/a | +16.7% | +1.4% | +10.0% |

- 3 年 CAGR（FY2022–FY2025）：約 +9.2%。yfinance 年度損益表僅提供 2022–2025 四年，無 5 年 CAGR。
- 季度 YoY：Operating Revenue 2026 Q3 為 1.90B，對應 2025 Q3 1.58B，YoY +20.6%；Q1 2026 1.64B（與 2025 Q1 比對缺漏，標示 n/a）。
- TTM 營收（info.totalRevenue）：7.08B；info.revenueGrowth = +20.7%。TTM 與 FY2025 差異來自 2026 年營收成長，與季度趨勢一致。
- 分部（Data Center / Interconnection 等）營收占比：資料中 longBusinessSummary 僅描述業務範圍（300+ facilities、55+ metros、30+ countries），未提供分部數字，標示 DATA_UNAVAILABLE。

**獲利能力**

| 指標 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| Gross margin（Gross Profit / Revenue） | 57.0% | 52.6% | 54.7% | 55.4% |
| Operating margin | 14.1% | 13.3% | 13.6% | 15.1% |
| Normalized Income margin | 7.0% | 5.5% | 5.8% | 9.7% |
| Net margin（GAAP，含資產處分收益） | 8.1% | 17.3% | 10.8% | 21.4% |

- GAAP Net Income FY2025 為 1.31B，但其中 Gain On Sale Of Security 為 0.996B（FY2024 為 0.596B），是高度非經常性收益，GAAP 淨利率 21.4% 不具代表性。Normalized Income FY2025 為 0.59B（margin 9.7%）。
- ROE：info.returnOnEquity = 3.34%（TTM）。以 FY2025 普通股淨利 1.27B / 平均普通股權益約 21.4B 估算約 5.9%；以 Normalized Income 估算約 2.8%。
- ROIC（估算）：FY2025 Operating Income 0.92B × (1 − 2.4% 有效稅率) / 平均 Invested Capital 約 39.0B ≈ 2.3%。REIT 資金成本一般高於此水準（估計 6–7%），顯示資本報酬率偏低，目前成長主要靠規模擴張而非單位效率提升。
- 利息負擔：FY2025 Interest Expense 0.44B；Operating Income / 利息 = 2.1x；Normalized EBITDA / 利息 = 6.7x。

**FFO / AFFO（REIT 專用）**

- yfinance 未提供公司公告的 FFO、Core FFO、AFFO，標示 DATA_UNAVAILABLE。
- 以 Nareit 近似方式估算（僅供趨勢參考，非公司公告值）：FFO_est ≈ 普通股淨利 + Depreciation − Gain On Sale Of Security。
  - FY2023：約 1.74B，平均股數約 301M，FFO/sh_est ≈ 5.78
  - FY2024：約 1.78B，平均股數約 324M，FFO/sh_est ≈ 5.49
  - FY2025：約 2.21B，平均股數約 340M，FFO/sh_est ≈ 6.49（YoY 約 +18%）
- 估算的限制：未扣除 JV 調整、交易成本、非現金租金調整等；gain 項目可能包含非不動產收益，因此 FFO_est 的絕對值有誤差。2024 年下滑與 2025 年回升的幅度受 gain 與股數加權影響大，不宜作為精確數字使用。
- AFFO 需扣除 recurring capex 與 straight-line rent，資料中無法拆分維護性資本支出，標示 DATA_UNAVAILABLE。

**Occupancy / utilization / same-store growth**：yfinance 無此欄位，標示 DATA_UNAVAILABLE。

## Cashflow & balance sheet

**現金流品質**

| 指標 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|
| Operating Cash Flow（= Free Cash Flow in yfinance，B USD） | 1.66 | 1.63 | 2.26 | 2.41 |
| FCF margin（OCF / Revenue） | 35.4% | 29.8% | 40.7% | 39.5% |
| OCF / 淨利（GAAP） | 4.39x | 1.72x | 3.75x | 1.84x |

- yfinance 的 Free Cash Flow 等於 OCF（投資性不動產支出列於投資活動），因此 FCF 定義為 OCF。若扣除 Purchase Of Investment Properties，FY2025 為 2.41 − 3.18 = −0.77B，代表資本支出與收購遠超營運現金流，需依賴外部融資。
- FCF / NI：GAAP 淨利含大額處分收益，比率 1.84x 高估品質；以 FFO_est 計算 OCF / FFO_est ≈ 1.09x，屬健康範圍（>0.9）。
- 2026 Q3 單季 OCF 為 0.38B，對比 2025 Q3 0.65B，YoY −41.4%，需於下季追蹤是否為營運資金時點因素。

**資產負債表（REIT 結構性高槓桿）**

| 指標 | FY2025（12/31） | 2026 Q3（09/30） |
|---|---|---|
| Total Debt（B USD） | 19.66 | 20.69 |
| Cash & Equivalents（B USD） | 3.45 | 0.80 |
| Net Debt（B USD） | 14.95 | 18.69 |
| Net Debt / Normalized EBITDA（FY25） | 5.08x | — |
| Net Debt / TTM EBITDA（info 3.37B） | — | 5.55x |
| Total Debt / Total Assets | 39.8% | 36.6% |
| Total Debt / Common Equity | 0.89x | 0.76x |
| Current Ratio | 1.10x | 0.43x |
| Working Capital（B USD） | +0.48 | −3.52 |

- 注意：info.currentRatio = 0.575，與 BS 依 Total Current Assets / Total Current Liabilities 計算的值不一致，本報告以 BS 計算值為準。
- info.totalDebt（20.89B）、info.totalCash（0.84B）與 2026 Q3 BS（20.69B、0.80B）略有差異，可能為不同 as-of 日期，以 BS 為準。
- Investment Properties 由 2025 年底 26.43B 增至 2026 Q3 34.65B（+31.1%），同期 Working Capital 由正轉負，顯示資本支出以短期或額度融資支應，流動性緩衝變薄。
- 利息覆蓋：Normalized EBITDA / Interest 6.7x，仍屬可接受，但 GAAP Operating Income 覆蓋僅 2.1x。
- 商譽與無形資產 11.85B（佔總資產約 24%），若需認列減損將影響帳面淨值。

## Capital allocation & insider signal

**資本配置**

- Purchase Of Investment Properties（資本支出 / 不動產開發收購）：FY2022 2.64B、FY2023 3.53B、FY2024 2.83B、FY2025 3.18B；FY2025 佔 OCF 132%。
- Purchase Of Business（併購）：FY2025 0.84B。
- Cash Dividends Paid：FY2025 1.73B（FY2024 1.63B，YoY +5.8%）。
- 股息覆蓋（以 OCF 計）：OCF / 股息 = 1.40x；股息 / OCF = 71.7%（FY2024 為 72.2%）。
- 買回：FY2022–FY2025 皆無買回（Repurchase Of Capital Stock 為 0 或 n/a）。
- 股權募資：Issuance Of Capital Stock FY2024 3.65B、FY2025 1.11B；2026 Q1 0.87B、Q3 0.46B（Q2 缺漏）。流通股數由 FY2025 年底 343.6M 增至 2026 Q3 374.9M，+9.1%（約 9 個月）。稀釋效應需於每股 FFO 判讀時扣除。

**股息**

- 年化股息 dividendRate = 4.88 USD（季配 1.22 USD）；殖利率 2.83%；5 年平均殖利率 3.27%。
- 最近除息日 2026-12-15（已於分析日前生效）；Yahoo 欄位 dividendDate（派息相關）為 2027-01-15，屬未來排程。
- Payout ratio（GAAP）：info.payoutRatio = 206%，因 GAAP EPS 受處分收益與折舊影響，不具參考性。以 FFO_est 計算股息占比約 75%（4.88 / 6.49），以 OCF 計算約 72%。

**內部人交易（近 6 個月，2026-06-19 至 2026-12-19）**

| 日期 | 人員 | 職位 | 類型 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-08-21 | Rajesh Kalathur | Director | 買進 @177.00 | 2,829 | 0.50 |
| 2026-07-29 | Robert Joseph Meyer Jr | Officer | 賣出 @178.89 | 5,000 | 0.89 |
| 2026-07-29 | Ruth T. Dowling | General Counsel | 賣出 @169.54–174.96 | 1,791 | 0.31 |
| 2026-10-30 | Juan Hernandez Font | Officer | 賣出 @189.63 | 592 | 0.11 |

- 近 6 個月買進 0.50M（1 筆），賣出約 1.32M（3 筆），淨賣出約 0.82M。金額相對市值 66.27B 僅約 0.002%，規模極小，不構成明顯方向性訊號。
- 其餘為 2026-03-10 與 2026-02-25 等季度例行 Stock Award（無現金流）。
- 2026 年 3 月前後曾有 CEO Steven Vondran（賣出 6.31M）、COO Eugene Noel（賣出 7.87M）等大額行權後賣出（2026-03-02 至 03-04，合計約 14.2M 現金賣出），但已超出 6 個月窗口，僅作背景參考。
- 內部人持股比例 heldPercentInsiders = 0.03%（yfinance 值），內部人持股極低。

**機構持股**：institutionsCount 1,832；前五大為 BlackRock 11.4%、Vanguard（PM） 8.4%、Cohen & Steers 7.1%、Vanguard（CM） 6.3%、State Street 5.8%（資料日期 2026-09-30）。Norges Bank 於 2026-06-30 持股較前期減少 12.3%。

## Valuation

以 2026-12-18 cache 價格 172.14 USD 計算（info.regularMarketTime 2026-12-17）。

| 估值指標 | 數值 | 計算基礎 |
|---|---|---|
| Market Cap | 66.27B USD | info.marketCap，驗證：172.14 × 385.0M 股 ≈ 66.27B |
| Enterprise Value | 88.04B USD | info.enterpriseValue |
| Trailing P/E（GAAP） | 70.8x | EPS TTM 2.43 |
| Forward P/E（GAAP） | 57.6x | EPS fwd 2.99 |
| FY2026 EPS 估計 | 3.29 | epsCurrentYear，與 2026 前三季已公告 EPS 合計 1.69 相比，隱含 Q4 約 1.60，遠高於季度 run-rate（約 0.6），應視為含一次性收益的估計值 |
| P/FFO（估算） | 約 26.5x | 172.14 / FFO_est 6.49 |
| EV / EBITDA（TTM） | 26.1x | info.enterpriseToEbitda，EBITDA TTM 3.37B |
| EV / EBITDA（FY2025 Normalized） | 29.9x | 88.04B / 2.95B |
| P / OCF（FY2025） | 27.5x | 66.27B / 2.41B |
| P / OCF（TTM） | 24.6x | 66.27B / 2.70B（info.operatingCashflow） |
| P / S（TTM） | 9.4x | 66.27B / 7.08B |
| P / B | 2.36x | info.priceToBook |
| Dividend Yield | 2.83% | dividendRate 4.88 / 172.14 |

- 同業比較：yfinance 未提供同業數據，sector median 數值為估計值（REIT 類股一般區間），非實際抓取。
- 股價位置：收盤價 172.14 低於 52 週高點 208.14（−17.3%），高於 52 週低點 148.15（+16.2%）；低於 50 日均線 173.44（−0.7%）與 200 日均線 183.53（−6.2%）。
- 分析師目標價：mean 222.45、median 225.00、high 250.00、low 190.00（33 位）；相對現價，mean 目標價隱含 +29.2% 上行空間（分析師資料，非本報告判斷）。
- 估值結論：以 GAAP 與 EV/EBITDA 衡量估值偏貴；以 FFO_est 衡量 P/FFO 約 26.5x 亦屬高位。估值是否合理取決於 data center 高成長與 AI 需求延續的假設，本基本面報告不提供交易建議。

## Key catalysts

- **下次財報**：yfinance 估計日期 2027-02-11（isEarningsDateEstimate = True，屬未來估計）；Q4 2026 EPS 估計 0.43。
- **最近一次財報**：2026-10-29 公告 Q3 2026 EPS 0.61，優於估計 0.57（+5.7%）。前一季（2026-07-23）EPS 0.62，低於估計 0.73（−15.0%）。近四季 EPS 超預期/不及次數為 3 勝 1 負（以 yfinance 列表計）。
- **股息**：最近除息 2026-12-15（1.22 USD）；下一派息排程 2027-01-15（yfinance dividendDate）。
- **融資與資本支出**：2026 Q1–Q3 的股權募資與 Investment Properties 擴張為後續每股 FFO 與槓桿變化的關鍵，需於下次財報的 guidance 中驗證。
- **Guidance**：yfinance 未提供公司 FFO / Revenue guidance，標示 DATA_UNAVAILABLE。
- **分部與 same-store**：yfinance 無資料，標示 DATA_UNAVAILABLE。
- **資料日期提醒**：本報告引用之最晚事件日為 2026-10-30（內部人交易）與 2026-12-15（除息）；未引用任何 2026-12-19 之後的實際數據。2027-01-15 派息與 2027-02-11 財報為未來排程／估計，非已發生數據。

## Metrics table

金額單位：USD B（十億美元）／USD M（百萬美元）。比率以 % 或 x 表示。Sector median 欄位為估計值，非 yfinance 數據。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| Operating Revenue（USD B，FY2025） | 6.11 | +10.0% | n/a | 成長強 |
| Revenue TTM（USD B） | 7.08 | +20.7%（info） | n/a | 成長強 |
| 2026 Q3 Operating Revenue（USD B） | 1.90 | +20.6% | n/a | 成長強 |
| 3Y Revenue CAGR（FY22–25） | +9.2% | — | 約 5–8%（估計） | 優於 |
| Gross Margin（FY2025） | 55.4% | +0.7pt | n/a | 中性 |
| Operating Margin（FY2025） | 15.1% | +1.5pt | 約 25–35%（估計） | 偏弱 |
| Normalized Net Margin（FY2025） | 9.7% | +3.9pt | 約 10–15%（估計） | 偏弱 |
| GAAP Net Margin（FY2025，含處分收益） | 21.4% | +10.6pt | — | 不具代表性 |
| ROE（TTM，info） | 3.3% | — | 約 5–8%（估計） | 偏弱 |
| ROIC（估算，FY2025） | 2.3% | — | 約 5–6%（估計） | 偏弱 |
| FFO/sh（估算，FY2025） | 6.49 | +18% | n/a | 改善中，但估算 |
| FFO 公司公告值 | DATA_UNAVAILABLE | — | — | — |
| AFFO/sh | DATA_UNAVAILABLE | — | — | — |
| FCF Margin（OCF / Revenue，FY2025） | 39.5% | −1.2pt | 約 30–40%（估計） | 健康 |
| OCF / 股息（FY2025） | 1.40x | — | 約 1.2–1.5x（估計） | 可接受 |
| 股息占 OCF（FY2025） | 71.7% | −0.5pt | — | 可接受 |
| 股息占 FFO_est | 約 75% | — | 約 70–85%（估計） | 中性 |
| Net Debt（USD B，2026 Q3） | 18.69 | +25.0%（vs FY25 14.95） | — | 偏高 |
| Net Debt / TTM EBITDA（2026 Q3） | 5.55x | — | 約 5–6x（估計） | 偏高 |
| Total Debt / Total Assets（2026 Q3） | 36.6% | −3.2pt（vs FY25） | 約 40–50%（估計） | 可接受 |
| Total Debt / Common Equity（2026 Q3） | 0.76x | — | 約 0.8–1.2x（估計） | 中性 |
| Current Ratio（2026 Q3） | 0.43x | 由 1.10x 降至 0.43x | 約 1.0x（估計） | 紅旗 |
| Interest Coverage（Normalized EBITDA/利息） | 6.7x | — | 約 3–5x（估計） | 可接受 |
| 流通股數（2026 Q3，M） | 374.9 | +9.1%（vs FY25 343.6） | — | 稀釋中 |
| 股權募資（FY2025，USD B） | 1.11 | −70%（vs FY24 3.65） | — | 持續依賴 |
| 買回（FY2025） | 0 | — | — | 無買回 |
| Capex（Investment Properties，FY2025，USD B） | 3.18 | +12.3% | — | 擴張中 |
| 內部人 6 個月淨交易（USD M） | −0.82 | — | — | 規模小，無明顯訊號 |
| Dividend Yield | 2.83% | — | 約 3.5–4.5%（估計） | 略低於同業估計 |
| Trailing P/E（GAAP） | 70.8x | — | 約 15–25x（估計，REIT 以 P/FFO 為主） | 偏貴（GAAP 失真） |
| Forward P/E（GAAP） | 57.6x | — | 同上 | 偏貴 |
| P/FFO（估算） | 約 26.5x | — | 約 15–20x（估計） | 偏貴 |
| EV / EBITDA（TTM） | 26.1x | — | 約 18–22x（估計） | 偏貴 |
| P / S（TTM） | 9.4x | — | 約 6–9x（估計） | 偏貴 |
| P / B | 2.36x | — | 約 1.5–2.5x（估計） | 中性偏高 |
| 分析師共識 | Strong Buy（1.38，33 位） | — | — | 正面 |
| 分析師 mean 目標價 | 222.45 USD（隱含 +29.2%） | — | — | 正面（分析師觀點） |

## Red flags

- **獲利品質**：GAAP 淨利 1.31B 中，Gain On Sale Of Security 約 0.996B（FY2025），正常化淨利僅 0.59B，GAAP 數字高估可持續獲利能力。
- **流動性**：流動比率由 FY2025 的 1.10x 降至 2026 Q3 的 0.43x，Working Capital 轉為 −3.52B，短期債務 Current Debt 1.64B（2026 Q3）上升。
- **槓桿**：淨負債由 14.95B（FY2025 年底）增至 18.69B（2026 Q3），+25%，Net Debt / TTM EBITDA 5.55x。
- **股權稀釋**：流通股數 +9.1%（約 9 個月），股權募資與資本支出並行，每股 FFO 成長需扣除稀釋。
- **資本支出超過營運現金流**：FY2025 Investment Properties 購買 3.18B > OCF 2.41B（132%），自由現金流（扣除擴張支出）為負。
- **單季現金流下滑**：2026 Q3 OCF 0.38B，YoY −41.4%；2026 Q2 季度資料在 quarterly_fin / quarterly_bs 缺漏，無法完整計算 2026 前三季 OCF 與 TTM 指標。
- **EPS 估計不一致**：FY2026 EPS 估計 3.29 需要 Q4 約 1.60，與季度 run-rate 差距大，可能包含一次性收益假設，forward P/E 的可靠性降低。
- **Q2 2026 EPS 不及預期**：2026-07-23 公告 EPS 0.62 vs 估計 0.73（−15.0%）。
- **ROIC 低於資金成本（估計）**：ROIC 約 2.3%，低於一般 REIT 資金成本估計（6–7%），價值創造效率存疑。
- **資料缺口**：AFFO、公司公告 FFO、same-store、occupancy、分部營收、guidance 皆 DATA_UNAVAILABLE；short interest 欄位（shortPercentOfFloat = 0.0、sharesShort 4,546）與其他數據不一致，不予採用。
- **數據一致性**：info.currentRatio（0.575）、info.totalCash（0.84B）與 BS 計算值有差異；institutional holder 持股合計超過 100%（institutionsPercentHeld = 100.3%），屬 13F 重複計算的已知現象，不影響判讀。

FUNDAMENTALS REPORT COMPLETE
