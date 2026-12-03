# Fundamentals — CRWD as of 2026-12-04

資料基準：repo cache `prices/yf/CRWD.json`（refreshed 2026-12-03 06:59 UTC）；價格為 2026-12-02 收盤（regularMarketTime 2026-12-02 21:00 UTC）。最新財報季為 2026-10-31（FY27 Q3，`info.mostRecentQuarter`）。未使用 2026-12-04 之後的資料。金額單位：USD，以 B（十億）/ M（百萬）表示。

## Executive summary
CRWD 屬於「高成長、現金流為正、GAAP 仍虧損」的體質：FY26（1 月結）營收 4.81B USD（+21.7%，3 年 CAGR 29.0%），FCF 1.24B USD（FCF margin 25.8%），Oct-26 季末淨現金約 4.54B USD。獲利品質仍弱：FY26 GAAP 淨利率 -3.4%，SBC 佔營收 22.8%，扣除 SBC 後的 FCF 僅約 144M USD（3.0%）。估值極高（forward P/E 144.4x、P/S 42.9x、P/FCF 118x），過去 6 個月內部人賣出 439.3M USD 且無公開市場買入，估值吸引力偏低，目前股價能否維持取決於後續成長與 SBC 下降的兌現。

## Revenue & profitability

**營收與成長**
- 年度營收（USD B）：FY23 2.24 → FY24 3.06 → FY25 3.95 → FY26 4.81。YoY 分別為 +36.3%、+29.4%、+21.7%，成長率逐年收斂。
- 3 年 CAGR（FY23–FY26）29.0%。5 年 CAGR：DATA_UNAVAILABLE（cache 只有 4 個年度欄位）。
- TTM 營收 5.745B USD（`info.totalRevenue`），`info.revenueGrowth` 為 +28.3%。
- 季度營收（USD M）：Oct-25 1,234 → Jan-26 1,305 → Apr-26 1,386 → Jul-26 1,471（Jul-26 季 YoY 約 +25.8%，對照 Jul-25 季 1,169）。Oct-26 季在 quarterly_fin 欄位為 n/a；由 TTM 反推約 1,583M USD（推導值，與 info 的 +28.3% 成長率吻合，非直接資料）。
- 分部：yfinance 未提供分部資料；業務描述為 Falcon 平台的 SaaS 訂閱（endpoint、cloud、identity、data、SIEM/log 等模組），收入以訂閱為主。

**獲利能力（USD M，margin 為推算）**

| 年度 | 營收 | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|---|
| FY23 | 2,241 | 73.2% | -8.5% | -8.2% |
| FY24 | 3,056 | 75.2% | -0.6% | +2.4% |
| FY25 | 3,954 | 74.9% | -2.9% | -0.4% |
| FY26 | 4,812 | 74.7% | -6.1% | -3.4% |
| TTM | 5,745 | 75.4% | -1.3% | +1.7% |

- 毛利率穩定在 74–75%，屬高毛利 SaaS 水準。
- FY26 營業虧損（-293M）較 FY25（-116M）擴大，費用結構：R&D 1,385M（28.8% 營收）、S&M 1,831M（38.0%）、G&A 670M（13.9%）。
- 季度營業利益率已改善：Oct-25 -5.6%、Jan-26 +1.1%、Apr-26 -2.2%、Jul-26 -2.2%。Jan-26 季為唯一正營業利益季。
- ROE：TTM 2.3%（`info.returnOnEquity`）；FY26 以淨利 -162.5M 除平均權益約 3,854M 推算為 -4.2%。
- ROIC：FY26 以 EBIT -99M、稅率 0.4（yfinance `Tax Rate For Calcs`）、平均投入資本約 4,599M 推算約 -1.3%（估算）。
- 非 GAAP 數字（adjusted operating income、non-GAAP EPS）不在本次資料中；`earnings_dates` 的 EPS 為調整後口徑，與 GAAP 不同。

## Cashflow & balance sheet

**現金流（USD M）**

| 年度 | OCF | Capex | FCF | FCF margin | SBC | SBC / 營收 | FCF - SBC |
|---|---|---|---|---|---|---|---|
| FY23 | 941 | -266 | 675 | 30.1% | 527 | 23.5% | 148 |
| FY24 | 1,166 | -237 | 929 | 30.4% | 649 | 21.2% | 280 |
| FY25 | 1,382 | -314 | 1,068 | 27.0% | 861 | 21.8% | 207 |
| FY26 | 1,612 | -371 | 1,241 | 25.8% | 1,097 | 22.8% | 144 |

- FCF / 淨利（FY26）：淨利為負，比率 n/m（不適用）。以 FCF 與淨利比較無法判讀品質；改以 FCF - SBC 衡量，FY26 僅 144M（3.0% 營收），較 FY25 的 207M 下降。
- 季度 FCF（USD M）：Oct-25 297、Jan-26 378、Apr-26 471、Jul-26 376。OCF：Oct-25 398、Jan-26 498、Apr-26 591、Jul-26 530。
- 營運現金流的主要來源是遞延收入增加與 SBC 非現金費用（FY26 SBC 1,097M），而非淨利。

**資產負債表（USD M）**
- 最新季（Oct-26，info 值）：現金及約當現金 5,367M、總債務 824M，淨現金約 4,543M。
- Jul-26 季（quarterly_bs）：現金及短期投資 5,014M、總債務 820M（長期債務約 745M，其餘為租賃），淨現金約 4,194M。
- 流動比率：Jul-26 推算 1.57（6,955 / 4,430）；info 值 1.59（Oct-26）；quick ratio 1.38。
- 負債權益比：Jul-26 推算 16.1%（820 / 5,102）；info `debtToEquity` 為 13.8%（單位為百分比，兩者不同，見 Red flags）。
- 遞延收入：Jul-26 流動遞延收入 3,497M（YoY +25.7%，對照 Jul-25 的 2,781M），加上非流動遞延收入 1,345M，合計約 4,842M，為主要的未來營收能見度指標。
- 商譽與無形資產：Jul-26 合計 2,525M，佔總資產 12,025M 的 21.0%（Jan-26 為 1,500M）。FY26 之後的收購使商譽由 1,363M 升至 Apr-26 的 2,267M。
- 有形帳面價值（tangible book）Jul-26 為 2,577M，低於 Jan-26 的 2,928M，主要因收購使無形資產增加。

## Capital allocation & insider signal

**資本配置**
- 股利：無（`dividendYield` 0）。
- 回購：Apr-26 季回購 176M USD，Jul-26 季為 0；FY26 全年回購 DATA_UNAVAILABLE（年報欄位為 n/a）。
- 收購：FY26 購併現金支出 382M、FY25 310M、FY24 239M；Apr-26 季單季 881M USD（`Purchase Of Business`），為近期最大的資本支出項目，超過全年 Capex（371M）。
- Capex：FY26 371M，佔營收 7.7%（FY25 為 7.9%）。
- 股數：FY26 年底流通股 1,013M（FY25 991M，+2.2%）；info `sharesOutstanding` 1,030.6M（較 Jan-26 再增 1.7%）。SBC 造成的稀釋大於回購規模。
- 股利覆蓋率：不適用（無股利）。

**內部人交易（過去 6 個月，2026-06-04 至 2026-12-03，來源 `insider`）**
- 公開市場賣出合計 439.3M USD（97 筆）；公開市場買入 0 筆。
- 占市值（246.6B USD）0.18%；過去 90 天（2026-09-04 起）賣出 239.6M USD。
- 賣出金額分布（USD M）：George Kurtz（CEO）301.7（75 筆，占總額 68.7%）；Gerhard Watzinger（董事）35.6；Sameer Gandhi（董事）30.2；Michael Sentonas（President）19.9；Burt Podbere（CFO）17.3；Roxanne Austin（董事）11.9；Anurag Saha 10.3；Cary Davis（董事）7.4；Denis O'Leary（董事）2.7；Johanna Flower（董事）2.3。
- CEO 的交易多為 2 萬股左右的固定批量、近乎每週進行，形式上類似預定交易計畫；資料中未標註 10b5-1 計畫，此為推測，無法確認。
- 其他：2026-07-06 董事 O'Leary 有 49,500 股贈與；2026-06-15 CFO 有贈與 18,516 股；9 月 18 日董事有小額股票獎勵。
- 資料附註：2026-07-02 有 4:1 分割（`lastSplitDate`），分割前交易價格未調整（例如 2026-07-01 CEO 出售價 3,090.96）。上表金額以 `Value` 欄位（實際美元收款）加總，不受分割影響；股數欄位不應跨分割日直接比較。
- 持股：內部人持股 1.35%（`heldPercentInsiders`）；機構持股 77.9%（機構數 3,517）。

## Valuation

（價格 239.25 USD；市值 246.57B USD；企業價值 242.07B USD）

- Trailing P/E 1,993.8x：TTM EPS 0.12 極低，數字無參考意義（NM）。
- Forward P/E 144.4x（`forwardEps` 1.657）；FY27 current-year EPS 1.283 對應 P/E 186.4x。
- P/S（TTM）42.9x；EV/Sales 42.1x。
- EV/EBITDA 1,261.7x：GAAP EBITDA 僅 191.9M，此倍數無參考價值（NM）。
- P/FCF（TTM FCF 2.08B）約 118x；FCF yield 約 0.84%。
- P/B 41.7x（`bookValue` 5.737 USD/股）。
- 與價格趨勢：股價 vs 50 日均 244.30 為 -2.1%；vs 200 日均 179.67 為 +33.2%；52 週區間 85.68–286.99，目前離高點 -16.6%，52 週漲幅 +77.8%。Beta 1.15。
- 空單：22.6M 股，占流通股 2.2%，回補天數 2.4 日。
- 分析師（48 位）：平均目標價 250.31 USD（較現價 +4.6%）、中位數 252、最高 320（+33.8%）、最低 174（-27.3%）；推薦均值 1.57（buy 區間）；評等分布 strongBuy 8 / buy 31 / hold 10 / sell 0 / strongSell 0。
- 同業中位數：DATA_UNAVAILABLE（cache 無同業資料）；下表的「Sector median (estimate)」為依一般雲端安全 / 基礎設施軟體大型股的粗估值，非資料來源，僅供相對比較。

**結論性描述**：以 GAAP 指標估值幾乎全部失效（trailing P/E、EV/EBITDA），僅能以 forward P/E、P/S、P/FCF 比較。在這些指標上 CRWD 明顯高於估計的同業區間，市場定價隱含高成長與 SBC 占比下降的假設。

## Key catalysts
- **已發生：FY27 Q3 財報（2026-11-23）**：EPS 實際 0.34 vs 預期 0.31（+9.2%）。近 12 季皆為 EPS 超預期（驚喜幅度約 +1.6% 至 +19.9%）。該季營收由 TTM 反推約 1,583M（+28.3% YoY）。股價反應與 Q3 GAAP 細項 DATA_UNAVAILABLE。
- **下次財報**：2027-03-02（`earningsTimestampStart`，EPS 預估 0.36，該日期為 yfinance 標示，未見官方確認）。
- **公司指引（guidance）**：DATA_UNAVAILABLE。cache 不含管理層指引。
- **收購整合**：Q1 FY27 的 881M 收購支出與商譽大增，後續需觀察整合效益與 SBC / 攤銷的變化。
- **FY27 EPS 預估**：current-year 1.283、forward 1.657（yfinance 口徑，來源非公司指引）。
- **內部人交易持續性**：CEO 固定批量賣出若持續，會是短期的供給壓力訊號。
- **分割後的股本與價格**：4:1 分割已於 2026-07-02 完成，後續每股指標皆以分割後為基準。

## Red flags
- **估值極端**：forward P/E 144x、P/S 42.9x、P/FCF 約 118x；股價已接近 52 週高點的 -16.6% 區間，但分析師平均目標僅高 4.6%，上檔空間依賴後續 EPS 大幅成長。
- **SBC 佔營收 22.8% 且仍在上升**：FY26 SBC 1,097M、FCF - SBC 僅 144M；GAAP 獲利能力主要被 SBC 壓抑。
- **GAAP 營業虧損擴大**：FY26 營業損益 -293M（FY25 -116M）；TTM 雖接近損益平衡，但 Apr-26、Jul-26 兩季營業利益仍為負。
- **內部人大量賣出、無買入**：6 個月賣出 439.3M USD，CEO 占 68.7%，無任何公開市場買入紀錄。
- **股本持續稀釋**：流通股 1 年內增加約 2–4%，回購規模遠小於 SBC。
- **收購規模大增**：Apr-26 季收購支出 881M，商譽由 1.36B 增至 2.25B（占總資產 21%），整合風險與減損風險需追蹤。
- **資料品質（需注意）**：
  - 本次工具呼叫中，部分 `yf` 回傳 Palo Alto Networks（PANW，Santa Clara，7 月結）資料，已完全捨棄；最終採用的 `prices/yf/CRWD.json` 經 info 核對為 CrowdStrike（Austin，TX，1 月結）。
  - EPS 對帳不一致：TTM `trailingEps` 0.12，但 TTM 淨利 96.6M ÷ 約 1,030M 股 ≈ 0.09；未能完全對帳。
  - 負債權益比：info 13.8%（隱含權益約 5.95B）與 Jul-26 季報推算 16.1%（權益 5.10B）不一致；`bookValue` 5.737 × 股數 1,030.6M 亦隱含約 5.9B 權益，Oct-26 季權益未在季報欄位中確認。
  - `info.freeCashflow` TTM 2.08B 與季度 FCF 加總（至 Jul-26 為 1.52B）差距約 0.56B，隱含 Oct-26 單季 FCF 約 0.86B，未能驗證。
  - `quarterly_bs` Jul-26 的 Capital Stock 欄位為 512M，與其他季 127M 不符，判定為來源錯誤，未採用。
  - `fulldayChangePercent`（+6.1%）與 `regularMarketChangePercent`（+2.7%）不一致，本報告採用後者（239.25 vs 前收 232.97）。
  - 分割前後的交易價格（insider 表）與股數需分開看待。
- **非 GAAP 指標缺失**：無 adjusted EBITDA、non-GAAP 營業利益，無法評估營運槓桿的真實口徑。

## Metrics table
（欄位「Sector median (estimate)」為粗估，非資料來源；DATA_UNAVAILABLE 表示資料缺失，未推測。）

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM（USD B） | 5.745 | +28.3% | 約 12–18%（成長率估計） | 優於同業 |
| 營收 FY26（USD B） | 4.81 | +21.7%（3 年 CAGR 29.0%；5 年 DATA_UNAVAILABLE） | 約 12–18% | 優 |
| 毛利率 TTM | 75.4% | FY26 74.7%（FY25 74.9%，-0.2pt） | 約 70–78% | 中上 |
| 營業利益率 TTM | -1.3% | FY26 -6.1%（FY25 -2.9%，-3.2pt） | GAAP 約 0–10%（估計） | 偏弱 |
| 淨利率 TTM | +1.7% | FY26 -3.4%（FY25 -0.4%） | 約 5–10% | 偏弱 |
| ROE（TTM） | 2.3% | FY26 推算 -4.2% | 約 10–15% | 偏弱 |
| ROIC（FY26 推算） | 約 -1.3% | DATA_UNAVAILABLE | 約 8–12% | 偏弱 |
| SBC / 營收（FY26） | 22.8% | FY25 21.8%（+1.0pt） | 約 10–15% | 紅旗 |
| FCF margin（FY26） | 25.8% | FY25 27.0%（-1.2pt） | 約 20–25% | 優 |
| FCF / 淨利（FY26） | n/m（淨利為負） | — | >1.0x | 無法判讀 |
| FCF - SBC margin（FY26） | 3.0% | FY25 5.2% | 約 5–10%（估計） | 偏弱 |
| 淨現金（Oct-26，USD B） | 4.54 | DATA_UNAVAILABLE | 估計 0 至正值 | 優 |
| 流動比率 | 1.59（info） | Jul-26 推算 1.57 | 約 1.5–2.0 | 中性 |
| 負債權益比（Jul-26 推算） | 16.1%（info 13.8%） | DATA_UNAVAILABLE | 約 20–40% | 良好 |
| Capex / 營收（FY26） | 7.7% | FY25 7.9% | 約 3–6% | 中性 |
| 購併現金支出（FY26，USD M） | 382 | FY25 310（+23%） | DATA_UNAVAILABLE | 需追蹤 |
| 回購（Apr-26 季，USD M） | 176 | Jul-26 季 0 | DATA_UNAVAILABLE | 規模小於 SBC 稀釋 |
| 流通股數（info，B） | 1.031 | 較 Jan-26 +1.7% | DATA_UNAVAILABLE | 稀釋中 |
| 內部人賣出（6 個月，USD M） | 439.3（買入 0） | 90 天 239.6 | DATA_UNAVAILABLE | 負面 |
| Forward P/E | 144.4x | FY27 current-year 186.4x | 約 40–60x | 偏貴 |
| Trailing P/E | 1,993.8x（NM） | — | DATA_UNAVAILABLE | NM |
| EV/EBITDA（TTM） | 1,261.7x（NM） | — | 約 25–35x | NM |
| P/FCF（TTM） | 約 118x | — | 約 35–50x | 偏貴 |
| P/S（TTM） | 42.9x | — | 約 12–15x | 偏貴 |
| P/B | 41.7x | — | 約 5–8x | 偏貴 |
| 分析師平均目標價 | 250.31 USD（+4.6%） | 最高 320 / 最低 174 | — | 中性 |
| 推薦均值 | 1.57（buy） | 48 位分析師 | — | 偏多 |
| 空單占流通股 | 2.2% | 回補天數 2.4 | 約 3–5%（估計） | 偏低 |

FUNDAMENTALS REPORT COMPLETE
