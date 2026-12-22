# Fundamentals — LITE (Lumentum Holdings Inc.) as of 2026-12-23

資料基準: 分析基準日 2026-12-23。工具資料最新至 2026-12-22 盤前（最近一筆常規收盤為 2026-12-21，依 `regularMarketTime`）。2026-12-23 當日收盤資料不在工具輸出內。最新財報為 FQ1 FY27（2026-09-30 季，2026-11-02 公布），未見 2026-12-23 之後的資料。LITE 財年截止於 6 月底（FY26 = 2025-07 至 2026-06）。

資料來源注意: `yf` 的 Yahoo 即時連線多次遭代理回報 HTTP 403，`fast_info` 標示 `source: cache`（feed: cnyes，快取時間 2026-12-22 13:51 UTC）。其餘欄位未標示來源，視為可能含快取。工具另回報 "possibly delisted" 警告，但同一批次 `quoteType: EQUITY`、`exchange: NMS`、`marketState: PRE`，股票仍在掛牌，本報告不採信下市判定。

單位: 財務報表以 **USD M**（百萬美元）；市值與 EV 以 **USD B**（十億美元）。不涉及 TWD / KRW。

## Executive summary
FY26（截至 2026-06-30）營收 3,014.0 USD M 年增 83.2%，營益率由 FY25 的 -11.7% 翻正至 17.8%，但 GAAP 淨損 -6,935.1 USD M 主要來自 Q4 約 -7,741 USD M 的一次性項目（工具無法判定其性質），剔除後標準化淨利為 558.2 USD M；資產負債表短期穩健（2026-09-30 淨現金約 549.4 USD M、流動比率 1.61），但 FY26 股數增加 26.9% 並募資約 1,999.7 USD M，TTM 自由現金流僅約 356.3 USD M。估值明顯偏高（EV/EBITDA TTM 53.8x、P/S TTM 16.7x、TTM P/FCF 約 175x），前瞻 P/E 17.2x 則高度依賴 FY27 EPS 40.10 美元的達成，財務體質在改善、估值未給安全邊際。

## Revenue & profitability

**營收與成長（USD M）**
- 年度: FY23 1,767.0 → FY24 1,359.2（-23.1%）→ FY25 1,645.0（+21.0%）→ FY26 3,014.0（+83.2%）。
- 3 年 CAGR（FY23→FY26）約 19.5%（自算）。FY22 為 null，3–5 年 CAGR 無法完整計算，此處僅有 3 年。
- 季度: FQ1 FY26（2025-09）533.8 → FQ2 665.5 → FQ3 808.4 → FQ4 1,006.3 → FQ1 FY27（2026-09）1,262.6，該季 YoY +136.5%（對 533.8）。
- TTM 營收 3,742.8 USD M（季度合計與 `info.totalRevenue` 一致）。
- 分部營收: DATA_UNAVAILABLE。`longBusinessSummary` 僅描述產品類別（component products、system products、光模組、光路交換器、工業雷射），未給分部金額或占比。

**毛利率**
- 年度: FY23 32.2% → FY24 18.5% → FY25 28.0% → FY26 41.7%。
- 季度: 2025-09 34.0% → 2025-12 36.1% → 2026-03 44.2% → 2026-06 47.4% → 2026-09 51.0%，連續五季上升。
- TTM 毛利率依季度報表合計為 45.9%（1,718.4 / 3,742.8，自算）；`info.grossMargins` 為 47.97%（`grossProfits` 1,795.6 USD M），兩者不一致，見「Red flags」。

**營業利益與費用**
- 營業利益: FY23 -87.6 → FY24 -361.4 → FY25 -192.2 → FY26 536.2（營益率 17.8%）。
- 季度營益率: 2.8% → 9.6% → 21.7% → 28.0% → 27.9%。TTM 營益率 23.4%，與 `info.operatingMargins` 一致。
- 研發費用 FY26 356.5（占營收 11.8%），FY25 為 303.9（18.5%）；SG&A FY26 363.2（12.1%），FY25 為 348.2（21.2%）。營運槓桿明顯。

**淨利與報酬率**
- GAAP 淨利: FY23 -131.6 → FY24 -546.5 → FY25 +25.9 → FY26 -6,935.1（淨利率 -230%）。
- Q4 FY26（2026-06 季）`Total Unusual Items` 約 -7,741 USD M（年度欄位）；`Other Special Charges` 年度 +7,756.6 USD M。工具未提供項目內容（商譽減損不成立，因商譽由 1,060.9 略升至 1,069.3）。
- 標準化淨利（Yahoo `Normalized Income`）FY26 558.2 USD M（淨利率 18.5%），FY25 為 20.0 USD M（1.2%）。
- 季度淨利: 2025-09 4.2 → 2025-12 78.2 → 2026-03 144.2 → 2026-06 -7,161.7 → 2026-09 360.3。
- ROE: `info.returnOnEquity` TTM -245.8%（受一次性項目影響，不具參考性）；FY26 以標準化淨利 ÷ 平均股東權益（2,889.3）自算約 19.3%。
- ROIC（自算）: FY26 營業利益 × (1 − 3.2%) ÷ 平均投入資本 4,994.6 ≈ 10.4%；FY25 ≈ -4.0%。

## Cashflow & balance sheet

**現金流量（USD M）**

| 年度 | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|
| 營業現金流 OCF | 179.8 | 24.7 | 126.3 | 751.4 |
| 資本支出 Capex | 128.5 | 137.0 | 231.0 | 451.3 |
| 自由現金流 FCF | 51.3 | -112.3 | -104.7 | 300.1 |
| FCF 利潤率（÷ 營收） | 2.9% | -8.3% | -6.4% | 10.0% |
| FCF / 標準化淨利 | n/a | n/a | n/a | 0.54x |

- FCF / 淨利: FY26 GAAP 淨利為負，比率無意義；以標準化淨利 558.2 計為 0.54x，低於 0.9 健康門檻。FCF / OCF 為 40%，代表 Capex 吃掉約六成營業現金流。
- TTM（FQ2 FY26–FQ1 FY27）: OCF 961.2、Capex 604.9、FCF 356.3（利潤率 9.5%，自算）。`info.freeCashflow` 為 142.85 USD M，與季度合計不符，本報告以季度報表合計為準。
- TTM SBC（股票報酬）為 260.3 USD M（季度合計）；扣除 SBC 後 TTM FCF 約 96 USD M（自算），說明 FCF 含有大量非現金薪酬的稀釋效果。

**資產負債（USD M）**

| 日期 | 現金 | 現金 + 短期投資 | 總債務 | 淨現金（自算）| 流動比率 | 負債/權益 |
|---|---|---|---|---|---|---|
| 2025-06-30（FY25） | 520.7 | 877.1 | 2,608.2 | -1,731.1 | 4.37x | 2.30x |
| 2025-09-30 | 772.9 | 1,121.8 | 3,280.2 | -2,158.4 | 1.37x | 4.20x |
| 2026-06-30（FY26） | 2,043.5 | 2,738.4 | 1,671.2 | 1,067.2 | 1.68x | 0.36x |
| 2026-09-30（最新） | 1,272.2 | 1,979.6 | 1,430.2 | 549.4 | 1.61x | 0.31x |

- 淨現金以「現金 + 短期投資 − 總債務」自算。Yahoo 季度欄位 `Net Debt`（2026-09-30）為 127.4 USD M，與自算值不一致，見 Red flags。
- 利息保障: TTM 營業利益 874.1 ÷ TTM 利息費用 18.5 ≈ 47x（自算）。總債務 ÷ TTM EBITDA（1,150.3）= 1.24x。
- 現金下滑: 現金 + 短期投資由 2026-03 的 3,172.3 降至 2026-09 的 1,979.6（一季減少約 1,193 USD M），而同期 FCF 僅 +37.9 USD M；差額原因工具未揭露（可能為債務償還、投資或其他流出），需查 10-Q。
- 2026-09 季總債務較 2026-06 減少約 241 USD M。FY26 全年債務償還 1,377.1、新增 1,302.6。

## Capital allocation & insider signal

**資本配置**
- 股權募資: FY26 `Issuance Of Capital Stock` 1,999.7 USD M。股東權益由 2026-03 的 2,973.4 升至 2026-06 的 4,643.9，主要因募資與 APIC 增加。APIC 由 1,986.8 增至 12,430.1 USD M（+10,443.3），非現金來源（例如股票換債、股票收購或可轉債換股）工具無法判定，DATA_UNAVAILABLE。
- 股數: 2025-06 69.8M → 2026-06 88.6M（+26.9%）→ 最新 `sharesOutstanding` 90.68M。
- 買回: FY23 175.6、FY24 0、FY25 0、FY26 102.0 USD M。FY26 買回金額僅為募資的約 5%，淨為增資。
- 股利: 無（`dividendYield` 0.0，`payoutRatio` 0.0），股利覆蓋率 n/a。
- Capex: FY26 451.3 USD M，年增 95.4%（對 231.0）；FQ1 FY27 單季 229.8 USD M，單季 Capex 占 OCF 約 84%。
- 債務: 總債務由 FY25 的 2,608.2 降至 FY26 的 1,671.2（-35.9%），為最明確的資本結構改善。

**內部人交易（2026-06-23 至 2026-12-22，共 6 個月）**
- 公開市場賣出共 21 筆，合計 77,617 股、毛額約 65.4 USD M，占市值 62.46 USD B 之 0.10%。
- 公開市場買入: 0 筆。
- 主要賣方: Retort Vincent D（Officer）3 筆 44,329 股（約 37.9 USD M，含 2026-08-25 單筆 38,663 股約 33.0 USD M）；Kim Jae（General Counsel）3 筆 15,270 股（約 13.0 USD M）；Wupen Yuen（Officer）12 筆 15,922 股（約 13.0 USD M）；Hurlston Michael E.（CEO）2 筆 1,096 股（約 0.84 USD M）；Lundstrom Paul R.（Director）1 筆 1,000 股（約 0.58 USD M）。
- 同期另有多筆 Stock Award（2026-07-15、2026-08-17、2026-08-25、2026-11-18）為授予，非買賣。
- 工具未標示交易是否為 10b5-1 計畫或稅務代扣，無法判定賣出動機。
- 內部人持股 `heldPercentInsiders` 0.35%。

**機構與空單**
- 機構持股 95.3%（2,013 家）。前幾大: BlackRock 10.72%（9,741,020 股，季增 6.1%）、Vanguard Capital Management 6.41%、Vanguard Portfolio Management 5.14%、State Street 4.27%、Invesco 3.80%。
- 空單 `sharesShort` 6.77M 股（占流通 7.47%、占浮動股 7.49%），前月為 8.11M（-16.5%），`shortRatio` 1.11 日。

## Valuation

**價格與估值指標**
- 最近收盤價 688.78 USD（2026-12-21）；2026-12-22 盤前 640.10 USD（-7.07%）。52 週區間 317.44–1,143.00，現價較 52 週高點低 39.7%。
- 50 日均線 666.26、200 日均線 810.44，現價高於 50 日、低於 200 日（對 200 日 -15.0%）。Beta 1.759。
- 市值 62.46 USD B，EV 61.92 USD B（`info.enterpriseValue`）。

| 指標 | 數值 | 計算說明 |
|---|---|---|
| 本益比 trailing（GAAP） | n/a | TTM GAAP EPS -90.42 |
| 本益比 TTM（以 earnings_dates 的 Reported EPS 合計 11.84） | 約 58.2x | 688.78 ÷ 11.84（自算，口徑非官方 GAAP） |
| 本益比 current year | 約 27.5x | `info.priceEpsCurrentYear` 27.48 |
| 本益比 forward | 17.2x | `forwardPE` 17.18；`forwardEps` 40.10 |
| EV/EBITDA TTM | 53.8x | `enterpriseToEbitda` 53.83，EBITDA 1,150.3 USD M |
| EV/Revenue TTM | 16.5x | `enterpriseToRevenue` 16.55 |
| P/S TTM | 16.7x | `priceToSalesTrailing12Months` 16.69 |
| P/B | 13.6x | `priceToBook` 13.65 |
| P/FCF TTM | 約 175x | 62,461.96 USD M ÷ 356.3（自算）；若用 `info.freeCashflow` 142.85 則約 437x |
| PEG | n/a | 無有效成長率 |

- 同業中位數（sector median）: DATA_UNAVAILABLE。工具無同業資料，不估算。
- 分析師共識: 25 家，平均目標價 1,027.07、中位數 1,132、最高 1,400、最低 638；`recommendationMean` 1.52（Buy）。平均目標價相對現價約 +49.1%（自算）。
- 前瞻 EPS 一致性: 前瞻 EPS 40.10 美元對應 FY27（至 2027-06）。已知 FQ1 FY27 實際 EPS 4.57、FQ2 估計 6.04，剩餘兩季需達約 29.5 美元，即單季約 15 美元，遠高於目前水準。此為工具數據之間的隱含假設，需查證。

## Key catalysts

- 最近財報 2026-11-02（FQ1 FY27）: EPS 4.57 對估計 4.22，超預期 +8.19%；營收 1,262.6 USD M，YoY +136.5%；毛利率 51.0%；營益率 27.9%。
- 下次財報: 2027-02-02（Yahoo 估計，`isEarningsDateEstimate` = true），EPS 估計 6.04。
- 盈餘超預期紀錄: 2024-11 起 9 季 EPS 全數超過估計，超預期幅度 +4.6% 至 +48.1%（2024-11 為 +48.05%，近 8 季 +4.62% 至 +18.56%）。
- 公司指引（guidance）: DATA_UNAVAILABLE。工具未提供營收或 EPS 指引數字。
- 分部與產品組合轉變: DATA_UNAVAILABLE（僅有定性描述）。
- 2026-12-22 盤前 -7.07% 的事件原因: DATA_UNAVAILABLE（工具無新聞資料）。
- 近期 Q4 FY26 一次性項目的性質與後續影響: DATA_UNAVAILABLE，建議查 10-K 附註。

## Metrics table

金額單位為 USD M，市值與 EV 為 USD B。Sector median 欄位工具無資料，統一標示 DATA_UNAVAILABLE。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 FY26（USD M） | 3,014.0 | +83.2% | DATA_UNAVAILABLE | 高成長 |
| 營收 TTM（USD M） | 3,742.8 | 最新季 +136.5% | DATA_UNAVAILABLE | 高成長 |
| 毛利率 FY26 | 41.7% | +13.7 pt（FY25 28.0%） | DATA_UNAVAILABLE | 改善 |
| 營益率 FY26 | 17.8% | +29.5 pt（FY25 -11.7%） | DATA_UNAVAILABLE | 改善 |
| 標準化淨利率 FY26 | 18.5% | +17.3 pt（FY25 1.2%） | DATA_UNAVAILABLE | 改善，但需扣除一次性項目 |
| GAAP 淨利 FY26（USD M） | -6,935.1 | 不可比 | DATA_UNAVAILABLE | 一次性項目主導，不宜用於估值 |
| ROE TTM（info） | -245.8% | 不可比 | DATA_UNAVAILABLE | 受減損影響，不具參考性 |
| ROIC FY26（自算） | 10.4% | 由 -4.0% 轉正 | DATA_UNAVAILABLE | 改善 |
| OCF FY26（USD M） | 751.4 | +494.9%（FY25 126.3） | DATA_UNAVAILABLE | 改善 |
| FCF FY26（USD M） | 300.1 | 由 -104.7 轉正 | DATA_UNAVAILABLE | 轉正，但規模小 |
| FCF / 標準化淨利 | 0.54x | 不可比 | 0.9（健康門檻） | 偏低 |
| FCF 利潤率 TTM（自算） | 9.5% | 不可比 | DATA_UNAVAILABLE | 偏低 |
| Capex / 營收 FY26 | 15.0% | FY25 14.0% | DATA_UNAVAILABLE | 投資期，資本支出增加 |
| 淨現金 2026-09（自算，USD M） | 549.4 | 2025-09 為淨債務 2,158.4 | DATA_UNAVAILABLE | 穩健 |
| 流動比率 2026-09 | 1.61x | 2025-09 為 1.37x | DATA_UNAVAILABLE | 尚可 |
| 負債/權益 2026-09 | 0.31x | 2025-09 為 4.20x | DATA_UNAVAILABLE | 改善 |
| 總債務 / TTM EBITDA | 1.24x | n/a | DATA_UNAVAILABLE | 可接受 |
| 流通股數（最新，M） | 90.68 | FY25 69.8 → FY26 88.6（+26.9%） | DATA_UNAVAILABLE | 稀釋，負面 |
| 內部人 6 個月淨買賣（USD M） | -65.4（淨賣出） | 無公開買入 | DATA_UNAVAILABLE | 偏空訊號 |
| 空單占浮動股 | 7.49% | 前月 8.11M → 6.77M（-16.5%） | DATA_UNAVAILABLE | 中性 |
| 本益比 forward | 17.2x | n/a | DATA_UNAVAILABLE | 依賴 FY27 EPS 達成 |
| EV/EBITDA TTM | 53.8x | n/a | DATA_UNAVAILABLE | 極高 |
| P/S TTM | 16.7x | n/a | DATA_UNAVAILABLE | 極高 |
| P/FCF TTM（自算） | 約 175x | n/a | DATA_UNAVAILABLE | 極高 |
| 分析師平均目標價 vs 現價 | 1,027.07 vs 688.78（+49.1%） | n/a | DATA_UNAVAILABLE | 共識偏多（sell-side） |

## Red flags

- **GAAP 虧損與一次性項目**: FY26 淨損 -6,935.1 USD M，主要來自 Q4 約 -7,741 USD M 的 `Total Unusual Items`，性質未知。TTM GAAP EPS -90.42。
- **大幅稀釋**: 股數 1 年內增加 26.9%；FY26 全年 APIC 增加 10,443.3 USD M（由 1,986.8 升至 12,430.1），股東權益結構大幅改變。
- **估值極端**: EV/EBITDA 53.8x、P/S 16.7x、TTM P/FCF 約 175x、P/B 13.6x。市場定價已反映大幅成長，任何指引下修都可能引發大幅修正。
- **現金流品質不足**: FCF / 標準化淨利 0.54x（低於 0.9）；扣除 SBC 後 TTM FCF 僅約 96 USD M；Capex 年增 95%。
- **現金快速下降**: 現金 + 短期投資在 FQ1 FY27 一季減少約 1,193 USD M，原因未揭露。
- **內部人淨賣出**: 6 個月內公開市場賣出約 65.4 USD M，無公開買入，其中 Retort Vincent D 單筆 38,663 股（約 33.0 USD M）最為顯著。
- **股價動能弱**: 現價低於 200 日均線 15.0%，較 52 週高點低 39.7%；2026-12-22 盤前再跌 7.07%，原因未知。
- **前瞻 EPS 隱含假設**: 前瞻 EPS 40.10 美元需後續季度大幅攀升，與 FQ2 估計 6.04 之間存在落差，需查證 consensus 口徑（FY27 或其他期間）。
- **工具數據不一致**:
  - `info.freeCashflow` 142.85 USD M vs 季度 OCF 減 Capex 合計 356.3 USD M。
  - `info.grossProfits` 1,795.6 USD M vs 季度毛利合計 1,718.4 USD M。
  - 2026-09 淨債務: Yahoo `Net Debt` 127.4 USD M vs 自算 549.4 淨現金（現金 + 短期投資 − 總債務）。
  - 以上僅以季度報表為準，未能完全調和。
- **即時資料不完整**: Yahoo 即時連線多次遭代理 403，部分資料可能為快取（`fast_info` 已確認為 cache），建議以 10-Q / 10-K 原始文件覆核。
- **資料缺口**: 分部營收、公司指引、同業中位數、Q4 FY26 一次性項目的性質，皆為 DATA_UNAVAILABLE。

FUNDAMENTALS REPORT COMPLETE
