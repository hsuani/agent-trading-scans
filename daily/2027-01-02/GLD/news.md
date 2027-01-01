# News — GLD as of 2027-01-02

> 資料狀況: DATA_UNAVAILABLE（大部分欄位）。系統當前日期為 2027-01-01，DATE 為 2027-01-02，屬於未來日期，無法取得 DATE 當日或之後的新聞。`pipeline/tools/yf GLD news` 因 agent proxy 對 query2.finance.yahoo.com 與 fc.yahoo.com 回 HTTP 403 而失敗，無法取得 yfinance 新聞清單。WebSearch 結果多為 2026 年或更早文章，日期混雜，且現貨金價數字互相矛盾，以下不採用任何無法確認日期的價格。未借用 daily/ 下其他日期報告的數字。

## Top company-specific headlines (last 14d)
- DATA_UNAVAILABLE — GLD 為實物黃金 ETF，無公司層級營運、財報、管理層異動。發行人為 State Street（SPDR）。唯一相關的結構性資訊是信託規模，但 yfinance info 快照沒有可確認的日期，不採用。
- 2026-12-22 — 金價單日大跌的報導指出市場預期 Fed 可能再度升息以對抗由能源價格推動的通膨（247wallst，2026-12-22）。Impact: bearish（對金價）。1 行理由: 升息預期推升實質利率與美元，壓抑不生息資產。此為 GLD 底層驅動因素，非公司事件。

## Sector macro
- 2026-12 月下旬 — 美國 ISM 製造業 PMI 與職缺數據偏強，引發 Fed 鷹派重新定價，美元與實質利率創新高（Khaleej Times/Investinglive 類報導，日期未完全確認）。Impact on 黃金 / GLD: bearish。實質利率與美元同時走強，是金價壓力的主要來源。
- 2026-12 — Standard Chartered 認為黃金與實質利率的傳統關係正在減弱，美元對近期金價的風險可能大於實質利率（Kitco 相關文章，原始日期 2026-09-21，屬於較早觀點）。Impact on 黃金 / GLD: 中性，說明利率敏感度可能改變。
- 2026-01 — 全球黃金 ETF 在 2026 年 1 月錄得創紀錄流入約 190 億美元，資產規模約 6,690 億美元（WGC 數據，來源為搜尋摘要）。這是 2026 年初事件，與 DATE 相隔約一年，僅作背景，不作當前流量判斷。Impact: 背景性偏多，但不具時效性。
- 2026-01 末 — 市場對 Kevin Warsh 獲提名為新任 Fed 主席的反應造成金價回檔（搜尋摘要）。Impact: 背景性，屬於歷史事件。

## Peer signals
- 無可確認 DATE 當日的同業訊號。IAU、GLDM、SLV 等黃金/白銀 ETF 的近期資金流與價格資料無法取得（yfinance 與財經頁面受限）。
- 金礦股（如 GDX 成分股）資料無法取得。

## Forward calendar (next 14d)
- 2027-01-26 至 01-27 — FOMC 會議（Fed 2027 年暫定行事曆；2026-11-12 修訂版，需於前一次會議確認）。決議於 01-27 公布。預期影響: 利率決議與點陣圖/聲明語氣會直接影響實質利率與美元，為 GLD 最重要的宏觀事件。此日期在 14 日視窗外（DATE 起算 14 日至 2027-01-16），僅列為後續觀察。
- 2027-01-02 至 01-16 — 美國經濟數據（非農、CPI、PCE 等）發布日期未由 WebSearch 確認，列為 DATA_UNAVAILABLE。
- 2027-01-02 至 01-16 — 地緣政治與美元走勢無確認事件，列為 DATA_UNAVAILABLE。

## Net read
以宏觀驅動觀察，近期可確認的新聞偏向利空: 2026 年 12 月的報導指出 Fed 升息預期、強勁 ISM 與職缺數據，推升美元與實質利率，對無息資產的黃金形成壓力。但這些資訊多數來自 2026 年 12 月下旬或更早，與 DATE 之間有明顯時間差，且搜尋結果中的金價水準互相矛盾（約 3,579 美元、約 4,282 美元、約 4,680 美元、約 5,600 美元的報導並存，其中部分日期不明），因此無法確認 2027-01-02 的現貨金價或 GLD 價格。Net headline tilt: bearish，幅度低到中等，但信心低，因為缺乏 DATE 當日的數據與同業訊號。14 日視窗內的主要已知事件為 2027-01-26 至 01-27 的 FOMC，超出視窗但值得追蹤。建議在資料源恢復後重跑此報告，並補上 yfinance 新聞與即時 XAU/USD、DXY、10 年期 TIPS 殖利率。

NEWS REPORT COMPLETE
