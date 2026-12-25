# Sentiment — UUP as of 2026-12-25

UUP 為 ETF（Invesco DB US Dollar Index Bullish Fund），非公司，無分析師評級覆蓋。本報告以美元指數（DXY）與聯準會利率預期作為情緒主軸；insider 與 holders 依規定略過。

## Analyst consensus
DATA_UNAVAILABLE。`rec_summary` 與 `recommendations` 回傳空陣列，ETF 本身亦無個別分析師評級。
- 外部參考（Zacks，日期不明）：UUP 評為 Zacks ETF Rank #3（Hold），風險等級 Medium。
- 無近期目標價或升降評變動可引用。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。兩個 search.json 端點皆無法連線（Reddit 來源遭拒）。
- StockTwits：DATA_UNAVAILABLE。`api.stocktwits.com` 無法解析，需在 session 網路設定中允許該網域後才能重試。
- X / 新聞聲量：WebSearch 結果稀少，且多為 SEO 型內容（Barchart、Zacks、Yahoo Finance 的 "Great Dollar Dump 2026" 系列）。無可靠的提及次數估計，聲量無法定性比較。
- 傾向：無法從零售端直接判定。新聞端偏中性。
- 主題（由新聞標題歸納）：
  - 美元「強勢延續」與「回落」兩派並存。
  - 聯準會是否升息或暫停升息，是市場焦點。
  - 美元走強是否可持續的質疑。
- 代表性標題（≤15 字）：「fed might halt the us dollar rally」（FXStreet，2026-12-08）。

## Macro driver (DXY / Fed)
- 2026-12-10 DXY 盤中高點約 105.76（21 個月高點），12-11 約 105.46，12-14 約 105.89。以上為搜尋摘要數字，未經行情來源驗證。
- 搜尋摘要稱 DXY 連續七週上漲，但未取得原始來源確認。
- 搜尋結果提到聯準會當週可能升息，但未找到聯準會聲明原文，無法確認實際決議。
- 2025 年底的舊文章（DXY 約 98–99、市場預期降息）與 2026 年 12 月脈絡衝突，已排除，不採用。

## Insider activity
略過（ETF，依規定）。

## Ownership shifts
略過（ETF，依規定）。major_holders 回傳空陣列。

## 基金基本面（僅供脈絡）
- 資產規模（搜尋摘要）：約 3.959 億美元（395.9M USD）。
- 年費率：0.70%。
- 數字來源為搜尋摘要，日期不明，未經 yf 工具驗證。

## Net sentiment score
Composite: **neutral**（信心：低）。
- 分析師端：無資料，ETF 無覆蓋。
- 零售端：全部來源不可用（Reddit、StockTwits 失敗；X 聲量無法量化）。
- 新聞 / 宏觀端：美元近期偏強但聯準會方向不明，市場對美元是否續強有分歧。

Divergence flag: **no（無法判定）**。零售與分析師兩端皆無可用資料，無法比較傾向是否相反。

資料缺口：Reddit、StockTwits、yf 分析師與持股資料全部不可用。若要提高信心，需允許 api.stocktwits.com 與 Reddit 來源，並取得聯準會 12 月決議原文與 DXY 行情驗證。

SENTIMENT REPORT COMPLETE
