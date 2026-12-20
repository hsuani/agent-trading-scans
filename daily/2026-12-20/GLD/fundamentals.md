# Fundamentals — GLD as of 2026-12-20

## Executive summary
GLD 是持有實物黃金的信託 ETF，沒有營收、獲利或資產負債表可分析，財務健全度的判讀不適用；本次僅能取得 info 與 fast_info 快取資料，財報、持有人、內部人與資金流向工具皆因 Yahoo 端點遭 proxy 封鎖而無資料。估值面以 NAV 衡量，收盤價 333.99 USD 相對 NAV 335.36 USD 僅小幅折價 0.41%，費用率 0.40%，AUM 約 121.2B USD，規模與流動性充足。價格動能偏弱（YTD -15.51%，低於 50 日均線 6.1%、200 日均線 15.1%），但仍距 52 週低點 313.96 約 6.4%。

## 資料來源與缺漏說明
- 取得成功：`info`、`fast_info`（資料來源標記為 cache，cached_at 約 2026-12-20 11:57–12:01 UTC）。
- 取得失敗（回傳空陣列或 403）：`financials`、`quarterly_fin`、`balance_sheet`、`quarterly_bs`、`cashflow`、`quarterly_cf`、`earnings_dates`、`insider`、`major_holders`、`inst_holders`。proxy 紀錄顯示 query2.finance.yahoo.com、finance.yahoo.com、guce.yahoo.com、fc.yahoo.com 被本 session 網路政策拒絕（HTTP 403）。依 proxy 說明不重複嘗試政策拒絕的連線，故以下相關欄位一律標 n/a。
- 時間戳：info 的 regularMarketTime（1797627600）換算約為 2026-12-17 16:00 ET 收盤。2026-12-20 為週日，若 12/18 為交易日，則 12/18 收盤未反映在本次資料中，價格可能落後一個交易日。無資料落在 as-of 日之後的情況。
- 價格來源不一致：fast_info 的 last_price 為 334.08，該數值與 info 的 bid（334.08）相同，非成交價；本報告以 info 的 regularMarketPrice 333.99 為準。

## Revenue & profitability
本節不適用。GLD 為被動持有實物黃金的信託，無營收、毛利、營業利益或淨利的報表。info 回報 epsTrailingTwelveMonths = -9.394，屬信託會計認列的數字，不代表營運獲利能力，不應用於 P/E 判斷。ROE、ROIC 皆 n/a。
- 資產規模（替代指標）：totalAssets = 121,222,176,768 USD，約 121.2B USD；netAssets 同值。
- 3 年平均年化報酬 21.96%，5 年平均年化報酬 15.11%（info 的 threeYearAverageReturn、fiveYearAverageReturn），反映金價長期走勢。
- 歷史 AUM 趨勢（多年度）：n/a，本次無資料。

## Cashflow & balance sheet
本節不適用。無現金流量表與資產負債表資料（financials 與 cashflow 工具皆失敗）。
- 信託本身無負債、無股息、無資本支出，這些指標對本標的沒有意義。
- 持有資產為實物黃金，資產負債表上的價值認列方式無法從本次資料確認。info 的 bookValue = 170.017 與 NAV 335.36 差距極大，推測為成本基礎認列（未經驗證），故 priceToBook = 1.96 不應解讀為溢價 96%。
- 淨債務、流動比率、負債權益比：n/a。

## Capital allocation & insider signal
- 股利：trailingAnnualDividendRate = 0.0，殖利率 0%，信託不配息，無股息覆蓋率概念。
- 買回與增發：信託以申購（Baskets 創建）與贖回運作，份額變動即資金流入流出。info 的 sharesOutstanding 欄位與 AUM 不一致（見下方紅旗），無法從本次資料判斷淨申購或淨贖回。
- 內部人交易：insider 工具回傳空陣列，n/a。GLD 為信託而非營運公司，一般不存在可比的內部人買賣訊號。
- 大股東與機構持股：major_holders 與 inst_holders 皆失敗，n/a。
- 資金流向（fund flow）：本次無資料，n/a。目前無法判斷近期是淨流入或淨流出。

## Valuation
- 價格與 NAV：收盤 regularMarketPrice 333.99 USD，navPrice 335.36 USD，折價 -0.41%。對被動持有實物黃金的 ETF 而言，折溢價在 ±0.5% 內屬正常套利範圍，表示估值層面無明顯偏離。
- 費用率：netExpenseRatio = 0.40%。以 AUM 121.2B USD 估算，年化管理費約 0.49B USD（約 485M USD），為持有成本的主要拖累。
- 市場估值指標：trailing P/E、forward P/E、EV/EBITDA、P/FCF、P/S 皆不適用於信託。priceToBook = 1.96 因 bookValue 基準不明，不採用。
- 技術位置：現價 333.99 低於 50 日均線 355.66（-6.1%）與 200 日均線 393.46（-15.1%）；距 52 週高點 509.7 為 -34.5%，距 52 週低點 313.96 為 +6.4%；創歷史高點（allTimeHigh）為 509.7。
- 波動與市場敏感度：beta3Year = 0.53，代表相對股市的低相關性；這是 ETF 相對股市的 beta，不代表對金價的敏感度。
- 流動性：當日成交量 9,554,287；averageVolume（3 個月）9,260,723；10 日均量 8,562,030。當日量約為 3 個月均量的 1.03 倍，流動性正常。買賣價差：bid 334.08、ask 335.19，約 0.33%（盤後快照）。

## Key catalysts
- 財報：不適用。GLD 無財報公告，earnings_dates 工具失敗，無法列出下次日期。
- 金價驅動：標的價格完全由現貨黃金價格與 NAV 決定，主要催化劑為金價走勢及影響金價的總體因素（實質利率、美元、央行買盤等）。本次無法從工具取得即時新聞或指引，此處僅列出一般性影響因子，未驗證具體數據。
- 費用與結構：sponsor 費用率、持有實物變動等由信託文件規範，本次無資料更新。
- 資金面：申購贖回的淨流向為重要觀察點，但本次無資料。

## Metrics table
單位：價格與 NAV 為 USD；AUM 為 B USD；管理費估算為 M USD。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 收盤價 (USD) | 333.99 | 1Y -18.19% | n/a | 動能偏弱 |
| NAV (USD) | 335.36 | n/a | n/a | — |
| 折溢價 | -0.41% | n/a | 約 0%（估計，正常套利區間） | 接近平價 |
| AUM (B USD) | 121.2 | n/a（無歷史） | n/a | 規模大，流動性足 |
| 費用率 | 0.40% | n/a | 約 0.10–0.25%（估計，依一般低費率黃金 ETF 知識，未由工具驗證） | 偏高 |
| 年化管理費估算 (M USD) | 約 485 | n/a | n/a | 持有成本拖累 |
| YTD 報酬 | -15.51% | — | n/a | 偏弱 |
| 3 個月報酬 | -20.02% | — | n/a | 偏弱 |
| 距 50 日均線 | -6.1% | — | n/a | 短期偏弱 |
| 距 200 日均線 | -15.1% | — | n/a | 中期偏弱 |
| 距 52 週低點 / 高點 | +6.4% / -34.5% | — | n/a | 區間中下段 |
| 3Y 平均年化報酬 | 21.96% | — | n/a | 長期強 |
| 5Y 平均年化報酬 | 15.11% | — | n/a | 長期強 |
| Beta (3Y) | 0.53 | — | n/a | 與股市低相關 |
| 殖利率 | 0% | — | n/a | 不配息，不適用 |
| 日成交量 / 3M 均量 | 9.55M / 9.26M（約 1.03x） | — | n/a | 流動性正常 |
| 買賣價差（盤後） | 約 0.33% | — | n/a | 正常 |
| 持倉集中度 | 100% 實物黃金（單一資產） | — | n/a | 單一資產高集中 |
| 股數（implied，netAssets / NAV） | 約 361.5M | — | n/a | 與 sharesOutstanding 不符 |
| sharesOutstanding（工具欄位） | 260.3M | — | n/a | 不採用，見紅旗 |
| 資金流向 | n/a | n/a | n/a | 無資料 |
| 內部人交易 / 機構持股 | n/a | n/a | n/a | 無資料 |
| 營收 / 獲利 / 現金流 / 負債 | n/a | n/a | n/a | 不適用（信託） |
| EPS TTM / P/B | -9.39 / 1.96 | — | n/a | 不適用（會計基準不明） |

## Red flags
- 單一資產集中：持倉為 100% 實物黃金，組合無分散，報酬與風險完全由金價決定。
- 股數欄位不一致：sharesOutstanding = 260.3M，但 netAssets / navPrice = 121.22B / 335.36 ≈ 361.5M。以 260.3M 計算的市值約 86.9B USD，與 AUM 不符；本報告以 AUM 與 NAV 為主，市值數字僅作參考。
- 價格時效：價格與 NAV 資料對應 12/17 收盤，12/20 為週日，12/18 收盤未反映。另 fast_info 的 last_price（334.08）為 bid，與官方收盤 333.99 不同。
- 資金面與持有人資料全部缺失：無法判斷近期淨申購或淨贖回，也無法確認大型持有人變動。
- 動能偏弱：YTD -15.5%、3 個月 -20.0%，價格低於 50 日與 200 日均線，並遠低於 52 週高點 509.7。
- 費用率偏高（相對低費率同類，估計）：0.40% 的年費會持續侵蝕報酬。
- 財務指標不適用：EPS 為負、P/B 基準不明，不應用於估值判斷。

FUNDAMENTALS REPORT COMPLETE
