# Fundamentals — 3260.TW as of 2026-12-24

## Executive summary
本次 yfinance 財務資料全數無法取得: 所有 Yahoo 端點 (finance.yahoo.com、query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com) 皆被 egress proxy 以 403 拒絕, `info` 僅回傳快取殘值 (trailingPegRatio null), 損益表、資產負債表、現金流量表、財報日、內部人交易與持股皆為空陣列或 null, 因此無法判定財務健康度。目前唯一可用的當日價格為 cnyes 快取 TWD 338.0 (前收 342.0), 估值無法以本期財務數字計算。基本面結論: 資料不足, 無法判定財務健康與估值是否具吸引力; 需先以 TWSE / MOPS 來源補齊財報後重算。

## Data status and gaps
- 執行時間與基準: 分析基準日 2026-12-24; 工具快取時間戳為 2026-12-23 (UTC 13:33–13:34), 即本報告所用價格為 2026-12-23 盤中快取, 非 2026-12-24 確認收盤。`daily/2026-12-24` 為基準日資料夾, 本次取得之資料未晚於分析基準日, 無 post-date 資料混入。
- 失敗原因: 所有 live 呼叫回傳 `Cookie/crumb fetch failed` 與 `CONNECT tunnel failed, response 403`。proxy 紀錄顯示上述 Yahoo host 被政策拒絕, 屬出口政策限制, 非公司資料缺失。工具輸出的 "possibly delisted" 訊息為誤導, 不代表 3260.TW 下市。依 proxy 規則不重試、不繞過。
- `info`: 僅 `trailingPegRatio: null`, P/E、beta、市值、sector、profile 皆 n/a。
- `financials` / `quarterly_fin` / `balance_sheet` / `quarterly_bs` / `cashflow` / `quarterly_cf`: 空陣列 `[]`, 無營收、獲利、資產負債、現金流數字。
- `earnings_dates`: 連線錯誤, 下次財報日 n/a。
- `insider` / `major_holders` / `inst_holders`: 空陣列, 內部人交易與法人持股 n/a。
- `fast_info`: cnyes 快取報價可用, `fifty_day_average` / `two_hundred_day_average` / `market_cap` / `shares` / `year_high` / `year_low` 皆 null 或 NaN。
- 幣別與單位: 本報告無可換算之財務金額。若後續取得資料, 營收、市值等以 TWD 億元 (1 億 = 100,000,000) 呈現, 不與 B 混用。
- 公司識別: 3260.TW 為威剛科技 (ADATA Technology), 台灣記憶體模組廠。

## Revenue & profitability
n/a。營收 CAGR、YoY、毛利率 / 營業利益率 / 淨利率、ROE、ROIC 皆因財務報表為空而無法計算。

僅供參考的舊資料 (非本次取得, 來源為 `daily/2026-11-27/3260.TW/fundamentals.md`, 距今約一個月, 未經 MOPS 原始公告核對):
- 2026-11-06 法說會提示第四季營收預期較第三季略降 (年底客戶庫存結算, 12 月備貨偏保守)。
- 法人認為第三季毛利因成本上升而低於預期。
- 管理層預期 2027 年 DRAM 缺貨可能較 2026 年嚴重, NAND 價格可望維持高檔。
- 單一券商 (玉山投顧) 預估 2027 年毛利率 28.64%, 未經核對。

## Cashflow & balance sheet
n/a。FCF、FCF/NI、淨負債、流動比率、負債權益比、現金部位皆無數據, 無法評估現金流品質與資產負債表。FCF/NI > 0.9 之健康門檻無法檢驗。

## Capital allocation & insider signal
- 資本支出、買回、股利與股利覆蓋率: n/a。
- 內部人交易 (近 6 個月): 工具回傳空陣列, 無法計算淨買賣與相對市值比例。此為資料缺口, 不代表無內部人交易。

## Valuation
- 當日價格 (cnyes 快取, 盤中非確認收盤): TWD 338.0, 前收 342.0, 當日高 345.0、低 335.0。
- 股數與市值: n/a (`shares`、`market_cap` 為 null), 無法換算市值。
- trailing P/E、forward P/E、EV/EBITDA、P/FCF、P/S: n/a (缺 EPS、EBITDA、FCF、營收、股數)。
- 同業 / 產業中位數: n/a。不做估計, 因缺乏公司自身基準。
- 舊資料對照 (僅說明價格區間變動, 非估值依據): 2026-11-27 快取價為 TWD 262.0, 本次 338.0, 約 +29%。此變動未能以財報驗證, 不可據以推論估值便宜或昂貴。
- 第三方單點預估 (舊資料, 未核對): 玉山投顧 2027E EPS 84.15 元, 若成立則 338 / 84.15 ≈ 4.0x 2027E 本益比。此為單一券商、景氣高點盈餘, 不可單獨採信。

## Key catalysts
- 下次財報日: n/a (earnings_dates 連線錯誤)。台股公司年度財報一般於次年第一季公布, 需由 MOPS 確認。
- 月營收: 台股公司通常於次月前期限內公布, 本次無資料, 需由 MOPS 確認最新月營收。
- 最近一次法說會: 2026-11-06 (舊資料, 見上節), 2026-12 之後的法說或營收公告未取得。
- 產業面: 2027 年 DRAM / NAND 價格與缺貨程度, 仍為盈餘預估的主要變數 (來自舊資料之管理層說法)。

## Metrics table
單位: 價格為 TWD; 財務金額欄位無數據, 故以 n/a 表示 (未換算億元)。

| Metric | Latest | YoY | Sector median (estimate) | Verdict |
|---|---|---|---|---|
| 股價 (TWD, cnyes 快取, 盤中) | 338.0 | n/a | n/a | 僅供參考, 非確認收盤 |
| 前收 (TWD) | 342.0 | n/a | n/a | n/a |
| 營收 (億 TWD) | n/a | n/a | n/a | 資料缺口 |
| 毛利率 | n/a | n/a | n/a | 資料缺口 |
| 營業利益率 / 淨利率 | n/a | n/a | n/a | 資料缺口 |
| ROE / ROIC | n/a | n/a | n/a | 資料缺口 |
| FCF / FCF 利潤比 | n/a | n/a | n/a | 資料缺口 |
| 淨負債 / 負債權益比 / 流動比率 | n/a | n/a | n/a | 資料缺口 |
| 資本支出 / 股利 / 買回 | n/a | n/a | n/a | 資料缺口 |
| 內部人淨買賣 (6 個月) | n/a | n/a | n/a | 資料缺口 |
| 市值 (億 TWD) | n/a | n/a | n/a | 資料缺口 (shares null) |
| Trailing / Forward P/E | n/a | n/a | n/a | 資料缺口 |
| 2027E P/E (舊資料單一券商 EPS 84.15) | ≈4.0x | n/a | n/a | 第三方單點估計, 未核對, 不可單獨採信 |
| EV/EBITDA, P/FCF, P/S | n/a | n/a | n/a | 資料缺口 |

## Red flags
- 基本面資料完全缺失 (Yahoo 全數 403, 快取空值), 無法排除財務風險, 也無法確認估值。這是本次最大的風險點, 不是財務健康的正面訊號。
- 舊資料顯示第三季毛利低於預期、第四季營收預期季減, 若屬實則短期獲利動能偏弱; 此點未能以本期財報驗證。
- 2027 年毛利率估計 (28.64%, 單一來源) 若成立, 代表目前盈餘可能已過高點; 以 2027E EPS 計算的低 P/E 可能是景氣高點的假象。
- 股價自舊資料 262 上升至 338 (約 +29%), 而財務面無法驗證此漲幅的基本面來源; 籌碼與情緒面的推動程度未知。
- 內部人與法人持股資料缺失, 無法評估籌碼面的基本面訊號。

FUNDAMENTALS REPORT COMPLETE
