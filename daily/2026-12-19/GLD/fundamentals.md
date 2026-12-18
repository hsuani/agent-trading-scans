# Fundamentals — GLD as of 2026-12-19

## Executive summary
GLD (SPDR Gold Shares) 是以實體金條為唯一資產的被動追蹤型信託 ETF，不具營收、獲利或資產負債表，本報告不做傳統財務健康度分析，改以資產規模、費用率、NAV 溢價/折價與價格結構評估。截至最新可用資料（2026-12-17 收盤 339.19 USD），NAV 為 335.36 USD，市價相對 NAV 溢價約 +1.14%，費用率 0.40%，淨資產約 121.22B USD；價格低於 50 日與 200 日均線，1 年變動約 -15%。資金流向與 AUM 歷史趨勢無法從可用資料取得（DATA_UNAVAILABLE），因此無法判斷近期申贖動向。

## Fund structure & holdings concentration
- 基金類型：Exchange Traded Fund（Grantor Trust 形式），fund family 為 State Street Investment Management，交易所 NYSEArca（ticker GLD），成立日 2004-11-18（fundInceptionDate 1100736000 換算）。
- 資產組成：依 longBusinessSummary，信託持有金條（gold bars），目標為讓股份價格反映黃金現貨價格扣除費用後的表現。實際持有之盎司數、金庫地點、保管機構（custodian）與報告期末庫存：DATA_UNAVAILABLE（快取資料與 yf 欄位均未提供）。
- 集中度：單一資產（100% 黃金）。此為設計上的結構性集中，而非持股分散度問題；分散化需由投資組合層級處理。
- 對手方/保管風險：資料中未提供保管機構資訊，無法量化，標示 DATA_UNAVAILABLE。
- 股利：trailingAnnualDividendRate 0.0，dividendYield 0.0%。金條信託不配息，收益來源僅為黃金價格變動。

## Expense, AUM & fund flows
- 費用率（netExpenseRatio）：0.40%。以淨資產 121.22B USD 估算，年化費用約 0.485B USD（0.40% × 121.22B，為推算值，非來源直接數字）。
- AUM（totalAssets / netAssets）：121,222,176,768 USD ≈ 121.22B USD（快取快照，日期與 info 欄位一致，約 2026-12-17）。AUM 趨勢（前期或年度比較）：DATA_UNAVAILABLE，資料僅含單一時點快照，無法計算 YoY 或 QoQ。
- 資金流（creation / redemption、淨流入/流出）：DATA_UNAVAILABLE。快取與 yf 無 fund flow 欄位；未能以外部來源補充，因此不推論資金方向。
- 成交量參考（股數）：averageVolume3M 9.25M 股、averageVolume10D 8.91M 股；2026-12-17 成交量 7.51M 股（prices/GLD.csv；info 欄位為 7.48M，兩者差異屬快取時點差）。10 日均量較 3 個月均量低約 3.7%，流動性無異常收縮跡象。
- 流動性：bid/ask 欄位於快取中為 0.0，無法評估即時買賣價差（DATA_UNAVAILABLE）。

## NAV vs market price
- 最新市價（regularMarketPrice，2026-12-17 收盤）：339.19 USD（前收 335.09，日漲 +1.22%）。
- NAV（navPrice）：335.36 USD（335.35742）。
- 溢價計算：339.19 / 335.35742 − 1 = +1.14%。注意 navPrice 之時點與收盤價可能不完全對齊，溢價數字屬近似值。
- 溢價/折價區間歷史統計：DATA_UNAVAILABLE（僅單一時點 NAV）。
- 對照：GLD 為大型 ETF，單日 +1.14% 溢價屬一般範圍內的短期價差，但不能僅憑單點溢價判定套利或結構性問題。

## Price structure & risk (替代估值的技術/風險面)
- 價格區間：52 週低 313.96（intraday，2026-11-25 有盤中低點紀錄）；52 週高 509.7（intraday，2026-01-29 盤中高點）。現價距 52 週低 +8.04%，距 52 週高 −33.45%。
- 均線：50 日均 356.55 USD（現價低於 −4.87%）；200 日均 394.12 USD（現價低於 −13.94%）。
- 報酬：YTD −15.51%（ytdReturn）；52 週 −14.99%（fiftyTwoWeekChangePercent）；以 CSV 計算 2025-12-17 收盤 399.29 至 2026-12-17 收盤 339.19，為 −15.05%，與 info 一致。
- 3 個月報酬：info 欄位 trailingThreeMonthReturns = −20.02%；但以 CSV 計算 2026-09-17 收盤 398.36 至 2026-12-17 收盤 339.19，為 −14.86%。兩者無法對齊，原因不明（可能為不同計算基期），已標示為資料不一致，建議下游以 CSV 為準。
- 波動率（由 CSV 日報酬計算，年化）：63 日 26.95%；252 日 30.14%。
- Beta（3Y）：0.53（info 欄位，為相對市場之歷史 beta，對黃金 ETF 之意義有限）。
- 近 1 年歷史高點價格與相關事件：本報告不做事件歸因。

## Valuation
- P/E（trailing）、forward P/E、EV/EBITDA、P/FCF、P/S：不適用於 ETF，標示 n/a。
- epsTrailingTwelveMonths = −9.394、bookValue = 170.017、priceToBook = 1.995：此三欄位為資料提供者之通用欄位，對信託型 ETF 無經濟意義，不應用於估值比較。
- 同業/板塊中位數：n/a（ETF 不適用公司型估值比較）。
- 可比較之替代指標：NAV 溢價（+1.14%）、費用率（0.40%）、價格相對 200 日均線（−13.94%）。
- 結論：估值面無基本面錨點，黃金 ETF 之價格主要反映黃金現貨與實質利率、美元等總體因素，而非公司盈餘。

## Key catalysts
- 財報/獲利公告：n/a（ETF 無 earnings；earnings_dates 為 null）。
- 內部人交易（insider）：n/a（ETF 無內部人申報；快取 insider = []）。
- 機構持有（inst_holders / major_holders）：快取為空陣列，DATA_UNAVAILABLE。
- 總體催化因子（非資料來源之定性觀察，未能以本次資料驗證）：美國利率與實質利率走向、美元強弱、地緣政治與央行黃金購買，皆為影響黃金現貨價格、進而影響 GLD NAV 的主要變數。本報告未取得上述指標之具體數值，不做量化判斷。
- 資料時效：最新價格資料為 2026-12-17 收盤；2026-12-18 之快取為盤前狀態（marketState PRE），未包含 2026-12-18 完整收盤。2026-12-19 分析日前無超出時點之資料被採用。

## Metrics table
| Metric | Latest（單位已標示） | YoY / 比較 | 同類中位數（estimate） | Verdict |
|---|---|---|---|---|
| 收盤價（USD） | 339.19（2026-12-17） | 1Y −15.05%（vs 399.29） | n/a | 價格偏弱，低於 200 日均線 |
| NAV（USD） | 335.36 | n/a | n/a | 與市價接近 |
| 市價對 NAV 溢價 | +1.14% | n/a | n/a | 屬短期正常價差範圍（單點資料） |
| 淨資產 AUM（B USD） | 121.22B | DATA_UNAVAILABLE | n/a | 規模大，流動性充足 |
| 費用率（%） | 0.40% | n/a | 被動黃金 ETF 常見區間（估計）約 0.10%–0.40% | 費用偏高於低成本黃金產品（估計） |
| 資金流（淨流入/流出，USD） | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判定 |
| 實體黃金盎司數 | DATA_UNAVAILABLE | DATA_UNAVAILABLE | n/a | 無法判定 |
| 股利殖利率 | 0.00% | n/a | 0%（黃金信託不配息） | 符合結構 |
| 52 週區間（USD） | 313.96–509.70 | 現價距低點 +8.04%，距高點 −33.45% | n/a | 位於區間偏下段 |
| YTD 報酬 | −15.51% | n/a | n/a | 弱勢 |
| 3M 報酬 | −20.02%（info）/ −14.86%（CSV 計算） | 來源不一致 | n/a | 需以 CSV 為準，標示資料不一致 |
| 200 日均線乖離 | −13.94% | n/a | n/a | 長期趨勢偏弱 |
| 年化波動率（252D） | 30.14% | 63D 為 26.95% | n/a | 波動中高 |
| Beta（3Y） | 0.53 | n/a | 1.00（市場基準） | 與股市相關性偏低（歷史） |
| 平均成交量（3M，股） | 9.25M | 10D 8.91M（−3.7%） | n/a | 流動性充足 |
| P/E、EV/EBITDA、P/FCF、P/S | n/a | n/a | n/a | ETF 不適用 |
| 內部人交易 | n/a | n/a | n/a | ETF 不適用 |

## Red flags
- 資金流與 AUM 歷史完全缺失，無法判斷近期是否有持續性資金流出，為本報告最大資料缺口。
- 股數不一致：info.sharesOutstanding = 260.3M 股，但 netAssets（121.22B USD）÷ navPrice（335.36）反推之股數約 361.5M 股；以 339.19 × 361.5M 推算之市值約 122.6B USD，與 netAssets 接近。sharesOutstanding 欄位疑似過期或錯誤，未用於任何計算。
- 3 個月報酬來源不一致（−20.02% vs CSV 推算 −14.86%），已標示，未修正。
- 價格低於 50 日與 200 日均線，且 1 年下跌約 15%、距 52 週高點 −33%，趨勢面偏弱。
- 費用率 0.40% 為既定成本，長期持有者持續拖累報酬；與低成本黃金產品相比費用偏高（估計）。
- 單一資產集中（100% 黃金）：ETF 報酬完全等同黃金現貨扣除費用後的表現，無分散化效果。
- 保管與實物持有資訊缺失（盎司數、金庫、保管機構），無法驗證實物支撐程度。
- 單日溢價 +1.14% 為單點快照，時點對齊不確定，不應單獨作為套利或溢價風險結論。
- 資料來源為快取（source: cache，feed 含 cnyes/nasdaq 等），且 2026-12-18 快取為盤前狀態，部分欄位（如 open、fifty_day_average in fast_info）為 null。

## Data gaps（DATA_UNAVAILABLE 彙整）
- 資金流（creation/redemption、淨流入/流出）
- AUM 歷史趨勢
- 實體黃金盎司數、金庫地點、保管機構
- NAV 溢價/折價歷史分布
- 機構持有人、主要持有人（快取為空）
- 內部人交易（ETF 不適用，但快取為空）
- 即時 bid/ask 與買賣價差

FUNDAMENTALS REPORT COMPLETE
