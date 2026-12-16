# Fundamentals — IONQ as of 2026-12-16

資料說明: Yahoo 即時連線在此環境被封鎖, 本報告資料取自 repo 快取 `prices/yf/IONQ.json` (refreshed 2026-12-16 09:43 UTC), 依指示視為有效資料。股價時間戳為 2026-12-15 收盤 (21:00 UTC)。所有資料皆早於或等於 2026-12-16, 未發現超出 as-of 日期的已實現數據; 2027-02-24 的財報日為 Yahoo 估計值 (`isEarningsDateEstimate=True`)。貨幣單位為 USD, 以 M (百萬) / B (十億) 標示。

## Executive summary
IONQ 營收在 2025 年後爆發式成長 (Q3'26 營收 173.8M, YoY +336%), 但 TTM 營業虧損約 -1,270M、TTM FCF 約 -686M, 且毛利率從 2022 年的 73.9% 壓縮至 TTM 24.1%, 財務體質屬於高度燒錢、依賴股權融資的早期階段。TTM 帳面淨利 +255M 來自非營業的證券公允價值 / 處分損益 (四季合計約 +1,254M), 不能代表本業獲利, 因此 Yahoo 給出的 trailing P/E 17.2x 不可信。估值上 P/S 36.2x、EV/Revenue 31.5x、P/B 2.44x, 以營收與帳面價值計算已屬高估, 但分析師平均目標價 53.46 (+79.6%) 與資產負債表上的淨現金 915M (Sep-26) 是多方論點的主要支撐; 整體財務健康度評級為偏弱, 估值吸引力評級為低。

## Revenue & profitability

**營收趨勢 (USD M)**

| 期間 | 營收 | 備註 |
|---|---|---|
| FY2022 | 11.1 | |
| FY2023 | 22.0 | |
| FY2024 | 43.1 | |
| FY2025 | 130.0 | YoY +201.6% |
| Q3'25 | 39.9 | |
| Q4'25 | 61.9 | |
| Q1'26 | 64.7 | |
| Q2'26 | 80.0 | |
| Q3'26 | 173.8 | YoY +335.6%, QoQ +117% |
| TTM (Q4'25–Q3'26) | 380.4 | 與 info.totalRevenue 一致 |

- 3 年 CAGR (FY2022→FY2025): 約 +127%; 2 年 CAGR (FY2023→FY2025): 約 +143%。Yahoo 未提供 2021 數據 (n/a), 無 5 年 CAGR。
- Q3'26 營收跳增 117% QoQ, 與同季 goodwill 增加約 1,036M、現金併購支出 894.4M 時間吻合, 推測部分營收來自併購, 但工具未揭露被併購對象與營收貢獻, 此點列為 DATA_UNAVAILABLE。
- 分部營收 (segment mix): DATA_UNAVAILABLE。業務摘要僅列出量子運算系統與雲端存取 (AWS Braket、Azure Quantum、Google Cloud Marketplace)、量子安全通訊與量子偵測、半導體製造服務、維修與諮詢等業務線, 但無各線營收比重。

**獲利能力**

| 指標 | FY2022 | FY2023 | FY2024 | FY2025 | TTM | Q3'26 |
|---|---|---|---|---|---|---|
| Gross margin | 73.9% | 63.2% | 52.2% | 40.4% | 24.1% | 21.9% |
| Operating margin | -772% | -717% | -539% | -488% | -334% (推算) | -249% |
| Net margin | -437% | -717% | -769% | -393% | +67% (非營業收益) | +324% (非營業收益) |

- 毛利率連續四年下滑, 成本增速快於營收: 研發成本 (R&D) FY2025 為 305.7M (占營收 235%), TTM 為 524.1M; SG&A TTM 為 580.6M, Q3'26 單季 201.8M (Q2'26 為 150.5M)。
- 營業虧損絕對金額持續擴大: 季度營業損益 Q4'25 -228.6M → Q1'26 -271.5M → Q2'26 -337.2M → Q3'26 -433.1M。營業利益率雖由 FY2022 的 -772% 改善至 FY2025 的 -488%, 但 TTM 營業虧損仍為 -1,270.4M。Yahoo info 給出 operatingMargins -306%, 與推算值 (-334%) 略有差異。
- 淨利非營業性: 季度 Gain On Sale Of Security (證券處分 / 公允價值變動) 分別為 Q4'25 +949.6M、Q1'26 +1,057.6M、Q2'26 -1,649.1M、Q3'26 +896.2M, 合計 TTM 約 +1,254M。利息收入 TTM 約 +109.5M。因此 TTM NI +255.4M 主要由 mark-to-market 損益支撐, 與本業營業虧損 -1,270M 形成對比。
- ROE 6.9% (info) 同樣受上述非營業收益影響, 不具代表性。ROA -12.0%。ROIC 以 TTM 營業利益 / (總負債 + 股東權益 − 現金) 推算約 -31%, 為估計值。

## Cashflow & balance sheet

**現金流量 (USD M)**

| 期間 | OCF | Capex | FCF | SBC |
|---|---|---|---|---|
| FY2025 | -283.2 | -16.4 | -299.6 | 312.0 |
| Q4'25 | -74.5 | -5.8 | -80.3 | 106.7 |
| Q1'26 | -151.0 | -8.4 | -159.4 | 128.5 |
| Q2'26 | -103.8 | -10.2 | -114.0 | 141.8 |
| Q3'26 | -315.5 | -16.3 | -331.9 | 146.9 |
| TTM | -644.8 | -40.7 | -685.6 | 523.9 |

- FCF margin: FY2025 -230%, TTM -180%。FCF / NI 比率: n/m (兩者皆為負, 或 NI 來自非營業收益, 比率無意義)。健康標準 (>0.9) 不適用, 現金品質判定為差。
- SBC 規模極大: TTM SBC 523.9M, 為 TTM 營收的 138%; 扣除 SBC 後的經營現金消耗實際更高。
- 資本支出溫和: FY2025 Capex 16.4M (占營收 12.6%); TTM 40.7M, Q3'26 單季 16.3M, 較 Q3'25 的 4.1M 大增。
- Yahoo info.freeCashflow 為 -120.7M, 與季度 FCF 加總 -685.6M 不一致, 本報告採用季度現金流量表數據 (見資料品質)。

**資產負債表 (Sep 30, 2026, USD M)**

| 項目 | Sep-26 | Dec-25 | 變化 |
|---|---|---|---|
| Cash + short-term investments | 1,069.5 | 2,392.2 | -1,322.7 |
| 其中: cash and equivalents | 209.5 | 1,030.9 | |
| Total debt (含租賃負債 88.6) | 154.3 | 30.0 | +124.3 |
| Net cash (cash+STI − debt) | 915.2 | 2,362.2 | -1,447.0 |
| Total assets | 7,853.0 | 6,570.4 | +1,282.6 |
| Goodwill | 3,222.1 | 1,963.6 | +1,258.5 |
| Investments and advances | 842.6 | 944.6 | |
| Total liabilities | 2,828.5 | 2,756.7 | |
| Stockholders' equity | 4,990.4 | 3,799.5 | +1,190.9 |
| Tangible equity (equity − goodwill) | 1,768.3 | 1,835.9 | |
| Current assets / current liabilities | 1,538.1 / 363.0 | 2,586.4 / 166.8 | |

- Current ratio 4.24x (info 4.237, 與推算一致); quick ratio 3.60x (info)。流動性仍佳, 但 Dec-25 為 15.5x, 比率明顯下降。
- Debt / Equity 約 3.1% (info debtToEquity 3.07, 為百分比單位)。負債水準仍低, 但 Total debt 自 Dec-25 的 30.0M 增至 154.3M。
- Goodwill 占總資產 41%、占股東權益 65%; 有形權益 (tangible equity) 僅 1,768.3M, 每股約 4.32 (以 Sep-26 股數 408.9M 計)。若未來併購商譽減損, 會直接侵蝕權益。
- **現金跑道 (runway)**: 以 Q3'26 單季 FCF -331.9M 年化 (-1,327.6M) 計算, 現有 cash+STI 1,069.5M 約可支撐 9.7 個月; 以 TTM FCF -685.6M 計算約 18.7 個月。此為依工具數據的推算, 不含 Investments and advances 842.6M (流動性與估值不確定) 與後續融資。

## Capital allocation & insider signal

**資本配置**
- 股利: 無 (dividendYield 0.0, payoutRatio 0.0)。
- 買回: 現金流量表無 repurchase 項目, 無買回。
- 股權融資 (主要資金來源): FY2025 Issuance Of Capital Stock 3,312.5M (H2'25: Q3 1,000.0M、Q4 1,954.3M; H1'25 推算約 358M)。2026 Q1–Q3 季度現金股權募資皆為 0.0。
- 股本稀釋: 股數 Dec-24 221.9M → Dec-25 362.6M (+63%); Sep-25 325.3M → Sep-26 408.9M (+25.7%); Yahoo 最新 sharesOutstanding 462.9M (比 Sep-26 多約 13%, 來源與日期不明)。2026 年的股數增加未見現金募資, 推測與股權形式的併購對價有關, 但工具未確認 (DATA_UNAVAILABLE)。
- 併購: 2026 Q3 Purchase of business -894.4M, Q1 -33.3M, Q2 +1.5M。併購對象未揭露。

**內部人交易 (Insider, 2026-06-16 至 2026-12-16)**
- 公開市場買進: 0 筆。
- 公開市場賣出 (4 筆, 皆為董事): Toledano 2026-06-18 2,757 股 @55.01 ($151.7K); Raymond 2026-06-18 3,815 股 @55.01 ($209.9K); Chou 2026-06-18 2,757 股 @55.02 ($151.7K); Raymond 2026-09-10 2,407 股 @37.21 ($89.6K)。合計約 $602.8K, 約為市值 13.78B 的 0.004%, 規模微小。
- 股票獎勵 (grant, 價格 0): CFO Gary Merrill 2026-12-03 獲配 798,258 股 (以現價 29.76 估算約 $23.8M 的授予價值, 非市場交易); 數名董事於 2026-06-17 與 2026-08-24 獲配 4,526 / 5,540 股。
- 內部人持股僅 0.79% (heldPercentInsiders)。
- 背景: 2025 年中有大額出售, Chapman (Officer and Director) 2025-06-17 / 06-20 兩筆合計約 $230.7M, CEO De Masi 2025-06-11 約 $104.8M (超出本次 6 個月視窗)。整體來看, 過去一年內部人以出售為主, 近六個月出售規模已大幅收斂。
- 另一方面, 2025-03-12 Scannell 與 2026-02-27 Teuber 有小額公開市場買進 (分別約 $2.0M、$115K), 信號混合。

**機構持股與空頭**
- 機構持股 41.5% (1,015 家機構)。前三大: Morgan Stanley 5.98% (Sep-26 季減 1.6%)、BlackRock 4.39% (減 9.2%)、Vanguard Capital Management 4.15% (增 15.1%)。
- 空頭: Short interest 59.2M 股, 占流通股 12.85%, 較前月 50.6M 增加約 17% (資料日期 2026-11-30); short ratio 2.45 日。

## Valuation

**估值倍數 (價格 29.76, 市值 13.78B, 時間 2026-12-15 收盤)**

- P/S (TTM) 36.2x; EV/Revenue (TTM) 31.5x (info EV 11.99B)。
- EV/EBITDA: n/m (EBITDA TTM 約 -914.6M, 負值)。
- P/FCF: n/m (FCF 為負)。
- P/B 2.44x (BVPS 12.20)。
- Trailing P/E: Yahoo 顯示 17.2x, 但其 trailingEps 1.73 與季度報告 EPS 加總 (1.93 − 0.34 − 5.08 + 1.35 = −2.14) 不一致, 且 TTM 淨利 255.4M / 股數 (約 365M 平均) 約 0.70/股, 故不採用。以市值 / TTM 淨利計算為 54.0x, 此數字同樣含非營業收益, 僅作參考。
- Forward P/E: n/m (forward EPS -1.42; FY2026 一致預期 EPS -1.31)。
- Sector median (估計, 工具未提供): 大型科技硬體 P/S 約 4–8x、P/B 約 3–5x、EV/EBITDA 多為正值中位數。IONQ 在 P/S 與 EV/Revenue 上遠高於此估計區間, 但量子運算為早期高成長賽道, 純量子標的通常以營收倍數估值, 此比較僅供參考。

**分析師觀點 (15 家)**
- 評等: strongBuy 1 / buy 12 / hold 2 / sell 0 / strongSell 0; mean rating 1.3 (Strong Buy)。近四個月評等結構穩定。
- 目標價: 平均 53.46 (+79.6% vs 29.76)、中位數 50.0、最高 70.0、最低 40.0。
- 價格位置: 52 週高 73.65 / 低 20.28; 52 週漲跌 -42.8% (S&P 500 同期 +2.7%); 現價低於 50 日均線 30.87 與 200 日均線 40.48。Beta 3.42。

## Key catalysts
- **已發生**: 2026-11-05 Q3'26 財報: EPS 1.35 vs 預期 -0.77 (帳面 beat 來自非營業收益), 營收 173.8M (YoY +336%)。
- **下次財報**: 2027-02-24 (Yahoo 估計值, 尚未確認), 一致預期 EPS -0.82。
- **公司指引 (guidance)**: DATA_UNAVAILABLE。工具未提供管理層營收或獲利指引。
- **併購整合**: Q3'26 併購支出 894.4M、商譽由 2,186.0M 增至 3,222.1M, 後續營收與商譽減損表現為觀察重點。
- **證券投資損益**: Investments and advances 842.6M 的公允價值變動會持續造成 GAAP EPS 波動 (Q2'26 單季 -1,649M, Q3'26 單季 +896M)。
- **融資事件**: 現金跑道約 10–19 個月, 後續股權或債務融資 (Dec-25 至 Sep-26 負債已增至 154.3M) 為可預期的事件。
- **內部人**: CFO 798,258 股授予 (2026-12-03) 已完成; 六個月內無公開市場買進。

## Red flags
- 營業虧損擴大: TTM 營業虧損 -1,270.4M, Q3'26 單季 -433.1M, 較 Q4'25 的 -228.6M 增加約 90%。
- 毛利率下滑: 由 FY2022 73.9% 降至 TTM 24.1%, Q3'26 為 21.9%, 規模化後毛利未改善。
- 帳面獲利失真: TTM 淨利 +255.4M 完全來自非營業證券損益 (TTM 約 +1,254M), 本業 FCF 為 -685.6M。Yahoo trailing P/E 17.2x 與 trailingEps 1.73 不可信。
- 現金跑道短: 以 Q3 燒錢速度推算約 9.7 個月, 後續高機率需要股權或債務融資。
- 股本稀釋: 2025 年股數增加 63%, 2026 年 9 個月再增 25.7%, 現金股權募資 2026 年為 0, 但股數仍大增, 來源待釐清。
- 商譽與權益集中: Goodwill 3,222.1M 占權益 65%, 有形權益僅 1,768.3M; 併購後的減損風險高。
- SBC 過高: TTM SBC 523.9M, 占營收 138%, 實質股東稀釋與經營成本被低估 (以 GAAP 計)。
- 負債增加: Total debt 由 Dec-25 的 30.0M 增至 Sep-26 的 154.3M (含租賃負債 88.6M), 雖占權益仍低, 但方向為上升。
- 估值極高: P/S 36.2x、EV/Revenue 31.5x, 相對於 TTM FCF 為負, 估值依賴未來成長兌現。
- 波動與空頭: Beta 3.42、52 週跌 42.8%、short interest 占流通股 12.85% 且月增約 17%。
- 內部人: 2025 年中大額出售 (CEO、Chapman 合計數億美元), 近六個月規模雖小但仍無公開市場買進。

## 資料品質與缺口 (Data quality)
1. info.freeCashflow (-120.7M) 與季度 FCF 加總 (-685.6M) 不一致, 本報告採用現金流量表數據。
2. info.trailingEps (1.73) 與季度 EPS 加總 (-2.14) 及淨利 / 股數推算 (約 0.70) 不一致, trailing P/E 不採用。
3. earnings_dates 中 Q1'26 (2026-05-06) Reported EPS -0.34, 但季度 Net Income 為 +805.4M, 符號不一致, 來源未明。
4. info.enterpriseValue (11,988.9M) 與推算 EV (市值 13,775.4 − 現金 1,069.5 + 負債 154.3 = 12,860.2M) 相差約 871M, 可能與 Investments and advances 的處理有關。
5. Shares: info sharesOutstanding 462.9M 與 Sep-26 資產負債表股數 408.9M 不同, 市值與 BVPS 計算採用各自來源。
6. info.operatingMargins (-306%) 與推算 (-334%) 不同, 本報告兩者並列。
7. info.debtToEquity (3.07) 為百分比單位, 應解讀為 3.1%。
8. Q4'25 Capex: 現金流量表 Capital Expenditure -5.8M vs PPE 行 -8.8M, 採用 Capital Expenditure 行。
9. 分部營收、公司指引、併購對象與併購營收貢獻: DATA_UNAVAILABLE。
10. 行業中位數為估計值, 工具未提供 sector median。

## Metrics table

金額單位: USD (M = 百萬, B = 十億); 百分比為占營收或市值之比例。Sector median 為估計值, 非工具數據。

| Metric | Latest | YoY / 趨勢 | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| Revenue TTM (USD M) | 380.4 | Q3'26 YoY +335.6%; FY25 YoY +201.6% | n/a | 高速成長, 基數小 |
| Gross margin | TTM 24.1%; Q3'26 21.9% | FY25 40.4% → TTM 24.1%, 持續下滑 | 35–45% | 弱 |
| Operating margin | TTM -334% (推算); Q3'26 -249% | FY25 -488%, 改善但絕對虧損擴大 | 10–20% | 極弱 |
| Net margin | TTM +67% (非營業) | 不具代表性 | ~10% | 誤導 |
| ROE | 6.9% (info) | ROA -12.0% | ~15% | 不可靠 |
| ROIC (推算) | 約 -31% | n/a | ~10% | 負 |
| Operating cash flow TTM (USD M) | -644.8 | FY25 -283.2 | 正 | 差 |
| FCF TTM (USD M) | -685.6 | FY25 -299.6 | 正 | 差 |
| FCF margin | TTM -180% | FY25 -230% | 10–15% | 差 |
| FCF / NI | n/m | n/m | >0.9 | 無法判讀 |
| SBC TTM (USD M) | 523.9 (占營收 138%) | FY25 312.0 (占營收 240%) | 約 10% 營收 | 極高 |
| Net cash (USD M) | 915.2 (Sep-26) | Dec-25 2,362.2, 下降 61% | n/a | 仍有淨現金但消耗快 |
| Cash runway (推算) | 約 9.7 個月 (Q3 年化) / 18.7 個月 (TTM) | n/a | n/a | 短, 融資壓力高 |
| Current ratio | 4.24x | Dec-25 15.5x | ~2x | 佳, 但快速下降 |
| Debt / Equity | 3.1% | Dec-25 0.8% | ~50% | 低 |
| Goodwill / Equity | 65% | Dec-25 52% | n/a | 偏高, 減損風險 |
| Capex TTM (USD M) | 40.7 | Q3'26 16.3 vs Q3'25 4.1 (+298%) | n/a | 增加中 |
| Share count (M) | 408.9 (Sep-26) | Sep-25→Sep-26 +25.7%; Dec-24→Dec-25 +63% | n/a | 稀釋嚴重 |
| Dividend / Buyback | 無 / 無 | n/a | n/a | 不適用 |
| Insider net (6M, open market) | 賣出約 $602.8K, 買進 0 | 2025 H1 大額賣出 | n/a | 中性偏弱, 規模小 |
| Insider ownership | 0.79% | n/a | n/a | 低 |
| Institutional ownership | 41.5% | n/a | n/a | 中性 |
| Short interest (% float) | 12.85% | 較前月 +17% | n/a | 偏高 |
| P/S (TTM) | 36.2x | n/a | 4–8x | 極貴 |
| EV/Revenue (TTM) | 31.5x | n/a | n/a | 極貴 |
| EV/EBITDA | n/m (EBITDA 為負) | n/a | 正值中位數 | 無法評估 |
| P/FCF | n/m (FCF 為負) | n/a | n/a | 無法評估 |
| P/B | 2.44x | n/a | 3–5x | 中性 |
| Trailing P/E | 17.2x (Yahoo, 不可信) / 54.0x (市值 / TTM NI) | n/a | n/a | 不可用 |
| Forward P/E | n/m (EPS -1.42) | n/a | n/a | 無法評估 |
| Analyst mean target | 53.46 (+79.6%) | 15 家, Strong Buy 1.3 | n/a | 分析師偏多 |
| Beta | 3.42 | n/a | ~1.0 | 波動極高 |
| 52W change | -42.8% | S&P 500 +2.7% | n/a | 弱勢 |

FUNDAMENTALS REPORT COMPLETE
