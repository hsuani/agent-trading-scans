# Fundamentals — PANW as of 2026-12-18

資料說明：財年截止 2026-07-31（FY26）；最新季為 2026-10-31 季（FQ1 FY27）。報價為 cache（cached_at 2026-12-17 12:49 UTC，last_price 455.27 USD）。內部人交易最新一筆為 2026-12-10，未發現 2026-12-18 之後的資料。單位：USD 以 B / M 表示；本報告無 TWD / KRW 金額。

## Executive summary
PANW 屬於「高營收成長、低 GAAP 獲利、以收購擴張」的財務結構：FY26 營收 11.48B USD（+24.5% YoY），最新季營收 3.445B USD 年增 39.2%，但 FY26 GAAP 營業利益率降至 6.1%（FY25 為 13.5%），TTM 淨利僅 455M USD（淨利率 3.7%），FY26 股本增加 22.0%。現金流是主要支撐（FY26 OCF 4.55B USD、FCF 4.11B USD、FCF 利潤率 35.8%），現金與短期投資 3.06B USD 高於總債務 2.64B USD，但流動比率僅 0.66、有形帳面淨值為負。估值極高（P/S 30.0x、forward P/E 92.6x、P/FCF 約 84–88x），股價 455.27 USD 高於分析師目標均價 427.16 USD，且近六個月內部人為淨賣出（約 82.0M USD，無公開市場買入）；就估值吸引力而言判讀為偏低。

## Revenue & profitability

**營收與成長**
- FY23 / FY24 / FY25 / FY26 營收分別為 6.89B / 8.03B / 9.22B / 11.48B USD；YoY 分別為 FY24 +16.5%、FY25 +14.9%、FY26 +24.5%。
- 3 年 CAGR（FY23→FY26）約 18.5%。FY22 無資料，無法計算 5 年 CAGR。
- 季度趨勢：2025-10 季 2.474B → 2026-01 季 2.594B → 2026-04 季 3.002B → 2026-07 季 3.410B → 2026-10 季 3.445B USD。最新季年增 39.2%，與 info 的 revenueGrowth 0.392 一致。
- 營收加速與 2026-04 季起的 goodwill / 股本大幅增加同步出現，推論含收購貢獻，但工具未拆分有機成長與併購成長，此點為 DATA_UNAVAILABLE。
- 分部營收（segment mix）：DATA_UNAVAILABLE。info.longBusinessSummary 僅列出產品線（Prisma Access、Strata Cloud Manager、Prisma AIRS、Cortex XSIAM / XDR / XSOAR / Xpanse、Unit 42 威脅情報），沒有分部營收數字。

**獲利能力趨勢（GAAP，年度）**

| 年度 | 毛利率 | 營業利益率 | 淨利率 | 淨利 (USD M) |
|---|---|---|---|---|
| FY23 | 72.3% | 5.6% | 6.4% | 439.7 |
| FY24 | 74.3% | 8.5% | 32.1%（含 -1.59B 稅務項目，淨利被稅務利益放大） | 2,578 |
| FY25 | 73.4% | 13.5% | 12.3% | 1,134 |
| FY26 | 70.4% | 6.1% | 2.7% | 307 |

- FY26 毛利率下降約 3.0 個百分點，主因收入成本 3.40B USD（FY25 為 2.45B USD，+38.9%）。
- FY26 營業費用 7.38B USD（FY25 5.53B USD，+33.6%），其中 R&D 2.55B（+28.6%）、SG&A 4.83B（+36.3%），費用增速高於營收增速，是營業利益率下滑的主因。
- 季度 GAAP 獲利波動極大：2026-01 季營業利益 397M、2026-04 季 -183M、2026-07 季 +172M、2026-10 季 +96M USD；2026-04 季與 2026-07 季淨利分別為 -177M、-282M USD。工具未說明單季一次性項目細節（DATA_UNAVAILABLE）。
- ROE（vendor）2.44%；以 FY26 平均股東權益 17.66B USD 手算 ROE 約 1.7%。
- ROIC（手算，NOPAT = 營業利益 × (1 - 稅率)，稅率取 tax rate for calcs）：FY24 約 10.3%、FY25 約 12.7%、FY26 約 2.2%。FY26 ROIC 大幅下降，反映收購後投入資本（invested capital）由 7.82B 增至 29.27B USD。

**EPS 與盈餘品質**
- Vendor trailing EPS（GAAP）0.57 USD；forward EPS 4.92 USD（vendor 口徑未標明，推測為非 GAAP，無法確認）。
- 手算校驗：TTM 淨利 455M USD ÷ trailing EPS 0.57 ≈ 798M 股，與 info 的 trailingPE（798.7x）及股本約 800M 量級一致。

## Cashflow & balance sheet

**現金流**

| 年度 | OCF (B USD) | Capex (M USD) | FCF (B USD) | FCF 利潤率 | FCF / 淨利 | SBC / 營收 | (FCF - SBC) 利潤率 |
|---|---|---|---|---|---|---|---|
| FY23 | 2.78 | 146 | 2.63 | 38.2% | 6.0x | 15.6% | 22.6% |
| FY24 | 3.26 | 157 | 3.10 | 38.6% | 1.2x | 13.4% | 25.2% |
| FY25 | 3.72 | 247 | 3.47 | 37.6% | 3.1x | 14.0% | 23.6% |
| FY26 | 4.55 | 440 | 4.11 | 35.8% | 13.4x | 15.5% | 20.4% |

- TTM（2026-01 至 2026-10 四季合計）：OCF 4.71B、Capex 443M、FCF 4.27B USD，FCF 利潤率 34.3%。
- info 的 freeCashflow 為 4.48B USD（vendor 口徑與手算 4.27B 有 0.21B 差異，本報告以手算為準並標註）。
- FCF / 淨利 比率 >0.9 的健康門檻在本案例失真：GAAP 淨利被收購攤銷與 SBC 壓低，FY26 比值 13.4x 不具可比性；改看 FCF 扣除 SBC 後的利潤率（20.4%）較為保守。
- FY26 營運現金流的成長部分來自遞延收入增加（current + non-current deferred revenue：2026-10 季 14.59B USD，較 2025-10 季 12.23B USD 增 19.3%）。

**資產負債表（最新 2026-10-31 季）**
- 現金與短期投資：3.055B USD（2025-10 季 4.210B，YoY -27.4%；FY26 年底 3.071B）。
- 總債務：2.641B USD（流動短期債務 1.930B + 長期租賃負債 0.711B）。Vendor info 的 totalDebt 為 2.712B USD（差 0.07B，口徑不同）。
- 淨現金（BS 手算）：約 0.41B USD；vendor 口徑 0.34B USD。2025-10 季淨現金約 3.86B USD，年內減少明顯。
- 流動比率（current ratio）：0.66（FY26 年底 0.87、FY25 年底 0.94）。營運資金 -3.91B USD，主因流動遞延收入 7.73B USD，屬訂閱型模式的常見結構，但短期債務上升後的流動性緩衝已收窄。
- 負債 / 股東權益（D/E）：0.09x（2026-10 季；info debtToEquity 9.461 為百分比口徑，即 0.095x）。
- 商譽與無形資產：29.43B USD，佔總資產 49.11B USD 的 60%。商譽由 2025-10 季 4.57B 增至 2026-04 季後的 21.9B USD。
- 有形帳面淨值（Tangible book value）：-0.76B USD（2025-10 季為 +3.38B USD）。

## Capital allocation & insider signal

**資本配置**
- Capex 佔營收比由 FY23 的 2.1% 升至 FY26 的 3.8%（440M USD，YoY +78%）。
- 併購支出（Purchase of business）：FY23 0.20B、FY24 0.61B、FY25 1.05B、FY26 4.66B USD。FY26 2026-01 季與 2026-04 季分別支出 2.58B 與 1.99B USD（季度資料）。收購標的名稱：DATA_UNAVAILABLE（工具未提供）。
- 股本變化：流通股數 FY23 616.6M → FY24 650.2M → FY25 667.9M → FY26 815.0M（FY26 +22.0%）→ 2026-10 季 818.8M（YoY +18.3%）。2026-01 季至 2026-04 季間股數由 703M 增至 813M，與商譽同步增加，推論為股票型收購對價，但未獲工具直接確認。
- 股票買回：FY23 273M、FY24 567M、FY25 0、FY26 1.00B USD。買回金額低於 FY26 的股權稀釋幅度，淨效果仍為股本增加。
- 股利：無（dividendYield 0.0）；股利覆蓋率 n/a。
- SBC 佔營收比 15.5%（FY26），是 GAAP 淨利與 FCF 之間差距的主要來源，對股東稀釋的實際成本需納入估值考量。

**內部人交易（近 6 個月：2026-06-18 至 2026-12-18，資料最新至 2026-12-10）**
- 公開市場賣出：18 筆，合計 215,041 股，約 82.0M USD（以 info 市值 373.78B USD 計，佔比約 0.02%）。
- 公開市場買入：0 筆。
- 主要賣方：GOETZ JAMES JOSEPH（董事）約 45.8M USD；JENKINS WILLIAM D JR（President）約 19.9M USD；GOLECHHA DIPAK（CFO）約 12.2M USD；KEY JOHN PHILLIP（董事）0.94M USD；BAWA APARNA（董事）約 1.1M USD；PAUL JOSHUA D.（Officer）約 1.9M USD；THORNING SCHMIDT HELLE（董事）0.24M USD。
- 最大單筆：2026-12-01 GOETZ 賣出 95,000 股，約 38.2M USD（價格 393.15–407.06）。
- 非公開市場交易：2026-12-08 董事股票獎勵（Stock Award）、2026-12-10 KLARICH LEE 股票贈與（Stock Gift 50,000 股），均不計入賣出統計。
- 最近一次公開市場買入：2026-03-27 CEO ARORA NIKESH 買入 68,085 股，約 10.0M USD（價格 146.87–147.48）。之後無買入紀錄。
- 內部人持股比例（insidersPercentHeld）0.64%。
- 判讀：賣出規模相對市值很小，但方向一致（無買入、多位高階主管與董事持續減持），且賣出價格區間集中在 340–407 USD，高於 2026-03 買入價約 2.5 倍。

## Valuation

以 455.27 USD 報價、821M 股（info）計算市值約 373.8B USD；EV 約 373.4B USD（vendor 口徑）。

- P/E（TTM，GAAP）：798.7x（TTM EPS 0.57 USD），不具參考價值。
- P/E（forward）：92.6x（forward EPS 4.92 USD，口徑待確認）。
- EV/EBITDA：229.8x（vendor EBITDA 1.625B USD）。若改用季度 normalized EBITDA 合計 1.281B USD 手算，EV/EBITDA 約 291.5x。兩者差異來自 vendor 與手算口徑，本報告兩者並列。
- P/S（TTM）：30.0x（TTM 營收 12.45B USD）。
- P/FCF（TTM）：約 87.6x（手算 FCF 4.27B USD）；vendor 口徑約 83.4x。
- 同業中位數（sector median）：工具未提供同業資料，**DATA_UNAVAILABLE**。下表「同業中位數（估計）」為依 Software - Infrastructure 大型股的經驗估計區間，僅供量級比較，非工具數據。
- 股價位置：較 50 日均線（378.99 USD）高 20.1%，較 200 日均線（303.95 USD）高 49.8%；52 週高低點：DATA_UNAVAILABLE。
- 分析師：51 位，recommendationKey 為 buy，目標均價 427.16 USD，現價高於目標均價 6.6%。
- Beta 0.93。

## Key catalysts
- **已發生財報**：2026-11-18 公布 FQ1 FY27，EPS 1.05 USD，優於預估 0.97 USD（+8.2%）。近六次財報 EPS 皆優於預估（+4.4% 至 +9.9%）。
- **下次財報**：2027-02-16（vendor 日期，EPS 預估 1.03 USD）。
- **財測 / 管理層指引**：DATA_UNAVAILABLE（工具未提供 guidance 內容）。
- **收購整合**：FY26 大額收購的整合進度、併購綜效與遞延收入認列，是 FY27 毛利率與營業利益率能否回升的關鍵。
- **產品線**：Prisma AIRS（AI 生態安全）、Cortex XSIAM（AI 驅動 SOC）、Unit 42 威脅情報等，為 info 列出之成長方向；成長貢獻金額：DATA_UNAVAILABLE。
- **資本配置**：後續買回是否延續、以及股本稀釋是否趨緩，會影響每股指標。

## Metrics table

金額單位：USD（B = 十億、M = 百萬）。同業中位數為經驗估計，非工具數據。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 12.45 | +39.2%（最新季 vs 2025-10 季） | 約 12–15%（成長率） | 強於同業 |
| 營收 FY26 (USD B) | 11.48 | +24.5% | 約 12–15% | 強於同業 |
| 毛利率 FY26 | 70.4% | -3.0 pp | 約 75% | 偏弱 |
| 營業利益率 FY26 | 6.1% | -7.4 pp | 約 15–20% | 偏弱 |
| 淨利率 TTM | 3.7% | FY26 2.7% vs FY25 12.3% | 約 10–15% | 偏弱 |
| ROE（vendor） | 2.4% | n/a | 約 15% | 偏弱 |
| ROIC（手算 FY26） | 2.2% | FY25 12.7%，-10.5 pp | 約 12% | 偏弱 |
| FCF FY26 (USD B) | 4.11 | +18.6% | n/a | 強 |
| FCF 利潤率 TTM | 34.3% | FY26 35.8%，-1.5 pp | 約 25% | 強 |
| FCF / 淨利 FY26 | 13.4x | 失真（淨利被壓低） | 約 1.0x | 不具參考性 |
| (FCF - SBC) 利潤率 FY26 | 20.4% | -3.2 pp | 約 15% | 尚可 |
| 流動比率（2026-10 季） | 0.66 | FY25 年底 0.94 | 約 1.5 | 偏弱 |
| 現金與短期投資 (USD B，2026-10 季) | 3.06 | -27.4%（vs 2025-10 季 4.21） | n/a | 偏弱 |
| 淨現金 (USD B，BS 手算，2026-10 季) | +0.41 | 由 +3.86 降至 +0.41 | n/a | 偏弱 |
| 負債 / 股東權益 (2026-10 季) | 0.09x | 由 0.04x 升至 0.09x | 約 0.3x | 低槓桿 |
| 有形帳面淨值 (USD B，2026-10 季) | -0.76 | 由 +3.38 降至 -0.76 | n/a | 偏弱 |
| 商譽 + 無形資產 / 總資產 | 60% | 由 2025-10 季約 22% 升至 60% | n/a | 偏弱 |
| 股本增加（流通股數） | 818.8M 股 | +18.3%（FY26 年底 +22.0%） | 約 2–5% | 稀釋明顯 |
| SBC / 營收 | 15.5% | +1.5 pp | 約 8% | 偏高 |
| 資本支出 / 營收 | 3.8% | +1.7 pp | 約 3–5% | 正常 |
| 股利殖利率 | 0.0% | n/a | 約 0.5% | 無配息 |
| 內部人淨賣出 6M (USD M) | 82.0（公開市場賣出，無買入） | 佔市值約 0.02% | n/a | 偏負面（方向一致） |
| P/E TTM (GAAP) | 798.7x | n/a | 約 50x | 不具參考性 |
| P/E forward | 92.6x | n/a | 約 35x | 極高 |
| EV/EBITDA（vendor） | 229.8x | n/a | 約 30x | 極高 |
| P/S TTM | 30.0x | n/a | 約 10x | 極高 |
| P/FCF TTM（手算） | 87.6x | n/a | 約 30x | 極高 |
| 股價 vs 分析師目標均價 | 455.27 vs 427.16（+6.6%） | n/a | n/a | 高於目標均價 |
| Beta | 0.93 | n/a | 約 1.0–1.2 | 中性 |

## Red flags
- **GAAP 獲利接近失效**：TTM 淨利 455M USD、淨利率 3.7%；FY26 營業利益率由 13.5% 降至 6.1%，費用增速（+33.6%）高於營收（+24.5%）。
- **估值與獲利落差極大**：trailing P/E 約 799x、forward P/E 92.6x、P/S 30.0x；股價 455.27 USD 高於分析師目標均價 6.6%。
- **收購後資產品質下降**：商譽與無形資產佔總資產 60%，有形帳面淨值 -0.76B USD；投入資本由 7.82B USD 增至 29.27B USD，ROIC 由 12.7% 降至 2.2%。
- **流動性收緊**：流動比率 0.66；短期債務 1.93B USD；現金與短期投資較去年同期減少 27%。
- **股本稀釋**：FY26 流通股數 +22.0%，SBC 佔營收 15.5%；FY26 買回 1.00B USD 未能抵銷稀釋。
- **內部人持續減持**：近 6 個月公開市場賣出約 82.0M USD，無買入；其中單一董事 GOETZ 單月約 38.2M USD。
- **季度盈餘波動**：2026-04 季與 2026-07 季 GAAP 淨損（-177M、-282M USD），單季 GAAP 獲利不穩定。
- **資料口徑差異（需注意）**：
  - vendor EBITDA 1.625B USD 與季度 normalized EBITDA 手算 1.281B USD 不一致。
  - vendor FCF 4.48B USD 與手算 4.27B USD 不一致。
  - vendor totalDebt 2.712B USD 與資產負債表 2.641B USD 不一致。
  - major_holders / inst_holders 的 pctHeld 欄位不可靠（例：BlackRock 顯示 80.3%，但以持股 78.2M 股除以 821M 股約為 9.5%）。本報告未採用該欄位。
- **分析缺口（DATA_UNAVAILABLE）**：分部營收、管理層財測、同業中位數、52 週高低點、單季買回明細、收購標的與金額明細。

FUNDAMENTALS REPORT COMPLETE
