# Fundamentals — IRM as of 2026-12-05

## Executive summary
Iron Mountain（IRM）營收維持雙位數成長（FY2025 營收 6.90B USD，YoY +12.2%；TTM 營收 7.80B USD），但財務體質偏弱：FCF 連續三年為負（FY2025 FCF -1.01B USD），股東權益為負（Q3 2026 -1.39B USD），淨負債（不含租賃）16.27B USD、約為 TTM EBITDA 的 6.7 倍，股利支付率高達 226%（以 EPS 計）。估值方面，trailing P/E 67.5x、EV/EBITDA 19.9x，明顯高於一般 REIT 水準（同業數字為估計），目前股價 105.37 USD 低於 50 日與 200 日均線；財務健康度判定為偏弱、估值判定為偏貴，成長與股息的可持續性高度依賴外部融資。

## Revenue & profitability
**營收與成長（USD B）**
- FY2022 5.10 → FY2023 5.48 → FY2024 6.15 → FY2025 6.90。
- 2022–2025 年複合成長率（CAGR）約 10.6%；FY2024 與 FY2025 YoY 皆為 +12.2%。
- 最近一季 Q3 2026 營收 1.99B USD，YoY +13.5%（Q3 2025 為 1.75B USD）。TTM 營收 7.80B USD，與 yfinance info 的 totalRevenue 一致。
- 分部資料：yfinance 未提供分部拆分，無法量化 records management、data center、asset lifecycle 等業務的占比；以下判斷僅依 `longBusinessSummary` 的業務描述，不做數字推估。

**獲利能力**
- 毛利率（gross margin）：FY2022 57.1%、FY2023 57.0%、FY2024 56.1%、FY2025 55.4%，呈緩慢下滑；Q3 2026 為 53.4%（Q3 2025 為 54.8%）。
- 營業利益率（operating margin）：FY2022 20.5%、FY2023 20.3%、FY2024 19.7%、FY2025 20.3%，大致持平；TTM 為 20.8%（info operatingMargins）。
- 淨利率（net margin）：FY2022 10.9%（含一次性利得）、FY2023 3.4%、FY2024 2.9%、FY2025 2.1%；TTM 5.9%（info profitMargins）。
- FY2025 Total Unusual Items 為 -0.36B USD（FY2024 為 -0.24B USD），顯示盈餘品質受非經常性項目影響較大。
- ROE：n/m。股東權益為負（FY2025 -0.98B USD），ROE 不具經濟意義。
- ROIC（估計）：以 FY2025 EBIT 1.06B USD × (1 - 27.9% 稅率) 得 NOPAT 約 0.76B USD，除以平均 invested capital（13.22B 與 15.45B USD 的平均，約 14.33B）得約 5.3%。REIT 的 WACC 估計約 6–7%（估計），ROIC 可能低於資金成本。

**利息負擔**
- Interest expense：FY2024 0.74B、FY2025 0.85B USD（+14.9%）。
- EBIT / interest 約 1.25x，EBITDA / interest 約 2.5x，利息保障倍數偏薄。

## Cashflow & balance sheet
**現金流（USD B）**

| 年度 | 營運現金流 OCF | 資本支出 Capex | FCF | FCF margin | FCF / NI |
|---|---|---|---|---|---|
| FY2022 | 0.93 | 0.88 | 0.04 | 0.9% | n/m |
| FY2023 | 1.11 | 1.35 | -0.23 | -4.2% | n/m（NI 為正但 FCF 為負） |
| FY2024 | 1.20 | 1.85 | -0.66 | -10.7% | n/m |
| FY2025 | 1.34 | 2.35 | -1.01 | -14.6% | n/m（NI 0.15B） |

- OCF CAGR（2022–2025）約 13.0%，成長性良好；但 capex 同期 CAGR 約 38%，capex 占營收比由 17.3% 升至 34.0%。
- FCF / NI 比值為負，遠低於健康門檻 0.9。
- TTM OCF 1.70B USD（與季度加總一致）；TTM FCF 依 info 為 -0.45B USD（季度推算範圍約 -0.5 至 -0.6B，依 capex 定義而異）。
- 季度 FCF 自 Q3 2025 起連續五季為負（Q3 2025 -0.27、Q4 2025 -0.07、Q1 2026 -0.18、Q2 2026 -0.08、Q3 2026 -0.30 USD B）。

**資產負債表（USD B）**

| 項目 | FY2025 年末 | Q3 2026 | 備註 |
|---|---|---|---|
| Total debt（含租賃） | 19.05 | 20.16 | 租賃負債 FY2025 為 2.62 |
| Net debt（yfinance 定義，不含租賃） | 16.27 | 17.78 | 2022 為 10.43，三年增加約 56% |
| Cash | 0.16 | 0.19 | 現金水位極低 |
| Stockholders equity | -0.98 | -1.39 | 負權益，持續擴大 |
| Tangible book value | -7.54 | n/a | 含商譽與無形資產 6.56B |
| Current ratio | 0.74（1.94 / 2.62） | 0.56（2.10 / 3.79） | 流動負債大於流動資產 |
| Net debt / TTM EBITDA | n/a | 6.7x（17.78 / 2.64） | 偏高 |
| Debt / Equity | n/m | n/m | 負權益 |

- 淨負債由 FY2022 的 10.43B 增至 FY2025 的 16.27B USD，年增約 16%，主要用於 capex 與併購。
- FY2025 gross debt issuance 18.40B、repayment 16.02B，淨借款 2.38B USD；融資活動現金流淨流入 1.27B，吸收 capex 與股利缺口。
- 資產面 Net PPE 由 FY2022 的 7.70B 增至 FY2025 的 12.01B USD，資本密集轉型明顯。

## Capital allocation & insider signal
**資本配置**
- 股利：FY2025 股利支付 0.92B USD（FY2024 0.79B，+16.3%）。info 的 dividendRate 為 3.97 USD，dividendYield 3.72%，payoutRatio 2.26（以 trailing EPS 1.56 USD 計算）。
- 股利覆蓋：FY2025 OCF / 股利 = 1.46x；TTM OCF / 股利 = 1.67x。但扣除 capex 後，FCF 無法覆蓋股利（FY2025 FCF -1.01B vs 股利 0.92B），股利需靠舉債支應。
- 買回（buyback）：現金流量表未見 repurchase 項目，無買回。
- 併購：FY2025 purchase of business 0.15B USD（FY2024 0.19B、FY2022 0.88B）。
- 股本：流通股數由 2022 年約 0.291B 增至 Q3 2026 約 0.298B，年化稀釋約 0.6%；SBC FY2025 為 0.14B USD。

**內部人交易（最近 6 個月，截至 2026-12-04）**
- 買進（open-market purchase）：0 筆。
- 賣出：15 筆，合計約 290,683 股、約 33.19M USD（以交易價計）。占市值（31.38B USD）約 0.11%。
- 主要賣方：CEO William L. Meaney 約 26.19M USD；Greg W. McIntosh 約 3.75M USD；Mark Kidd 約 3.25M USD。
- 另有 7 筆 option exercise 轉換（履約價 37.00 USD），屬行權而非市場賣出，未計入上述賣出金額。
- 判讀：six-month 內部人全面淨賣出，且 CEO 賣出規模最大；金額相對市值極小，但方向上無內部人加碼買進的訊號。內部人持股僅 0.87%（heldPercentInsiders）。
- 機構持股 87.9%，機構數 1,592 家（major_holders）。

## Valuation
**價格與市值**
- 價格：info currentPrice 105.37 USD（previousClose 106.85）；fast_info last_price 106.81 USD（cnyes cache，2026-12-04 14:40 UTC）。兩者時間戳不同，差異約 1.4%，本報告以 info 價格計算市值與倍數。
- 市值 31.38B USD；企業價值（EV）52.50B USD。
- 50 日均線 111.60 USD（股價低於 5.6%）；200 日均線 116.82 USD（股價低於 9.8%）。
- 52 週區間 77.77–134.68 USD，目前位於區間約 48% 位置。Beta 1.22。

**估值倍數**

| 倍數 | 數值 | 說明 |
|---|---|---|
| Trailing P/E | 67.5x | TTM EPS 1.56 USD |
| Forward P/E | 38.8x | forwardEps 2.72 USD |
| EV / EBITDA | 19.9x | info ebitda 2.64B USD |
| EV / Revenue | 6.7x | TTM 營收 |
| P / S | 4.0x | |
| P / FCF | n/a | FCF 為負 |
| P / B | n/m | 負權益（bookValue -4.66 USD/股） |
| P / FFO（粗估） | 約 26x | 以 NI + D&A 近似 FFO 見下方說明 |

- FFO / AFFO：本次數據工具（yfinance）未提供 FFO 或 AFFO 欄位，無法取得公司公告值。粗估 FFO（NI + D&A）= FY2025 0.145 + 1.057 = 1.20B USD，約 4.06 USD/股（0.296B 股）。此估計未調整房地產折舊、減值與出售利得，僅供量級參考，不可與公司公告 AFFO 直接比較。
- 同業中位數（估計，非資料工具提供）：data center 與 specialty REIT 的 EV/EBITDA 約 18–20x、P/S 約 5–7x、股息殖利率約 3–4%，P/E 因折舊口徑差異一般不具比較意義。IRM 的 EV/EBITDA 與 P/S 處於同業偏高區間，trailing P/E 明顯偏高。
- 分析師共識：11 位，recommendationKey 為 buy，targetMeanPrice 138.73 USD（相對現價約 +31.7%）。此為外部共識，本報告不作交易建議。

## Key catalysts
- 最近一季財報：2026-11-05 發布 Q3 2026，EPS 0.64 USD vs 預估 0.61 USD，超預期 +4.6%；營收 1.99B USD，YoY +13.5%。
- 下次財報：yfinance 列為 2027-02-11，預估 EPS 0.69 USD（Q4 2026）。日期來源為 yfinance，請以公司公告為準。
- 盈餘超預期紀錄：近 24 季中 17 季超預期（約 71%），最近五季皆為正向超預期（+2.4%、+3.8%、+15.8%、+7.5%、+4.6%）。
- 指引（guidance）：本次資料工具未提供公司年度或季度指引，無法評估指引變化，記為 n/a。
- 分部與業務轉型：資料未提供分部營收；長期 capex 持續上升（FY2025 2.35B USD）與 Net PPE 增加，顯示資本投入偏向 data center 等成長型資產，後續需觀察 capex 轉換為營收與 AFFO 的時程。
- 融資與評級：淨負債持續增加、流動比率低於 1，後續再融資成本與信用評級變化為重要事件風險（資料工具未提供評級資訊，記為 n/a）。

## Metrics table
單位：營收、EBITDA、現金流、淨負債、市值等以 USD B（10 億美元）計；USD M 僅用於內部人交易金額。同業中位數皆為估計值，非資料工具提供。

| Metric | Latest (USD B 或 %) | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（FY2025） | 6.90 | +12.2% | 估計 5–10% 成長 | 優於估計同業 |
| 營收（TTM） | 7.80 | Q3 2026 +13.5% | n/a | 成長動能強 |
| 毛利率（FY2025） | 55.4% | -0.7 pt | n/a（REIT 口徑不一） | 緩降，留意 |
| 營業利益率（FY2025） | 20.3% | +0.6 pt | 估計 20–30% | 持平偏弱 |
| 淨利率（FY2025） | 2.1% | -0.8 pt | 估計 15% 以上 | 偏弱 |
| 淨利率（TTM） | 5.9% | n/a | 估計 15% 以上 | 偏弱 |
| ROE | n/m（負權益） | n/a | 估計 5–10% | 無法判定 |
| ROIC（估計） | 約 5.3% | n/a | 估計 WACC 6–7% | 低於資金成本（估計） |
| OCF（FY2025） | 1.34 | +11.9% | n/a | 成長良好 |
| FCF（FY2025） | -1.01 | 負值擴大約 53% | 估計為正 | 偏弱 |
| FCF margin（FY2025） | -14.6% | 惡化 | 估計正值 | 偏弱 |
| FCF / NI | n/m（FCF 為負） | n/a | 估計 ≥ 0.9 | 不健康 |
| Capex（FY2025） | 2.35 | +26.6% | 估計 REIT 低於營收 20% | 偏高 |
| Capex / 營收（FY2025） | 34.0% | +3.9 pt | n/a | 投入強度高 |
| Net debt（不含租賃，FY2025） | 16.27 | +20.0% | n/a | 偏高 |
| Net debt / TTM EBITDA | 6.7x | n/a | 估計 5–6x | 偏高 |
| Current ratio（Q3 2026） | 0.56 | 2025 年末 0.74 | 估計 1.0 以上 | 偏弱 |
| Debt / Equity | n/m（負權益） | n/a | n/a | 無法判定 |
| 股東權益（Q3 2026） | -1.39 | 較 2025 年末擴大負值 | n/a | 偏弱 |
| 現金（Q3 2026） | 0.19 | -3.6% vs Q3 2025 | n/a | 極低 |
| EBIT / Interest（FY2025） | 1.25x | n/a | 估計 2x 以上 | 偏弱 |
| 股利支付率（TTM EPS 基準） | 226% | n/a | 估計 REIT 以 AFFO 計 | 不可持續（以 EPS 計） |
| 股利殖利率 | 3.72% | n/a | 估計 3–4% | 持平 |
| 股利（FY2025 支付） | 0.92 | +16.3% | n/a | 股利成長快於 FCF |
| 內部人 6 個月淨買進（賣出） | -0.033（淨賣出） | n/a | n/a | 偏負面 |
| Trailing P/E | 67.5x | n/a | 估計 REIT 不適用 | 偏貴 |
| Forward P/E | 38.8x | n/a | 估計 30–40x | 偏貴 |
| EV / EBITDA | 19.9x | n/a | 估計 18–20x | 中性偏貴 |
| P / S | 4.0x | n/a | 估計 5–7x | 中性 |
| P / FCF | n/a（FCF 為負） | n/a | n/a | 無法判定 |
| 分析師目標價均值 | 138.73 USD（+31.7%） | n/a | n/a | 外部共識偏多 |

## Red flags
- FCF 連續三年為負（FY2023–FY2025），TTM 亦為負，季度 FCF 連續五季為負；capex 強度由 FY2022 占營收 17.3% 升至 FY2025 的 34.0%。
- 股東權益為負（Q3 2026 -1.39B USD），每股淨值 -4.66 USD，財務結構屬於高槓桿。
- 淨負債（不含租賃）16.27B USD（FY2025），Q3 2026 升至 17.78B USD；Net debt / TTM EBITDA 約 6.7x，EBIT / interest 僅 1.25x。
- 流動比率 0.56、現金僅 0.19B USD，短期流動性依賴循環信用額度與再融資（資料工具未提供額度資訊，記為 n/a）。
- 股利支付率 226%（以 EPS 計），股利 FY2025 支付 0.92B USD 高於 FCF 缺口的覆蓋能力，股利成長快於 FCF。
- 淨利率由 FY2022 的 10.9% 降至 FY2025 的 2.1%，且 FY2025 非經常性項目合計 -0.36B USD，盈餘品質需審慎看待。
- 估值偏貴：trailing P/E 67.5x、EV/EBITDA 19.9x，股價低於 50 日與 200 日均線，市場對現金流轉正的時點存疑。
- 內部人 6 個月全面淨賣出（15 筆、約 33.2M USD），CEO 賣出約 26.2M USD，無任何 open-market 買進。
- ROIC 估計約 5.3%，可能低於資金成本估計值，資本配置效率需持續觀察。
- 資料限制：yfinance 未提供 FFO/AFFO、分部資料、公司指引、債務到期結構與信用評級；info 欄位部分來自快取（cookie / crumb 取得失敗），價格時間戳與 fast_info 相差約 1.4%。

## 資料時效與來源說明
- 分析日期 2026-12-05；所有財報資料最新至 Q3 2026（2026-09-30），內部人交易最新至 2026-12-01，fast_info 快取時間為 2026-12-04，均不晚於分析日期，無明顯盈餘後資料。
- 美元金額原始單位為 USD，本報告以 B（10 億）呈現；未使用億，避免與 TWD 混用。
- 估計值（同業中位數、ROIC、粗估 FFO）已於表格或段落內標示。

FUNDAMENTALS REPORT COMPLETE
