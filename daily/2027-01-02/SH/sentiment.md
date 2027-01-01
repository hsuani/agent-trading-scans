# Sentiment — SH as of 2027-01-02

資料狀態：本次可用資料不足，整體情緒判定為「中性（低信心）」。SH 為 ETF（ProShares Short S&P500，-1x 反向指數），不適用 insider 與 major_holders 分析，已跳過。

## Analyst consensus
DATA_UNAVAILABLE。`yf SH rec_summary` 回傳空值，`yf SH recommendations` 亦無資料；Yahoo Finance 連線遭 agent proxy 以 HTTP 403 拒絕，無法取得。反向型 ETF 通常不受個股式分析師評級覆蓋，故即使連線正常，預期也無 buy/hold/sell 分布。
近期升降評、目標價變動：DATA_UNAVAILABLE。

## Retail social
- Reddit：DATA_UNAVAILABLE。依規定僅能使用 WebSearch，未能直接檢索 r/wallstreetbets 或 r/stocks 的 SH 討論串；搜尋結果中未出現 2027-01 的 SH 相關討論。
- StockTwits / X：DATA_UNAVAILABLE。StockTwits 頁面無法直接讀取；WebSearch 僅回傳一則無日期的 StockTwits 新聞摘要，內容將反向 ETF 描述為市場波動升高時的可能受惠工具，但無法確認時間點，不計入評分。
- 熱度量（mention count）：DATA_UNAVAILABLE，無法與近期基準比較。
- 其他背景線索（皆非 DATE 當下資料，僅供參考，不計入評分）：
  - TipRanks 頁面標示 SH 投資人情緒為「Very Negative」，但頁面無日期。
  - 一篇 247wallst 文章（2026-09）指 SH 為做空 S&P 500 最常用的無保證金工具之一，並提及 SH 十年期間表現長期落後 SPY；此為 2026 年資料，已超出時效。
  - Bloomberg（2025-04）報導 SH 單日流入約 3.73 億美元，屬舊資料，不採用。
- Themes：無法形成當期主題。搜尋結果中反覆出現的主題為「市場波動與地緣政治風險提高時，反向 ETF 成為避險/做空工具」，以及「長期持有 -1x 反向 ETF 的耗損效應」，但兩者皆非 2027-01 的實測情緒。
- Retail tilt：無法判定（偏空與偏多的定義對反向 ETF 而言需先區分：買入 SH 代表看空大盤）。

## Insider activity
不適用（ETF，無內部人交易）。

## Ownership shifts
不適用（依任務指示跳過 major_holders）。

## Net sentiment score
Composite：**中性（信心：低）**。
- 分析師面：無資料。
- 散戶面：無當期資料，僅有無日期與舊資料的零星線索，不足以定方向。
- 因此綜合分數不以任何外部數字推算，亦不引用 daily/ 下舊報告的數值。

Divergence flag：**無法判定（no）**。因分析師與散戶兩側皆缺乏 DATE 當期資料，無法確認散戶傾向是否與分析師傾向相反。

資料缺口與後續建議：
1. Yahoo Finance 相關端點遭 proxy 封鎖（fc.yahoo.com、query1/query2.finance.yahoo.com、guce.yahoo.com），需於可連線環境補抓 `rec_summary` 與 `recommendations`。
2. Reddit / StockTwits 直接 JSON 端點需於允許的網路環境重跑，以取得 mention 量與 tilt。
3. 若要判斷 SH 的散戶情緒，需取得 2027-01-02 當日或之前的 StockTwits 訊息流與 Reddit 討論串。

資料時間說明：今日系統日期為 2027-01-01，早於 DATE（2027-01-02）。DATE 之後的資料一律視為未知，本報告未使用。

SENTIMENT REPORT COMPLETE
