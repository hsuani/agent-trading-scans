# Fundamentals — MOD (Modexus Solutions, Inc., 前 Modine Manufacturing) as of 2026-12-25

資料來源: `pipeline/tools/yf MOD`（cache 資料，Yahoo 即時連線被 proxy 擋下，屬正常 cache 行為）。價格為 2026-12-24 收盤（2026-12-25 美股休市）。金額單位: 年度/季度損益與現金流為 USD M，市值與 EV 為 USD B。資料中未出現晚於 2026-12-25 的資料點；唯一的前瞻日期為下次財報估計 2027-02-03。

## Executive summary
MOD 營收規模在 FY26（3 月結）跳升 23.1% 至 USD 3,181.1M，但獲利率回落（FY26 淨利率 3.8%，FY25 為 7.1%），TTM 自由現金流為負（USD -9.9M），淨負債在 2026-09-30 升至 USD 573.7M，財務體質屬中性偏弱。估值方面，當年 EPS 估算 P/E 約 47x、EV/EBITDA 28.7x，股價 52 週漲幅 +84.3%，已明顯反映成長預期；以 yfinance 數據無法取得同業中位數，估值吸引力只能以公司自身歷史與分析師目標價作相對參照。

## Revenue & profitability

**營收與成長（USD M）**
| 年度（3 月結） | 營收 | YoY | 毛利率 | 營業利益率 | 淨利率 |
|---|---|---|---|---|---|
| FY23 | 2,297.9 | n/a | 16.9% | 6.8% | 6.7% |
| FY24 | 2,407.8 | +4.8% | 21.8% | 10.5% | 6.7% |
| FY25 | 2,583.5 | +7.3% | 24.9% | 12.1% | 7.1% |
| FY26 | 3,181.1 | +23.1% | 23.0% | 11.7% | 3.8% |

- 3 年 CAGR（FY23→FY26）為 11.5%。yfinance 只提供 4 個年度點，無法計算 5 年 CAGR。
- 最新季 Q/2026-09-30 營收 USD 994.4M，YoY +34.6%（對 Q/2025-09-30 的 USD 738.9M）；TTM 營收 USD 3,627.9M。
- 成長有併購成分: FY26 購併支出 USD 182.4M（FY24 為 USD 198.2M），商譽由 FY23 的 USD 165.6M 增至 FY26 的 USD 292.1M。FY26 營收跳升中，有多少來自併購需看 10-K 分部附註，yfinance 無此數據。
- 分部結構: yfinance 無分部營收數字。longBusinessSummary 描述的業務線包括熱交換產品、Data Center 冷卻（chiller、CRAH、CDU、immersion）、Powertrain 冷卻、電池熱管理與塗層服務；各線營收占比 n/a。

**獲利能力**
- 毛利率: FY26 23.0%（FY25 24.9%）；最新季 Q/2026-09-30 為 20.7%，對比 Q/2025-09-30 的 22.3%，YoY 下滑約 1.6 個百分點。
- 營業利益率: FY26 11.7%（yfinance 的 Operating Income USD 371.0M）；最新季 10.1%（去年同季 10.9%）。注意 yfinance 另列 EBIT USD 218.1M，兩者差異來自非營業項目的歸類，本報告以 Operating Income 為準。
- 淨利率: FY26 3.8%；TTM 淨利 USD 129.8M，淨利率 3.6%（info profitMargins 0.03578）。
- 季度淨利波動大: Q/2025-12-31 GAAP 淨損 USD -47.4M，其中 Other Special Charges 為 USD 116.1M、其他非營業費用 USD -117.0M，原因在資料中未說明。Q/2026-09-30 淨利 USD 30.0M，YoY -32.4%。
- ROE 11.4%（info returnOnEquity）；以平均股東權益計算 FY26 約 11.5%，與 info 一致。
- ROIC（本報告推算）: NOPAT = Operating Income 371.0 × (1 − 有效稅率 33.9%) ≈ USD 245.3M；平均投入資本 (1,630.8 + 1,261.0)/2 = 1,445.9，ROIC ≈ 17.0%。此數為推算值，不是 yfinance 欄位。
- EBITDA: 標準化 EBITDA FY26 USD 333.1M（EBITDA 利潤率 10.5%）；info ebitda USD 493.8M（TTM）。兩者口徑不同，EV/EBITDA 以 info 為準。

## Cashflow & balance sheet

**現金流（USD M）**
| 年度 | OCF | Capex | FCF | FCF 利潤率 | FCF/NI |
|---|---|---|---|---|---|
| FY23 | 107.5 | 50.7 | 56.8 | 2.5% | 0.37 |
| FY24 | 214.6 | 87.7 | 126.9 | 5.3% | 0.79 |
| FY25 | 213.3 | 84.0 | 129.3 | 5.0% | 0.70 |
| FY26 | 248.7 | 143.3 | 105.4 | 3.3% | 0.87 |

- FY26 FCF/NI 0.87，低於 0.9 健康門檻；FY23 至 FY25 皆低於 0.9，只有 FY24 接近 0.8。
- TTM（2025-12 至 2026-09 四季加總）: OCF USD 162.5M、Capex USD 172.4M，FCF USD -9.9M，FCF/NI 為負，不符合健康門檻。
- 最新季 Q/2026-09-30 OCF 為 USD -98.5M，主要來自營運資金擴張: 應收帳款 USD 795.1M（YoY +42%）、存貨 USD 697.5M（YoY +32%）、應付帳款 USD 563.9M（YoY +42%）。

**資產負債（2026-09-30，USD M）**
- 現金 150.6；總負債（quarterly BS 口徑）724.3；長期負債 677.4；淨負債 573.7（YoY +15%，對 Sep-25 的 498.3）。
- 總負債 YoY: 724.3 對 582.1，+24.4%。
- 股東權益 1,230.8；info debtToEquity 70.0%。
- 流動比率 2.17、速動比率 1.21；營運資金 981.3（對 Sep-25 的 626.0）。
- 淨負債/EBITDA: 以 info EBITDA 493.8 計為 1.16x；以季度標準化 EBITDA TTM 357.0 計為 1.61x。
- 利息保障倍數（FY26 Operating Income / Interest Expense 31.6）為 11.7x。
- 無形資產含商譽 289.7（Sep-26）。淨 PPE 559.6。有形淨值 FY26 USD 705.4M。
- 資料不一致: info totalDebt USD 867M 與 quarterly BS 總負債 724.3M 不同，前者可能含租賃負債，本報告以 quarterly BS 為準並標註。

## Capital allocation & insider signal

**資本配置**
- Capex 自 FY23 USD 50.7M 升至 FY26 USD 143.3M；TTM Capex USD 172.4M，約為 TTM D&A USD 83.0M 的 2.1 倍，屬擴產期。
- 併購: FY26 購併 USD 182.4M，推測由債務支應（FY26 借款 USD 829.6M、還款 USD 745.9M）。
- 股東回報: 目前無股利（dividendYield 0、payoutRatio 0），股利覆蓋率 n/a。買回 FY26 USD 7.0M；TTM 買回 USD 67.0M，其中 Q/2026-06-30 單季 USD 64.6M。
- 股本: 流通股數由 FY23 的 52.1M 股增至 2026-09-30 的 53.2M 股。Q/2026-06 有買回但股數仍增，股本變動原因需看 10-Q 核對。
- SBC FY26 USD 22.1M。

**內部人交易（近 6 個月，2026-06-25 至 2026-12-25）**
- 公開市場賣出 1 筆: Brian Jon Agen（VP & Chief HR Officer）2026-09-10 賣出 4,306 股，成交價 USD 180.30，金額 USD 0.78M。
- 公開市場買進: 0 筆。
- 選擇權行權（非買賣）: CEO Neil David Brinker 2026-12-18 行權 38,652 股（履約價 USD 16.73，金額 USD 0.65M）；Brian Jon Agen 2026-09-10 行權 5,269 股（金額 USD 0.06M）。
- 授予（Stock Award）多筆，主要為 2026-05-20/26 管理層授予及 2026-08-20 董事授予，無現金流。
- 淨額: 近 6 個月賣出約 USD 0.78M，佔市值 0.006%，規模可忽略。
- 窗口外參考: 2026-06-01 至 06-18 有 5 筆大額賣出，合計約 USD 27.1M（包括 Agen 38,282 股 USD 11.3M、McGinnis 38,082 股 USD 10.9M、Ashleman 15,000 股 USD 4.3M）；2026-02 CFO Lucareli 賣出 19,595 股 USD 4.3M。這些交易在 6 個月窗口外，但仍是近期高價區的主要賣壓來源。
- 內部人持股 2.02%；CEO 在 2026-12-18 行權後數據中未見賣出。

**機構與空單**
- 機構持股 100.7%（數據超過 100%，口徑不一致，待確認），持有機構 750 家。
- 前十大: BlackRock 5.31%（持股 2.83M 股）、Vanguard Capital 4.48%、Vanguard Portfolio 4.34%、FMR 3.09%（季增 +55.8%）、Capital Research 2.89%、Paradigm 2.73%、State Street 2.28%、Fuller & Thaler 2.24%、Geode 2.15%、T. Rowe 2.07%。
- 空單: 3.32M 股，占流通股 6.35%，short ratio 1.13 日；上月為 2.44M 股，增加約 35.8%。

## Valuation

- 股價 USD 252.48（2026-12-24 收盤，前收 253.65，當日 -0.46%）；市值 USD 13.43B；EV USD 14.16B；流通股 52.1M 股、總股數 53.2M 股。
- 52 週區間 USD 87.84–323.25，股價距 52 週高點 -21.9%，距 50 日均線（160.94）+56.9%，距 200 日均線（210.94）+19.7%。
- 52 週股價漲幅 +84.3%，S&P 500 同期 +6.5%。Beta 1.805。
- P/E:
  - Trailing P/E 106.1x（GAAP TTM EPS USD 2.38）。TTM 受 Q/2025-12 一次性損失影響，失真。
  - 當年 EPS 估計 USD 5.35，P/E 47.2x。
  - Forward P/E 23.8x 來自 forwardEps USD 10.59；但下一季 EPS 一致預估 USD 1.28（見 Catalysts），年化約 USD 5.1，與 10.59 不一致，forward P/E 不採用。
  - PEG 10.15。
- P/S TTM 3.70x；P/B 10.9x（bookValue USD 23.14）。
- EV/EBITDA 28.7x（info EBITDA USD 493.8M）。
- P/FCF: TTM FCF 為負，P/FCF 不適用（n/m）；以 FY26 FCF USD 105.4M 計為 127x。
- 分析師: 6 位，目標價平均 USD 264.23、中位數 USD 267.00、最高 USD 267.35、最低 USD 250.00，評級平均 2.78（hold）。現價在目標價區間內但略低於平均目標。
- 同業中位數: yfinance 不提供，本報告 n/a，不估計。

## Key catalysts

- 下次財報: 2027-02-03（isEarningsDateEstimate = True，為估計值），對應季度 EPS 一致預估 USD 1.28（EPS 為 yfinance 的 adjusted 口徑）。
- 近期財報結果（EPS 為 adjusted 口徑，與 GAAP 淨利不同）:
  - 2026-11-03: 實際 USD 1.35 vs 預估 USD 1.52，不及 -11.4%。
  - 2026-07-29: 實際 USD 1.53 vs 預估 USD 1.27，超出 +20.0%。
  - 2026-05-26: 實際 USD 1.71 vs 預估 USD 1.55，超出 +10.0%。
  - 2026-02-04: 實際 USD 1.19 vs 預估 USD 0.99，超出 +19.7%。
  - 近 4 季有 3 次超預期，最近一季不及。
- 公司事件: 2026-12-24 更名為 Modexus Solutions, Inc.（前名 Modine Manufacturing Company，nameChangeDate 2026-12-24；longBusinessSummary 寫為 2026 年 11 月更名，兩者不一致）。
- 資料中有 lastSplitFactor 1086:1000、lastSplitDate 2026-10-02 的紀錄，yfinance 股本與價格歷史的調整需要核對，本報告不採用。
- 指引（guidance）: yfinance 不提供，n/a。
- 分部/產品動向: Data Center 相關產品線（chiller、CRAH、immersion 冷卻等）出現在業務描述與高階人員職稱（President of Data Centers）中，營收占比 n/a。

## Metrics table
單位: 營收、利潤、現金流、負債為 USD M；市值與 EV 為 USD B；比率以 % 或倍數表示。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 營收 (FY26, USD M) | 3,181.1 | +23.1% | n/a | 成長強，含併購 |
| 營收 TTM (USD M) | 3,627.9 | Q/Sep-26 +34.6% | n/a | 高速成長 |
| 毛利率 (Q/Sep-26) | 20.7% | -1.6 pp | n/a | 轉弱 |
| 營業利益率 (FY26) | 11.7% | -0.4 pp | n/a | 持平偏高 |
| 淨利率 (FY26) | 3.8% | -3.3 pp | n/a | 偏弱 |
| ROE | 11.4% | n/a | n/a | 中等 |
| ROIC (推算) | 約 17.0% | n/a | n/a | 尚可 |
| FCF (FY26, USD M) | 105.4 | -18.5% | n/a | 偏弱 |
| FCF (TTM, USD M) | -9.9 | n/a | n/a | 不合格 |
| FCF/NI (FY26) | 0.87 | 上升自 0.70 | 0.9（健康門檻） | 接近門檻 |
| 淨負債 (2026-09-30, USD M) | 573.7 | +15.1% | n/a | 上升 |
| 淨負債/EBITDA | 1.16x（info）/1.61x（標準化 TTM） | n/a | n/a | 中等 |
| 流動比率 | 2.17 | n/a | n/a | 健康 |
| 負債/股東權益 | 70.0% | n/a | n/a | 中等偏高 |
| 股息殖利率 | 0.0% | n/a | n/a | 無股利 |
| 內部人 6 個月淨買賣 | 賣出 USD 0.78M | n/a | n/a | 無顯著訊號 |
| Trailing P/E | 106.1x | n/a | n/a | 失真 |
| 當年 P/E（EPS USD 5.35） | 47.2x | n/a | n/a | 偏貴 |
| Forward P/E（數據不一致） | 23.8x | n/a | n/a | 不採用 |
| P/S TTM | 3.70x | n/a | n/a | 偏高 |
| EV/EBITDA | 28.7x | n/a | n/a | 偏貴 |
| P/FCF | n/m（TTM 為負） | n/a | n/a | 不適用 |
| 市值 (USD B) | 13.43 | n/a | n/a | 中型股 |
| 52 週股價漲幅 | +84.3% | n/a | S&P 500 +6.5% | 大幅跑贏大盤 |

## Red flags
- 估值偏高: 當年 P/E 47.2x、EV/EBITDA 28.7x、P/S 3.70x，PEG 10.15，股價 52 週漲 84%，且距 50 日均線 +56.9%。
- 自由現金流轉負: TTM FCF USD -9.9M，Q/2026-09-30 OCF USD -98.5M，FCF/NI 未達 0.9。
- 營運資金急升: 應收 +42%、存貨 +32%、應付 +42%（YoY，Sep-26），與營收 +34.6% 相比，現金回收速度下降。
- 淨負債與總負債持續上升: 淨負債 USD 573.7M（+15%），總負債 USD 724.3M（+24%），併購以債務支應。
- 毛利率與淨利率下滑: Q/2026-09-30 毛利率 20.7%（-1.6 pp）；FY26 淨利率 3.8%（FY25 為 7.1%）。
- 季度淨利異常: Q/2025-12-31 GAAP 淨損 USD -47.4M，Other Special Charges USD 116.1M，性質未說明。
- 最近一季財報不及預期: Q/2026-09 adjusted EPS USD 1.35 vs 預估 USD 1.52（-11.4%）。
- 內部人與機構: 2026-06 大額賣出 USD 27.1M（窗口外）；空單占流通股 6.35% 且月增約 36%。
- 無股利，股東回報主要靠股價，買回金額小（TTM USD 67.0M，但股數仍增加）。
- 資料品質（需人工核對，本報告未採用不一致的數字）:
  - info totalDebt USD 867M 與 quarterly BS 724.3M 不一致。
  - info EBITDA USD 493.8M 與季度標準化 EBITDA TTM USD 357.0M 不一致。
  - info freeCashflow USD -109.0M 與 OCF − Capex 推算的 USD -9.9M 不一致。
  - forwardEps USD 10.59 與下一季一致預估年化約 USD 5.1 不一致。
  - 機構持股 100.7%（超過 100%）。
  - 公司更名日期（2026-11 vs 2026-12-24）與 lastSplitFactor 紀錄（2026-10-02）需確認。
  - yfinance 即時連線失敗，數據來自 cache（fast_info cached 2026-12-25T01:50 UTC；info cached 2026-12-25T01:54 UTC）。
- 無同業中位數數據: 估值與毛利率無法與同業比較，sector median 欄位全部 n/a。

FUNDAMENTALS REPORT COMPLETE
