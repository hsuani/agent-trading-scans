# Sentiment — JBL as of 2026-12-14

資料截止：2026-12-14。晚於此日期之資料視為未知，未納入判斷。

## Analyst consensus
10 位分析師：2 strong buy / 7 buy / 1 hold / 0 sell（yf rec_summary，0m 與 -1m、-2m、-3m 四個期間完全相同）。
Recent moves：yf recommendations 歷史顯示近四個月評等分布無變動，未見近期升評或降評紀錄。目標價（target price）資料本次未取得。
資料一致性提醒：Yahoo 網頁摘要稱「9 strong buy、1 hold」，與 yf 的 2 strong buy + 7 buy 分布不同，兩者為不同來源、統計口徑可能不一致，本報告以 yf 為準。另有 UBS Neutral 評等為 2025 年 12 月資料，已過時。
下一個催化劑：財報預計 2026-12-16（屬於 as-of 日之後的預定事件，僅作為時間點參考）。

## Retail social
- Reddit：本次嘗試以 r/wallstreetbets 與 r/stocks 搜尋 JBL，WebFetch 回傳 "unable to fetch"（無法連線），未取得貼文樣本。soft-fail，未納入評分。
- StockTwits：api.stocktwits.com 無法解析（DNS 失敗，疑為網路白名單限制），未取得訊息與多空標籤。soft-fail，未納入評分。
- X / 新聞搜尋：WebSearch 找到的少數 2026 年 12 月前後資料如下：
  - Earnings Whispers 報導，看多比例由約 29% 降至約 25%（財報前後的群眾情緒指標，非 Reddit/StockTwits）。
  - AAII 文章列出近期股價單日漲跌（如下跌 5.48%、7.46%，上漲 7.80%），未提供日期與原因細節，僅作為波動參考。
  - 2026 年 12 月 3 日前後股價約 257.75 美元，年初至今約 +13%（AAII）。
  - 其餘 Benzinga 選擇權情緒頁為 2025 年資料，已過時。
- 聲量（buzz volume）：無法量化，無相對於常態的提及次數資料，定性判斷為資料不足。
- 語錄樣本：本次無可引用的社群貼文原文，不引用。
- Themes（由新聞摘要歸納，非社群原文）：財報前波動、AI 相關需求與估值消化（2026 年股價自高點回落後的估值討論）、分析師仍偏多但短線情緒轉弱。

## Insider activity
Net 6mo（2026-06-14 至 2026-12-14）：$0.15M 買入、$0.63M 賣出，淨賣出約 $0.48M。
- 買入：Director TYAGARAJAN NALLICHERI VYDIANATHAN，2026-07-17，500 股，約 $0.15M（每股 299.63 美元）。
- 賣出：
  - CEO 未在 6 個月窗口內賣出股票。
  - Officer GARY K. SCHICK 三筆：2026-07-15 約 $0.32M（1,000 股，315–330 美元）、2026-10-20 約 $0.28M（1,000 股，274–280 美元）。
  - Officer MATTHEW CROWLEY，2026-07-06，94 股，約 $0.03M（345 美元）。
- 2026-10-22 有大批 RSU / stock award 授予（CEO Michael Dastoor 93,490 股、CFO Gregory Hebard 16,205 股等），屬於薪酬授予，非市場買入，不計入淨買賣。
- 背景：CEO Dastoor 於 2026-01-22（約 $3.70M）與 2026-04-08（約 $2.71M）有大額賣出，皆在 6 個月窗口之外，但顯示過去一年內部人以賣出為主。2025 年 6 月起 Mondello（Officer and Director）多次大額賣出，窗口外。
- 內部人持股比例：約 1.19%（yf major_holders）。

## Ownership shifts
- 機構持股（institutionsCount）：1,505 家。
- institutionsPercentHeld 回傳 100.45%，超過 100%，明顯為資料口徑問題，不應直接解讀為機構持股過半以上。
- 機構持股比例時間序列本次未取得，無法判斷集中度趨勢。
- 資料限制：Yahoo 連線被 proxy 拒絕（403），major_holders 僅為當下快照。

## Net sentiment score
Composite：**中性偏多（neutral-to-bullish）**，信心度：**低**。
- 分析師（偏多，權重最高）：10 家中 9 家為 buy 以上，無 sell；但近四個月評等未變，資訊量有限。
- 散戶（資料不足）：Reddit 與 StockTwits 均未取得；僅有 Earnings Whispers 看多比例約 25% 的弱代理指標，傾向偏空或中性。
- 內部人（偏空，幅度小）：6 個月淨賣出約 $0.48M，CEO 窗口內未賣出；買入僅一筆董事小額買入。
- 信心度低的主因是散戶面向缺資料，且分析師與內部人資料的日期分布不同。

Divergence flag：**是（弱訊號，低信心）**。分析師傾向偏多，而可得的散戶代理指標（看多比例下降）與內部人淨賣出偏空，兩者方向相反。因散戶資料本身不完整，此旗標僅作為待確認事項，不應單獨作為判斷依據。

待補資料：Reddit 與 StockTwits 恢復可連線後重跑本報告；取得 target price 與機構持股時間序列。

SENTIMENT REPORT COMPLETE
