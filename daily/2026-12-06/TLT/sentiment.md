# Sentiment — TLT as of 2026-12-06

> 資料完整度低。Yahoo 類工具回傳空值、Reddit 與 StockTwits 無法連線，本報告主要依賴 2026 年 5 月至 9 月的新聞與自動化摘要，並非 12 月當期資料。

## Analyst consensus
不適用。TLT 為 ETF，無個股式分析師評級。`rec_summary` 與 `recommendations` 工具皆回傳空陣列（Yahoo cookie/crumb 取得失敗），無 buy/hold/sell 分布，也無目標價變動可報。

## Retail social
- Reddit: r/wallstreetbets 與 r/stocks 搜尋皆被拒絕存取（Claude Code 無法連線 www.reddit.com），無法取得樣本帖文與 tilt。
- StockTwits / X: StockTwits 網域 `api.stocktwits.com` 在本環境無法解析（DNS 失敗），需在 session 網路設定中允許該網域後才能重試。X 端無可用資料。
- 替代來源（新聞與平台聚合，時效偏舊）:
  - Invezz 2026 年 9 月報導：TLT 跌至約 80 美元，為 2025 年 7 月以來最低，AI 情緒分數 18/100（偏空）。該文同時提到當月資金流入增加。
  - Invezz 2026 年 5 月報導：出現多年來最大單週資金流出，並給出 Sell 觀點，預期價格續探 80 美元心理關卡。
  - ETF.com 文章論點偏逆勢：殖利率升高後，耐心的長線投資人可能獲得較佳報酬。
  - TipRanks 投資人情緒標示為 Very Positive，TradingView 技術摘要 1 週與 1 月皆為 Sell。平台情緒依使用者活動計算，屬弱訊號。
- 聲量: 無法量化。未取得可比較的提及次數，故無法判斷相對常態的高低。
- Themes（自新聞與摘要歸納）:
  - 長端殖利率上升是價格下跌的主因，多數論述圍繞 30 年期殖利率是否突破關鍵門檻（5% 附近）。
  - 聯準會累計降息 75 個基點後，利率路徑仍不確定，市場對降息幅度與時點存在分歧。
  - 「低價是否為買點」的逆勢論點，認為高殖利率提供了進場報酬。
  - 資金流向: 自動化 ETF 流量提醒多數未標註日期，數字互相矛盾（例如 52 週價格區間分別列為 84.89–101.64 美元與 133.19–155.12 美元，顯示來源期間不一致），無法採信為當期資金流。

## Insider activity
不適用。ETF 無內部人交易申報，本段依規格略過。

## Ownership shifts
不適用。依指示略過 `major_holders` 分析。

## Net sentiment score
Composite: 偏空（信心低）。依據為 2026 年 9 月前後的新聞語氣與平台技術評級偏空，但資料為 3 個月前，且缺少 12 月當期的 Reddit、StockTwits 與資金流資料，無法確認當前情緒。

Divergence flag: 無法判定。因無分析師評級分布，無法比較零售與分析師的傾向。

## 資料缺口與後續建議
1. 允許 `api.stocktwits.com` 網域後重試 StockTwits 串流。
2. Reddit 需另尋可用管道（例如透過已授權的搜尋工具），目前無法取得樣本。
3. 取得可信的 TLT 週度資金流（shares outstanding 變化）與 2026 年 11 月至 12 月的利率新聞，以更新情緒判斷。
4. Yahoo 類資料恢復後，再確認 rec_summary 是否有值（ETF 通常無此資料，預期仍為空）。

SENTIMENT REPORT COMPLETE
