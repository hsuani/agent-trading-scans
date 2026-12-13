# Sentiment — 6438.TW (迅得) as of 2026-12-14

資料完整度：低。Reddit 與 StockTwits 無法存取（見下方），分析師樣本僅 2–3 家，內部交易資料未取得。本報告信心偏低。

## Analyst consensus
分析師樣本數：當期（0m）3 家（strongBuy 2 / buy 1 / hold 0 / sell 0 / strongSell 0）。上一期（-1m）2 家（strongBuy 1 / buy 1）。
結論：全部評等偏多，無 hold 或 sell。樣本過小，統計意義有限。

Recent moves：
- 本期家數由 2 增至 3，strongBuy 由 1 增至 2，推測有一家新進或上調至 strongBuy，但 yfinance 未提供券商名稱與目標價，無法確認是哪一家。
- 目標價變動：無資料。
- 歷史評等變化明細：yf recommendations 僅回傳上述兩期彙總，無逐筆升降評紀錄。

注意：Yahoo cookie/crumb 取得失敗，部分欄位可能不完整。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法取得。WebFetch 回傳 Claude Code 無法連線 www.reddit.com，視為 soft-fail，未納入評分。
- StockTwits：無法取得。api.stocktwits.com DNS 解析失敗（網路白名單未開放），soft-fail。
- X / 新聞搜尋：一次以繁中關鍵字搜尋（討論、評價、2026年12月），以及一次搜尋 PTT 股板，均未找到散戶討論串或社群貼文，結果多為股價、法人、財報資料頁。PTT 股板未能直接存取。
- 聲量（buzz volume）：無法量化。在可取得的來源中，未見可辨識的散戶討論熱度，判定為「低可見度」，但這可能只是來源受限造成，不代表市場無人討論。
- 散戶傾向（tilt）：無法判定 bullish / bearish / mixed。

Themes（來自新聞與公司公告，非散戶言論）：
- 正面：董事長表示配合半導體應用成長，看好第 4 季優於第 3 季、2026 年半導體成長力道持續；新廠預計 2026 年 1 月目標產能全開。Jan 2026 營收 5.66 億元，年增 11.2%。上半年 EPS 3.79 元，擬配息 3 元。
- 負面 / 疑慮：財報狗健診顯示僅通過約三分之一排除地雷股檢查項目，財務體質風險標示偏高。本益比約 25.65、股價淨值比約 1.92。2026 年 1 月外資單日賣超 262 張。
- 注意時效：上述多為 2026 年 1–2 月資料，Goodinfo 提到董事會已通過 2026 年第 3 季合併財報，但未見確切日期與數字，列為「待確認」。

## Insider activity
Net 6mo：無法計算。yf insider 回傳空陣列，同時 Yahoo cookie/crumb 失敗，無法區分「確實無申報」與「取得失敗」。不應視為淨買賣為零。
Notable：無資料。

## Ownership shifts
- insidersPercentHeld：25.2%（大股東 / 內部人持股比例偏高）
- institutionsPercentHeld：1.6%；institutionsFloatPercentHeld：2.1%；institutionsCount：7
- 機構持股占比極低，法人覆蓋面窄。趨勢（季變化）無資料，無法判定集中度變化方向。

## Net sentiment score
Composite：neutral（信心：低）

依據：
- 分析師：偏多（3 家中 3 家買進或強力買進），但樣本小。
- 散戶：無有效資料，無法加權。
- 內部人：無資料。
- 基本面新聞：營收年增、EPS 與配息尚可，但估值與財務健診有疑慮，中性偏多。

Divergence flag：無法判定（no）。散戶傾向資料缺失，無法確認是否與分析師方向相反。

資料缺口與後續可補項目：
1. api.stocktwits.com 與 www.reddit.com 需加入網路白名單後重抓。
2. Yahoo cookie/crumb 修復後重跑 insider 與 major_holders，確認內部人申報。
3. 取得 PTT 股板或 Dcard 直接存取，補散戶聲量與主題。

SENTIMENT REPORT COMPLETE
