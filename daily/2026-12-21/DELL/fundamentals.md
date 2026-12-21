# Fundamentals — DELL as of 2026-12-21

## Executive summary
Dell Technologies (DELL) 基本面在 FY26（截至 2026-01-31）至最新季（2026-10-30，TTM 口徑）呈現明顯加速：TTM revenue 約 179.1B USD、FY26 營收年增 18.8%，FCF/NI 於 FY26 為 1.44，但財務結構仍偏槓桿（total debt 約 38.6B USD、股東權益為負）。估值面以 forward P/E 約 10.1x、EV/EBITDA 約 10.7x 來看偏低，trailing P/E 約 14.6x，P/FCF 依 TTM 口徑在 23x 至 43x 之間，取決於 FCF 口徑。同期 Silver Lake（>10% 股東）六個月內出售約 999M USD 股票、無公開市場買入，且股價較 52 週高點 595.51 USD 回落約 41%，需留意內部人與市場情緒訊號。本報告僅陳述基本面事實，不提供交易建議。

## 資料範圍與資料品質說明
- 資料來源：`prices/yf/DELL.json` 快取（`_refreshed_at` 2026-12-21T14:56:32+00:00，`_misses` 為空）。`pipeline/tools/yf` 即時連線遭 proxy 阻擋（guce / query2 / fc.yahoo.com 回 403），故本報告所有數字來自快取，屬正常的 cache fallback。
- 單位：本報告為 USD，以 B（10 億美元）與 M（百萬美元）表示。TWD/KRW 單位不適用。
- 資料截止：財報季資料至 2026-07-31（quarterly_fin/quarterly_bs/quarterly_cf）。info 的 `mostRecentQuarter` 為 2026-10-30，且 earnings_dates 已有 2026-11-24 發布的 FY27 Q3 EPS（Reported EPS 9.45），但快取中的季報三表**未包含** 2026-10 季，屬資料缺口，相關數字已標註為推算。
- 無 2026-12-21 之後的資料。最新一筆內部人交易為 2026-12-11；下次財報 2027-02-25 為預估日期。
- 快取內 fast_info（cnyes 來源，14:52 快取）價格 355.68 USD，info（14:56）`currentPrice` 為 351.25 USD。本報告以 351.25 USD 計算估值。
- 數據一致性問題：info 的 `sharesOutstanding` 為 305.6M，與 marketCap 反推股數（約 623.5M）不符，推測為單一股別（Class A 或 C）數字；本報告採用 marketCap 與資產負債表股數。

## Revenue & profitability
**營收（Operating Revenue，USD B，FY 年底 1/31）**

| FY | 營收 | YoY | Gross margin | Operating margin | Net margin |
|---|---|---|---|---|---|
| FY23 | 102.30 | n/a | 22.2% | 5.6% | 2.4% |
| FY24 | 88.43 | -13.6% | 23.8% | 6.7% | 3.8% |
| FY25 | 95.57 | +8.1% | 22.2% | 7.0% | 4.8% |
| FY26 | 113.54 | +18.8% | 20.0% | 7.4% | 5.2% |

- 3 年 CAGR（FY23 至 FY26）約 3.5%。快取中無 FY22 之前的完整資料，無法計算 5 年 CAGR。
- FY26 營收大幅回升，但毛利率由 FY24 的 23.8% 降至 20.0%，顯示成長來自低毛利的 AI 伺服器與 ISG 出貨組合。
- 季度趨勢（USD B）：2025-07 季 29.78、2025-10 季 27.01、2026-01 季 33.38、2026-04 季 43.84、2026-07 季 46.97，2026-07 季 YoY 為 +57.7%。2026-10 季為推算值約 54.9（TTM 179.13 減去前三季合計 124.19），無法直接驗證。
- 季度毛利率：2026-07 季 20.9%、2026-04 季 17.7%、2026-01 季 20.2%、2025-10 季 20.7%、2025-07 季 18.3%。
- 季度營業利潤率：2026-07 季 11.6%、2026-04 季 8.6%、2026-01 季 9.4%、2025-10 季 8.0%、2025-07 季 6.4%，呈持續改善。
- TTM（info）：gross margin 20.13%、operating margin 11.32%、profit margin 8.66%。
- ROIC（FY26 近似）：EBIT 8.82B × (1 - 稅率 18.3%) ÷ 平均投入資本 26.06B（期初 23.09B、期末 29.03B）約 27.7%。
- ROE：n/m（股東權益為負，FY26 為 -2.47B USD）。ROA（TTM）10.9%。
- 分部組合：CSG（PC）與 ISG（伺服器、儲存、網路）兩個分部；快取中無分部營收拆分，無法量化 AI 伺服器占比，標記為 DATA_UNAVAILABLE。

## Cashflow & balance sheet
**現金流（USD B）**

| FY | OCF | Capex | FCF | NI | FCF/NI | FCF margin |
|---|---|---|---|---|---|---|
| FY23 | 3.57 | 3.00 | 0.56 | 2.44 | 0.23 | 0.6% |
| FY24 | 8.68 | 2.76 | 5.92 | 3.39 | 1.75 | 6.7% |
| FY25 | 4.52 | 2.65 | 1.87 | 4.59 | 0.41 | 2.0% |
| FY26 | 11.19 | 2.63 | 8.55 | 5.94 | 1.44 | 7.5% |

- FY23 至 FY26 累積 FCF/NI 為 1.03，整體品質尚可；但單年波動大，FY23 與 FY25 的 FCF/NI 遠低於 0.9 的健康門檻。
- FY25 FCF 偏低主因營運資金（應收、存貨增加）。FY26 OCF 11.19B 中一部分來自應付帳款增加（Accounts Payable 由 20.83B 增至 33.63B），這類營運資金貢獻可能不具持續性。
- TTM（info）：OCF 15.44B、freeCashflow 5.14B，兩者隱含 capex 約 10.3B，與季報 capex 約每季 0.7 至 1.2B 不一致，判定為 info 數字口徑或版本問題，標記為資料不一致。依季報加總的 2026-04 至 2026-07 三季加上 2026-01 季（2026-01、04、07 三季 FCF 合計 8.06B）與 info 5.14B 有差距，無法確認。

**資產負債表（USD B）**

| 期間 | Total debt | Net debt | Cash | 股東權益 | Current ratio |
|---|---|---|---|---|---|
| FY25（2025-01） | 24.57 | 20.93 | 3.63 | -1.48 | 0.78 |
| FY26（2026-01） | 31.50 | 19.98 | 11.53 | -2.47 | 0.91 |
| 2026-07 季 | 34.47 | 22.90 | 11.57 | -1.43 | 0.96 |

- info 的 TTM totalDebt 38.56B、totalCash 13.55B，淨債務約 25.0B，ND/EBITDA（TTM EBITDA 23.05B）約 1.08x，TD/EBITDA 約 1.67x。
- info currentRatio 1.049，但季報計算值為 0.96（2026-07），差異來自 2026-10 季資料未納入快取。
- 利息保障倍數：FY26 operating income 8.45B ÷ interest expense 1.56B ≈ 5.4x。
- 負債增加趨勢：FY26 發行債務 15.00B、償還 8.52B，總債務由 24.6B 升至 31.5B。
- 營運資金為負（FY26 -5.67B），依賴供應商信用與客戶預收款融資。

## Capital allocation & insider signal
**資本配置（USD B）**

| FY | Capex | Capex/營收 | 回購 | 股利 | 回購+股利 / FCF |
|---|---|---|---|---|---|
| FY23 | 3.00 | 2.9% | 3.28 | 0.96 | 不適用（FCF 0.56） |
| FY24 | 2.76 | 3.1% | 2.45 | 1.07 | 58% |
| FY25 | 2.65 | 2.8% | 3.17 | 1.28 | 238% |
| FY26 | 2.63 | 2.3% | 6.40 | 1.46 | 92% |

- Capex/D&A（FY26）0.87，維持資本支出低於折舊，資本密集度低。
- 股數縮減：普通股 FY25 696.1M → FY26 651.8M，減少 6.4%；2026-07 季為 640M。
- 股利：FY26 股利 1.46B，FCF 覆蓋倍數約 5.9x（以 FCF 計）；股利殖利率 0.72%（info）、payout ratio 10.2%（info）。
- 回購 + 股利合計約佔 FY26 FCF 的 92%，FY25 因 FCF 低而超過 FCF，需依賴負債融資。

**內部人交易（2026-06-21 至 2026-12-21）**
- 公開市場出售：76 筆，合計約 999.3M USD，約 1.91M 股。
- 公開市場買入：0 筆。
- 轉換 / 行使衍生性證券：5 筆，約 0.31M USD（非市場交易，未計入上述）。
- 主要賣方：Silver Lake Partners IV（約 370M USD）、SL SPV-2（約 342M USD）、Silver Lake Partners V（約 213M USD）、Silver Lake Technology Investors IV/V（合計約 13M USD）。Silver Lake 為 >10% 股東且有董事關聯。
- 其他董事 / 高管：Trizzino Peter（約 21M USD）、Kennedy David Alan（約 14M USD）、Saavedra Jennifer D.（約 13M USD）、Rothberg Richard Jay（約 6M USD）、Radakovich Lynn Vojvodich（約 4.6M USD）、Tunnell Jane（約 2.9M USD）、Sharp Richard Troy（約 0.35M USD）。
- 相對市值：999.3M ÷ 219.0B ≈ 0.46%。規模不大，但方向一致（全數為賣出），且大部分價格落在 571 至 589 USD（2026-10 初），高於目前股價約 351 USD。
- 大股東持股：內部人合計 7.96%，機構合計 78.3%（機構 3,064 家）。
- 機構前十大（2026-09-30）：BlackRock 8.56%（+8.5% 持股變動）、Vanguard Capital Management 6.37%、State Street 4.57%、JPMorgan 3.06%（-10.5%）、Bank of America 2.88%（-19.0%）、Vanguard Portfolio Management 2.71%、FMR 2.64%（+42.9%）、Geode 2.57%、Morgan Stanley 2.22%（-4.2%）、Norges Bank 1.41%（2026-06-30，-10.6%）。

## Valuation
| 指標 | 數值 | 計算基礎 |
|---|---|---|
| 股價 | 351.25 USD | info currentPrice（14:56） |
| 市值 | 219.0B USD | info marketCap |
| EV | 245.9B USD | info enterpriseValue |
| Trailing P/E | 14.6x | 351.25 ÷ trailingEps 24.02（GAAP 口徑） |
| TTM 報告 EPS 口徑 P/E | 13.9x | 351.25 ÷ 25.24（earnings_dates 四季 Reported EPS 合計，可能為非 GAAP） |
| Forward P/E | 10.1x | 351.25 ÷ forwardEps 34.93 |
| EV/EBITDA（TTM） | 10.7x | 245.9B ÷ 23.05B |
| P/S（TTM） | 1.22x | 219.0B ÷ 179.1B |
| P/FCF（TTM，info） | 42.6x | 219.0B ÷ 5.14B |
| P/FCF（TTM，季報加總至 2026-07） | 23.2x | 219.0B ÷ 9.43B（2025-10 至 2026-07 四季 FCF 合計） |

注意：季報加總 FCF 為 0.503 + 1.868 + 3.953 + 3.118 = 9.44B（2025-10 至 2026-07 四季），P/FCF 23.2x 以此計算。

- 估值相對行業：OEM / 電腦硬體板塊中位數為估計值（非資料來源）：P/E 約 20x、forward P/E 約 16x、EV/EBITDA 約 12x、P/S 約 0.6x、P/FCF 約 18x。DELL 在 earnings-based 指標上低於估計中位數，P/S 略高，P/FCF 依 info 口徑顯著偏高。
- 分析師：26 位，rec_summary 為 6 strongBuy、15 buy、9 hold、0 sell，recommendationKey = buy。平均目標價 474.65 USD，較現價 +35.1%。最高 / 最低目標價為 DATA_UNAVAILABLE。
- 股價位置：較 52 週高點 595.51 USD 低 41.0%，較 50 日均線 385.56 USD 低 8.9%，較 200 日均線 367.58 USD 低 4.4%。52 週低點 110.22 USD（資料中未說明時間點，需留意為異常大的區間）。
- Beta 1.51（info）。

## Key catalysts
- 最近財報：2026-11-24（FY27 Q3）。Reported EPS 9.45 USD，預估 6.59 USD，超出 43.5%。
- 上一季：2026-09-01（FY27 Q2）Reported EPS 7.04 USD，預估 4.92 USD，超出 43.1%。FY27 Q1（2026-05-28）EPS 4.86 USD，超出 63.8%。近四季 EPS 皆大幅超預期。
- 下次財報：2027-02-25（預估日期），EPS 預估 8.58 USD（earnings_dates）。
- 指引（guidance）內容：DATA_UNAVAILABLE（快取無管理層指引文字）。
- 分部轉變：ISG（AI 伺服器與儲存）為主要成長來源，但快取無分部營收 / 獲利明細，DATA_UNAVAILABLE。
- 歷史 EPS 超預期率（近八季）：2024-08 +10.2%、2024-11 +4.3%、2025-02 +6.4%、2025-05 -8.4%、2025-08 +1.2%、2025-11 +4.6%、2026-02 +10.7%、2026-05 +63.8%、2026-09 +43.1%、2026-11 +43.5%。最近三季大幅超預期，與營收加速一致。
- 股價 52 週區間 110.22 至 595.51 USD，股價在 2026-10 初高於 570 USD（內部人出售價），之後回落至約 351 USD，需於 trader 層面與 AI 需求與毛利率敘事一併評估。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（FY26，USD B） | 113.54 | +18.8% | n/a（板塊估計值不提供） | 成長加速 |
| 營收（TTM，USD B） | 179.13 | info revenueGrowth +103.4% | n/a | 高成長，數字需核對 |
| 季營收（2026-07 季，USD B） | 46.97 | +57.7%（vs 2025-07 季 29.78） | n/a | 強勁 |
| Gross margin（FY26） | 20.0% | -2.2 pt（vs FY25 22.2%） | 約 20% | 中性，低於前期 |
| Operating margin（TTM） | 11.3% | 季度由 6.4% 升至 11.6% | 約 6% 至 8% | 改善 |
| Net margin（FY26） | 5.2% | +0.4 pt（vs FY25 4.8%） | 約 4% | 中性偏佳 |
| ROIC（FY26 近似） | 27.7% | n/a | 約 10% 至 12% | 強 |
| ROE | n/m（股東權益為負） | n/a | 約 20% | 不適用 |
| FCF/NI（FY26） | 1.44 | 由 0.41 升至 1.44 | >0.9 健康 | 健康（單年） |
| FCF/NI（FY23 至 FY26 累積） | 1.03 | n/a | >0.9 | 健康 |
| FCF margin（FY26） | 7.5% | +5.6 pt（vs FY25 2.0%） | 約 3% 至 5% | 良好 |
| Total debt（2026-07 季，USD B） | 34.47 | 較 2025-07 季 28.69 增 20% | n/a | 偏高 |
| Net debt（TTM，info，USD B） | 25.0 | n/a | n/a | 中等 |
| ND/EBITDA（TTM） | 1.08x | n/a | 約 2x | 健康 |
| Current ratio（2026-07 季） | 0.96 | 較 2025-07 季 0.83 升 | 約 1.5x | 偏低 |
| Debt/Equity | n/m（負權益） | n/a | 約 1x | 結構性問題 |
| 利息保障倍數（FY26） | 5.4x | n/a | 約 8x | 尚可 |
| Capex/營收（FY26） | 2.3% | -0.5 pt | 約 3% | 低資本密集 |
| 股數變化（FY26） | -6.4% | n/a | n/a | 回購積極 |
| 股利覆蓋（FCF/股利，FY26） | 5.9x | n/a | 約 3x | 充足 |
| 內部人淨買賣（6 個月） | 淨賣 999.3M USD | n/a | n/a | 負面（無公開買入） |
| Trailing P/E | 14.6x | n/a | 約 20x | 偏低 |
| Forward P/E | 10.1x | n/a | 約 16x | 偏低 |
| EV/EBITDA（TTM） | 10.7x | n/a | 約 12x | 略低 |
| P/S（TTM） | 1.22x | n/a | 約 0.6x | 偏高 |
| P/FCF（TTM，info） | 42.6x | n/a | 約 18x | 偏高（資料口徑存疑） |
| 分析師平均目標價 | 474.65 USD（+35.1%） | n/a | n/a | 多數買進 |

## Red flags
- 內部人持續賣出：Silver Lake（>10% 股東）6 個月內出售約 999M USD，無公開市場買入，且出售價位（571 至 589 USD）遠高於現價 351 USD。
- 負債與負權益：股東權益為負（-1.43B USD，2026-07 季），總債務由 24.6B 升至 34.5B（FY25 至 2026-07 季）。
- 營運資金依賴：FY26 應付帳款由 20.8B 增至 33.6B，OCF 中有相當部分來自供應商融資，後續若 AP 週轉收縮，FCF 可能下降。
- 毛利率收縮：FY26 gross margin 由 22.2% 降至 20.0%，成長以低毛利組合換取。
- 流動比率偏低：0.96（2026-07 季），營運資金為負。
- 資料不一致：info freeCashflow（5.14B）與季報加總 FCF（約 9.4B）及 OCF 隱含 capex（約 10.3B）無法對齊；info sharesOutstanding（305.6M）與 marketCap 反推股數（約 623.5M）不符；trailingEps（24.02，GAAP 口徑推測）與 earnings_dates 報告 EPS 合計（25.24）不一致。應於下游引用前先核對。
- 2026-10 季財務三表缺失，目前 TTM 與 2026-10 季數字為推算或 info 來源，無法獨立驗證。
- 股價波動：52 週區間 110.22 至 595.51 USD，目前股價低於 50 日與 200 日均線，beta 1.51。
- 指引與分部資料缺失：快取無管理層 guidance 文字與分部營收，無法評估 AI 伺服器占比與 CSG 趨勢（DATA_UNAVAILABLE）。

FUNDAMENTALS REPORT COMPLETE
