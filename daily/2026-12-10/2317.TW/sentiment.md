# Sentiment — 2317.TW (鴻海) as of 2026-12-10

資料基準：yfinance 快取（prices/yf/2317.TW.json，refreshed 2026-12-09），即時 Yahoo 端點於沙箱中不可達，屬正常情況。Reddit、StockTwits、TWSE 皆無法存取。

## Analyst consensus

以 rec_summary（0m 期）計：**21 家 — 9 strong buy / 12 buy / 0 hold / 0 sell / 0 strong sell**（info 欄位記載 numberOfAnalystOpinions = 20，兩者差 1 家，屬數據源更新時點不同）。

- 目標價（info）：mean 340.9 TWD、high 435.0、low 267.0；快取現價 215.5 TWD，mean 目標價隱含上行約 58%（340.9 / 215.5 − 1）。
- 近期變化：2 個月前（-2m）為 7 strong buy / 12 buy / 1 hold / 0 buy-side sell / 1 strong sell；0m 已變為 9 strong buy / 12 buy / 0 hold / 0 strong sell。即一家 hold、一家 strong sell 轉為偏多或退出，評等結構在 -2m 到 -1m 之間轉強。
- 近期升降評等明細（recommendations 逐筆）：yf 工具未回傳個別券商的升降評等紀錄，無法列出具名的 upgrade / downgrade，標記為 DATA_UNAVAILABLE（僅提供彙總計數）。
- WebSearch 補充（時點較舊，僅供脈絡）：一家投顧曾將目標價由 335 元下修至 305 元，理由為 AI 下游缺乏亮點；另一美系外資維持買進、目標價 400 元。這些是 2026 年 3 月至 6 月間的報導，非本次 12 月的最新評等，不納入計數。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（沙箱封鎖）。
- StockTwits：DATA_UNAVAILABLE（沙箱封鎖）。
- PTT / 股市社群：本次搜尋未取得 12 月的社群討論，無法評估聲量。
- X / 新聞鏈：WebSearch 未找到 2026 年 12 月的鴻海散戶觀點報導，最新可得的散戶相關報導多為 2026 年 3 月至 6 月。
  - 3 月的下跌報導：財報獲利不如預期（Q4 淨利約 452 億元，市場原估 638 億元）、毛利率與營益率同步下滑，外資賣超約 24.34 萬張，股價跌破年線與 200 元。
  - 同期技術派與散戶論述偏向「下跌後分批布局、5 至 6 月歷史勝率較高」。
  - 6 月股東會前後：董事長劉揚偉喊出「未來每年賺兩個股本」，股價當日漲停，屬偏多情緒高點。
- 整體聲量：無法與典型水準比較（DATA_UNAVAILABLE）。
- 主要主題（僅依 3 至 6 月可得報導）：
  1. AI 伺服器需求與輝達供應鏈議價權（多空交錯）。
  2. 獲利能力與毛利率是否持續下滑（偏空論點）。
  3. 外資買賣超方向與估值（P/E 約 16 倍，部分投顧視為相對 AI 族群的低基期）。
  4. 董總分治、2027 年前分開的治理議題（中性偏正面）。

Retail tilt：**本期無法判定**（mixed / DATA_UNAVAILABLE）。

## Insider activity

- yf insider：快取與即時皆回傳空陣列，**DATA_UNAVAILABLE**（不得推定為零交易；台股董監事持股異動另見公開資訊觀測站，本工具鏈不涵蓋）。
- Net 6mo：DATA_UNAVAILABLE。Notable：無法列出 CEO、CFO 或其他董監的具名交易。

## Ownership shifts

- major_holders：insidersPercentHeld 12.36%、institutionsPercentHeld 32.03%、institutionsFloatPercentHeld 36.54%、institutionsCount 431。
- inst_holders：僅回傳單一筆（Pacer Advisors，2026-06-30 申報，股數 243,374，持股變動 +1.45%），樣本過小，無法判定機構集中度趨勢。
- 結論：機構持股比重約三成，集中度無法判斷時序變化（DATA_UNAVAILABLE 趨勢資料）。

## Market cap 單位核對

- info.marketCap = 3,033,003,720,704 TWD = 約 30,330 億 TWD（約 3.03 兆 TWD）。
- 核算：marketCap / 現價 215.5 ≈ 14.07 十億股，屬合理的流通股數量級。本報告僅以 億 TWD 表示，未混用 B。

## Net sentiment score

Composite：**偏多（bullish，信心低至中）**。

- 分析師面：強烈偏多（21 家中 21 家 buy 或 strong buy，0 家賣出，mean 目標價隱含約 58% 上行）。
- 散戶面：無 12 月資料，無法評分（DATA_UNAVAILABLE）。
- 內部人面：DATA_UNAVAILABLE。
- 因資料缺口多（散戶與內部人皆缺），本綜合判斷主要依賴分析師端，信心屬低至中。

Divergence flag：**no（無法判定）**。散戶語意無法取得，故不能確認與分析師是否反向。若日後取得 12 月社群資料，需特別比對「分析師一致偏多、散戶轉弱」是否成立，以及 3 月時的散戶偏多是否仍延續。

## 資料缺口摘要

- DATA_UNAVAILABLE：Reddit、StockTwits、社群聲量、12 月散戶語意、yf insider（快取與即時皆空）、個別券商升降評等、機構持股時序。
- 無法連線：yf 的 cookie/crumb（fc.yahoo.com）失敗，改用快取，此為本沙箱常態。

SENTIMENT REPORT COMPLETE
