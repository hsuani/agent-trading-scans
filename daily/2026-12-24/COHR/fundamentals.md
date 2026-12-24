# Fundamentals — COHR (Coherent Corp.) as of 2026-12-24

資料說明：價格與基本面取自 `pipeline/tools/yf`（info 為 cache 結果；多數 Yahoo 即時連線經 proxy 回 403，部分欄位以 statement 重新推算並註明）。技術面取自 `pipeline/tools/ta COHR snapshot / levels`（as_of 2026-12-23）。幣別 USD，金額單位統一為 B（十億美元）/ M（百萬美元）；FY 指財年（6/30 結束），例如 FY26 = 2025/7~2026/6。資料時點超過 as-of 日的項目：無；最新季為 2026-09-30（FY27 Q1），已於 2026-11-04 公布。

## Executive summary
COHR 的營收與獲利在 FY26 與 FY27 Q1 明顯加速（FY27 Q1 營收 2.37B USD，YoY +49.9%，GAAP 淨利率 16.2%），體質改善方向清楚。但 TTM 自由現金流為 -1.84B USD（FCF/NI 為負），總負債自 2026-06 的 3.54B 升至 2026-09 的 4.35B，且 FY26 增發股權 2.00B USD、股本增加 25.8%，擴張成本由債務與股權共同承擔。估值面以 trailing 指標看偏貴（調整後 P/E 約 40x、EV/EBITDA 32.8x），以 forward P/E 16.6x 看則高度依賴分析師所預期的 EPS 大幅成長；財務健全度判定為「獲利改善、現金流與槓桿為主要風險」。

## Revenue & profitability

**營收趨勢（USD B）**
- FY23 5.16B → FY24 4.71B（-8.8%）→ FY25 5.81B（+23.4%）→ FY26 7.12B（+22.5%）
- 3 年 CAGR（FY23→FY26）：11.3%。資料中 FY22 為 null，無法計算 4-5 年 CAGR。
- FY24 下滑原因於資料中未說明；FY26 出現 Gain On Sale Of Business 約 124M，其與營收的關係資料中未說明。yfinance 未提供業務線拆分，原因為 DATA_UNAVAILABLE。
- 最新季 FY27 Q1（2026-09-30）：2.37B，YoY +49.9%（去年同季 1.58B）。TTM 營收 7.91B。

**分部結構**
- yfinance 無 segment revenue 欄位。`longBusinessSummary` 列出兩大報告分部：Datacenter and Communications（收發器、co-packaged optics、optical circuit switch、VCSEL/EEL 等）與 Industrial（excimer / solid-state / CO2 雷射、半導體設備用雷射、材料加工、engineered materials 等）。各分部營收佔比：DATA_UNAVAILABLE。

**獲利能力（統計 USD B / %）**
- 毛利率：FY23 31.4% → FY24 30.9% → FY25 35.2% → FY26 37.5%；FY27 Q1 39.1%（去年同季 36.6%）。
- 營業利益率：FY23 1.6% → FY24 2.6% → FY25 9.2% → FY26 12.7%；FY27 Q1 16.3%（去年同季 10.9%）。
- 淨利率（FY26 淨利 0.80B，約 11.3%）：此數字含 FY26 Gain On Sale Of Business 約 0.12B，並非純營運獲利。TTM 淨利率約 12.2%（info profitMargins）。
- ROE：9.3%（info returnOnEquity）。
- ROIC（估計）：約 6.2%。計算方式為 FY26 營業利益 0.90B × (1 - 7% 稅率) ≈ NOPAT 0.84B，除以投入資本（總債 3.54B + 總股東權益含少數股權 11.24B - 現金 1.16B ≈ 13.61B）。此為 analyst 自行推算，非 yfinance 欄位。

**EPS（per-share）**
- Trailing GAAP-ish EPS 4.83（info trailingEps）；FY27 Q1 報告 EPS 2.09（earnings_dates Reported EPS，口徑與 Yahoo 一致但應視為公司調整後）。
- 最近四季 Reported EPS 合計：1.29 + 1.41 + 1.74 + 2.09 = 6.53。
- 驗算：trailing EPS 4.83 × 流通股 196.96M ≈ 0.95B，與 netIncomeToCommon 0.96B 相符。

## Cashflow & balance sheet

**現金流量（USD M）**

| 期間 | 營業現金流 | 資本支出 | 自由現金流 | FCF 利潤率 |
|---|---|---|---|---|
| FY23 | 634.0 | 436.1 | 198.0 | 3.8% |
| FY24 | 545.7 | 346.8 | 198.9 | 4.2% |
| FY25 | 633.6 | 440.8 | 192.8 | 3.3% |
| FY26 | 79.5 | 1,110.1 | -1,030.6 | -14.5% |
| TTM（至 FY27 Q1） | -59.1 | 1,781.7 | -1,840.8 | -23.3% |

- FCF/NI：FY26 與 TTM 皆為負值，遠低於 0.9 健康門檻，判定不健康。FY25 FCF/NI 因淨利僅 49.4M 而無意義。
- 注意：info 的 freeCashflow 為 -1,684.6M，與 statement 推算的 TTM FCF -1,840.8M 不一致，本報告採 statement 推算值。OCF TTM -59.1M 與 info operatingCashflow 相符。
- FY27 Q1 單季 OCF -92.7M、capex 775.5M，資本支出佔營收 32.7%。

**資產負債（USD B）**

| 指標 | 2026-06 (FY26) | 2026-09 (FY27 Q1) |
|---|---|---|
| 總負債 | 3.54 | 4.35 |
| 長期負債 | 3.21 | 3.98 |
| 現金及等價物 | 1.16 | 1.55 |
| 現金+短期投資 | 1.99 | 1.75 |
| Net Debt（Yahoo 列值） | 2.06 | 2.45 |
| 股東權益 | 10.90 | 11.33 |
| 流動比率 | 2.43（6.93/2.85 計算） | 2.29（7.92/3.46 計算） |
| 速動比率 | n/a | 0.97（info，最新期） |

- Net debt 自 2026-03 的 1.60B 升至 2026-09 的 2.45B。依 total debt 減去 cash+STI 重算為 2.59B，兩者差約 0.15B，原因為 yfinance 內部定義差異，本報告兩者都列出。
- 負債股權比：info debtToEquity 為 37.3%；以 2026-09 數字計算為 38.4%。
- 營運資金：FY26 4.07B，FY27 Q1 4.47B。流動負債由 FY25 的 1.79B 升至 FY27 Q1 的 3.46B，成分未拆解（DATA_UNAVAILABLE）。
- 近期債務動向：FY26 發行債務 1.92B、償還 2.40B。FY27 Q1 再發行 0.79B、償還 0.01B。

## Capital allocation & insider signal

**資本配置**
- 資本支出：FY25 0.44B → FY26 1.11B（+152%），佔營收由 7.6% 升至 15.6%；FY27 Q1 佔比 32.7%。擴張幅度大，屬於以現金流換成長的配置方式。
- 股權增發：FY26 發行股票 2.00B（Common Stock Issuance），股本由 155.6M 股增至 195.8M 股（+25.8%）。以 2026-12-23 市值 51.55B 計，2.00B 約佔 3.9%，但股本稀釋為實際事實。
- 股利：FY25 與 FY26 各支付 11.4M 普通股股利，FY27 Q1 為 0。dividendYield 0.0%，無股息。
- 買回：無（Repurchase Of Capital Stock 於資料中為 null 或 0）。
- 優先股股息：FY25 129.9M → FY26 35.1M，FY27 Q1 為 null。結構變化原因於資料中未說明。

**內部人交易（2026-06-24 至 2026-12-24，USD M）**
- 買入：5 筆，合計 53.29M。其中 Stephen G. Pagliuca（Director）於 2026-11-20 至 11-25 陸續買入，合計 52.07M，成交價區間約 183.70 至 221.52。另 CEO James Robert Anderson 於 2026-11-09 買入 1.00M（@199.48），Enrico Digirolomo 於 2026-11-10 買入 0.22M（@222.88）。
- 賣出：12 筆，合計 10.07M。主要為 Julie Sheridan Eng（CTO）3.73M、Enrico Digirolomo 2.03M、Sherri R. Luther（CFO）1.97M、Robert P. Beard 0.89M。
- 淨額：+43.23M（淨買入），約佔市值 0.08%。
- 解讀：淨買入主要來自單一董事一次性大額買入，屬於資料內的內部人行為事實；是否為特定交易計畫（如 10b5-1）資料中未標示。
- 注意：2026-11-19 董事獲得 919 股 stock award，屬於例行薪酬，不計入買賣統計。

**股東結構**
- 機構持股 88.4%（1,785 家），內部人持股 4.4%。
- 前列持股者（2026-09-30）：State Street 4.37%、FMR 4.16%、NVIDIA Corp 3.95%（7.79M 股）、Invesco 3.02%、Capital International 2.77%、Geode 2.71%、Morgan Stanley 1.52%。NVIDIA 持股為資料內的策略性持股事實，其業務關係與原因需另查（DATA_UNAVAILABLE）。
- 空單：Short % of float 5.97%，short ratio 1.08 天，較上月 10.02M 股增至 11.73M 股。

## Valuation

**絕對估值（price 261.73，市值 51.55B，EV 54.47B）**
- 市值計算驗算：261.73 × 196.96M 股 = 51.55B，與 info marketCap 相符。
- Trailing P/E：54.2x（以 GAAP-ish trailing EPS 4.83）；以四季調整後 EPS 6.53 計算約 40.1x。
- Forward P/E：16.6x（forwardEps 15.79）；當年度 P/E 25.3x（epsCurrentYear 10.36）。Forward 與當年度數字差距大，代表分析師對 EPS 的時間分布假設有很大差異。
- 下一季（FY27 Q2）EPS 估計 2.40。
- EV/EBITDA：32.8x（TTM EBITDA 1.66B）。
- EV/Revenue：6.9x。P/S：6.5x。P/B：4.5x（book value/share 57.53）。PEG：4.13。
- P/FCF：TTM FCF 為負，無意義（n/a）。
- 分析師共識（26 位）：平均目標價 368.96（+41.0%），中位 350.00，最低 228.00，最高 524.96；recommendation mean 1.46（資料 key: strong_buy）。此為外部共識資料，不代表本報告立場。

**相對估值（sector median 為估計，非工具輸出）**
- 產業分類為 Technology / Scientific & Technical Instruments。以光通訊與工業雷射同業的一般區間估計：forward P/E 約 25-35x、EV/EBITDA 約 18-25x、P/S 約 3-5x。COHR 的 forward P/E 16.6x 低於估計區間，但 EV/EBITDA 32.8x、P/S 6.5x 高於區間，兩者方向不一致，反映 EPS 成長的時間結構與 D&A 比重。

**技術面參考（ta，as_of 2026-12-23）**
- 股價 261.73；MA20 252.33、MA50 231.75、MA200 296.74。股價位於 MA20 與 MA50 之上，低於 MA200 約 11.8%。
- RSI(14) 53.4；MACD 10.56 / 訊號 8.96 / 柱狀 +1.60；ATR(14) 23.39（約 8.9% 股價）。
- 布林 %B 0.60；20 日年化波動率 105%；beta 2.16。
- 動能：1M +21.3%、3M -9.9%、6M -35.7%、12M +37.0%。
- 52 週區間 160.23 至 440.00；距高點 -40.5%，距低點 +63.3%。
- 關鍵價位（ta levels）：壓力 341.76（2026-10-05）與 391.37（2026-08-07）；支撐 255.25（2026-09-03）、220.68（2026-07-29）、174.96（2026-11-25）、160.23（2026-11-05）。

## Key catalysts
- 下一次財報：yfinance 列 2027-02-03（after close，EPS 估計 2.40），但 `isEarningsDateEstimate = true`，屬估計日期，待公司正式公告確認。
- 近期財報表現：最近 4 季 EPS 皆高於估計（Q4 FY26 +7.6%、Q1 FY27 +6.0%，Q3 FY26 +1.1%，Q2 FY26 +6.8%）。過去 12 季僅 2023-05 一季低於估計（-29.1%）。
- 最近一季（FY27 Q1）：營收 2.37B（+49.9% YoY）、毛利率 39.1%、營業利益率 16.3%。
- 資本支出與融資節奏：FY27 Q1 單季 capex 775.5M 與債務發行 785.0M 為下一季最需追蹤的現金流指標。
- 營運與政策：資料未提供 guidance 內容與政府或出口管制相關事件（DATA_UNAVAILABLE）。
- 內部人交易：Pagliuca 大額買入是否延續，為後續觀察點。

## Metrics table

| Metric | Latest | YoY | Sector median (estimate, 估計) | Verdict |
|---|---|---|---|---|
| 營收 TTM (USD B) | 7.91 | FY26 +22.5% | n/a | 成長強勁 |
| 最新季營收 FY27 Q1 (USD B) | 2.37 | +49.9% | n/a | 加速 |
| 3Y 營收 CAGR FY23-26 (%) | 11.3 | n/a | ~8 (估計) | 中高於估計 |
| 毛利率 FY26 (%) | 37.5 | +2.3 pt | ~40 (估計) | 改善中，略低於估計 |
| 營業利益率 FY26 (%) | 12.7 | +3.5 pt | ~12 (估計) | 持平至改善 |
| 淨利率 FY26 (%) | 11.3 | +10.5 pt | ~8 (估計) | 含一次性收益，偏高 |
| ROE (%) | 9.3 | n/a | ~12 (估計) | 偏弱 |
| ROIC 估計 (%) | 6.2 | n/a | ~10 (估計) | 偏弱 |
| 營業現金流 TTM (USD M) | -59.1 | n/a | 正值 | 紅旗 |
| 自由現金流 TTM (USD M) | -1,840.8 | n/a | 正值 | 紅旗 |
| FCF 利潤率 FY26 (%) | -14.5 | 由 +3.3 下降 | ~8 (估計) | 紅旗 |
| FCF/NI | 負值 | n/a | >0.9 | 不健康 |
| 資本支出佔營收 FY26 (%) | 15.6 | +8.0 pt | ~5 (估計) | 擴張中 |
| 流動比率 | 2.29 | 2026-06 為 2.43 | ~1.8 (估計) | 尚可 |
| 速動比率 | 0.97 | n/a | ~1.2 (估計) | 偏低 |
| 總負債 2026-09 (USD B) | 4.35 | 2026-06 為 3.54 | n/a | 上升 |
| Net debt 2026-09 (USD B) | 2.45 | 2026-03 為 1.60 | n/a | 上升，需注意 |
| D/E (%) | 38.4 | n/a | ~50 (估計) | 尚可 |
| 股本 (M 股) | 195.8 (FY26) | +25.8% | n/a | 稀釋 |
| 股利殖利率 (%) | 0.0 | n/a | ~1 (估計) | 無股息 |
| Trailing P/E (GAAP-ish) | 54.2 | n/a | ~25 (估計) | 偏貴 |
| 調整後 P/E（TTM EPS 6.53） | 40.1 | n/a | ~25 (估計) | 偏貴 |
| Forward P/E | 16.6 | n/a | ~25-35 (估計) | 低於估計，依賴成長假設 |
| EV/EBITDA (TTM) | 32.8 | n/a | ~18-25 (估計) | 偏貴 |
| P/S (TTM) | 6.5 | n/a | ~3-5 (估計) | 偏貴 |
| P/B | 4.5 | n/a | ~3 (估計) | 偏貴 |
| P/FCF | n/a（FCF 為負） | n/a | n/a | 無法評估 |
| 內部人 6M 淨買入 (USD M) | +43.2 | n/a | n/a | 正面（集中於單一董事） |
| 股價距 52 週高 (%) | -40.5 | n/a | n/a | 大幅回檔 |
| 股價 vs MA200 (%) | -11.8 | n/a | n/a | 弱於長期均線 |
| Beta | 2.16 | n/a | ~1.0 (估計) | 波動偏高 |

## Red flags
- 自由現金流深度為負：FY26 FCF -1.03B、TTM -1.84B，OCF TTM 為 -59M。擴張性資本支出（FY27 Q1 佔營收 32.7%）尚未轉換為現金。
- 槓桿與淨負債快速上升：總負債 2026-03 3.43B → 2026-09 4.35B；net debt 1.60B → 2.45B（單季增加約 0.85B）。
- 股權稀釋：FY26 增發股權 2.00B，股本 +25.8%。股東報酬以股價成長為主，無股息與買回。
- 估值偏貴（trailing 口徑）：調整後 P/E 約 40x、EV/EBITDA 32.8x；分析師 forward P/E 16.6x 依賴 EPS 明顯成長。
- 一次性收益影響獲利品質：FY26 淨利含 Gain On Sale Of Business 約 0.12B；多季 Total Unusual Items 為負，需區分營運獲利與非經常項目。
- 價格與動能弱：股價距 52 週高 -40.5%，6 個月動能 -35.7%，低於 MA200；20 日年化波動率 105%，beta 2.16。
- 治理風險評分偏高：yfinance overallRisk 8 / 10、shareHolderRightsRisk 9 / 10（資料內的評分，數據來源為 Yahoo 治理資料）。
- 資料不一致：info freeCashflow 與 statement 推算 TTM FCF 差約 0.16B；Net Debt 兩種算法差約 0.15B；trailing EPS（4.83）與四季調整後 EPS（6.53）口徑不同。判讀時需注意。
- 資料取得限制：本次 Yahoo 即時連線多數回 403，info 與 fast_info 為 cache 數值（cached_at 2026-12-24 13:41-13:44 UTC）。價格 261.73 為 2026-12-23 收盤後資料，as-of 日（2026-12-24）開盤前的即時價未能確認。

FUNDAMENTALS REPORT COMPLETE
