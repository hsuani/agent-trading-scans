# Fundamentals — PANW (Palo Alto Networks) as of 2026-12-05

## Executive summary
PANW 營收仍維持高速成長（FY26 營收 11.48B USD，YoY +24.5%；最新季 Oct-26 季 YoY +39.2%），但成長主要來自 2026 年密集併購，GAAP 獲利大幅縮水（FY26 淨利 307M USD，淨利率 2.7%），資產負債表也因併購出現負有形淨值（TBV -763M USD，Oct-26）與流動比率 0.66。現金流仍強（FY26 FCF 4.11B USD，FCF margin 35.8%），但扣除 SBC（1.77B USD）後仍為正，財務體質屬「高成長、低 GAAP 獲利、併購消化中」。估值面，股價 466.61 USD 對應 trailing P/E 818.6x、forward P/E 94.8x、P/FCF 約 86–90x、P/S 30.8x，遠高於一般大型軟體與資安同業估計區間；分析師平均目標價 415.13 USD 低於現價約 11%。

## Revenue & profitability

**資料範圍與時間基準**：年度財報截至 FY 結束日 2026-07-31（FY26）；季度資料至 2026-10-31（Oct-26 季，2026-11-18 公布）。依 2026-12-05 as-of 日，所有引用資料皆未晚於 as-of 日；最新價格為快取 2026-12-04 收盤（regularMarketTime 2026-12-04 21:00 UTC）。

**營收趨勢（USD）**

| 會計年度 (7 月結) | 營收 | YoY | 毛利率 | 營業利益率 | 淨利 | 淨利率 |
|---|---|---|---|---|---|---|
| FY23 | 6.89B | n/a | 72.3% | 5.6% | 440M | 6.4% |
| FY24 | 8.03B | +16.5% | 74.3% | 8.5% | 2.58B | 32.1%（含 -1.59B 稅務利益，非經常性） |
| FY25 | 9.22B | +14.9% | 73.4% | 13.5% | 1.13B | 12.3% |
| FY26 | 11.48B | +24.5% | 70.4% | 6.1% | 307M | 2.7% |

- 營收 CAGR：FY23→FY26 三年 CAGR 約 18.5%；FY24→FY26 兩年 CAGR 約 19.6%。FY22 營收為 n/a，無法計算五年 CAGR。
- 季度趨勢（USD）：Oct-25 2.47B → Jan-26 2.59B → Apr-26 3.00B → Jul-26 3.41B → Oct-26 3.45B。Oct-26 季 YoY +39.2%，但 QoQ 僅 +1.0%，成長動能於最新一季明顯放緩（QoQ 由 Apr/Jul 的 +15.7% / +13.6% 降至 +1.0%）。
- TTM 營收 12.45B USD（Jan-26 至 Oct-26 四季加總，與 info.totalRevenue 一致）。
- 成長結構：商譜（goodwill）由 FY25 的 4.57B 升至 FY26 的 22.01B，Purchase of Business 在 FY26 合計 4.66B USD 現金；加上 Jan–Apr 2026 股本大增，顯示併購已於 2026 上半年完成並併入營收。**yfinance 不提供分部營收或併購貢獻拆分，因此「有機成長」無法從工具數據量化（DATA_UNAVAILABLE）。** info.longBusinessSummary 列出的產品線為 Prisma Access、Strata、Prisma AIRS、Cloud/Code-to-cloud、Cortex（XSIAM/XDR/XSOAR/Xpanse）、Unit 42 等，但無分部金額。
- 遞延收入：Oct-26 遞延收入合計 14.59B USD（流動 7.73B + 非流動 6.86B），YoY +19.3%，為訂閱制營收能見度的正向訊號。

**獲利能力與品質**
- 毛利率 FY26 70.4%，較 FY25 下滑約 3.0 個百分點；Oct-26 季毛利率 68.0%，較 Oct-25 季 74.2% 下滑約 6.2 個百分點，可能與併購後產品組合與攤銷成本有關（yfinance 未提供細項，原因為推測）。
- 營業利益率 FY26 6.1%（FY25 13.5%）；Oct-26 季 GAAP 營業利益率 2.8%（96M / 3.45B），Oct-25 季為 12.5%。D&A 由 FY25 的 343M 升至 FY26 的 855M，Oct-26 季 D&A 為 347M，反映併購無形資產攤銷。
- 淨利：FY26 307M USD；TTM 淨利約 455M USD（yfinance netIncomeToCommon 455M 一致）。Oct-26 季 GAAP 淨利 482M，但該季 pretax income 僅 25M，tax provision 為 **-457M（稅務利益）**，淨利主要由稅務項目推升，獲利品質需保留。
- 非營業項目：FY26 Other Non-Operating 為 -556M USD（Jul-26 季 -595M），屬併購或投資相關非經常性損失（yfinance 未說明細項）。
- Non-GAAP EPS（yfinance earnings_dates 中 EPS Estimate/Reported 口徑，推測為 non-GAAP）：Oct-26 季 1.05（預估 0.97，超預期 +8.2%）；Jul-26 季 1.02（預估 0.98，+4.4%）；Apr-26 季 0.85（預估 0.80，+6.6%）；Jan-26 季 1.03（預估 0.94，+9.9%）。近 24 季資料中 EPS 全數超預期（surprise 3.6%–35.4%）。
- ROE（info.returnOnEquity）：2.4%（TTM GAAP 口徑）。ROIC（估算）：FY26 NOPAT（營業利益 695M × (1-40%)）÷ 平均投入資本約 2.2%；FY25 約 12.7%。ROIC 大幅下滑與併購導致投入資本由 7.8B 膨脹至 29.3B 直接相關。

## Cashflow & balance sheet

**現金流品質（USD）**

| 指標 | FY23 | FY24 | FY25 | FY26 | TTM (至 Oct-26) |
|---|---|---|---|---|---|
| 營業現金流 OCF | 2.78B | 3.26B | 3.72B | 4.55B | 4.67B（Jan+Apr+Jul+Oct-26 合計） |
| 資本支出 Capex | -146M | -157M | -247M | -440M | -443M（同期合計） |
| 自由現金流 FCF | 2.63B | 3.10B | 3.47B | 4.11B | 4.27B |
| FCF margin | 38.2% | 38.6% | 37.6% | 35.8% | 34.3% |
| FCF / 淨利 | 5.98x | 1.20x | 3.06x | 13.40x | 9.38x（以 TTM 淨利 455M 計） |
| SBC | 1.07B | 1.08B | 1.30B | 1.77B | — |
| (FCF - SBC) margin | 22.6% | 25.2% | 23.6% | 20.4% | — |

- FCF / 淨利比值（>0.9 為健康）在 FY26 數值為 13.4x，但這是因為 GAAP 淨利被併購攤銷、非營業損失與稅務項目壓低，**不能視為「現金流品質極佳」的證據**。較可靠的觀察是 FCF 本身穩定在 34%–39% margin 區間，且 OCF 主要由遞延收入與 D&A、SBC 非現金項目支撐。
- SBC 佔營收比例 FY26 為 15.5%，高於 FY23–FY25 區間（13.4%–15.6%）。扣除 SBC 後的 FCF margin 仍約 20%，屬可接受但不寬裕。
- 季度現金流：Oct-26 季 OCF 1.93B、FCF 1.84B（FCF margin 53.5%），為典型季節性高峰（與 Jan-26 季 FCF 0.38B 形成對比），TTM 計算需注意季節性。
- Oct-26 季 Investing CF -1.90B（含 Purchase of Business -0.62B），持續併購支出。

**資產負債表（USD，Oct-26 季為最新，FY26 為 Jul-26 年底）**

| 項目 | FY26 (Jul-26) | Oct-26 季 | 說明 |
|---|---|---|---|
| 總資產 | 48.46B | 49.11B | FY25 為 23.58B，併購使資產翻倍 |
| 商譽 | 22.01B | 22.56B | FY25 為 4.57B |
| 無形資產 | 7.02B | 6.87B | 併購取得 |
| 股東權益 | 27.49B | 28.67B | |
| 有形淨值 TBV | -1.54B | -0.76B | 負值，商譽/無形資產吃掉權益 |
| 現金 + 短期投資 | 3.07B | 3.06B | |
| 總負債（有息）| 2.50B | 2.64B | 流動債 1.93B + 長期 0.71B（Oct-26） |
| 淨現金 | 0.57B | 0.41B | info.totalCash 3.055B、totalDebt 2.712B 推算約 0.34B |
| 流動比率 | 0.87x | 0.66x | info.currentRatio 0.656 一致 |
| 速動比率 | n/a | 0.50x | info.quickRatio 0.502 |
| 負債權益比 | n/a | 0.09x | info.debtToEquity 9.46（%） |

- 負債結構：總負債中遞延收入合計 14.59B，為非典型「借款」，屬客戶預付款性質，是流動比率偏低的主要原因（SaaS/訂閱型資安公司常見特徵），並非即時償債壓力。
- 有息負債數量不大（約 2.6B），淨現金為正，短期無償債風險。但有息負債由 FY25 的 0.34B 增至 Oct-26 的 2.64B，為近期舉債支應併購所致（推測）。
- Net debt：以 FY26 年底計約 -0.57B（淨現金）；以 Oct-26 計約 -0.41B（淨現金）。

## Capital allocation & insider signal

**資本配置**
- Capex：FY26 440M，佔營收 3.8%（FY25 為 2.7%，+78% YoY），支出上升。
- 股票回購：FY26 回購 1.00B USD（FY25 為 0、FY24 為 567M），但同期股本由 668M 股增至 815M 股（+22%），**回購完全被併購發股抵銷，淨股數仍大幅增加**。FY23→Oct-26 股數累計增加約 33%（617M → 819M）。
- 股利：無（dividendYield 0.0）。
- 併購：FY26 Purchase of Business 4.66B USD 現金，另有股票對價（capital stock 由 5.29B 升至 24.77B），此為 FY26 最主要資本配置。
- 債務：FY26 償還債務 160M；Oct-26 季流動借款增至 1.93B（Apr-26 為 0.16B），總負債上升但仍維持淨現金。

**股利覆蓋**：不適用（無股利）。

**內部人交易（yfinance insider，USD，as-of 2026-12-05）**
- 資料期間：2024-12-10 至 2026-12-01，共 134 筆，無晚於 as-of 日之資料。
- **近 6 個月（2026-06-05 至 2026-12-05）**：
  - 公開市場賣出（Sale）21 筆，合計 244,009 股，約 90.1M USD；
  - 公開市場買入（Purchase）0 筆；
  - 獎勵/授予（Award/Grant）5 筆，628,080 股，市值 0；
  - 賣出金額占市值（383.09B）約 0.024%，規模極小。
- 主要賣出：
  - 2026-12-01 Director GOETZ JAMES JOSEPH 賣出 95,000 股，約 38.2M USD（為近半年最大單筆）；
  - 2026-09-24 CFO GOLECHHA DIPAK 賣出 27,500 股，約 10.8M USD；
  - 2026-11-02 / 11-04 President JENKINS WILLIAM D JR 合計賣出 55,990 股，約 19.9M USD；
  - 2026-09-17 Director GOETZ 賣出 20,000 股，約 7.5M USD。
- 賣出價格區間約 265–408 USD，與近期股價區間相符。
- 長期脈絡：2025 年 CEO ARORA NIKESH 有大量期權行使後賣出（單筆最大約 172.7M USD，2025-09-23）；但 2026 年 6 個月窗口內 CEO 無賣出紀錄。
- 唯一公開市場買入：2026-03-27 CEO ARORA 買入 68,085 股，約 10.0M USD，成交價約 146.87–147.48 USD（資料中唯一 Purchase 紀錄，發生於股價低檔）。
- 內部人持股比例 heldPercentInsiders 0.64%，持股淺，內部人與股東利益綁定主要依賴期權與 RSU。
- 解讀（事實層）：近半年內部人以選擇權附近高價位出售，公開市場無買入；規模相對市值微小，不構成強烈結構性警訊，但「只賣不買」為中性偏負面的訊號。

## Valuation

**估值數字（info，TTM / forward）**

| 指標 | 數值 | 計算依據 |
|---|---|---|
| 股價 | 466.61 USD | fast_info / info.currentPrice（快取 2026-12-04 收盤） |
| 市值 | 383.09B USD | info.marketCap；466.61 × 821M 股 ≈ 383.1B 驗證一致 |
| 企業價值 EV | 382.74B USD | info.enterpriseValue |
| Trailing P/E | 818.6x | GAAP TTM EPS 0.57 |
| Forward P/E | 94.8x | forward EPS 4.92（yfinance 未標明口徑，推測為 non-GAAP 共識） |
| P/E（non-GAAP TTM 估算）| 約 118x | Non-GAAP 近四季 EPS 1.05+1.02+0.85+1.03 = 3.95 |
| PEG | 13.6 | info.pegRatio |
| EV/EBITDA | 235.5x | info.enterpriseToEbitda（TTM EBITDA 1.625B）；以季度 EBITDA 加總 1.33B 計約 287x |
| P/FCF | 85.5x | info.freeCashflow 4.48B；以季度 TTM FCF 4.27B 計約 89.8x |
| P/S | 30.8x | info.priceToSalesTrailing12Months |
| P/B | 13.3x | info.priceToBook（BVPS 35.0） |

- EBITDA 來源差異：info 的 TTM EBITDA（1.625B）與季度 EBITDA 加總（1.333B）不一致（差約 0.29B），本報告兩者並列，不擇一。
- 同業比較（估計）：以下 sector median 為 **本人依一般認知之粗估，非工具輸出**，僅供量級參考，實際值應以同業即時資料校正。大型資安軟體同業約略為 P/S 10–15x、forward P/E（non-GAAP）40–60x、EV/EBITDA 35–60x、P/FCF 30–45x、FCF margin 25–35%。PANW 各指標皆顯著高於此區間。

**分析師共識（info / rec_summary / ratings）**
- 評級分布（0m）：Strong Buy 10、Buy 34、Hold 9、Sell 1、Strong Sell 1（合計 55；info 顯示 numberOfAnalystOpinions 為 52，口徑略有差異）。Buy 以上占 80%；averageAnalystRating 1.6（Buy）；recommendationMean 1.64。
- 目標價：平均 415.13 USD、中位數 425 USD、最高 517 USD、最低 190 USD。平均目標價較現價 466.61 USD **低約 11.0%**。
- 近 3 個月評級分布無明顯上調或下調趨勢（Buy 由 32 升至 34，Hold 由 11 降至 9，屬小幅正向）。

**股價位置（info）**：52 週區間 139.57–474.29 USD，現價距 52 週高點約 -1.6%；50 日均線 369.31、200 日均線 290.36，現價在兩條均線之上；52 週漲幅約 +132%，同期 S&P 500 約 +7.8%。Beta 0.93。

## Key catalysts

- **上次財報**：2026-11-18 公布 Oct-26 季（EPS 1.05 vs 預估 0.97，營收 3.45B USD，YoY +39.2%）。
- **下次財報**：2027-02-16（yfinance earnings_dates 與 earningsTimestampStart 一致，EPS 預估 1.01）。此為 yfinance 排程日期，非公司正式確認，屬待確認事件。
- **指引（guidance）**：yfinance 工具未提供公司管理層財測或季度指引，**DATA_UNAVAILABLE**。
- **併購整合**：FY26–Oct-26 併購大量加入 商譽與無形資產，後續營收/毛利率能否回穩（毛利率由 74% 降至 68%）、有機成長率是否回到 20% 以上，是下一季財報的核心觀察點。
- **FCF 季節性**：Jan-26 季 FCF 僅 0.38B 為 TTM 內最弱季，Apr-26 0.79B、Jul-26 1.25B、Oct-26 1.84B 逐季走強；季度 FCF 不宜直接年化。
- **空方與持股**：short interest 占流通股 2.46%（sharesShort 20.0M，days to cover 3.27），機構持股 84.4%（4,092 家），內部人持股 0.64%。
- **治理風險**：yfinance 治理評分 overallRisk 8、boardRisk 8、shareHolderRightsRisk 9（1–10 分制，數字越高風險越高），auditRisk 1。
- **資料限制**：info 的 bid 469.50 高於 ask 405.00（交叉報價），屬快取資料品質問題，本報告不以盤口價判斷。

## Metrics table

金額單位：USD，以 B（十億）/ M（百萬）標示；除非另註，Latest 為 FY26（Jul-26 年度）或 Oct-26 季（已標註）。

| Metric | Latest | YoY | Sector median (estimate, 本人粗估) | Verdict |
|---|---|---|---|---|
| 營收 Revenue（FY26，USD B）| 11.48B | +24.5% | 約 +15% 成長 | 優於同業（含併購）|
| 營收季度 Revenue（Oct-26 季，USD B）| 3.45B | +39.2% | 約 +15% | 優於同業，但 QoQ 僅 +1.0%，動能放緩 |
| 3y 營收 CAGR（FY23–26）| 18.5% | n/a | 約 15% | 偏優 |
| 毛利率 Gross margin（FY26）| 70.4% | -3.0 pt | 約 75–80% | 偏弱，併購後下滑 |
| 毛利率（Oct-26 季）| 68.0% | -6.2 pt | 約 75–80% | 偏弱 |
| 營業利益率 Operating margin（FY26，GAAP）| 6.1% | -7.4 pt | 非 GAAP 約 20–25% | 偏弱（GAAP 口徑）|
| 淨利率 Net margin（FY26）| 2.7% | -9.6 pt | 非 GAAP 約 15–20% | 弱（GAAP）|
| 淨利 Net income（TTM，USD M）| 455M | n/a | — | 低，GAAP 獲利薄 |
| ROE（TTM）| 2.4% | n/a | 約 10–20% | 弱 |
| ROIC（FY26，估算）| 約 2.2% | 由 12.7% 降 | 約 10–15% | 弱，併購拖累 |
| OCF（FY26，USD B）| 4.55B | +22.5% | — | 強 |
| FCF（FY26，USD B）| 4.11B | +18.6% | — | 強 |
| FCF margin（FY26）| 35.8% | -1.8 pt | 約 25–35% | 優 |
| FCF margin（TTM）| 34.3% | — | 約 25–35% | 優 |
| FCF / 淨利（FY26）| 13.4x | n/a | >0.9 為健康 | 失真，不採信 |
| (FCF - SBC) margin（FY26）| 20.4% | -3.2 pt | — | 可接受 |
| SBC / 營收（FY26）| 15.5% | +1.5 pt | 約 5–10% | 偏高，稀釋風險 |
| 資本支出 Capex / 營收（FY26）| 3.8% | +1.1 pt | 約 2–4% | 中性 |
| 總負債（Oct-26，USD B）| 2.64B | 由 0.35B 增（併購舉債）| — | 中性 |
| 淨現金（Oct-26，USD）| 約 0.41B 淨現金 | — | — | 健康 |
| 流動比率 Current ratio（Oct-26）| 0.66x | — | 約 1.5x | 弱，但來自遞延收入（非借款）|
| 負債權益比 Debt/Equity | 0.09x | — | 約 0.3–0.5x | 優 |
| 有形淨值 TBV（Oct-26，USD M）| -763M | 由 +3.38B 降 | — | 弱，商譽佔比高 |
| 股數（Oct-26，M）| 819M | +22.6%（vs FY25 668M）| 約 +1–3% | 稀釋明顯 |
| 股利殖利率 | 0.0% | — | 約 0.5–1% | 無股利 |
| 內部人 6 個月淨買賣（USD M）| 淨賣出 約 90.1M，公開買入 0 | — | — | 偏負面，但占市值 0.024% |
| Trailing P/E | 818.6x | — | 約 30–40x（GAAP）| 極高 |
| Forward P/E | 94.8x | — | 約 40–60x（non-GAAP）| 偏高 |
| EV/EBITDA（TTM）| 235.5x | — | 約 35–60x | 極高 |
| P/FCF（TTM）| 85.5x–89.8x | — | 約 30–45x | 極高 |
| P/S（TTM）| 30.8x | — | 約 10–15x | 極高 |
| 分析師平均目標價 vs 現價 | 415.13 vs 466.61（-11.0%）| — | — | 目標價低於現價 |
| 近 24 季 EPS 超預期次數 | 24 / 24 | — | — | 優 |
| 最近一次財報 EPS（Oct-26）| 1.05（預估 0.97）| — | — | 優 |
| 下次財報日 | 2027-02-16（EPS 預估 1.01）| — | — | 待確認 |

## Red flags
- **估值極端**：trailing P/E 818.6x、EV/EBITDA 235x、P/FCF 86–90x、P/S 30.8x；分析師平均目標價 415.13 USD 低於現價約 11%，估值對成長假設高度敏感。
- **GAAP 獲利薄弱且品質差**：FY26 淨利率 2.7%，營業利益率由 13.5% 降至 6.1%；Oct-26 季淨利 482M 完全來自 -457M 稅務利益（pretax 僅 25M），非經常性。
- **併購驅動的成長與稀釋**：FY26 營收 YoY +24.5%、Oct-26 季 +39.2% 主要來自併購（商譽由 4.57B 升至 22.56B），有機成長無法由工具驗證；股數 FY25→Oct-26 增加 22.6%，回購 1.0B 完全被發股抵銷。
- **有形淨值為負**：TBV -763M USD（Oct-26），商譽與無形資產佔總資產約 60%，若未來出現減損，權益將進一步下降（推測風險，非既定事實）。
- **毛利率下滑**：FY26 70.4%、Oct-26 季 68.0%，較 FY25 的 73.4% 與 Oct-25 季的 74.2% 明顯下降；併購後產品組合或攤銷增加的影響尚未有細項揭露。
- **營收動能放緩**：Oct-26 季 QoQ 僅 +1.0%（前兩季 +15.7%、+13.6%）。
- **SBC 高企**：FY26 SBC 1.77B USD（15.5% 營收），為 FY23 的 1.65 倍。
- **流動比率 0.66x**：主要由遞延收入構成，若客戶續約率或預付款模式轉弱，現金流會受影響。
- **內部人只賣不買**：近 6 個月公開市場賣出 90.1M USD、買入 0；大額單筆集中於 2026-12-01（Director GOETZ 38.2M USD）。唯一公開買入為 2026-03-27 CEO 10.0M USD（~147 USD）。
- **治理風險分數偏高**：yfinance overallRisk 8、shareHolderRightsRisk 9（1–10 分制）。
- **資料缺口（DATA_UNAVAILABLE）**：公司財測/指引、分部營收與有機成長、併購標的與對價細節、各 Non-GAAP 調整項目明細、sector median 精確值（本報告為粗估）。
- **資料品質提醒**：info bid/ask 交叉；TTM EBITDA 與季度加總不一致（1.625B vs 1.333B）；info.freeCashflow（4.48B）與季度 TTM FCF（4.27B）不一致；快取資料 source=cache，非即時報價。

FUNDAMENTALS REPORT COMPLETE
