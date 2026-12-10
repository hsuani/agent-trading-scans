# Fundamentals — SYM as of 2026-12-11

資料來源：`pipeline/tools/yf SYM` 各子命令（快取模式，`source: cache`，cnyes 報價快取時間 2026-12-10T09:59Z）。未找到 WebSearch 工具，新聞與公司指引（guidance）未取得，列為資料缺口。金額：USD 以 B/M 表示。

## Executive summary
Symbotic 已由虧損轉為微利（TTM 淨利率約 1.0%，FQ3 FY26 單季 GAAP 淨利 11.7M），帳上淨現金約 20.2 億 USD（約佔市值 43%），財務體質短期無償債壓力，但獲利品質薄弱、FCF 波動大，且 2022–2025 股本膨脹約 95%。估值上，forward P/E 32.8x、EV/EBITDA 約 17–20x 偏高，P/FCF 約 11x 與 P/S 約 1.7x 則相對低，綜合判讀為「現金支撐、獲利未證明」，估值吸引力取決於後續營運槓桿能否兌現。

## Revenue & profitability
- **營收趨勢**：FY25（9/30 結束）營收 22.47 億 USD，YoY +25.7%；FY24 為 17.88 億（+51.9%）；FY22–FY25 三年 CAGR 約 55.9%（593.3M → 2,246.9M）。TTM 營收 28.05 億（info.totalRevenue）。
- **季度動能**：FQ3 FY26（2026-06-30）營收 720.8M，YoY +21.7%（vs 592.1M）；FQ2 676.5M；FQ1 630.0M；FQ4 FY25 618.5M。以 TTM 反推，FQ4 FY26 約 777.6M（QoQ +7.9%，屬推算值，快取中無 2026-09-30 季度損益表）。
- **業務結構**：info.longBusinessSummary 僅描述為倉儲自動化（棧板、箱件、單品處理），服務食品飲料、零售超市、醫療、服飾、CPG 等客戶；工具未提供分部營收，無法量化 segment mix。依 inst_holders，Walmart 持股 11.47%（15.0M 股），為重要關係人，客戶集中度需後續確認。
- **毛利率**：FY22 16.8%、FY23 16.1%、FY24 13.7%、FY25 18.8%；FQ3 FY26 22.3%（FQ3 FY25 為 18.9%），TTM 22.1%（info.grossMargins）。毛利率連續改善。
- **營業利益率**：FY25 -4.1%（-92.1M）；FQ3 FY26 4.6%（32.9M），FQ2 0.9%，FQ1 1.5%；TTM 4.1%。已轉正但尚未穩定。
- **淨利率**：FY25 歸屬母公司淨利 -16.9M（-0.75%）；FQ3 FY26 +11.7M（1.6%）；TTM 0.98%（info.profitMargins），對應 TTM NI 約 27.6M。
- **ROE / ROIC**：info.returnOnEquity 15.5%，但以 TTM 淨利 27.6M ÷ 母公司股東權益 708.8M（2026-06-30）僅約 3.9%，兩者不一致，採保守值。ROIC 因公司持有大量現金、投入資本定義模糊，工具無直接數值，本報告不計算（n/a）。
- **費用結構**：FY25 R&D 216.0M（9.6% 營收）、SG&A 298.7M（13.3%）；FQ3 FY26 R&D 43.8M（6.1%）、SG&A 84.2M（11.7%），費用率較 FQ3 FY25（R&D 8.4%、SG&A 12.1%）下降，為營運槓桿證據之一。

## Cashflow & balance sheet
- **經營現金流**：FY25 OCF 866.9M，FY24 為 -58.1M，FY23 230.8M，FY22 -148.2M，波動極大。FQ1 FY26 191.5M、FQ2 261.3M、FQ3 -147.3M，FQ3 單季轉負。
- **自由現金流**：FY25 FCF 787.9M（FCF margin 35.1%），但 FY24 -102.5M、FY22 -166.2M，屬於不可視為穩定的水準。TTM FCF 416.9M（14.9% of TTM 營收），FQ3 FY26 單季 FCF -164.6M。
- **FCF / NI**：FY25 因母公司淨利為負，比率 n/m；TTM 為 416.9 ÷ 27.6 ≈ 15x，因分母過小，同樣 n/m。結論是現金流與會計獲利脫鉤，不宜以此比率判斷現金流品質，需以 OCF 與 SBC 一併判讀（FY25 SBC 183.9M，已超過 FY25 絕對淨利）。
- **現金與負債**：最新現金 2,048.3M、總負債（totalDebt）24.0M（info，對應最新季度，快取中 FQ4 FY26 資產負債表明細缺失）。FQ3 FY26 現金 1,746.4M（FQ3 FY25 為 777.6M，+124.6%）。淨現金 ≈ 2,024.3M，約佔市值 43%。
- **流動性**：Current ratio 1.3（info）；FQ3 FY26 流動資產 2,857.8M ÷ 流動負債 2,147.1M = 1.33，與 info 一致。
- **權益與負債結構**：FQ3 FY26 母公司股東權益 708.8M（FQ3 FY25 為 210.8M）；非控制權益（Minority Interest）425.2M；含 NCI 總權益 1,134.0M。總負債 2,390.2M（母公司權益倍數 3.37x），但主要為營運性負債（遞延收入、客戶相關），有息負債比重極低（24.0M ÷ 708.8M ≈ 3.4%）。
- **資料不一致**：info.debtToEquity 為 194.5%，與有息負債口徑（約 3%）及總負債口徑（約 337%）皆不吻合，無法確認其定義，本報告不採用。

## Capital allocation & insider signal
- **資本支出**：FY22 17.9M（3.0% 營收），FY23 21.3M，FY24 44.4M，FY25 79.0M（3.5% 營收）。FQ1–FQ3 FY26 合計約 62.8M。
- **併購**：FY25 收購支出（Purchase of Business）141.8M，同年另有 129.9M 投資性淨買入。
- **股本與稀釋**：股數 FY22 57.7M → FY23 82.1M → FY24 104.7M → FY25 112.6M → info 最新 130.8M。FY22–FY25 增加約 95%（年化約 24.9%）。現金流量表顯示 FY22 股票發行 384.7M、FY24 發行 258.0M，屬明顯資金募集型擴張。
- **股利與回購**：dividendYield 0；快取中未見回購（Repurchase）紀錄。無股利、無回購。
- **SBC**：FY25 183.9M（8.2% 營收），FY24 112.2M，FY23 154.2M。SBC 為股東真實成本，佔營收比重高。
- **內部人交易（6 個月窗口 2026-06-10 至 2026-12-10）**：共 36 筆，其中 23 筆明確為 "Sale"，合計 6.09M USD、150,498 股；0 筆公開市場買進。賣出金額前列：Kuffner 1.80M、Martins（CFO）1.40M、Boyd 0.97M、Alexander 0.72M、Krasnow 0.60M。其餘 13 筆為無文字說明之交易（多為授予/轉換類，工具未分類），不計入。對市值 4.65B 之比例約 0.13%，規模小。另 SOFTBANK GROUP CORP 之大額賣出（合計約 4.68 億 USD）均在 6 個月窗口之前，不列入本期信號。
- **股東結構**：insidersPercentHeld 13.6%；institutionsPercentHeld 81.7%（552 家）；SoftBank 持股 30.45%（39.8M 股，2026-09-30）為最大股東，屬潛在籌碼壓力來源；Walmart 11.47%；Baillie Gifford 9.32%。

## Valuation
以 yfinance 價格 35.59 與 sharesOutstanding 130.79M 直接計算，市值約 4.65B USD。info.marketCap（21.58B）與此不一致，且 info.priceToSalesTrailing12Months（7.69x）由其推算，已棄用；P/S 以 1.66x 為準。
- **P/E**：trailing 169.5x（EPS 0.21，n/m）；forward 32.8x（forwardEps 1.086）。
- **EV/EBITDA**：TTM EBITDA 156.0M。以本報告淨現金推算 EV ≈ 2.63B，約 16.9x；yfinance 之 EV 3.13B，約 20.1x。以 17–20x 為範圍。
- **P/FCF**：TTM FCF 416.9M，約 11.2x。
- **P/S**：約 1.66x（TTM 營收 2.80B）。
- **P/B**：6.31x（info.priceToBook，與 35.59 ÷ 5.636 一致）。
- **股價位置**：現價 35.59，前收 36.55，50 日均線 38.66，200 日均線 45.32，52 週區間 30.33–73.97。股價低於兩條均線，距 52 週高點約 -52%。
- **分析師**：目標均價 56.59（較現價 +59%），區間 33–87，16 位分析師，推薦 buy。
- **同業中位數（估計，非工具輸出）**：工業機械（specialty industrial machinery）forward P/E 約 25–30x、EV/EBITDA 約 15x、P/S 約 2x、P/FCF 約 20x。SYM 在 forward P/E 與 EV/EBITDA 偏高，在 P/S 與 P/FCF 偏低。
- **估值判讀**：以 forward EPS 估值偏貴，以營收與 FCF 估值偏便宜，結果高度取決於獲利能否從 TTM 1.0% 淨利率繼續擴張。

## Key catalysts
- **最近一次財報**：2026-11-23，EPS 0.17，優於預期 0.16（+8.3%）。前幾季 surprise 皆為大幅正向（2026-08-05 +220.6%、2026-05-06 +294.1%、2026-02-04 +364.2%）。需注意 yfinance 之 Reported EPS 與 GAAP 數字口徑不同（例如 FQ3 FY26 GAAP NI 11.7M，換算約 0.09/股，與 0.41 不符），應視為調整後 EPS。
- **下次財報**：2027-02-01（yfinance 日期，EPS 預估 0.17）。
- **公司指引（guidance）**：工具未提供，且本環境無新聞搜尋，指引與近期新聞為資料缺口。
- **潛在催化劑（待確認）**：FQ4 FY26 營收（推算約 777.6M）是否延續 QoQ 成長；毛利率能否維持 22% 以上；FCF 是否在 FQ4 回正；SoftBank 持股之後續動向。

## Metrics table
單位：USD（B/M）。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 股價 (USD) | 35.59 | 52w 區間 30.33–73.97 | n/a | 低於 200 日均線（45.32） |
| 市值（price × shares，推算） | 4.65B | n/a | n/a | info.marketCap 21.58B 不一致，已棄用 |
| 營收 TTM (B) | 2.80B | +25.7%（FY25） | 估計 YoY 約 5–10% | 高成長 |
| 營收 FQ3 FY26 (M) | 720.8M | +21.7% | n/a | 維持成長 |
| 毛利率 TTM | 22.1% | FY25 18.8% → TTM 22.1%，+3.3pp | 估計 25–35% | 偏低，持續改善 |
| 營業利益率 TTM | 4.1% | FY25 -4.1%，+8.2pp | 估計 8–12% | 剛轉正，偏低 |
| 淨利率 TTM | 0.98% | FY25 -0.75% | 估計 5–8% | 薄弱 |
| ROE | 15.5%（yf）/ 約 3.9%（推算） | n/a | 估計 10–15% | 口徑不一致，偏弱 |
| FCF TTM (M) | 416.9M | FY25 787.9M → TTM 416.9M | n/a | 波動大 |
| FCF margin TTM | 14.9% | FY25 35.1% | 估計 8–12% | 高但不穩定 |
| FCF / NI | n/m | n/m | n/a | 無法判讀 |
| 淨現金 (B) | 2.02B | 現金 FQ3 FY25 0.78B → FQ3 FY26 1.75B | n/a | 強，佔市值 43% |
| 流動比率 | 1.33（FQ3 FY26） | n/a | 估計 2.0 | 偏低，但有息負債極低 |
| 有息負債 / 母公司權益 | 約 3.4%（推算） | n/a | 估計 30–50% | 極低 |
| 股數 (M) | 130.8M（info） | FY25 +7.6%；FY22→FY25 +95% | n/a | 高稀釋 |
| SBC / 營收 | 8.2%（FY25） | FY24 5.5% | 估計 3–5% | 偏高 |
| Capex / 營收 | 3.5%（FY25） | FY24 2.5% | 估計 2–4% | 正常 |
| Forward P/E | 32.8x | n/a | 估計 25–30x | 偏貴 |
| Trailing P/E | 169.5x | n/a | 估計 25–35x | n/m |
| EV/EBITDA | 16.9x–20.1x | n/a | 估計 15x | 偏貴 |
| P/FCF | 11.2x | n/a | 估計 20x | 便宜 |
| P/S | 1.66x | n/a | 估計 2x | 中性偏低 |
| P/B | 6.31x | n/a | 估計 2–3x | 偏貴（權益基數小） |
| 內部人 6 個月淨買賣 | 淨賣 6.09M USD，0 筆買進 | 佔市值 0.13% | n/a | 賣出為主，規模小 |
| 股利殖利率 | 0% | n/a | 估計 1–2% | 無股利 |

## Red flags
- 獲利品質弱：TTM 淨利率 0.98%，FY25 仍為淨虧損，FQ3 FY26 淨利主要來自營業利益由負轉正，持續性未證明。
- 現金流不穩：FY22、FY24 為負 FCF，FQ3 FY26 單季 OCF -147.3M，FY25 正 FCF 與 FY24 -102.5M 落差過大，無法外推。
- 股本稀釋：FY22–FY25 股數 +95%，FY23–FY24 大規模股票發行，SBC 達營收 8.2%，SBC 超過 FY25 絕對淨利。
- 大股東：SoftBank 持股 30.45%，歷史上有大額賣出（約 4.68 億 USD，窗口外），潛在供給壓力。
- 客戶集中：Walmart 持股 11.47%，屬重要關係人，營收集中度未能由工具量化。
- 資料可靠性：info.marketCap（21.58B）、priceToSalesTrailing（7.69x）、debtToEquity（194.5%）、returnOnEquity（15.5%）彼此互不一致，本報告已各自以原始數字重算並標註；EPS 口徑（調整後 vs GAAP）亦不同。
- 資料缺口：FQ4 FY26（2026-09-30）損益與資產負債表明細缺失，guidance 與新聞未取得，同業中位數為估計。
- 股價動能：現價低於 50 日與 200 日均線，距 52 週高點 -52%；beta 2.03，波動度高。
- 資料時效：本次資料最新至 2026-11-24（內部人交易）與 2026-11-23（財報），均早於 2026-12-11，未見 post-date 資料。

FUNDAMENTALS REPORT COMPLETE
