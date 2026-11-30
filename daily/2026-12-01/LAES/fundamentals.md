# Fundamentals — LAES (SEALSQ Corp) as of 2026-12-01

## Executive summary
SEALSQ（LAES）2025 年營收 18.25M USD、營業虧損 -39.8M USD、FCF -32.5M USD，仍處於高度燒錢、尚未獲利的階段；財務體質靠 2025 年約 429.3M USD 股權募資撐起，截至 2026-06-30 現金及約當現金 479.8M USD、總負債僅 7.14M USD，短期無償債壓力。估值面以 P/S 約 15.7x、P/B 約 0.71x 呈現，EPS 與 FCF 為負故 P/E、P/FCF 無意義，股價在 2026-11-30 單日大漲 25.2% 並伴隨約 21 倍均量的成交，但基本面與股價走勢背離，估值是否合理取決於營收能否持續放量且燒錢速度能否收斂。

資料時點說明：本報告以 2026-12-01 為 as-of 日期；工具快取時間為 2026-11-30 19:01 UTC，最新一季財報為 2026-06-30（Q2 2026 資產負債表），最新年報為 FY2025（2025-12-31）。未見晚於 2026-12-01 的資料。quarterly_fin 與 quarterly_cf 在快取中為空陣列，季度損益表與季度現金流量表為 DATA_UNAVAILABLE，TTM 數字僅引用 info 欄位。`ratings` 並非 yf.py 支援的子命令，分析師評等改用 rec_summary。`news` 回傳為空，DATA_UNAVAILABLE。

## Revenue & profitability
**營收趨勢（USD M，來源 financials 年報）**

| 年度 | Total Revenue | YoY | Gross Profit | 毛利率 | Operating Income | 營業利益率 | Net Income | 淨利率 |
|---|---|---|---|---|---|---|---|---|
| FY2022 | 23.20 | n/a | 9.80 | 42.2% | 2.58 | 11.1% | 5.77 | 24.9% |
| FY2023 | 30.06 | +29.6% | 14.05 | 46.7% | -4.14 | -13.8% | -3.27 | -10.9% |
| FY2024 | 10.98 | -63.5% | 3.73 | 34.0% | -17.19 | -156.6% | -21.20 | -193.1% |
| FY2025 | 18.25 | +66.2% | 8.63 | 47.3% | -39.80 | -218.1% | -34.19 | -187.3% |

- 3 年 CAGR（FY2022→FY2025）：約 -7.7%；2 年 CAGR（FY2023→FY2025）：約 -22.1%。營收呈大幅波動，2025 年雖較 2024 年成長 66.2%，但仍低於 2022 與 2023 水準，不宜以單年成長率外推。
- yfinance info 的 revenueGrowth 為 131.1%（TTM 口徑，基準期未揭露），與年報算出的 66.2% 口徑不同，兩者並列供參考；info 的 totalRevenue（TTM）為 24.58M USD。
- 費用結構：2025 年 R&D 12.48M USD、SG&A 38.56M USD（其中 G&A 25.79M、銷售與行銷 12.77M），SG&A 為營收的 2.1 倍，成本結構明顯超出營收規模。2025 年 Stock Based Compensation 為 11.26M USD。
- ROE（info，TTM）：-12.3%；ROA（TTM）：-8.4%；ROIC 估算（EBIT -33.98M / 年末 Invested Capital 463.19M）：約 -7.3%。
- 季度損益（quarterly_fin）：DATA_UNAVAILABLE。

**營收組合**：info.longBusinessSummary 描述業務包含 VaultIC 安全元件、量子抗性 RISC-V 安全晶片、安全 ARM 平台、智慧卡讀卡晶片、客製化晶片設計與 ASIC 服務、PKI 與 SaaS／憑證管理平台（INeS）、以及 WISeRobot 平台等。快取中無分部營收拆分，DATA_UNAVAILABLE。

## Cashflow & balance sheet
**現金流（USD M，來源 cashflow 年報）**

| 年度 | Operating CF | Capex | FCF | FCF margin | Stock Issuance | 期末現金 |
|---|---|---|---|---|---|---|
| FY2022 | 0.45 | -0.30 | 0.15 | 0.6% | 0 | 4.06 |
| FY2023 | -2.75 | -3.02 | -5.77 | -19.2% | 0 | 6.89 |
| FY2024 | -10.12 | -0.57 | -10.70 | -97.4% | 60.00 | 84.62 |
| FY2025 | -31.26 | -1.24 | -32.50 | -178.1% | 429.27 | 417.66 |

- FCF / NI：FY2025 為 0.95（-32.50 / -34.19），但兩者皆為負值，比率不具判讀意義（n/m）；以絕對值看，公司連續三年 FCF 為負且金額放大。
- FY2025 營運現金流出中，SBC 11.26M USD 為非現金項，約佔 OCF 的 36%；營運資金變動吸收 -8.86M USD，其中應付帳款與應計項目變動 -7.48M USD。
- 投資活動 FY2025 -35.31M USD，包含購買投資 -22.42M、併購支出 -10.55M（對應期末 Goodwill 5.66M、其他無形資產 20.95M），以及購買 PPE -0.74M、無形資產 -0.50M。

**資產負債表（USD M）**

| 項目 | FY2024 (2024-12-31) | FY2025 (2025-12-31) | Q2 2026 (2026-06-30) |
|---|---|---|---|
| Cash & Cash Equivalents | 84.62 | 417.66 | 479.80 |
| Total Debt | 8.88 | 8.00 | 7.14 |
| Net Cash（現金 - 總債務） | 75.74 | 409.66 | 472.66 |
| Total Assets | 97.57 | 504.18 | 614.64 |
| Current Assets | 93.06 | 449.64 | 521.81 |
| Current Liabilities | 16.89 | 28.25 | 36.16 |
| Current Ratio | 5.5x | 15.9x | 14.4x |
| Stockholders' Equity | 76.49 | 461.51 | 554.68 |
| Debt / Equity | 11.6% | 1.7% | 1.3% |
| Accounts Receivable | 3.60 | 12.38 | 19.09 |
| Inventory | 1.42 | 2.01 | 2.10 |
| Goodwill + 無形資產 | 0.00 | 26.61 | 42.10 |
| Retained Earnings | -41.91 | -76.11 | n/a |

- 負債結構極輕：2025 年底總負債 42.67M USD，其中 Long Term Debt 0.99M、Long Term Capital Lease 5.59M，流動負債中 Payables & Accrued 23.67M。
- 應收帳款 DSO 估算（FY2025）：約 248 天（12.38 / 18.25 × 365），相較 2024 年 AR 3.60M / 營收 10.98M 的約 120 天明顯拉長，應收品質需追蹤。
- 商譽與無形資產自 2025 年起大幅增加（併購 + 投資），2026 年中 Goodwill + 無形資產 42.10M USD，佔總資產約 6.9%。
- 長期股權投資（equity method）2025 年底 14.22M USD、Investments and advances 2026 年中 35.03M USD，屬非核心流動性資產。
- info.totalCash（TTM 口徑）為 482.28M USD，totalCashPerShare 2.088 USD。

## Capital allocation & insider signal
**資本配置**
- 資本支出極小（FY2025 capex -1.24M USD，約為營收的 6.8%），主要資金投入是併購與金融資產配置，而非產能擴張。
- 股利：無（dividendYield 0.0，payoutRatio 0.0）。買回：快取中無 buyback 資料，DATA_UNAVAILABLE。FY2025 為淨增資 429.27M USD，屬淨稀釋。
- 股本變化（Ordinary Shares Number，百萬股）：FY2023 16.95 → FY2024 101.54 → FY2025 193.02 → 2026-06-30 224.93；info 現行 sharesOutstanding 223.43M、floatShares 214.95M。FY2025 股本增加約 90%（年內股數變動含增資與認股權行使），dilution 風險為核心結構問題。
- Diluted Average Shares FY2025 為 135.03M，低於年末股本，代表年內股本有明顯增加。

**內部人交易（yf insider，近 6 個月 2026-06-01 至 2026-11-30）**
- 公開市場賣出（Sale）共 10 筆，合計 163,030 股，約 421,908 USD；全部為賣出，無公開市場買進。
  - ENGUENT JEAN-PIERRE（Officer）：302,069 USD（6 筆，2026-07 至 2026-11，價格 1.38 至 2.82 USD）
  - MOREIRA CARLOS CREUS（CEO）：62,702 USD（2026-05-29 與 2026-06-03/05）
  - O'HARA JOHN CHARLES（CFO）：57,137 USD（2026-05-29 至 2026-06-05）
- 占市值比：約 0.11%（421,908 / 385.76M USD），規模小，不構成顯著的內部人出貨訊號。
- 選擇權／認股權轉換（Conversion of Exercise of derivative security at price 0.01）：近 6 個月內多筆，包含 2026-11-13 CEO Moreira 轉換 1,606,226 股、2026-11-16 CFO O'Hara 160,624 股、2026-11-19 Buonanno 50,000 股等。轉換為行權，非市場交易，但 2026-11 月集中行權後，後續是否出售需持續追蹤（Form 4 原始文件未取得，DATA_UNAVAILABLE）。
- 持股比率：insider 3.79%（heldPercentInsiders）、institution 7.56%（institutionsPercentHeld，119 家機構）；shortPercentOfFloat 4.48%，sharesShort 9.69M 股。
- 機構前幾大：Susquehanna International Group 2.70M 股（1.41%，2026-09-30 季報，較前期增加 91.66%），BNY Mellon 1.49M 股（0.78%）。

## Valuation
以 2026-11-30 收盤價 1.715 USD 計算（previousClose 1.37 USD，單日 +25.18%）。

| 指標 | 數值 | 說明 |
|---|---|---|
| Market Cap | 385.76M USD | info.marketCap，與 1.715 × impliedShares 224.93M ≈ 385.8M 相符 |
| Enterprise Value | -151.31M USD | yfinance 原始值；以 Market Cap + Total Debt 7.14M - totalCash 482.28M 自算約 -89.4M，兩者差距未揭露來源，以 n/m 處理 |
| Trailing P/E | n/a | TTM EPS -0.20 USD，負值 |
| Forward P/E | -6.35x | forwardEps -0.27 USD，負值，n/m |
| P/S（TTM） | 15.7x | 385.76M / 24.58M TTM revenue |
| P/B | 0.71x | 1.715 / bookValue 2.402 |
| P/FCF | n/m | FCF TTM -32.42M USD，負值 |
| EV/EBITDA | n/m | EBITDA TTM -46.07M USD，負值；yfinance 顯示 3.28x 係負值除以負值的假象，不可採信 |
| Beta | n/a | yfinance 回傳 -7.122，數值不合理，不採用 |

- 股價位置：52 週區間 0.881 至 5.48 USD，現價距 52 週高點 -68.7%、距低點 +94.7%；50 日均線 1.72 USD、200 日均線 2.65 USD，現價貼近 50 日線、遠低於 200 日線。52 週漲跌幅 -67.2%。
- 分析師：rec_summary 顯示 2 位分析師（1 strongBuy、1 buy），targetMeanPrice 5.875 USD（區間 3.75 至 8.00 USD），相對現價隱含 +242.6%，樣本過少，參考價值有限。
- 同業中位數（估計）：quantum 同業與半導體安全晶片同業的 P/S 中位數無資料來源，僅能估計約 5x 至 10x（估計值，非工具數據）；LAES 的 P/S 15.7x 高於此估計區間，P/B 0.71x 則低於一般半導體中位數（估計值）。

## Key catalysts
- 下次財報：yf earnings_dates 顯示 2027-03-22（時間 13:00 UTC，isEarningsDateEstimate 為 false）。info.earningsTimestamp 為 2026-09-11，屬已過去的日期，應為前次財報日（推測）。
- 財報電話會議：info.earningsCallTimestampStart 對應 1789477200，換算約 2026-09-15（已過去）。
- 2026-11-30 單日事件：價格 +25.18%、成交量 105.45M 股（averageVolume 4.90M，約 21.5 倍），盤中區間 1.69 至 2.06 USD。快取中新聞為空（DATA_UNAVAILABLE），無法確認催化劑來源。
- 盈餘指引（guidance）：快取中無最新指引資料，DATA_UNAVAILABLE。info.forwardEps -0.27 USD、epsCurrentYear -0.24 USD，為分析師一致預估的虧損延續，未見轉虧為盈的時點。
- 內部人行權：2026-11 CEO 與 CFO 等集中轉換選擇權，後續是否出售為待觀察事件。

## Metrics table
單位：USD M（除非另註）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| Total Revenue（FY2025） | 18.25 | +66.2% | n/a（估計：半導體成長股中位數通常為正成長） | 成長回升但規模仍小，3 年 CAGR -7.7% |
| Gross Margin（FY2025） | 47.3% | +13.3 pt（FY2024 34.0%） | 約 50% 至 60%（估計） | 毛利率尚可，但未能覆蓋營運費用 |
| Operating Margin（FY2025） | -218.1% | -61.5 pt（FY2024 -156.6%） | 約 10% 至 20%（估計） | 極度虧損，費用率過高 |
| Net Margin（FY2025） | -187.3% | +5.8 pt（FY2024 -193.1%） | 約 10% 至 15%（估計） | 虧損，未改善至獲利 |
| ROE（TTM，info） | -12.3% | n/a | 約 10% 至 15%（估計） | 負值，股東權益被稀釋中 |
| ROIC（FY2025 估算） | -7.3% | n/a | 約 10% 至 15%（估計） | 負值，無資本效率 |
| FCF（FY2025） | -32.50 | +203.7%（FY2024 -10.70） | 正值（估計） | 持續燒錢，金額放大 |
| FCF Margin（FY2025） | -178.1% | 較 FY2024 -97.4% 惡化 | 約 10% 至 20%（估計） | 負值，無法自給 |
| FCF / NI（FY2025） | 0.95（兩者為負，n/m） | n/a | >0.9 為健康（系統定義） | 不具判讀意義 |
| Cash & Equivalents（2026-06-30） | 479.80 | +297% vs 2025-06-30 120.94 | n/a | 充足，靠增資支撐 |
| Total Debt（2026-06-30） | 7.14 | +12.1% vs 2025-06-30 6.37 | n/a | 極低 |
| Net Cash（2026-06-30） | 472.66 | 大幅增加 | n/a | 淨現金部位顯著 |
| Current Ratio（2026-06-30） | 14.4x | 2025 年末 15.9x | 約 1.5x 至 2.5x（估計） | 流動性極佳 |
| Debt / Equity（2026-06-30） | 1.3% | 2025 年末 1.7% | 約 30% 至 60%（估計） | 槓桿極低 |
| DSO（FY2025 估算） | 約 248 天 | 2024 年約 120 天 | 約 40 至 60 天（估計） | 應收拉長，需追蹤 |
| Capex / Revenue（FY2025） | 6.8% | 2024 年 5.2% | 約 3% 至 8%（估計） | 投資極輕 |
| SBC / OCF（FY2025） | 36.0% | 2024 年 -1.5%（SBC 0.15） | n/a | 股權激勵佔燒錢比重高 |
| 股本增加（FY2025） | 193.02M 股 | +90.1% | n/a | 高度稀釋 |
| Insider 賣出（近 6 月，USD） | 0.42 | n/a | n/a | 規模小（占市值 0.11%），無買進 |
| P/S（TTM） | 15.7x | n/a | 約 5x 至 10x（估計） | 偏貴 |
| P/B（現價 / BVPS） | 0.71x | n/a | 約 2x 至 5x（估計） | 帳面折價，但帳面含併購商譽與無形資產 |
| P/E（TTM） | n/a | n/a | 約 25x（估計） | 虧損，不適用 |
| EV/EBITDA | n/m | n/a | 約 15x（估計） | EBITDA 為負，不適用 |
| Analyst Target（均值） | 5.875 USD | n/a | n/a | 樣本僅 2 位，參考性低 |

## Red flags
- 持續虧損且營業利益率由 -156.6%（FY2024）惡化至 -218.1%（FY2025），費用成長速度快於營收。
- FCF 連續 3 年為負，FY2025 達 -32.50M USD，FCF Margin -178.1%，目前依賴股權募資而非營運自給。
- 股本在 FY2025 增加約 90%，2026-06-30 已達 224.93M 股，稀釋壓力顯著；2026-11 CEO 與 CFO 等集中行權，須追蹤後續出售。
- 應收帳款 DSO 估算約 248 天（FY2025），應收品質與收款風險需追蹤。
- 2026 年中併購與投資使 Goodwill + 無形資產升至 42.10M USD、長期投資升至 35.03M USD，整合與減損風險提高。
- 估值面 P/S 約 15.7x 相對營收基礎偏高；52 週股價下跌 -67.2%，且 2026-11-30 單日 +25.2% 伴隨約 21.5 倍均量，短期波動極大，beta 為不合理負值。
- yfinance 的 EV 與 EV/EBITDA 欄位不可靠（EV -151.31M 無法由 info 欄位重建；EV/EBITDA 3.28x 為負負相除），本報告已以 n/m 處理。
- 季度損益與季度現金流（quarterly_fin、quarterly_cf）與新聞、分部營收、管理層指引皆為 DATA_UNAVAILABLE，本報告的近期趨勢判斷證據不足。
- 分析師覆蓋僅 2 位，目標價參考性低。

FUNDAMENTALS REPORT COMPLETE
