# Fundamentals — WDC as of 2026-12-16

資料來源與時效: Yahoo 直連遭 proxy 403 封鎖，所有數字取自 repo 快取 `prices/yf/WDC.json`（`_refreshed_at` 2026-12-15 15:49 UTC）。股價為 2026-12-15 盤中報價（regularMarketTime 15:49 UTC，約美東 10:49），非 12-16 收盤。未發現晚於 as-of 日的資料。單位: USD 以 B（十億美元）、M（百萬）標示；股數以 M 股標示。財年為 6 月結（FY26 = 2025/07–2026/06）。

## Executive summary
WDC 基本面在 FY26 明顯改善：營收 12.92B USD（+35.7% YoY）、毛利率 48.9%（FY25 為 38.8%）、FCF 3.51B USD，且已由淨負債轉為淨現金，最近一季（2026/09）營收年增 55.5%、毛利率 57.8%。然而 FY26 GAAP 淨利 9.30B USD 中約 6.5B 來自 Jun-26 季的「Gain On Sale Of Business」，正常化淨利約 3.8B USD；EPS 歷史與股數欄位也互相不一致，盈餘品質與股本稀釋（股數 +7.8% since FY25 期末）需 10-K 確認，內部人 6 個月僅賣出無買進。估值依基準而異：GAAP trailing P/E 11.5x、forward P/E 8.3x 看似便宜，但以正常化盈餘計 P/E 約 29x、EV/EBITDA 約 19x、TTM P/FCF 約 29x，結論為基本面強、盈餘品質待確認、估值未見明顯低估。

## Revenue & profitability

### 年度趨勢（USD B）
| 財年 | 營收 | YoY | 毛利 | 毛利率 | 營業利益 | 營業利益率 | GAAP 淨利 | 淨利率 |
|---|---|---|---|---|---|---|---|---|
| FY23 | 6.26 | DATA_UNAVAILABLE | 1.39 | 22.2% | -0.40 | -6.4% | -1.68 | -26.9% |
| FY24 | 6.32 | +1.0% | 1.77 | 28.1% | 0.10 | 1.5% | -0.80 | -12.6% |
| FY25 | 9.52 | +50.7% | 3.69 | 38.8% | 2.13 | 22.4% | 1.86 | 19.5% |
| FY26 | 12.92 | +35.7% | 6.31 | 48.9% | 4.60 | 35.6% | 9.30 | 72.0% |

- 3 年 CAGR（FY23→FY26）營收 +27.4%；5 年 CAGR 為 DATA_UNAVAILABLE（FY22 欄位為 null）。
- FY26 營業利益 4.60B USD 與 2025-09 至 2026-06 四季營業利益加總一致（0.80+0.96+1.24+1.61 = 4.60B USD）。
- 歷史資料疑似為 HDD 單一業務（continuing operations）的重編口徑，FY24 以前數字不宜直接與舊版財報比較（推測，未經 10-K 確認）。

### 季度趨勢（USD B）
| 季度（期末） | 營收 | 營收 QoQ | 毛利率 | 營業利益率 | GAAP 淨利 | 非經常項目 |
|---|---|---|---|---|---|---|
| 2025-09（FY26 Q1） | 2.82 | n/a | 43.5% | 28.2% | 1.18 | ≈0 |
| 2025-12（FY26 Q2） | 3.02 | +7.1% | 45.7% | 31.9% | 1.84 | -0.06 |
| 2026-03（FY26 Q3） | 3.34 | +10.6% | 50.2% | 37.0% | 3.21 | -0.59 |
| 2026-06（FY26 Q4） | 3.75 | +12.3% | 54.1% | 42.9% | 3.07 | +6.46 |
| 2026-09（FY27 Q1） | 4.38 | +16.9% | 57.8% | 47.7% | 1.78 | ≈0 |

- 營收 QoQ 連續四季加速（+7.1% → +10.6% → +12.3% → +16.9%），YoY +55.5%（2026-09 對 2025-09）。
- 毛利率四季擴張 14.3pp（43.5%→57.8%），營業利益率由 28.2% 升至 47.7%，為本次分析最強的基本面訊號。
- Jun-26 季非經常項目 +6.46B USD（Total Unusual Items 約 6.46B USD），主要為「Gain On Sale Of Business」6.50B USD，與 NAND 業務處分相關（推測，未經 10-K 確認）。剔除後該季正常化淨利為負（-0.33B USD），與同季 EPS 超預期的記錄衝突，見紅旗。
- 2026-09 季 GAAP 淨利 1.78B USD，對應 reported EPS 4.64 的隱含稀釋股數約 383M，與股數 374M 相符。

### 獲利品質指標
- ROE: info TTM 129.6%（權益基數低且含一次性利益，不具代表性）；FY26 正常化 ROE 約 52%（正常化淨利 3.78B ÷ 平均權益 7.20B）。
- ROIC（近似）: FY26 營業利益 4.60B × (1 - 稅率) ÷ 平均投入資本 9.97B。稅率採 FY26 計算用 5% 時約 44%，採 FY25 有效稅率 25.6% 時約 34%。
- 正常化淨利（normalized income）: FY26 3.78B USD、FY25 2.11B USD。

## Cashflow & balance sheet

### 現金流（USD B）
| 財年 | 營運現金流 | 資本支出 | FCF | FCF margin | FCF / GAAP NI | FCF / 正常化 NI |
|---|---|---|---|---|---|---|
| FY23 | -0.41 | 0.82 | -1.23 | -19.6% | n/m | n/m |
| FY24 | -0.29 | 0.49 | -0.78 | -12.4% | n/m | n/m |
| FY25 | 1.69 | 0.41 | 1.28 | 13.4% | 0.69 | 0.61 |
| FY26 | 3.93 | 0.42 | 3.51 | 27.2% | 0.38 | 0.93 |

- FCF/NI（GAAP）在 FY26 僅 0.38，因 NI 含 6.5B 處分利益（非現金）。以正常化 NI 計為 0.93，達健康水準（>0.9）。
- TTM（2025-12 至 2026-09）季度加總: OCF 4.86B、資本支出 0.57B、FCF 4.29B，FCF/正常化 NI 約 1.02。2026-09 季 FCF margin 31.4%。
- 資本支出 FY26 僅佔營收 3.2%，但 2026-09 季資本支出 0.23B USD，較 2025-09 季 0.07B 成長 211%，需追蹤是否為擴產訊號。

### 資產負債表（USD B）
| 項目 | FY25（2025-06） | FY26（2026-06） | 2026-09（最新季） |
|---|---|---|---|
| 現金與短期投資 | 2.11 | 1.58 | 1.31 |
| 總債務（BS 口徑） | 4.71 | 1.05 | 0.79（僅流動債務，長期債 DATA_UNAVAILABLE） |
| 淨負債（負值為淨現金） | 2.60 | -0.53 | -0.52 |
| 股東權益 | 5.54 | 8.86 | 9.35 |
| 流動比率 | 1.08 | 1.33 | 1.43 |
| 負債 / 權益 | 0.85x | 0.12x | 0.08x |
| 存貨 | 1.29 | 1.51 | 1.78 |
| 應收帳款 | 1.49 | 2.03 | 2.23 |

- 2025-12 現金與短期投資為 4.04B，至 2026-09 降至 1.31B（-67%），原因為季度買回與債務償還（TTM 償還 4.02B、新增 2.85B）。
- 債務去化顯著，2025-12 總債務 4.66B → 2026-09 0.79B，利息支出 FY26 0.17B USD（FY25 0.36B USD）。
- info 欄位 totalDebt 0.92B、totalCash 1.31B（淨現金約 0.39B），與 BS 口徑略有差異，屬口徑問題，兩者皆顯示淨現金。
- 存貨增速（2026-09 對 2025-09 為 +28%）低於營收增速（+55%）；應收增速（+65%）略高於營收增速，DSO 由約 44 天升至約 46 天，屬溫和變化，尚未見明顯營運資金惡化。

## Capital allocation & insider signal

### 資本配置（USD B）
| 項目 | FY25 | FY26 | 2026-09 季 |
|---|---|---|---|
| 股票買回 | 0.15 | 2.59 | 1.00 |
| 股利 | 0.04 | 0.18 | 0.06 |
| 償還債務 | 2.09 | 2.88 | 1.17 |
| 資本支出 | 0.41 | 0.42 | 0.23 |
| 買回 + 股利 占 FCF | n/m | 79% | 77% |

- 股本（M 股）: FY25 期末 347 → FY26 期末 361 → 2026-09 期末 374，較 FY25 期末增加 7.8%。儘管 FY26 買回 2.59B USD，股數仍上升，原因未知（SBC 僅 0.02B USD，不足以解釋；需 10-K 確認）。
- 股利: 季度 0.175 USD，年化 0.70 USD，殖利率 0.21%，payout ratio 1.9%，覆蓋極為充裕。
- 資本配置順序: 先大幅去債（FY26 總債務降至 1.05B），再加速買回（季度買回由 2025-09 的 0.55B 升至 2026-09 的 1.00B）。

### 內部人交易（2026-06-16 至 2026-12-15）
- 賣出 14 筆，共 57,688 股，合計 22.8M USD，約佔市值 0.019%。
- 買進（open market purchase）0 筆。
- 贈與 2 筆（CEO Tan Irving，2026-09-01 112,500 股、2026-12-01 209,000 股，零對價）。
- 董事 / 高管股票授予（Grant）約 52,404 股（15 筆）；另有大量 5–15 股的小額申報，推測為稅務扣繳或 ESPP，未經確認。
- 主要賣出者: CEO Tan Irving 15.07M USD（2 筆，各 20,000 股，2026-08-11 約 444 USD、2026-11-13 約 305–312 USD）；CLO Tregillis 約 2.6M USD（多筆小額）；董事 Streeter 2.52M USD（2026-09-01 約 447–455 USD）；董事 Cole 1.80M USD（2026-07-28）；EVP Gubbi 0.83M USD（2026-09-04 約 460 USD）。
- 賣價趨勢: 6 月約 529–545 USD → 8 月約 441–478 USD → 10 月約 380 USD → 11–12 月約 302–312 USD。內部人在股價自高點回落過程中持續賣出，無逢低買進。
- 解讀: 絕對金額與市值相比極小（0.02%），不構成強烈看空訊號，但 0 筆買進加上持續賣出的方向性偏空。內部人持股僅 0.37%。
- 機構持股 89.2%（2,435 家），前二大為 BlackRock 9.09%、FMR 8.43%。空單比例 3.2%（short float），short ratio 1.48，空方擁擠度低。

## Valuation

- 股價: 328.22 USD（前收 315.35，日內 +4.1%；日內區間 316.50–329.76）。
- 市值: 122.86B USD（與股價 × 374.3M 股吻合）。
- EV（自算）: 122.47B USD = 市值 + 總債務 0.92B - 現金 1.31B。Yahoo info 的 EV 為 117.65B USD，隱含淨現金約 5.2B，與資產負債表不符，採自算值。
- 52 週區間 165.47–799.87 USD；現價較 52 週高點 -59.0%，較 200 日均線 424.17 USD 低 22.6%，50 日均線 331.98 USD。Beta 2.37。

| 估值口徑 | 數值 | 說明 |
|---|---|---|
| Trailing P/E（GAAP） | 11.5x | info EPS 28.43 USD，含一次性處分利益 |
| Trailing P/E（正常化） | 約 29x | 正常化 TTM NI 4.19B USD |
| Forward P/E（info） | 8.3x | info epsForward 39.70 USD（FY27 隱含 NI 約 14.9B USD，為 FY26 正常化 NI 的 3.9 倍） |
| Forward P/E（run-rate） | 14.0x | 4 × 下季 EPS 預估 5.87 USD = 23.48 USD |
| EV / EBITDA（TTM） | 約 19.4x | 正常化 TTM EBITDA 6.31B USD（info 顯示 18.6x，基於其 EV） |
| EV / Revenue（TTM） | 約 8.5x | 營收 TTM 14.48B USD |
| P / S（TTM） | 8.5x | info priceToSalesTrailing12Months 8.48 |
| P / FCF（TTM） | 約 28.6x | FCF TTM 4.29B USD（季度加總）；info freeCashflow 2.73B 口徑不同 |
| P / FCF（FY26） | 35.0x | FCF 3.51B USD |
| P / B | 13.1x | bookValue 24.995 USD/股 |

- 同業中位數（估計，非工具數據，低信心）: 硬碟 / 儲存同業 trailing P/E 約 20–25x、EV/EBITDA 約 12–16x、P/S 約 3–5x、P/FCF 約 18–22x。
- 分析師: 26 家（info 顯示 24 家）；strongBuy 5、buy 17、hold 4、sell 0，平均評等 1.5（Strong Buy）。目標價均值 569.5 USD（+73.5%）、中位數 607.5 USD、最高 900 USD、最低 300 USD（-8.6%，低於現價）。目標價分散度極大。
- 估值判讀: GAAP 基準看似低估，但正常化基準下 EV/EBITDA、P/FCF、正常化 P/E 皆處於偏高區間。估值是否合理取決於 FY27 EPS 預估 39.70 USD 能否兌現（隱含獲利為 FY26 正常化的 3–4 倍）；以 run-rate 估算則隱含獲利約為正常化的 2.3 倍。

## Key catalysts
- 最近一次財報 2026-10-22: EPS 4.64 USD，預估 4.10 USD，超預期 +13.2%；營收 4.38B USD（+55.5% YoY）。
- 下次財報 2027-01-28（yfinance 標示為估計，isEarningsDateEstimate = True）；EPS 預估 5.87 USD，較最近實際值 4.64 USD 高 26.5%。
- 過去五季 EPS 全數超預期（+7.9% 至 +13.6%，平均 +11.6%）。注意: earnings_dates 的 reported EPS 與同期 NI 和股數不一致（見紅旗），超預期幅度僅作為方向性參考。
- 股利: 季度 0.175 USD，最近除息日 2026-12-04（已過）。
- 買回加速與債務大幅去化，資本配置方向明確。
- 產業面（工具無數據，依任務背景僅作定性參考）: AI 資料中心 nearline 需求、HDD 供給紀律、Seagate 雙寡頭格局。HDD 價格與 Seagate 數據為 DATA_UNAVAILABLE，需由產業研究補充。
- 產能訊號（待確認）: 資本支出季增、股數增加，可能與擴產或其他股權事件有關。

## Metrics table
| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收（B USD） | 12.92（FY26） | +35.7% | 約 5–10%（估計） | 強於同業（估計） |
| 季度營收（B USD） | 4.38（2026-09） | +55.5% | DATA_UNAVAILABLE | 加速成長 |
| 毛利率 | 48.9%（FY26） | +10.1pp | 約 35–45%（估計） | 優 |
| 營業利益率（正常化口徑） | 35.6%（FY26） | +13.2pp | 約 15–20%（估計） | 優 |
| GAAP 淨利率 | 72.0%（FY26） | +52.5pp | 約 8–12%（估計） | 不具代表性（含 6.5B 處分利益） |
| 正常化淨利（B USD） | 3.78（FY26） | +79%（FY25 為 2.11） | DATA_UNAVAILABLE | 獲利改善，但基數低 |
| ROE（TTM，info） | 129.6% | DATA_UNAVAILABLE | 約 15–20%（估計） | 不具代表性 |
| ROIC（近似） | 34–44%（FY26） | DATA_UNAVAILABLE | 約 10–15%（估計） | 優 |
| FCF margin | 27.2%（FY26） | +13.8pp | 約 10–15%（估計） | 優 |
| FCF / 正常化 NI | 0.93（FY26） | DATA_UNAVAILABLE | 約 0.8–1.0（估計） | 健康 |
| FCF / GAAP NI | 0.38（FY26） | DATA_UNAVAILABLE | 約 0.8–1.0（估計） | 偏低（處分利益所致） |
| 流動比率 | 1.43（2026-09） | 較 FY25 的 1.08 上升 | 約 1.5–2.0（估計） | 可接受 |
| 負債 / 權益 | 0.08x（2026-09，BS） | 較 FY25 的 0.85x 下降 | 約 0.3–0.6x（估計） | 優 |
| 淨負債（B USD） | -0.52（淨現金，2026-09） | 較 FY25 的 +2.60 改善 | DATA_UNAVAILABLE | 優 |
| 現金與短期投資（B USD） | 1.31（2026-09） | 較 2025-12 的 4.04 下降 67% | DATA_UNAVAILABLE | 需關注（買回與還債所致） |
| 資本支出 / 營收 | 3.2%（FY26） | 季度資本支出 YoY +211% | 約 4–6%（估計） | 需追蹤擴產 |
| 買回（B USD） | 2.59（FY26） | FY25 為 0.15 | DATA_UNAVAILABLE | 積極，但未減股本 |
| 股本（M 股） | 374（2026-09） | +7.8% vs FY25 期末 | DATA_UNAVAILABLE | 紅旗（淨稀釋） |
| 股利殖利率 | 0.21% | DATA_UNAVAILABLE | 約 0.5–1.0%（估計） | 低，覆蓋充裕 |
| 內部人 6 個月淨交易（USD） | 賣出 22.8M，買進 0 筆 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | 偏空（方向性），絕對金額小 |
| 內部人持股 | 0.37% | DATA_UNAVAILABLE | DATA_UNAVAILABLE | 持股比例低 |
| P/E（GAAP trailing） | 11.5x | DATA_UNAVAILABLE | 約 20–25x（估計） | 看似便宜，受處分利益扭曲 |
| P/E（正常化 trailing） | 約 29x | DATA_UNAVAILABLE | 約 20–25x（估計） | 偏高 |
| P/E（forward，info） | 8.3x | DATA_UNAVAILABLE | 約 15–20x（估計） | 依賴 EPS 預估 39.70 |
| P/E（forward，run-rate） | 14.0x | DATA_UNAVAILABLE | 約 15–20x（估計） | 中性 |
| EV / EBITDA（TTM） | 約 19.4x | DATA_UNAVAILABLE | 約 12–16x（估計） | 偏高 |
| P / S（TTM） | 8.5x | DATA_UNAVAILABLE | 約 3–5x（估計） | 偏高（但毛利率為同業上緣） |
| P / FCF（TTM） | 約 28.6x | DATA_UNAVAILABLE | 約 18–22x（估計） | 偏高 |
| 股價 vs 52 週高點 | -59.0%（328.22 vs 799.87） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | 大幅回檔 |
| Beta | 2.37 | DATA_UNAVAILABLE | 約 1.0–1.5（估計） | 波動度高 |
| 分析師平均評等 | 1.5（Strong Buy，26 家） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | 共識偏多 |
| 分析師目標價均值 | 569.5 USD（+73.5%） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | 上行空間大，但分散度極高（300–900） |

## Red flags
- 盈餘品質: FY26 GAAP NI 9.30B USD 中約 6.5B 為 Jun-26 季的「Gain On Sale Of Business」（非經常性）。剔除後 Jun-26 季正常化淨利為負，但同季 EPS 3.56 USD 超預期，兩者無法調和。TTM 正常化 P/E 約 29x 與 GAAP P/E 11.5x 差距極大。
- EPS 資料不一致: info trailingEps 28.43 USD，但過去四季 reported EPS 加總僅 13.05 USD。以 NI ÷ 股數重算，僅 2026-09 季可對得上（隱含股數約 383M），其餘季度（2025-09、2025-12、2026-03、2026-06）皆無法與股數對齊。EPS 成長率與超預期幅度應作為方向性參考，不宜直接計算。
- 股本持續增加: 股數 347M（FY25）→ 361M（FY26）→ 374M（2026-09），Jun-26 與 Sep-26 兩季各增加約 13–16M 股，同期 FY26 買回 2.59B USD。淨稀釋來源（非 SBC，SBC 僅約 0.02B USD）需 10-K 確認。
- 現金快速下降: 現金與短期投資由 2025-12 的 4.04B USD 降至 2026-09 的 1.31B USD（-67%）。TTM FCF 4.29B USD 被買回、還債與股利消耗；若 FCF 轉弱，資本配置空間將收窄。
- 內部人行為: 6 個月 14 筆賣出、0 筆買進，CEO 於 2026-11-13 以約 305–312 USD 賣出 20,000 股，賣價低於 2026-08 的約 444 USD。
- 預估不一致: info forward EPS 39.70 USD（隱含 FY27 NI 約 14.9B USD，為 FY26 正常化 NI 的 3.9 倍），但最近季度 EPS 預估 5.87 USD 的 run-rate 僅 23.48 USD。預估可信度低，forward P/E 8.3x 不宜作為主要估值依據。
- 資料口徑差異: info EV 117.65B USD 與自算 122.47B USD 不符；info freeCashflow 2.73B USD 與季度加總 4.29B USD 不符；info numberOfAnalystOpinions 24 與 recommendations 26 不符。
- 資本支出跳升: 2026-09 季資本支出 YoY +211%，若為擴產則需與產能、定價紀律一併評估。
- 股價波動與回檔: Beta 2.37，52 週區間 165.47–799.87 USD，現價較 52 週高點回檔 59%，且低於 200 日均線 22.6%；分析師最低目標價 300 USD 與現價僅差 8.6%。
- 分部資訊缺口: yfinance 不提供分部資料，無法確認 residual NAND 業務規模與 SanDisk 分拆後的獨立財務基礎；FY22 及更早資料為 null，5 年 CAGR 無法計算。

## 資料缺口（DATA_UNAVAILABLE）
- 分部營收與獲利（HDD 與殘餘 NAND）: DATA_UNAVAILABLE
- FY22 及以前財務數據、5 年 CAGR: DATA_UNAVAILABLE
- 2026-09 長期債務明細: DATA_UNAVAILABLE
- 同業中位數（硬碟 / 儲存）實際數據: DATA_UNAVAILABLE（表中僅為估計，低信心）
- HDD 價格、供給紀律、Seagate 財務比較: DATA_UNAVAILABLE（工具無此來源）
- 下次配息日與金額確認: DATA_UNAVAILABLE（僅有最近季度股利 0.175 USD）
- 股本增加的原因（發行、轉換、重組）: DATA_UNAVAILABLE（需 10-K / 10-Q）
- 「Gain On Sale Of Business」的交易對象與金額明細: DATA_UNAVAILABLE（需 10-K）

FUNDAMENTALS REPORT COMPLETE
