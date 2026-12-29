# Fundamentals — COHR as of 2026-12-30

資料說明：價格取自 repo cache（fast_info，cached_at 2026-12-29 14:53 UTC，source: cache，為前一完整交易日資料，非 12-30 盤中/收盤）。財報為 FY 截至 2026-06-30 之年度資料與截至 2026-09-30 之季度資料（FQ1 FY27，2026-11-04 公布）。內部人交易最晚為 2026-12-16，未見 DATE 之後之資料。sector 標籤為 cooling，但 yfinance 將 COHR 歸為 Technology / Scientific & Technical Instruments（光通訊收發模組、雷射、光學元件），本報告以光通訊與雷射元件同業為比較基準。

## Executive summary

COHR 營收與獲利正在快速改善：FQ1 FY27（2026-09-30 季）營收 USD 2.37B、YoY +49.9%，營業利益率 16.3%（去年同期 10.9%）。但財務體質仍偏弱，資本支出暴增使 FY26 自由現金流為 USD -1.03B、TTM 約 USD -1.84B，同時股數 FY 內增加 25.8%、發行股票募資約 USD 2.0B，盈餘也含一次性出售事業利得與極低稅率。估值以 forward P/E 約 16.0x 看似合理，但以 GAAP trailing P/E 52.3x、EV/EBITDA 31.6x 計算偏貴，整體屬「成長強、現金流與稀釋風險高」的組合。

## Revenue & profitability

**營收趨勢**（單位：USD B，來源：yf financials / quarterly_fin）

| 年度 (6 月底) | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率（歸屬普通股） |
|---|---|---|---|---|---|
| FY23 | 5.16 | n/a | 31.4% | 1.6% | -7.8% |
| FY24 | 4.71 | -8.8% | 30.9% | 2.6% | -5.9% |
| FY25 | 5.81 | +23.4% | 35.2% | 9.2% | -1.4% |
| FY26 | 7.12 | +22.5% | 37.5% | 12.7% | 10.8% |

- 3 年 CAGR（FY23→FY26）約 +11.3%。yfinance 年度資料僅 4 年，無法計算 5 年 CAGR（FY22 為 null）。
- 最新季 FQ1 FY27 營收 USD 2,370.3M，YoY +49.9%，QoQ +15.9%（前季 USD 2,045.5M）。TTM 營收 USD 7.91B，與 info totalRevenue 7.907B 吻合。
- 季度趨勢：營收自 FQ1 FY26 USD 1,581.4M 連續五季成長，為季增速加速。
- 分部營收：info 僅提供文字描述（Datacenter & Communications 與 Industrial 兩大部門），工具未提供分部營收數字，分部占比 n/a。

**獲利能力**（季度，USD M）

| 季度 | 營收 | 毛利率 | 營業利益率 | 淨利率（歸屬普通股） |
|---|---|---|---|---|
| 2025-09 | 1,581.4 | 36.6% | 10.9% | 12.2% |
| 2026-09 | 2,370.3 | 39.1% | 16.3% | 16.2% |

- 營運槓桿明顯：季度營業費用 USD 541.3M，YoY +33.0%，遠低於營收 +49.9%。R&D 占營收 10.0%，SG&A 占營收 12.9%。
- 盈餘品質需留意：
  - FY26 pretax income USD 847.7M 中含 gain on sale of business USD 124.1M（FY26 年度列示）。
  - FY26 稅率僅 7.2%（tax provision USD 60.8M / pretax USD 847.7M），且 tax rate for calcs 為 0.07。
  - FQ1 FY27 出現稅務收益 USD -22.8M（tax provision 為負），該季淨利 USD 384.7M 含稅務利益。
  - TTM normalized income 約 USD 1,049M，TTM 歸屬普通股淨利約 USD 962M。
- ROE 9.3%、ROA 4.0%（info）。ROIC 為估計值：FY26 NOPAT（營業利益 × (1-25%)）USD 676M / 平均投入資本 USD 11.73B ≈ 5.8%；FY25 約 4.3%。

## Cashflow & balance sheet

**現金流**（USD M）

| 項目 | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|
| 營業現金流 (OCF) | 634.0 | 545.7 | 633.6 | 79.5 |
| 資本支出 (Capex) | -436.1 | -346.8 | -440.8 | -1,110.1 |
| 自由現金流 (FCF) | 198.0 | 198.9 | 192.8 | -1,030.6 |
| FCF 利潤率（FCF / 營收） | 3.8% | 4.2% | 3.3% | -14.5% |
| 股權激勵 (SBC) | 148.9 | 126.0 | 160.2 | 186.5 |

- 季度（USD M）：FQ1 FY27 OCF -92.7、capex -775.5、FCF -868.2；單季 capex 占營收 32.7%，為過去五季由 USD 103.9M 快速升至 775.5M 的連續擴張。
- TTM（四季加總）：OCF -59.1M（與 info operatingCashflow -59.1M 吻合）、capex -1,781.7M、FCF -1,840.8M。info freeCashflow 為 -1,684.6M，與季度加總不同，本報告以季度加總為準並註記差異。
- FCF / NI 比率：FY26 為負（NI 為正），比率無意義（n/m），不符合 >0.9 之健康門檻。FY25 歸屬普通股淨利為負，比率同樣 n/m。
- Capex / D&A：FY26 為 2.1x（capex 1,110.1 / D&A 521.9），表示目前資本投入遠超折舊，屬擴產階段。

**資產負債表**（USD B；USD M 為季度細項）

| 項目 | FY26 年末 (2026-06-30) | 最新季 (2026-09-30) | 前期比較 |
|---|---|---|---|
| 現金及約當現金 | 1.16 | 1.55 | FY26 現金+短期投資 1.99 |
| 總債務 | 3.54 | 4.35 | FY25 總債務 3.89；2026-06 → 09 季增 +22.9% |
| 淨負債（yf） | 2.06 | 2.45 | FY25 2.78 |
| 股東權益 | 10.90 | 11.33 | FY25 8.13 |
| 流動比率 | 2.43 | 2.29 | FY25 2.19 |
| 總債務 / 股東權益 | 32.5% | 38.4%（info 口徑 37.3%） | FY25 47.9% |
| 淨負債 / EBITDA | 1.32x（EBITDA 1.56B） | 1.47x（TTM EBITDA 1.66B） | — |
| 利息保障倍數（營業利益 / 利息） | 4.7x | TTM 6.3x（營業利益 1.12B / 利息 0.18B） | — |

- 利息支出：FY26 USD 190.3M（FY25 USD 243.3M），TTM 約 USD 177.9M，利息負擔逐年下降。
- 存貨：FY26 USD 2.58B，較 FY25 USD 1.44B 增 +79.6%；應收帳款 USD 1.34B，增 +39.3%。兩者增速明顯高於營收 +22.5%，需留意營運資金占用。
- 商譽 USD 4.38B，占總資產 23.9%。
- 有形帳面價值由 FY25 負值（USD -2.03B）轉為 FY26 正值 USD 3.64B，主因股權募資與優先股權益由 USD 2.48B 降為 0。
- 流動性：現金與短期投資足以支應近期利息，但 FCF 為負時，capex 缺口需仰賴外部融資。

## Capital allocation & insider signal

**資本配置**
- 股數：FY25 年末 155.6M 股 → FY26 年末 195.8M 股（+25.8%）；info sharesOutstanding 196.96M。
- 股權募資：FY26 net common stock issuance USD 2,000M（issuance of capital stock USD 1,998.6M）。
- 債務：FY26 發行債務 USD 1,921.3M、償還 USD 2,399.6M，淨還款 USD 478.3M；年末總債務 USD 3.54B 較 FY25 下降 9.1%，但 FQ1 FY27 單季總債務回升至 USD 4.35B。
- 回購：年度資料中無股票回購（Repurchase Of Capital Stock 為 n/a）。
- 股利：info dividendRate 缺值，dividendYield 0.0，普通股無配息。FY26 現金股利支付 USD 11.4M（與 FY25 相同），性質未於工具資料中說明，應為優先股或少數股東相關。payout ratio 0.0。
- 目前資本配置重點明顯為 capex 擴產（FY26 USD 1.11B），由股權與債務共同支應。

**內部人交易**（yf insider，最近 6 個月：2026-06-30 至 2026-12-30）
- 買進：5 筆，合計 USD 53.3M（269,160 股），其中董事 Stephen G. Pagliuca 於 2026-11-20 至 11-25 買進約 263,160 股，合計 USD 52.1M（價格區間 USD 183.7–221.5）。執行長 James Robert Anderson 於 2026-11-09 以 USD 199.48 買進 5,000 股（USD 1.0M）。董事 Enrico DiGirolamo 於 2026-11-10 以 USD 222.88 買進 1,000 股（USD 0.2M）。
- 賣出：12 筆，合計 USD 10.1M（35,851 股）。主要為 CTO Julie Sheridan Eng（USD 3.7M，2026-09-01，價格 USD 270.7–276.8）、董事 DiGirolamo（USD 2.3M，2026-09-11，USD 306.0）、CFO Sherri R. Luther（USD 2.0M，2026-12-16，USD 263.5）。
- 淨額：6 個月淨買入約 USD 43.2M，佔市值 USD 49.7B 約 0.09%，絕對金額有限，但以董事大額買進為近期最重要的內部人訊號。買進價位（USD 183–223）明顯低於 2026-09 的賣出價位（USD 270–306）。
- 背景：2025-11-07 大股東 Bain Capital Investors 賣出 750 萬股（USD 1.08B，超出本 6 個月視窗，列為歷史出貨紀錄）。
- 股票獎勵（Stock Award）於 2026-11-19 等日期發放給多位董事，金額為 0，為例行性授予。

**機構持股**（yf major_holders / inst_holders，截至 2026-09-30）
- 機構持股 88.4%，內部人持股 4.4%，機構家數 1,785。
- 前幾大：BlackRock 8.68%、Vanguard Capital Management 6.50%、Vanguard Portfolio Management 5.13%、State Street 4.37%。

## Valuation

| 指標 | 數值 | 計算 / 來源 |
|---|---|---|
| 股價 | USD 255.17 | fast_info last_price（cache，前一交易日） |
| 市值 | USD 49.7B | info marketCap；價格 × 股數 196.96M ≈ USD 50.3B，差異約 1%，屬股數口徑差 |
| 企業價值 (EV) | USD 52.6B | info enterpriseValue |
| Trailing P/E | 52.3x | 255.17 / trailingEps 4.83（與 TTM 歸屬普通股淨利 USD 962M / 196.96M 股 ≈ 4.88 吻合） |
| Forward P/E | 16.0x | 255.17 / forwardEps 15.79（consensus，口徑需確認是否為 non-GAAP） |
| 以 TTM normalized 計 P/E | 約 48x | TTM normalized income USD 1,049M / 股數 |
| EV / EBITDA（TTM） | 31.6x | info enterpriseToEbitda；EBITDA USD 1.66B |
| P / S（TTM） | 6.3x | info priceToSalesTrailing12Months |
| P / FCF | n/m | TTM FCF 為負 |
| P / B（最新季） | 4.4x | 市值 49.7B / 股東權益 11.33B |
| 分析師目標均價 | USD 368.96（26 位） | info targetMeanPrice，相對現價 +44.6%；recommendationKey 為 none，建議評等 n/a |

- 價格位置：52 週區間 USD 160.23–440.00，現價位於區間 33.9%，較 52 週高點 -42.0%、較 52 週低點 +59.3%。
- 均線：50 日均線 USD 231.66（現價高於 +10.2%）；200 日均線 USD 296.83（現價低於 -14.0%）。
- Beta：2.16（高波動）。
- 同業中位數（估計，非工具資料，信心低）：光通訊與雷射元件同業 forward P/E 約 25–35x、EV/EBITDA 約 18–25x、P/S 約 4–6x。以此估計，COHR forward P/E 16x 偏低，trailing 與 EV/EBITDA 偏高，判讀取決於 FCF 何時轉正。

## Key catalysts

- **下次財報**：2027-02-03（yf earnings_dates，時間 21:00 UTC，美股盤後口徑），對應 FQ2 FY27（2026-12 季）。consensus EPS 估計 USD 2.40。
- **近期 EPS 表現**：yf 列出的 12 季皆超預期，驚喜幅度 +1.1% 至 +41.0%。最近一季（2026-11-04 公布，FQ1 FY27）實際 EPS USD 2.09 對比估計 USD 1.97，驚喜 +6.0%。
- **Forward EPS**：consensus forward EPS USD 15.79，相較 trailing USD 4.83 隱含大幅獲利成長；此預估是否涵蓋 capex 擴產後的折舊與利息，需在下次財報確認。
- **資本支出與融資**：單季 capex USD 775.5M 為目前最大現金流壓力來源；後續是否持續擴產、是否再次募資或增加借款，為重要觀察點。
- **內部人**：董事大額買進（USD 52.1M）為近期正向訊號；後續是否有 10b5-1 計畫之賣出，需留意 Form 4 申報。
- **分部與指引**：工具未提供分部營收與公司 guidance 文字，無法量化。WebSearch 工具在本次任務中不可用，故未核對最新財報會議或新聞指引，此項為資料缺口。

## Metrics table

單位：營收、市值、EV、淨負債、現金流欄位為 USD B 或 USD M（表頭已標示）；比率為 %/x。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（USD B，FY26） | 7.12 | +22.5% | 約 15–20%（估計 YoY 成長） | 優於同業 |
| 營收（USD M，FQ1 FY27 季） | 2,370.3 | +49.9% | — | 強勁成長 |
| 毛利率（季，%） | 39.1% | +2.5pt（36.6%） | 約 35–40%（估計） | 改善 |
| 營業利益率（季，%） | 16.3% | +5.4pt（10.9%） | 約 12–15%（估計） | 改善，優於同業 |
| 淨利率（季，歸屬普通股，%） | 16.2% | +4.0pt（12.2%） | 約 8–12%（估計） | 偏強，含稅務利益 |
| ROE（%） | 9.3% | n/a | 約 10–15%（估計） | 偏弱 |
| ROIC（估計，%，FY26） | 5.8% | 較 FY25 4.3% 上升 | 約 8–10%（估計） | 偏弱，改善中 |
| FCF 利潤率（FY26，%） | -14.5% | 較 FY25 +3.3% 惡化 | 約 5–10%（估計） | 不健康 |
| FCF / NI | n/m（FCF 為負） | — | 大於 0.9 為健康 | 不健康 |
| TTM FCF（USD M） | -1,840.8 | — | — | 負面 |
| 資本支出 / 營收（FY26，%） | 15.6% | 較 FY25 7.6% 上升 | 約 5–8%（估計） | 偏高，擴產中 |
| 流動比率（最新季，x） | 2.29 | FY25 2.19 → FY26 2.43 | 約 1.5–2.5（估計） | 尚可 |
| 總債務 / 股東權益（%） | 37.3%（info） | FY25 47.9% 降至 FY26 32.5% | 約 40–60%（估計） | 中性 |
| 淨負債 / EBITDA（x） | 1.47x | FY26 1.32x | 約 1–2x（估計） | 中性 |
| 利息保障倍數（TTM，x） | 6.3x | FY26 4.7x | — | 改善 |
| 股數變動（FY，%） | +25.8%（155.6M → 195.8M） | — | 約 1–3%/年（估計） | 負面，稀釋明顯 |
| 內部人 6 個月淨額（USD M） | 淨買 +43.2（買 53.3 / 賣 10.1） | — | — | 偏正面 |
| Trailing P/E（x） | 52.3 | — | 約 30–40x（估計，GAAP 口徑） | 偏貴 |
| Forward P/E（x） | 16.0 | — | 約 25–35x（估計） | 偏便宜，口徑待確認 |
| EV / EBITDA（TTM，x） | 31.6 | — | 約 18–25x（估計） | 偏貴 |
| P / S（TTM，x） | 6.3 | — | 約 4–6x（估計） | 偏貴 |
| P / FCF | n/m | — | — | 無法評估 |
| 分析師目標均價（USD） | 368.96（+44.6%） | — | — | 目標價高於現價，但評等 n/a |

## Red flags

- **自由現金流深度為負**：FY26 FCF USD -1.03B（利潤率 -14.5%），TTM 約 USD -1.84B；FQ1 FY27 單季 FCF USD -868M，capex 占營收 32.7%，尚無轉正跡象。
- **股權稀釋**：FY26 股數增加 25.8%，股權募資約 USD 2.0B，優先股權益歸零。後續每股獲利成長需先扣除稀釋。
- **盈餘品質**：FY26 淨利包含約 USD 124M 出售事業利得與 7% 低稅率；FQ1 FY27 出現稅務收益 USD -22.8M。GAAP trailing P/E 52x 中，一次性項目影響不可忽視。
- **營運資金**：存貨 +79.6%、應收帳款 +39.3%，明顯快於營收 +22.5%。
- **負債回升**：2026-06 至 2026-09 總債務由 USD 3.54B 升至 USD 4.35B（+22.9%），淨負債由 USD 2.06B 升至 USD 2.45B（+18.8%）。
- **估值依賴未來獲利**：以 GAAP 計 P/E 52x、EV/EBITDA 31.6x；forward P/E 16x 依賴 consensus EPS USD 15.79 與其口徑（需確認是否為 non-GAAP）。
- **股價高波動**：beta 2.16，52 週內由 USD 440 跌至 USD 160 再反彈至 USD 255，現價低於 200 日均線 14.0%。
- **資料缺口與口徑差異**：
  - 分部營收與公司 guidance 文字工具未提供，無法量化。
  - info freeCashflow（-1.68B）與季度加總（-1.84B）不一致，本報告採季度加總。
  - recommendationKey 為 none，無法採計評等統計。
  - 同業中位數皆為估計，信心低。
  - 標籤 sector 為 cooling，但 COHR 非冷卻設備公司，比較基準已依光通訊同業調整。
  - 價格為 2026-12-29 cache，非 2026-12-30 當日價。

FUNDAMENTALS REPORT COMPLETE
