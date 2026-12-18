# Sentiment — DLR as of 2026-12-19

資料時點說明：yf 工具的 cookie/crumb 取得失敗（Yahoo 網域被 agent proxy 以 403 阻擋），以下分析師與內部人數據可能為快取值，快取時點未能確認。社群數據僅能透過 WebSearch 取得，無法直接讀取 Reddit / StockTwits 原文。

## Analyst consensus

目前（0m）共 34 位分析師：7 Strong Buy / 24 Buy / 3 Hold / 0 Sell / 0 Strong Sell。買方占比約 91%，無賣方評等。

近三個月趨勢（yf recommendations 趨勢表）：

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|------|-----------|-----|------|------|------|
| 0m（當前） | 7 | 24 | 3 | 0 | 34 |
| -1m | 6 | 24 | 4 | 0 | 34 |
| -2m | 5 | 24 | 5 | 0 | 34 |
| -3m | 5 | 24 | 5 | 0 | 34 |

Recent moves: 三個月內 Hold 由 5 家降至 3 家，Strong Buy 由 5 家增至 7 家，屬於評等小幅上調方向。yf 工具只回傳彙總計數，未提供個別券商的升降評等事件，因此具名的 upgrade / downgrade 與目標價調整：DATA_UNAVAILABLE（本工具無法取得）。

目標價：DATA_UNAVAILABLE（結構化來源未回傳）。WebSearch 找到的數字彼此不一致，無法採信為當前共識：
- 某篇 Barchart 轉載文章提及平均目標價約 $215.60，文中指出高於當時股價約 10.4%，但文章未標示發布日期。
- 另一篇提及平均目標價 $193.43（31 位分析師，Moderate Buy），明顯為較舊資料。
- TipRanks 頁面提及 3 個月內 16 位分析師 Moderate Buy，平均目標價 $196.00。
- 個別券商：Scotiabank 將目標價調降至 $189（維持 Outperform）；DBS 維持 Buy、目標價 $213；Truist 維持 Buy、目標價 $200（2025 年 11 月）。以上日期與年份多數無法確認，僅供參考。

## Retail social

- Reddit：WebSearch 未找到 r/wallstreetbets 中以 DLR 為主題的近期討論串，無法列出代表性討論串與情緒傾向：DATA_UNAVAILABLE。第三方追蹤站點（autobound 類）顯示 Reddit 提及數分別為過去 7 日 19 次（較前 7 日 +19%）與 33 次（+74%），資料窗口約為 2026-10 月，且追蹤站點標示該變動不具統計顯著性。這些數字顯示討論量屬低水準，且與當前分析日期相隔約兩個月。
- r/stocks：僅找到一則 2025 年中的舊討論串（非 wallstreetbets，且日期過舊），不納入判斷。
- StockTwits：可見情緒頁面，但 WebSearch 結果中無可讀取的貼文內容，無法判定多空比例：DATA_UNAVAILABLE。
- X / 新聞評論：一篇 Seeking Alpha 留言認為 DLR 短期偏過熱、估值偏高，股息殖利率過低，屬於偏空觀點，但僅為單一留言，日期未知，樣本代表性不足。
- 整體 Retail tilt：資料不足，無法判定為 bullish / bearish / mixed，信心低。
- 聲量（buzz volume）：定性判斷為低於一般水準（追蹤站點數字小、變動不顯著），但缺乏 DLR 自身歷史基線，無法量化比較。

Themes：
- 資料中心（data center）需求與 AI 基礎建設題材，為主要的基本面敘事（來自新聞與分析師文章）。
- 估值與股息殖利率（偏空觀點的核心論點）。
- 同業競爭與自建資料中心的風險（一則舊的 r/stocks 討論串提及，非近期）。

## Insider activity

yf insider 回傳資料（以下以 2026-06-19 至 2026-12-19 為 6 個月窗口，美元計）：

- 6 個月內淨買入：$0（無公開市場買入紀錄）
- 6 個月內賣出：約 $0.039M（1 筆，Director Mark R. Patterson，2026-08-27，200 股，約 $193.96/股，即 $38,792，約等於 200 × 193.96，已手動核對）
- 6 個月內淨額：約 -$0.039M（規模極小，占內部人持股比例極低）

窗口外的重要紀錄（僅供脈絡，不計入 6 個月統計）：
- CEO Andrew P. Power，2025-09-15，58,000 股，約 $175.10/股，合計約 $10.16M（約等於 58,000 × 175.10，已核對）。為較大額賣出，但距今已超過 12 個月。
- Director Mary Hogan Preusse，2025-12-01，4,166 股，約 $157.42/股，合計約 $0.66M（約 12 個月前）。
- Director Patterson，2025-06-05，175 股，$0.03M。
- 其餘多為董事與高階主管的例行股票授予（grant），非市場交易：Kornegay（2026-03-13，626 股；2025-12-31，1,131 股）、Mandeville（2026-05-29，1,289 股）。

內部人持股比例（major_holders）：insidersPercentHeld 約 0.03%，屬極低水準，內部人對股價的敏感度有限。

Notable: 近六個月唯一的市場交易為非 CEO / CFO 董事之小額賣出；CEO 的大額賣出發生在 15 個月前。目前無內部人買入紀錄。

## Ownership shifts

- institutionsPercentHeld：yf 回傳 100.26%，超過 100%，明顯為資料計算口徑問題（機構持股重複計算或快取資料），不能直接採用。
- institutionsCount：1,832 家（當前快照）。
- 機構持股集中度的趨勢（季度間變化）：DATA_UNAVAILABLE（工具未回傳歷史持股變化）。

## Net sentiment score

Composite: **偏多（bullish）**，信心中等。
- 分析師面：偏多，信心中高（34 家中 31 家買方評等，無賣方，近三個月 Hold 減少）。
- 內部人面：中性偏空（規模小，6 個月內僅一筆董事賣出，無買入；CEO 大額賣出在 15 個月前）。
- 散戶面：無法判定（資料不足，信心低）。

Divergence flag: **無法判定**。分析師偏多，但散戶傾向資料不足，無法確認兩者是否背離。若後續取得可靠的 Reddit / StockTwits 原文，應再行比對。目前唯一的偏空散戶線索（Seeking Alpha 估值留言）為單一樣本。

資料缺口摘要（DATA_UNAVAILABLE）：
- 個別分析師升降評等事件與目標價調整（yf 僅回傳彙總）
- 當前平均目標價（來源互相衝突，無法確認時點）
- Reddit wallstreetbets 近期討論原文與情緒比例
- StockTwits 貼文與多空比例
- 機構持股的季度趨勢
- institutionsPercentHeld 數值有口徑問題（>100%）

SENTIMENT REPORT COMPLETE
