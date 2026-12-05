# Sentiment — 4977.TW (眾達-KY) as of 2026-12-06

> 資料缺口警示：本次 Yahoo Finance 分析師與內部人資料全部回傳空值（cookie/crumb 取得失敗），Reddit 工具被拒絕存取，StockTwits 無法解析網域。本報告僅能依賴 Goodinfo 與搜尋摘要的零散資訊，整體信心低。

## Analyst consensus
無法取得。`yf recommendations`、`yf rec_summary` 皆回傳空陣列，故無最新 buy / hold / sell 分布，也無近期升降評與目標價變動。

參考基準（已過期）：2026-06-03 的舊報告記錄僅 1 位分析師、評級中性（none），目標價低於當時現價約 40.5%。此資料距今約半年，不能代表目前共識，只能說明覆蓋度極低。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：工具存取被拒（WebFetch 無法連線 www.reddit.com），本次無樣本。
- StockTwits：`api.stocktwits.com` 無法解析，需在 session 網路設定中允許該網域後才能補查。
- X / 新聞搜尋：搜尋結果未找到 2026 年 12 月的情緒文章。CMoney 股市討論區頁面沒有可見的近期留言。
- 最新可見的市場行情（約 11 月 20 日）：Goodinfo 顯示股價約 160 TWD，單日跌約 9.9%，前兩日連續下跌，同日台股大盤亦有大跌新聞。這屬於價格事件，不是散戶情緒樣本。
- 籌碼面（約 10 月 19 日）：外資淨賣超約 164 張，外資持股比重約 14.5%；融資餘額上升，借券/放空比約 1.7%。
- 聲量：無法量化提及次數，依現有資料無法判斷相對於常態的高低。
- 傾向：無可靠樣本，無法判定 bullish / bearish。
- 主要主題：無法從可用資料歸納。

## Insider activity
Net 6mo: 無法取得（`yf insider` 回傳空值）。
無法確認 CEO / CFO 或其他董監事的買賣方向與金額。

## Ownership shifts
- 內部人持股約 9.83%（`major_holders`）。
- 機構持股比例約 1.08%，機構家數 5 家；機構持股占浮動股比約 1.20%。
- 外資持股約 14.5%（Goodinfo，約 10 月資料），與 yfinance 機構口徑不同，兩者不可直接比較。
- 趨勢：無法從單一時點判斷機構集中度的變化方向。機構持股極低，顯示大型機構覆蓋與參與度有限。

## Net sentiment score
Composite: **neutral（信心：低）**。
理由：分析師端無資料、散戶端無有效樣本、內部人端無資料。唯一可見的是近期價格大跌與外資賣超，這些屬於價格與籌碼訊號，不足以構成可靠的情緒判斷。

Divergence flag: **無法判定**。缺乏分析師與散戶兩端的有效資料，無法比較兩者傾向是否相反。

資料日期注意：本報告 as-of 日期為 2026-12-06，但執行當下的系統日期為 2026-12-05，且搜尋可取得的最新行情僅到約 11 月 20 日。實際最新資料可能落後數週，請勿將上述價格或籌碼數字視為當日狀態。

## 待補資料
1. Yahoo Finance cookie/crumb 恢復後重跑 `yf recommendations`、`rec_summary`、`insider`。
2. 允許 `api.stocktwits.com` 網域後補 StockTwits 樣本。
3. Reddit 存取恢復後補 r/wallstreetbets、r/stocks 搜尋。
4. 以 Goodinfo 或 Anue 補取最新分析師評等與外資買賣超。

SENTIMENT REPORT COMPLETE
