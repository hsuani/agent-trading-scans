# Fundamentals — AMT as of 2026-12-26

## Executive summary
American Tower (AMT) 財務體質屬於「高現金流、高槓桿」型態：TTM 營收 11.01B USD、TTM FCF 3.96B USD（FCF margin 約 36%），但淨債務約 35.71B USD、流動比率僅 0.35、ND/EBITDA 約 5.0x，且股東權益（普通股）為正但極薄，TBV 為負。估值方面，trailing P/E 28.8x、EV/EBITDA 20.4x、P/FCF 約 23.9x，明顯高於一般 REIT 的估計中位數，但分析師平均目標價 217.83 USD 仍高於現價約 6.6%。以上為基本面描述，不構成交易建議。

資料時點說明：價格與 info 快照取自 2026-12-25 快取（cached 2026-12-25T13:33 UTC），財報最新為 2026-09-30 季（Q3 2026，2026-10-27 公布）。未使用 2026-12-26 之後的資料。

## Revenue & profitability
- **營收（Operating Revenue，USD）**：2022 年 9.65B → 2023 年 10.01B → 2024 年 10.13B → 2025 年 10.64B。2022–2025 年 CAGR 約 3.3%（可取得年度資料僅 4 年，無法計算 3–5 年 CAGR 的完整版本）。2025 年 YoY +5.1%。
- **TTM 營收**：11.01B USD（Q4'25 2.74B + Q1'26 2.74B + Q2'26 2.75B + Q3'26 2.79B，加總 11.01B，與 info totalRevenue 11.01B 相符，單位統一為 B USD）。yfinance info 的 revenueGrowth 為 +2.5%，與 Q3'26 YoY（2.79B vs 2.72B）相符。
- **Q4'25 與 Q1'26 營收同為 2,737.5M USD**，屬需留意的資料異常，建議下游確認原始財報。
- **分部結構**：info 之 longBusinessSummary 僅描述為多租戶通訊地產（逾 147,000 座通訊站）與美國資料中心，yfinance 未提供分部營收拆分，分部佔比 DATA_UNAVAILABLE。
- **毛利率**：2025 年 74.2%（Gross Profit 7.90B / Revenue 10.64B）；TTM 73.5%（info grossMargins 0.735）。
- **營業利益率**：2025 年 46.3%（Operating Income 4.93B）；TTM 約 45.6%（info operatingMargins 45.5%）。2023 年 35.3%、2024 年 45.4%，2025 年回升。
- **淨利率**：2025 年 23.8%（NI to common 2.53B）；TTM 30.1%（NI to common 3.31B，info profitMargins 30.1%）。淨利波動大：2023 年 14.8%，主要受 non-cash 項目（減損、證券處分損益、已終止營運）影響。2024 年已終止營運損失 0.98B USD；2025 年證券處分損益為 -0.81B USD（Gain on Sale of Security 欄位）。
- **EPS 波動**：季度 GAAP EPS 歷史上大幅波動（2025-07 季 0.78，2024-02 季 0.25，2023-02 季 -1.47），近四季為 1.75 / 1.84 / 1.87 / 1.64。
- **ROE**：info returnOnEquity 32.96%，係以含非控制權益之總股東權益計算；以普通股權益（Q3'26 3.52B USD）計算約 94%，數字因權益基數極小而失真，僅供參考。
- **ROIC（自行估算）**：TTM Operating Income 5.02B × (1 − 13%) ÷ Invested Capital 41.10B ≈ 10.6%。稅率 13% 取自 Q3'26 tax rate for calcs。
- **FFO / AFFO**：yfinance 未提供，REIT 產業主流指標 DATA_UNAVAILABLE。

## Cashflow & balance sheet
**現金流（USD B）**

| 期間 | 營業現金流 OCF | 資本支出 Capex | FCF | FCF margin | FCF / NI |
|---|---|---|---|---|---|
| 2022 年 | 3.70 | 1.87 | 1.82 | 18.9% | 1.03x（NI 1.77） |
| 2023 年 | 4.72 | 1.80 | 2.92 | 29.2% | 1.97x（NI 1.48） |
| 2024 年 | 5.29 | 1.59 | 3.70 | 36.5% | 1.64x（NI 2.26） |
| 2025 年 | 5.46 | 1.68 | 3.78 | 35.5% | 1.50x（NI 2.53） |
| TTM（至 Q3'26） | 5.71 | 1.75 | 3.96 | 36.0% | 1.20x（NI 3.31） |

- FCF / NI：2025 年 1.50x，TTM 1.20x，均高於 0.9 健康門檻；但 TTM FCF / NI 較 2025 年下降，主因 NI 上升（含非現金利益）而 FCF 增幅較小。
- 注意：info freeCashflow 為 3.02B USD，與季度 FCF 加總（3.96B）不一致，本報告採季度加總值，差異原因 DATA_UNAVAILABLE（yfinance 定義差異）。

**資產負債（Q3'26，2026-09-30，USD B）**

| 項目 | 金額 |
|---|---|
| 現金及約當現金 | 1.87 |
| 總負債（Total Debt，含租賃） | 45.29 |
| 淨債務（Net Debt） | 35.71 |
| 流動負債中之短期債務（Current Debt） | 5.36 |
| 普通股權益（Stockholders Equity） | 3.52 |
| 含非控制權益之總權益 | 9.77 |
| 有形淨值（TBV） | -22.32 |
| 營運資金 | -5.78 |

- 流動比率：0.35（流動資產 3.15B / 流動負債 8.93B），info currentRatio 0.353 一致。
- 負債權益比：以普通股權益計 12.9x；以含 NCI 總權益計 4.6x（info debtToEquity 463.8%）。
- 槓桿：淨債務 / TTM EBITDA 約 4.9x–5.0x（EBITDA 分別取 7.32B 季度加總與 7.08B info 值）；Net Debt / EV 約 25%。
- 利息保障：TTM EBIT 5.02B / 利息費用 1.41B ≈ 3.6x。
- 到期結構：短期債務 5.36B USD，需關注再融資（利率環境敏感）。
- 現金水位（1.87B）相對短期債務偏低，流動性依賴再融資與營運現金流。

## Capital allocation & insider signal
**資本配置**
- 資本支出：2022 年 1.87B → 2025 年 1.68B，TTM 1.75B，占營收約 15.9%。
- 股利：2022 年 2.63B → 2023 年 2.95B → 2024 年 3.07B → 2025 年 3.16B（年增約 6%）。每股股利 1.79 USD/季（年化 7.16 USD），殖利率 3.5%。
- 股利覆蓋：TTM FCF / 股利支付（3.27B）= 1.21x。以 GAAP EPS 計 payout ratio 99.6%（info payoutRatio），以 NI 計約 99%，顯示 GAAP 盈餘覆蓋偏緊，REIT 應以 AFFO 為準，AFFO DATA_UNAVAILABLE。
- 回購：2022 年 0.02B，2023–2024 年為 0，2025 年 0.36B，2026 年 Q1–Q3 合計 0.50B USD（Q3'26 單季 0.30B）。流通股數由 2025-12-31 的 479.4M（已發行）降至 2026-09-30 的 464.2M（普通股），-3.2%。
- 負債操作：2025 年舉債 9.08B、償還 9.45B，淨償還 0.37B，顯示以再融資為主、未明顯增加槓桿。

**內部人交易（2026-06-26 至 2026-12-26，約 6 個月）**
- 賣出：Font Juan Hernandez 2026-10-30 賣出 592 股（約 0.11M USD）；Meyer Robert Joseph Jr 2026-07-29 賣出 5,000 股（約 0.89M USD）；Dowling Ruth T 2026-07-29 賣出 1,791 股（約 0.31M USD）。合計約 1.32M USD。
- 買進：Kalathur Rajesh（董事）2026-08-21 買進 2,829 股（約 0.50M USD）。
- 授予（Grant）：Blanchett Paul 2026-10-01 授予 16,299 股（無現金價值）。
- 淨額：約 -0.82M USD（淨賣出）。相對市值 94.74B USD，僅約 0.001%，訊號強度極弱。
- 較早期（窗口外）：2026-03 CEO Vondran 出售約 6.31M USD，行使衍生性證券後出售；CFO Smith 2026-02 出售約 6.60M USD。若考慮 12 個月，內部人為明顯淨賣出，但屬於 RSU / 選擇權行使後的例行出售。
- 內部人持股僅 0.1%（heldPercentInsiders 0.001），機構持股 98.0%，機構數 2,420。
- 空方：Shares Short 7.07M，佔流通股 1.76%，Short Ratio 2.78 天，前月 6.41M，空單微增。

## Valuation
- 現價 204.29 USD（2026-12-25 收盤，快取），市值 94.74B USD，企業價值 EV 144.41B USD（市值 + 總負債 45.29 + NCI 6.25 − 現金 1.87）。
- Trailing P/E 28.8x；Forward P/E 29.2x（forwardEps 6.997）；當年度 EPS 估計 6.949，P/E 29.4x。
- EV/EBITDA 20.4x（EBITDA 7.08B，info 值）。
- P/FCF：TTM 約 23.9x（以季度 FCF 3.96B 計）；以 info freeCashflow 計約 31.4x。
- P/S（TTM）8.6x。P/B 27.0x，因 TBV 為負，P/B 參考價值低。
- PEG 5.35（yfinance pegRatio）。
- 52 週區間 160.06–204.29 USD，現價位於區間高點（距高點 0%）；52 週漲幅 +15.8%；50 日均線 188.20、200 日均線 178.67，現價均在上方。Beta 0.835。
- 分析師（24 位）：平均評等 1.5（Strong Buy）；目標價平均 217.83、中位數 219.50、最高 260.00、最低 188.00，相對現價上行空間約 +6.6%（平均）/ +7.4%（中位數）。
- 板塊估計（estimate，非 tool 直接提供）：一般 REIT 板塊中位數 EV/EBITDA 約 18x、Forward P/E（REIT 通常以 P/FFO 計）無可靠中位數；此處僅作粗估，請下游勿當作精確基準。

## Key catalysts
- **Q4 / FY2026 財報**：下次財報日（預估）2027-02-23，EPS 預估 1.64 USD（yfinance 標註為預估日期，`isEarningsDateEstimate = True`）。
- **近期財報表現**：近四季 EPS 皆高於預估（2026-02-24 +19.1%、2026-04-28 +17.0%、2026-07-28 +20.7%、2026-10-27 +0.5%，Q3 僅小幅超標）。Q3'26 EPS 1.64 vs 預估 1.63。
- **股利**：公司已宣布每股 1.79 USD 現金股利，除息日 2026-12-29（資料於快取期間已公布）。
- **公司指引（guidance）**：WebSearch 工具不可用，且 yfinance 未提供管理層指引，**guidance DATA_UNAVAILABLE**。
- **分部 / 業務變化**：yfinance 無分部拆分；2024 年已終止營運之負面影響已反映於歷史財務（已終止營運損失 0.98B USD）。
- **利率與再融資**：短期債務 5.36B USD 將於近期需再融資，利率走勢為主要外部變數。
- **資產減損 / 證券處分**：歷年 GAAP 盈餘受非現金項目影響大，財報季需留意此類項目。

## Metrics table
單位：金額為 USD（B = 十億、M = 百萬）；比率為 %、x。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Revenue（TTM，B USD） | 11.01 | +2.5%（Q3'26 YoY） | n/a | 穩定成長，低單位數 |
| 營收 Revenue（FY2025，B USD） | 10.64 | +5.1% | n/a | 健康 |
| 毛利率 Gross margin（TTM） | 73.5% | 2025 年 74.2% | n/a | 高，資產型態支撐 |
| 營業利益率 Operating margin（TTM） | 45.6% | 2025 年 46.3% | n/a | 高 |
| 淨利率 Net margin（TTM） | 30.1% | 2025 年 23.8% | n/a | 偏高，含非現金項目 |
| ROE（含 NCI） | 33.0% | n/a | n/a | 數字高但權益基數小，僅參考 |
| ROIC（估算） | 10.6% | n/a | n/a | 合理，略高於一般資本成本估計（估計） |
| FCF（TTM，B USD） | 3.96 | 2025 年 3.78 | n/a | 成長中 |
| FCF margin（TTM） | 36.0% | 2025 年 35.5% | n/a | 優 |
| FCF / NI（TTM） | 1.20x | 2025 年 1.50x | n/a | 健康（>0.9） |
| 流動比率 Current ratio | 0.35x | n/a | 約 1.0x（estimate） | 偏弱，REIT 常見 |
| 淨債務 Net debt（B USD） | 35.71 | 2025 年底 35.75 | n/a | 高絕對值 |
| 淨債務 / EBITDA | 約 5.0x | n/a | 約 5–6x（estimate） | 中高槓桿，與同業相當 |
| 負債權益比（含 NCI） | 4.6x | info 463.8% | n/a | 高，需留意 |
| 利息保障 EBIT / Interest | 3.6x | n/a | n/a | 尚可，偏薄 |
| 股利覆蓋（FCF / 股利） | 1.21x | 2025 年 1.20x | n/a | 足夠 |
| 殖利率 Dividend yield | 3.5% | 5 年平均 3.05% | n/a | 高於 5 年均值 |
| 股利 Payout（GAAP EPS） | 99.6% | n/a | n/a | 偏緊，以 AFFO 判斷 DATA_UNAVAILABLE |
| 資本支出 / 營收 | 15.9%（TTM） | 2025 年 15.8% | n/a | 穩定 |
| 近期回購（2026 YTD，M USD） | 503 | 2025 年 365 | n/a | 回購恢復 |
| 內部人 6 個月淨買賣（M USD） | -0.82 | n/a | n/a | 淨賣出但金額極小 |
| Trailing P/E | 28.8x | n/a | 約 30x（estimate，REIT P/E 偏高） | 略高於估計中位數 |
| Forward P/E | 29.2x | n/a | 約 25–30x（estimate） | 中性偏貴 |
| EV/EBITDA | 20.4x | n/a | 約 18x（estimate） | 偏貴 |
| P/FCF（TTM） | 23.9x | n/a | 約 20x（estimate） | 偏貴 |
| P/S（TTM） | 8.6x | n/a | 約 6–8x（estimate） | 偏高 |
| 52 週漲幅 | +15.8% | n/a | S&P 500 +7.2% | 強於大盤 |
| 分析師平均目標價 | 217.83 USD（+6.6%） | n/a | n/a | 上行空間有限但正向 |

## Red flags
- 流動比率 0.35x、短期債務 5.36B USD，流動性與再融資風險需注意。
- 普通股權益僅 3.52B USD、TBV 為 -22.32B USD，財務結構對資產減損與利率變動較敏感。
- 淨債務 / EBITDA 約 5.0x，利息保障約 3.6x，利率上升將壓縮 GAAP 獲利與 FCF 分配。
- 股利 payout 以 GAAP EPS 計高達 99.6%，若無 AFFO 數據，無法確認股利安全邊際（DATA_UNAVAILABLE）。
- 季度營收 Q4'25 與 Q1'26 完全相同（2,737.5M USD），資料異常，建議人工核對。
- info freeCashflow（3.02B）與季度 FCF 加總（3.96B）不一致，口徑需確認。
- GAAP 淨利與 EPS 歷史波動大，含證券處分損益與減損，不宜單以 P/E 判斷。
- 估值相對板塊估計偏貴（EV/EBITDA 20.4x、P/FCF 23.9x），現價位於 52 週高點。
- 內部人 6 個月淨賣出（約 0.82M USD），金額小，但方向上與分析師評等（Strong Buy）不一致，訊號偏弱。
- 無外部指引（guidance）與 FFO / AFFO 資料，基本面判斷依賴 GAAP 口徑，不完整。

FUNDAMENTALS REPORT COMPLETE
