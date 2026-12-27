# Fundamentals — AIXA (AIXTRON SE, Xetra) as of 2026-12-28

## 狀態: DATA_UNAVAILABLE

本次分析無法取得任何可用的財務數據。依指示，未使用記憶或網路資料補充，因此本報告不含任何數字。

## 資料取得結果 (pipeline/tools/yf AIXA)

| 工具指令 | 回傳結果 |
|---|---|
| info | 僅回傳 trailingPegRatio: null 與快取時間戳 (2026-12-27T13:02:49+00:00)，無 P/E、市值、產業等欄位 |
| fast_info | 全部欄位為 null (價格、均線、市值、幣別、交易所皆缺)，52 週高低為 NaN |
| financials | 空陣列 |
| balance_sheet | 空陣列 |
| cashflow | 空陣列 |
| earnings_dates | 錯誤: ConnectionError (curl 7, CONNECT tunnel 403) |
| insider | 空陣列 |
| major_holders | 空陣列 |

## 原因判斷

- Proxy 日誌顯示 guce.yahoo.com、query2.finance.yahoo.com、fc.yahoo.com、finance.yahoo.com 皆回傳 HTTP 403 (本 session 網路設定不允許)。
- 此為連線層封鎖，並非代碼或暫時性錯誤，重試大概率仍會失敗。
- yfinance 回傳 "possibly delisted; no price data found" 為封鎖造成的誤判，不應解讀為 AIXA 下市。

## 缺漏項目 (全部 n/a)

- 營收與獲利趨勢、毛利/營益/淨利率、ROE、ROIC
- FCF、FCF/NI、淨負債、流動比率、負債權益比、現金部位
- CapEx、買回、股利覆蓋率
- 內部人交易 (近 6 個月)、機構持股集中度
- 估值 (P/E、EV/EBITDA、P/FCF、P/S) 與產業中位數比較
- 下次財報日與 EPS 驚喜歷史

## 紅旗

- 資料完全缺漏，無法判斷財務健康度或估值吸引力，下游研究員不應以本報告作為基本面依據。
- 需待網路封鎖解除或改用可用資料源後重新執行。

FUNDAMENTALS REPORT COMPLETE
