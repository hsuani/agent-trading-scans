# Fundamentals — UUP as of 2026-12-19

本報告分析標的為 UUP（Invesco DB US Dollar Index Bullish Fund），屬 ETF 而非營運公司，因此略過營收、獲利率與資產負債表分析。分析基準日 2026-12-19；工具資料之報價時間為 2026-12-17 收盤（regularMarketTime 對應 2026-12-17 16:00 EST），快取寫入時間為 2026-12-18 UTC，皆早於 as-of 日，無資料落在分析日之後。

## Executive summary
UUP 為追蹤美元指數（DX 期貨籃）多頭的被動式商品 ETF，淨資產約 4.86 億美元（486.07M USD），費用率 0.75%，且 NAV 與市價幾乎貼合（折溢價約 -0.03%）。基金本身無獲利與估值概念，「估值吸引力」在此指的是美元指數本身的位置：價格位於 52 週區間上緣（52 週高點 30.53，距高點僅 -0.6%），YTD 報酬 +10.16%。本報告不含基金申購贖回與持倉明細的即時數據（工具未提供），相關項目均標示 DATA_UNAVAILABLE。

## Revenue & profitability
- 不適用：UUP 為 ETF，無營收、毛利、營業利益或淨利之概念。
- 替代指標：threeYearAverageReturn 為 0.0643、fiveYearAverageReturn 為 0.0658。欄位單位未明確標示（與 ytdReturn 之百分比單位不同，可能為小數形式），故無法確定為 6.4% 或 0.06%，本報告不下數值結論，標示為單位待核實。
- 近三個月 NAV 報酬 +6.08%（trailingThreeMonthNavReturns 6.08324），YTD 報酬 +10.16%（ytdReturn 10.15885）。

## Cashflow & balance sheet
- 不適用：ETF 無現金流量表與資產負債表。
- 基金規模：totalAssets / netAssets = 486,067,616 USD（約 486.07M USD）。
- 股息：yfinance 欄位顯示 yield 0.0311（3.11%）與 dividendYield 3.11，但 trailingAnnualDividendRate 與 trailingAnnualDividendYield 皆為 0.0。兩者互相矛盾，且 UUP 持有的是期貨部位，配息來源多為 T-bill 利息與期貨報酬之分配，此處無法確認，標示為資料不一致。

## Capital allocation & insider signal
- 申購贖回與基金規模變化：工具僅提供單一時點的 totalAssets，無歷史序列，AUM 趨勢無法計算 → DATA_UNAVAILABLE。
- 近期資金流向（fund flows）：工具無此欄位 → DATA_UNAVAILABLE。
- 持倉組成（holdings）：工具無 ETF 持倉端點；依標的設計（DX 期貨籃）之結構性描述，指數由六種成分貨幣相對美元之 DX 期貨構成，歐元占比最重。具體當前權重未由工具取得，若需引用請另行核實 → 不列入數值。
- 內部人交易（insider）：ETF 無內部人，工具回傳空陣列，不適用。
- 機構持股（major_holders / inst_holders）：工具回傳空陣列 → DATA_UNAVAILABLE。
- 費用率：netExpenseRatio 0.75%（年化，由基金收取）。

## Valuation
- 本基金無 P/E、EV/EBITDA、P/FCF 或 P/S 概念，相關倍數不適用。
- 價格與 NAV 關係：navPrice 30.35，regularMarketPrice / 最新價 30.34（快取值 cnyes feed），折溢價 = 30.34 / 30.35 - 1 ≈ -0.03%，屬合理範圍。若以盤中買賣報價中價 (30.34 + 30.40) / 2 = 30.37 計算，相對 NAV 約 +0.07%。注意 navPrice 為前一交易日 NAV，與即時報價存在時間差。
- 價格位階：現價 30.34；50 日均線 29.45（現價高於 +3.0%）；200 日均線 28.36（現價高於 +7.0%）；52 週區間 26.40–30.53，現價位於區間約 95% 位置；歷史最高 30.76、最低 20.84。
- 波動：當日高低區間 30.33–30.46；10 日平均量 2,766,090，3 個月平均量 1,929,288。
- beta3Year 回傳 -13.21，與一般貨幣類 ETF 之 beta 應接近 0 的特性明顯不符，判斷為資料異常，不採用。

## Key catalysts
- 本基金無財報，不適用財報日（earnings_dates 工具呼叫失敗，回傳 ConnectionError）→ DATA_UNAVAILABLE。
- 實際驅動因子為美元指數本身：美國與主要經濟體利率預期、Fed 政策路徑、歐元區與日圓等成分貨幣之政策事件與經濟數據。以上屬宏觀事件，工具未提供其時程，本報告不列具體日期。
- 基金層面事件：年度配息（yield 欄位顯示約 3.11%，時點未確認）、可能之規模變化，皆無可驗證時程。

## Metrics table
單位：AUM 以 M USD 表示；價格以 USD 表示；比率以 % 表示。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 基金規模 totalAssets (M USD) | 486.07 | DATA_UNAVAILABLE（無歷史序列） | n/a | 中小型，流動性尚可 |
| 費用率 netExpenseRatio (%) | 0.75 | n/a | 約 0.5–0.9（指數型商品估計） | 中性，略高於大型指數 ETF |
| 最新價 / 市價 (USD) | 30.34 | n/a | n/a | 接近 NAV |
| NAV (USD) | 30.35 | n/a | n/a | 與市價貼合 |
| 折溢價 (%) | -0.03 | n/a | 0 附近 | 合理 |
| 52 週位置 (%) | 約 95（區間 26.40–30.53） | n/a | n/a | 接近年高 |
| 現價 vs 50 日均線 (%) | +3.0 | n/a | n/a | 短期趨勢偏強 |
| 現價 vs 200 日均線 (%) | +7.0 | n/a | n/a | 長期趨勢偏強 |
| YTD 報酬 (%) | +10.16 | n/a | n/a | 美元指數今年走強 |
| 近三個月 NAV 報酬 (%) | +6.08 | n/a | n/a | 強勢 |
| 近三年平均報酬 threeYearAverageReturn | 0.0643（單位待核實） | n/a | n/a | 長期報酬偏低 |
| 近五年平均報酬 fiveYearAverageReturn | 0.0658（單位待核實） | n/a | n/a | 長期報酬偏低 |
| 殖利率 yield (%) | 3.11 | n/a | n/a | 資料不一致，待核實 |
| 申購贖回 / 資金流 (M USD) | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法評估 |
| 持倉權重 (DX 籃) | DATA_UNAVAILABLE | n/a | n/a | 僅知結構，權重待核實 |
| beta3Year | -13.21（異常） | n/a | 約 0 | 不採用 |
| 內部人交易 | 不適用 | n/a | n/a | ETF 無內部人 |
| 財報 / 下次事件 | DATA_UNAVAILABLE | n/a | n/a | 不適用 |

## Red flags
- 資料來源為快取（source: cache，cached_at 2026-12-18），即時報價與 NAV 可能有時間差。
- 資金流、持倉權重、AUM 歷史、機構持股、財報日皆無法取得，相關判斷受限。
- yield 3.11% 與 trailingAnnualDividendRate 0.0 矛盾，配息資訊不可靠。
- beta3Year -13.21 明顯異常，不應用於風險計算。
- 價格位於 52 週高點附近且高於 50 / 200 日均線，若美元指數反轉，波動可能放大；此為位階描述，非交易建議。
- fast_info 中 50 日與 200 日均線欄位為 null，本報告之均線數值取自 info 欄位（fiftyDayAverage 29.45、twoHundredDayAverage 28.36）。

FUNDAMENTALS REPORT COMPLETE
