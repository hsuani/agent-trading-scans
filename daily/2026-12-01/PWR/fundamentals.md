# Fundamentals — PWR as of 2026-12-01

> 資料說明：分析基準日 2026-12-01。實際資料來自 `pipeline/tools/yf` 的 info/財報/內部人/持股/分析師端點，因沙箱無法連線市場資料，價格與 info 讀取自 repo 快取 `prices/yf/PWR.json`（refreshed 2026-11-30 19:01 UTC，最新交易日 2026-11-30）。未發現晚於 2026-12-01 的實際資料（`nextFiscalYearEnd` 2026-12-31、下次財報 2027-02-18 皆為未來日期，僅作預期用）。金額單位：USD，大額以 B（十億美元）、小額以 M（百萬美元）標示。財報年度為 FY（12/31 結束），最新季為 Q3'26（2026-09-30）。yfinance 未提供分部營收、營收/EPS 指引文字與 consensus 營收，相關欄位標 DATA_UNAVAILABLE。`ratings` 非本工具支援指令，改用 `recommendations`。

## Executive summary

PWR（Quanta Services）營收正處於高成長擴張期：FY2025 營收 28.48B USD（YoY +20.3%），TTM 營收 37.29B USD，Q3'26 營收年增 +57.4%，TTM FCF 約 3.14B USD（FCF/NI 約 1.87x），獲利品質與現金轉換良好；但財務槓桿與商譽同步上升（total debt 7.51B USD、有形淨值為負、商譽與無形資產佔權益約 107%），且 2026-05 執行長出售約 120.2M USD 股票、近六個月無公開市場買進。估值屬高溢價：GAAP TTM P/E 52.4x、FY2026E adjusted P/E 約 32.7x、EV/EBITDA 24.8x，股價 595.16 USD 位於 50 日與 200 日均線之下，較 52 週高點 788.75 USD 低約 24.5%，分析師共識為 strong buy（平均目標價 769.78 USD，隱含 +29.3%）。

## Revenue & profitability

**營收成長**（USD B）

| 年度 | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 | GAAP 稀釋 EPS |
|---|---|---|---|---|---|---|
| FY2022 | 17.07 | n/a | 14.8% | 4.9% | 2.9% | 3.32 |
| FY2023 | 20.88 | +22.3% | 14.1% | 5.2% | 3.6% | 5.00 |
| FY2024 | 23.67 | +13.4% | 14.8% | 5.5% | 3.8% | 6.03 |
| FY2025 | 28.48 | +20.3% | 15.0% | 5.6% | 3.6% | 6.80 |

- 3 年營收 CAGR（FY2022–FY2025）為 18.6%。yfinance 僅提供 4 個年度，無法計算 5 年 CAGR。GAAP 稀釋 EPS 3 年 CAGR 約 27.0%，FY2025 YoY +12.8%（淨利率小幅下降、股本增加）。
- 季度趨勢：Q3'25 7.63B → Q4'25 7.84B → Q1'26 7.87B → Q2'26 9.56B → Q3'26 12.01B USD。Q3'26 QoQ +25.7%、YoY +57.4%。Q3'26 毛利率 16.7%、營業利益率 8.6%、淨利率 5.8%，為本次資料中季度最高水準。
- TTM（至 Q3'26）營收 37.29B USD（與 info `totalRevenue` 吻合），TTM 毛利率 15.8%（info 15.76%）、淨利率 4.5%（info 4.51%）。TTM 營業利益率以財報 Operating Income 計算為 6.8%，info 顯示 7.1%，兩者定義有差異，以計算值為準。
- 分部結構：yfinance 無分部營收數字。依 longBusinessSummary，公司分為 Electric Infrastructure Solutions（電力輸配、變電站、再生能源工程等）與 Underground Utility and Infrastructure Solutions（天然氣、管線、工業服務）兩大部門。分部營收與占比：DATA_UNAVAILABLE。

**獲利能力**

- ROE：info TTM 18.0%；以 FY2025 淨利 1.03B 除以平均權益 8.13B 計算約 12.7%（ending equity 計算約 11.5%）。ROE 較高主要來自 Q3'26 獲利大幅提升。
- ROIC（自行估算，NOPAT = 營業利益 × (1 − 25% 稅率) ÷ yfinance Invested Capital）：FY2024 約 8.7%、FY2025 約 8.0%，略為下滑，因投入資本（14.93B）成長快於 NOPAT。TTM 估算約 12%（以 Q3'26 total debt + equity − cash 為分母，屬近似值）。
- 利息負擔：FY2025 利息支出 261M USD（FY2022 124M），TTM 利息支出 306.5M USD；EBIT / 利息 FY2025 約 6.1x，TTM 約 8.3x。
- 單季 GAAP 與 adjusted EPS 差距大：2026 年前三季 GAAP 稀釋 EPS 合計 8.96，adjusted（earnings_dates 公布口徑）合計 12.98，差距約 31%，需留意盈餘品質。Q1'26 有效稅率僅 9.7%，為當季 GAAP EPS（1.45）偏低的因素之一。

## Cashflow & balance sheet

**現金流量**（USD M）

| 年度 | 營業現金流 (OCF) | 資本支出 (Capex) | 自由現金流 (FCF) | FCF 利潤率 | FCF / NI |
|---|---|---|---|---|---|
| FY2022 | 1,130 | 428 | 703 | 4.1% | 1.43x |
| FY2023 | 1,576 | 435 | 1,141 | 5.5% | 1.53x |
| FY2024 | 2,081 | 604 | 1,477 | 6.2% | 1.63x |
| FY2025 | 2,230 | 609 | 1,621 | 5.7% | 1.58x |
| TTM (Q3'26) | 4,068 | 913 | 3,141（info；季度加總 3,156） | 8.4% | 1.87x |

- FCF/NI 連續四年高於 1.4x，遠高於 0.9 健康門檻；TTM OCF/NI 約 2.42x。需留意 FCF 有相當部分來自營運資本：應付帳款由 FY2025 的 2.83B 增至 Q3'26 的 4.26B（+50%），應收帳款由 6.85B 增至 10.14B（+48%）。
- DSO（應收帳款 ÷ 營收 × 365）由 FY2025 約 88 天升至 TTM 約 99 天，代表收款周期拉長，需持續追蹤。

**資產負債表**（USD B，Q3'26 = 2026-09-30）

| 項目 | FY2025 | Q3'26 | 說明 |
|---|---|---|---|
| 現金及約當現金 | 0.44 | 2.32 | Q3'26 大幅增加，當季營運現金流 1.45B 與融資淨流入 0.79B 合計支撐（當季發債 11.08B、還債 10.20B） |
| Total debt | 6.42 | 7.51 | 9 個月成長 +17%；長期負債 6.35B、短期負債 0.64B |
| Net debt（yfinance 欄位） | 5.56 | 4.68 | 與 total debt − cash（5.20B）不一致，差額待確認 |
| Net debt / TTM EBITDA | 2.17x（yf） | 1.25x（yf）/ 1.39x（自算） | 槓桿於 FY2025 高點後下降，主要因 EBITDA 增加 |
| Debt / Equity | 71.8% | 71.3%（yf info 70.7%） | 負債權益比仍偏高 |
| Current ratio | 1.14x | 1.16x（info 1.164） | 偏低，營運資本僅 2.21B |
| Quick ratio | n/a | 1.05（info） | |
| 總資產 | 24.93 | 32.75 | 規模擴大主要來自併購 |
| 股東權益 | 8.94 | 10.54 | BVPS 69.94 USD（info） |
| 商譽 | 7.32 | 8.08 | FY2022 為 3.59B，3 年成長約 2.0 倍 |
| 有形淨值（TBV） | −1.29 | −0.72 | 為負值 |

- 商譽與無形資產合計 11.25B USD，佔股東權益約 107%，有形淨值為負，代表權益完全由併購所形成之商譽支撐。
- 流動比率與速動比率中性偏低，但營運資本為正，短期流動性未見立即問題。

## Capital allocation & insider signal

**資本配置**

- 資本支出：FY2025 Capex 609M USD，佔營收 2.1%；資本支出 / 折舊（411.5M）約 1.48x，屬擴充型投資但未過度。
- 併購：收購支出 FY2022 0.27B → FY2023 0.66B → FY2024 1.83B → FY2025 3.20B USD，2026 年前三季合計 1.15B USD。FY2025 併購支出超過 OCF（2.23B），主要以新增債務融資，是本公司成長的主要資金去處。
- 股票回購：FY2022 128M、FY2023 約 0、FY2024 0、FY2025 135M USD，2026 年前三季為 0（季度現金流量表）。發行股數仍增加：稀釋加權股數由 FY2022 148.0M 增至 FY2025 151.3M（+2.2%），info 流通股數 150.68M，回購不足以抵銷股權激勵與併購發股。
- 股利：FY2025 已付股利 60.4M USD；TTM 約 65.9M USD；info 年化股利 0.52 USD/股，殖利率約 0.09%，payout ratio（info）約 4.0%。以 TTM FCF 計算股利保障倍數約 48x，股利負擔極輕。

**內部人交易**（近六個月 2026-06-01 至 2026-11-30）

- 公開市場買進：0 筆。
- 公開市場賣出：0 筆。
- 近六個月內僅有董事例行股票授予（2026-06-01，每人約 559–870 股，零價）。
- 近期重大賣出（六個月窗口之外，但仍在近一年內）：
  - 2026-05-05，執行長 Earl C. Austin Jr. 出售 155,992 股，成交價 765.14–777.60 USD，金額約 120.2M USD，約占市值 89.7B USD 的 0.13%、占流通股約 0.10%。
  - 2026-05-04，Officer Paul M. Nobel 出售 4,000 股，約 756.98 USD，金額約 3.0M USD。
  - 近一年合計約 123.2M USD（占市值約 0.14%）。
- 股票授予：2026-02-26 與 2025-02-27 有高階主管年度股票授予（執行長 90,154 股 / 109,189 股等），屬薪酬性質，非市場買賣。
- 2025-11-03 至 11-06 另有 Ducey、Wayne、Jackman、Fried 等人出售（合計約 14.3M USD），已超過一年窗口。
- 解讀：內部人無公開市場買進，且執行長於 765–778 USD 區間大額出售，目前股價 595 USD 已較該出售價低約 22%。此為偏負向的內部人訊號，但金額相對市值極小（約 0.14%），需結合其他訊號判讀。

**機構持股**：機構持股比例 90.98%（info），前十大持股包含 BlackRock 8.8%、Vanguard 兩個實體合計約 11.2%、State Street 4.4%（13F 日期 2026-09-30）。Short interest 3.39M 股，占浮動股數 2.58%（2026-11-13）。

## Valuation

以 2026-11-30 收盤 595.16 USD（info regularMarketPrice）、市值 89.68B USD、EV 92.77B USD 計算。sector median 為估計值，非資料來源，僅供相對判斷。

| 指標 | 數值 | 說明 |
|---|---|---|
| Trailing P/E（GAAP，info trailingEps 11.35） | 52.4x | 以季度 GAAP 稀釋 EPS 加總 11.04 計算約 53.9x |
| Trailing P/E（adjusted，TTM 16.14） | 36.9x | 依 earnings_dates 已公布 adjusted EPS 加總 |
| Forward P/E（FY2026E adjusted，epsCurrentYear 18.18） | 32.7x | 9 個月實際 12.98 + Q4 預估 5.21 ≈ 18.19，與 info 一致 |
| Forward P/E（info forwardEps 21.72，推測為 FY2027E） | 27.4x | |
| PEG（info） | 2.16 | |
| EV / EBITDA（TTM，EBITDA 3.74B） | 24.8x | |
| EV / Revenue（TTM） | 2.49x | |
| P / S（TTM） | 2.40x | |
| P / FCF（TTM，FCF 3.14B） | 28.6x（FCF yield 3.5%） | |
| P / B | 8.5x | |

- 相對 sector median（估計）：E&C 與電力基建類股整體 P/E、EV/EBITDA 通常低於 PWR 目前水準，PWR 的溢價可能反映市場對電網與大型工程需求的高成長預期（此為推論，非資料直接揭示）。
- 技術位置（情境參考）：股價 595.16 USD，低於 50 日均線 620.77 USD（−4.1%）與 200 日均線 636.40 USD（−6.5%），距 52 週高點 788.75 USD −24.5%、距 52 週低點 408.36 USD +45.7%。
- 分析師：30 位，recommendationMean 1.44（strong buy 區間），近期 0m 分布為 strongBuy 1 / buy 25 / hold 5 / sell 0 / strongSell 1。目標價平均 769.78 USD、最高 967 USD、最低 420 USD。

## Key catalysts

- 下次財報：預估 2027-02-18（FY2026 Q4 與全年度結果），adjusted EPS 預估 5.21（info 與 earnings_dates 一致）。此日期為預估。
- 最近一次財報：2026-10-29（Q3'26），adjusted EPS 6.06，較預估 5.03 高出 20.5%；前三次財報超預期幅度分別為 Q2'26 +28.1%、Q1'26 +31.8%、Q4'25 +4.7%（資料中近 12 季 adjusted EPS 皆為正向超預期）。
- 近期營運動能：Q3'26 單季營收 +57.4% YoY、季增 +25.7%，為主要驗證點。
- 下次除息日：2027-01-04（exDividendDate），年化股利 0.52 USD。
- 管理層指引（guidance）文字：DATA_UNAVAILABLE（工具未提供）。
- 分部轉移與新業務規模：DATA_UNAVAILABLE（工具未提供分部數字）。
- 併購整合：2026 年前三季併購支出 1.15B USD，後續整合進度與商譽減損風險待追蹤。

## Red flags

- 商譽與無形資產佔權益約 107%，有形淨值為負（−0.72B USD）；併購整合不佳時存在商譽減損風險。
- 總負債 9 個月內增加 +17%（6.42B → 7.51B USD），利息支出 Q3'26 較 Q3'25 增加 +17%；成長高度依賴外部融資。
- 應收帳款 9 個月增加 +48%，DSO 由約 88 天升至約 99 天；應付帳款增加 +50% 支撐了 OCF，營運資本品質需持續檢查。
- GAAP 與 adjusted EPS 差距大（2026 年前三季約 31%）；Q1'26 有效稅率僅 9.7%，盈餘品質需以 GAAP 為準再三確認。
- 估值高：GAAP P/E 52.4x、EV/EBITDA 24.8x、P/B 8.5x，股價低於 50 日與 200 日均線，市場對成長持續性的要求高。
- 執行長於 2026-05 出售約 120.2M USD（765–778 USD），近六個月無公開市場買進。
- 發行股數仍在增加，回購 2026 年前三季為零，股東稀釋未被完全抵銷。
- 財報資料缺口：分部營收、管理層指引、consensus 營收、Q1'25/Q2'25 季度數字不完整。
- 資料一致性：info Net Debt（4.68B）與 total debt − cash（5.20B）不一致；info trailingEps（11.35）與季度 GAAP EPS 加總（11.04）有小差異。

## Metrics table

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 Total Revenue（USD B，TTM） | 37.29 | FY25 +20.3%；Q3'26 +57.4% | 估計成長約 8% | 優於 |
| 毛利率 Gross margin（TTM） | 15.8% | FY24 14.8% | 估計約 13% | 持平偏優 |
| 營業利益率 Operating margin（TTM，計算） | 6.8% | FY24 5.5% | 估計約 6% | 持平 |
| 淨利率 Net margin（TTM） | 4.5% | FY24 3.8% | 估計約 4% | 持平 |
| ROE（info TTM） | 18.0% | FY25 約 12.7%（平均權益） | 估計約 12% | 優於 |
| ROIC（FY2025，自算） | 約 8.0% | FY24 約 8.7% | 估計約 8–9% | 持平偏弱 |
| FCF 利潤率（TTM） | 8.4% | FY25 5.7% | 估計約 5% | 優於 |
| FCF / NI（TTM） | 1.87x | FY25 1.58x | > 0.9 健康 | 優於 |
| Net debt / EBITDA（yf） | 1.25x（自算 1.39x） | FY25 2.17x | 估計約 2.0x | 持平（改善中） |
| Debt / Equity | 71.3% | FY25 71.8%；FY24 61.2% | 估計約 50–60% | 偏高 |
| Current ratio | 1.16x | FY25 1.14x；FY24 1.30x | 估計約 1.5x | 偏低 |
| 有形淨值 Tangible book（USD B） | −0.72 | FY25 −1.29 | 估計為正 | 偏弱 |
| 股利保障（FCF / 股利，TTM） | 約 48x | — | — | 無疑慮 |
| 內部人淨買賣（近 6 個月） | 0 買 / 0 賣（僅董事授予） | 近一年賣出約 123.2M USD（占市值 0.14%） | — | 中性偏負 |
| Trailing P/E（GAAP） | 52.4x | — | 估計約 25x | 偏貴 |
| Forward P/E（FY2026E adjusted） | 32.7x | — | 估計約 22x | 偏貴 |
| EV / EBITDA（TTM） | 24.8x | — | 估計約 15x | 偏貴 |
| P / S（TTM） | 2.40x | — | 估計約 1.5x | 偏貴 |
| P / FCF（TTM） | 28.6x | — | 估計約 20x | 偏貴 |
| 分析師目標價隱含上行（平均 769.78 USD） | +29.3% | — | — | 共識正向 |
| 股價 vs 200 日均線（636.40 USD） | −6.5% | — | — | 弱於長期均線 |

FUNDAMENTALS REPORT COMPLETE
