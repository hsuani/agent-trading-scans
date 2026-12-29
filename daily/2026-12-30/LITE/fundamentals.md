# Fundamentals — LITE (Lumentum Holdings Inc.) as of 2026-12-30

## Executive summary
Lumentum（LITE, NASDAQ, 產業 Communication Equipment）基本面明顯轉強：最近四季營收 TTM 3.74B USD（3,742.8M USD），較 FY2025 (6/2025) 的 1.65B USD 大幅擴張，2026-09 季毛利率升至 51.0%、營業利益率約 27.9%，TTM 自由現金流約 356.3M USD（FCF 利潤率約 9.5%）。資產負債表已由 2026-03 季的高槓桿（總債務約 3.31B USD）修復到 2026-09 季總債務 1.43B USD、現金及短期投資 1.98B USD，流動比率 1.61。FY2026 因一筆約 7.74B USD 的非經常性特別項目出現 GAAP 淨虧損 6.94B USD，TTM trailing EPS 為 -88.57，故 trailing P/E 無意義（n/a）；以 forward EPS 40.16 計 forward P/E 約 15.7x，但 TTM EV/EBITDA 49.5x、P/FCF 約 160x、P/S 15.2x，以估值面看仍屬高溢價，且 2025-09 季至 2026-09 季股本由 70.9M 股增至 90.6M 股（+27.8%），稀釋壓力需要持續追蹤。

（as-of 2026-12-30；價格來源為 yfinance cache，最新收盤約 628.62 USD（info.currentPrice），fast_info 報價 634.04 USD 為 cnyes feed，兩者差約 0.9%，以 info 為準。）

## Revenue & profitability

**營收趨勢（USD M，財年結束於 6 月底）**

| 財年 | 營收 | YoY |
|---|---|---|
| FY2023 | 1,767.0 | n/a |
| FY2024 | 1,359.2 | -23.1% |
| FY2025 | 1,645.0 | +21.0% |
| FY2026 | 3,014.0 | +83.2% |

- 3 年 CAGR（FY2023→FY2026）約 19.5%（以 FY2026 為終點，FY2022 數據缺失，無法算 4–5 年 CAGR）。
- 季度營收加速明顯：2025-09 季 533.8 → 2025-12 季 665.5 → 2026-03 季 808.4 → 2026-06 季 1,006.3 → 2026-09 季 1,262.6（USD M）；2026-09 季 YoY 約 +136.5%，QoQ 約 +25.5%。
- 分部：yfinance 無分部拆分欄位。`longBusinessSummary` 顯示產品線包括 component products（半導體雷射晶片、laser sub-assembly）、system products（光學模組、optical circuit switch、工業雷射），終端市場為 cloud / AI-ML、電信、消費與工業。分部營收占比 n/a（DATA_UNAVAILABLE）。

**獲利能力**

| 指標 | FY2025 | FY2026 | TTM（至 2026-09） |
|---|---|---|---|
| 毛利（Gross Profit, USD M） | 459.9 | 1,255.9 | 1,718.4 |
| 毛利率 | 28.0% | 41.7% | 45.9% |
| 營業利益（USD M） | -192.2 | 536.2 | 874.1（季度加總） |
| 營業利益率 | -11.7% | 17.8% | 23.4% |
| 淨利（USD M） | 25.9 | -6,935.1 | -6,579.0 |
| 淨利率 | 1.6% | -230.1% | -175.8% |
| Normalized Income（USD M） | 20.0 | 558.2 | 850.5 |

- 2026-06 季 GAAP 淨利為 -7,161.7M，主要來自 Special Income Charges -7,759.0M（FY2026 Other Special Charges 約 +7,756.6M 為對應科目）。yfinance 未給出該項目的性質，列為待查（DATA_UNAVAILABLE：項目性質）。扣除後 Normalized Income 在 2026-06 季為 289.2M。
- 季度毛利率趨勢穩定上升：2025-12 季 36.1%、2026-03 季 44.2%、2026-06 季 47.4%、2026-09 季 51.0%。
- 季度營業利益率：2025-12 季 9.6%、2026-03 季 21.7%、2026-06 季 28.0%、2026-09 季 27.9%（2026-09 季營業利益 352.9M）。
- ROE：info.returnOnEquity = -245.8%（受 GAAP 虧損扭曲，n/m）。以 TTM Normalized Income 850.5M 除以 2026-09 季股東權益 4,572.6M 估算，ROE 約 18.6%（估計）。
- ROIC（估計，非工具直接輸出）：TTM 營業利益 874.1M × (1-25%) ≈ NOPAT 655.6M，除以 2026-09 季投入資本（股東權益 + 總債務 = 4,572.6 + 1,430.2 = 6,002.8M USD），約 10.9%。若採淨債口徑（扣現金）則約 16%。稅率採 25% 為假設值，因 FY2026 實際稅率僅 3.2%。
- 研發費用（R&D）：FY2026 R&D 356.5M（占營收 11.8%），2026-09 季 R&D 191.8M（占營收 15.2%），SG&A 2026-09 季 99.3M（占營收 7.9%），研發強度上升，與 AI 光學產品線擴張一致。

## Cashflow & balance sheet

**現金流（USD M）**

| 指標 | FY2025 | FY2026 | TTM（至 2026-09） |
|---|---|---|---|
| 營業現金流 OCF | 126.3 | 751.4 | 961.2 |
| 資本支出 Capex | -231.0 | -451.3 | -604.9 |
| 自由現金流 FCF（OCF - Capex） | -104.7 | 300.1 | 356.3 |
| FCF 利潤率（FCF / 營收） | -6.4% | 10.0% | 9.5% |
| FCF / 淨利 | n/m | n/m | n/m |
| FCF / Normalized Income | n/m | 0.54 | 0.42 |

- FCF 品質：FY2026 FCF/OCF 為 0.40，主因 Capex 占營收 15.0%（FY2026）與 16.2%（TTM），以及 Change In Working Capital -292.0M。GAAP FCF/淨利不適用（淨利為負）；以 Normalized Income 計，TTM FCF/Normalized Income 約 0.42，低於 0.9 健康門檻。
- 資料不一致：info.freeCashflow = 142.85M USD，與由季度 OCF/Capex 加總得到的 TTM FCF 356.3M 不同，本報告採後者並標註。

**資產負債表（USD M）**

| 指標 | 2025-06（FY2025） | 2026-06（FY2026） | 2026-09（最新季） |
|---|---|---|---|
| 現金及短期投資 | 877.1 | 2,738.4 | 1,979.6 |
| 總債務 Total Debt | 2,608.2 | 1,671.2 | 1,430.2 |
| 流動債務 Current Debt | 10.6 | 1,596.9 | 1,360.3 |
| 淨債（總債務 - 現金及短投） | 1,731.1 | -1,067.2 | -549.4（本報告計算） |
| 股東權益 | 1,134.7 | 4,643.9 | 4,572.6 |
| 總資產 | 4,218.7 | 7,307.5 | 7,274.0 |
| 流動比率 | 4.37 | 1.68 | 1.61 |
| 負債/股東權益（總債務口徑） | 229.8% | 36.0% | 31.3% |
| 有形帳面價值 Tangible Book | -391.3 | 3,247.7 | 3,208.6 |

- 淨債口徑衝突：yfinance `Net Debt` 欄位 2026-09 季為 127.4M，但 Total Debt 1,430.2M 減 Cash & STI 1,979.6M 得 -549.4M（淨現金）。兩者不一致，本報告以「總債務與現金及短投直接相減」為準，並標註待核實。
- 總債務 / TTM normalized EBITDA（1,225.1M）約 1.17x；info EBITDA 口徑 1,150.3M，EV/EBITDA 採 info 的 49.5x。
- 短期到期壓力：2026-03 季總債務高達 3,313.7M（流動債務 3,238.6M），之後透過 FY2026 發行股本約 2.0B USD（Issuance Of Capital Stock 1,999.7M）及償還債務 1,377.1M（Repayment Of Debt）降至 1,430.2M。2026-09 季流動債務 1,360.3M 仍需由現金 1,979.6M 覆蓋（覆蓋倍數約 1.46x）。
- 營運資金：存貨 2026-09 季 807.7M（較 2025-09 的 531.6M 增 52%），應收帳款 725.7M（較 2025-09 的 307.0M 增 136%）。以 TTM COGS 2,024.4M 計，存貨週轉天數約 146 天；應收以 2026-09 季年化營收計 DSO 約 53 天。應收增速與營收同步，存貨增速低於營收增速，屬可接受但需監控。
- 商譽 + 無形資產 2026-09 季合計 1,364.0M，佔總資產 18.7%。

## Capital allocation & insider signal

**資本配置**
- Capex：FY2023 128.5M → FY2024 137.0M → FY2025 231.0M → FY2026 451.3M，3 年 Capex 增幅約 3.5x；Capex / D&A（FY2026 D&A 267.0M）約 1.7x，屬擴產期。TTM Capex 占營收 16.2%。
- 股息：0（dividendYield = 0.0）。
- 回購：FY2026 回購 102.0M USD；FY2023 為 175.6M，FY2024–FY2025 為 0。同期股本由 70.9M 增至 90.6M（+27.8%），回購規模遠小於發行規模，**淨為稀釋**。
- 股權發行：FY2026 Issuance Of Capital Stock 1,999.7M USD（約 2.0B USD），APIC 由 1,986.8M 增至 12,430.1M。FY2026 SBC 170.2M（占營收 5.6%）。
- 股息覆蓋：不適用（無股息）。

**內部人交易（最近 6 個月：2026-06-30 至 2026-12-30）**
- 公開市場賣出：21 筆，合計約 77.6 千股、約 65.4M USD；無公開市場買入。
- 主要賣方（USD M）：Vincent D. Retort 37.9、Jae Kim 13.0、Yuen Wupen 13.0、Michael E. Hurlston（CEO）0.8、Paul R. Lundstrom 0.6。
- 另有 28 筆 Stock Award（Grant，合計約 557 千股，無現金價值），包括 2026-12-21 CEO Hurlston 授予 187,253 股。
- 相對市值：65.4M / 57,006M ≈ 0.11%，規模偏小；內部人合計持股僅 0.35%（heldPercentInsiders = 0.00347）。
- 解讀：內部人淨賣出、無買入，但規模相對市值微小，且大部分賣出集中於 2026-08 至 2026-09 股價高檔（約 840–990 USD）期間，價格已回落至 628 USD 附近。此為事實描述，不構成交易建議。

## Valuation

| 指標 | 數值（tool） | 計算/備註 |
|---|---|---|
| 市值 | 57,006M USD（57.0B） | sharesOutstanding 90.68M × 價格 628.62 |
| 企業價值 EV | 56,913M USD（56.9B） | info.enterpriseValue |
| Trailing P/E | n/a | trailingEps = -88.57，不適用 |
| Forward P/E | 15.7x | 628.62 / forwardEps 40.16 |
| P/S（TTM） | 15.2x | info；以 57,006 / 3,742.8 驗證 |
| EV/EBITDA（TTM） | 49.5x | info EBITDA 1,150.3M；以 normalized EBITDA 1,225.1M 計約 46.5x |
| P/FCF（TTM） | 約 160x | 57,006 / TTM FCF 356.3 |
| P/B | 12.5x | info.priceToBook |
| Beta | 1.76 | info.beta |

- 估值解讀：forward P/E 低於 TTM 獲利所隱含的倍數，原因是 forwardEps 40.16 遠高於 TTM 季度 EPS 加總約 11.84（2026-09 季 4.57、2026-06 季 3.23、2026-03 季 2.37、2025-12 季 1.67）。Forward EPS 隱含 FY2027 獲利約 3.4x 於 TTM 水準，屬高度依賴分析師預估的數字，需待下次財報驗證。
- 同業中位數（估計，無即時同業數據）：Communication Equipment / 光學與 AI 網路供應鏈，forward P/E 約 25–35x、EV/EBITDA 約 20–30x、P/S 約 4–8x、毛利率約 35–50%（以上為估計，非工具輸出）。LITE 的 forward P/E 低於估計同業中位，但 EV/EBITDA、P/S、P/FCF 高於估計中位，兩者結論相反，需以 EBITDA 與 forward EPS 的可信度判斷。
- 價格位置：現價 628.62 vs 50 日均線 642.13（-2.1%）、200 日均線 810.15（-22.4%）、52 週高點 1,143.0（-45.0%）、52 週低點 317.44（+98.0%）。
- 分析師：目標均價 1,027.07 USD（25 位分析師，recommendationKey = buy）。隱含上行約 63%（僅為分析師意見，非本報告結論）。

## Key catalysts
- 下次財報：2027-02-02（yfinance earnings_dates，EPS 預估 6.04）。此日期為 DATE 之後的預定日，屬 forward-looking 資訊。
- 最近一次財報：2026-11-02，EPS 4.57 vs 預估 4.22，超預期 +8.2%。近 24 季（2021-02 至 2026-11）中 23 季 EPS 優於預估，僅 2023-05 一季低於預估（-3.88%）；近 8 季全數超預期。
- 2026-09 季營收 1,262.6M 與毛利率 51.0% 為近期最強數據，是下季指引與 forward EPS 40.16 能否兌現的核心。
- 近期 guidance 文字：WebSearch 工具在本次執行中不可用，未能核實管理層最新指引。guidance 數字列為 DATA_UNAVAILABLE。
- 資本市場事件：2025-09 至 2026-09 股本增加約 19.7M 股，FY2026 發行股本約 2.0B USD，後續若有再融資或可轉債再結構需追蹤。
- 產品線：AI/ML 光學模組與 optical circuit switch 為成長主軸；segment 占比 n/a。

## Metrics table
單位：營收、利潤、市值、現金流、債務欄位均為 USD；USD B 表示十億美元，USD M 表示百萬美元。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 TTM（USD B） | 3.74 | FY26 +83.2% | 估計 1.5–3.0 | 強 |
| 2026-09 季營收（USD M） | 1,262.6 | +136.5% | n/a | 強 |
| 毛利率 TTM | 45.9% | FY25 28.0% → FY26 41.7% | 35–50%（估計） | 改善中 |
| 營業利益率 TTM | 23.4% | FY25 -11.7% | 估計 10–20% | 優於同業（估計） |
| 淨利率 TTM（GAAP） | -175.8% | n/m | n/a | 受一次性項目扭曲 |
| ROE（normalized，估計） | 約 18.6% | n/a | 估計 10–15% | 偏佳（估計） |
| ROIC（估計） | 約 10.9% | n/a | 估計 8–12% | 中等 |
| FCF 利潤率 TTM | 9.5% | FY25 -6.4% → FY26 10.0% | 估計 10–15% | 中性 |
| FCF / Normalized Income | 0.42 | n/a | >0.9 健康門檻 | 偏弱 |
| 流動比率 | 1.61 | FY25 4.37（FY26 1.68） | 估計 1.5–2.0 | 合理（現金流動性下降需留意） |
| 總債務 / 股東權益 | 31.3% | FY25 229.8% | 估計 30–60% | 改善 |
| 淨債（總債務 - 現金及短投，USD M） | -549.4 | FY25 +1,731.1 | n/a | 淨現金（工具欄位 127.4，待核實） |
| Capex / 營收 TTM | 16.2% | FY25 14.0% | 估計 5–10% | 高（擴產） |
| 股本變動（2025-09 → 2026-09） | +27.8% | n/a | 估計 <5% | 稀釋 |
| 股息 | 0 | n/a | n/a | 無股息 |
| 內部人淨賣出（6 個月，USD M） | -65.4 | n/a | n/a | 偏空訊號（規模小） |
| Trailing P/E | n/a | n/a | 估計 30–40x | 不適用（EPS 為負） |
| Forward P/E | 15.7x | n/a | 估計 25–35x | 低於估計同業（依賴預估） |
| EV/EBITDA TTM | 49.5x | n/a | 估計 20–30x | 偏貴 |
| P/S TTM | 15.2x | n/a | 估計 4–8x | 偏貴 |
| P/FCF TTM | 約 160x | n/a | 估計 25–40x | 偏貴 |
| Beta | 1.76 | n/a | 估計 1.0–1.3 | 高波動 |

## Red flags
- FY2026 GAAP 淨虧損 -6,935.1M USD，主因 Special Income Charges 約 -7,740.5M（約 -7.74B USD）；性質未由工具確認，需查 10-K/10-Q 附註。
- trailingEps = -88.57，trailing P/E 不適用；ROE 與淨利率皆受該一次性項目扭曲。
- FCF / Normalized Income 0.42，低於 0.9 健康門檻；FY2026 Capex 占營收 15%，現金轉換仍弱。
- 2026-09 季流動債務 1,360.3M，佔現金及短投 69%，短期償債壓力仍存。
- 股本由 70.9M 增至 90.6M（+27.8%），FY2026 發行股本約 2.0B USD，每股獲利稀釋風險顯著。
- EV/EBITDA 49.5x、P/FCF 約 160x，估值高度依賴 forward EPS 40.16 的兌現，該數字與 TTM EPS 的比率約 3.4x，屬大幅預估外推。
- 內部人 6 個月內賣出約 65.4M USD，無買入；規模小但方向一致。
- 價格位於 200 日均線下方 22.4%、距 52 週高點 45%，技術面與估值波動大（Beta 1.76）。
- 資料缺口與不一致：(1) price：info 628.62 vs fast_info 634.04；(2) 淨債：工具 127.4M vs 本算 -549.4M；(3) FCF：info 142.85M vs 季度加總 356.3M；(4) 毛利率：info 47.97% vs TTM 計算 45.9%；(5) WebSearch 不可用，管理層最新 guidance 與新聞 n/a；(6) 分部營收 n/a。
- 版面標註：本次任務指定 SECTOR=cooling，但 LITE 在 yfinance 歸類為 Communication Equipment（光學元件與模組），是否屬 cooling 題材需由 sector 研究員確認。

FUNDAMENTALS REPORT COMPLETE
