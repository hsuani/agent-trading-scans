# Sentiment — 6830.TW (汎銓) as of 2026-12-21

資料可得性：Yahoo 部分端點被 agent proxy 阻擋（query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com 回 403），Reddit 與 StockTwits 無法連線（StockTwits 域名無法解析）。以下以 yf 工具可取得的快取資料與 WebSearch 結果為主，信心偏低。所有資料以 2026-12-21 為準，之後的資料視為未知。

## Analyst consensus
資料可用性：部分可用（覆蓋家數極少）。
yf rec_summary（period 0m）：1 strong buy / 0 buy / 0 hold / 0 sell / 0 strong sell，合計 1 家。買進比例 100%（樣本僅 1 家，不具統計意義）。
yf recommendations（歷史評等變動）：回傳為當期單筆彙總，無歷史升降評等紀錄。
目標價：DATA_UNAVAILABLE。WebSearch 未找到任何券商 2026 年目標價數字。
Recent moves：DATA_UNAVAILABLE（無可查證的近期升降評等）。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/wallstreetbets 與 r/stocks 的 JSON 端點無法連線，未取得樣本）。
- StockTwits / X：StockTwits DATA_UNAVAILABLE（域名無法解析，需於 session 網路設定中允許 api.stocktwits.com）。X 端 WebSearch 未回傳可辨識的散戶貼文，無法估算提及量。
- 新聞與媒體氛圍（替代指標，非散戶原始貼文）：營運面報導偏正向，包括 2026 年 11 月營收創月度新高（年增約 33%）、1 至 11 月累計營收 25.04 億元（年增 27.41%），以及矽光子與 CPO 相關業務的題材敘事（MSS HG 自研矽光子檢測設備，2026 年 11 月 5 日於竹北亮相，市場關注其首批付費訂單）。
- 同期報導也提到股價自高點回檔超過三成，以及 12 月初單日大幅震盪（約 +9.9% 與 約 -9.9% 的快照，兩者日期標示不完整，需交叉確認）。
- 注意股相關報導：Goodinfo 列有一筆汎銓第一次無擔保轉換公司債於櫃買市場觸發注意股規定，以及 12/07 一則「澄清媒體報導」公告，內容未能讀取，需人工核對。
- Themes（自新聞推估，非散戶原文）：AI 晶片失效分析需求、矽光子 / CPO 題材、2026 年內部營收年增 30%~50% 目標、獲利率與新廠折舊壓力、股價波動與可轉債稀釋疑慮。

## Insider activity
資料可用性：DATA_UNAVAILABLE。yf insider 回傳空清單，無法區分「真的無交易」與「端點被阻擋」，故不以 0 計。
WebSearch 僅得到 2026 年 4 月至 6 月的持股申報摘要（玩股網：董監持股比例自 12.39% 降至 11.93%，之後頁面顯示 0.00%，資料不一致，不可採信）。無 CEO / CFO 具體買賣金額與日期。
Net 6mo：DATA_UNAVAILABLE（不計算淨買賣金額，避免以不完整資料推論）。
公司於 2026 年曾辦理現金增資（Goodinfo 公告列表有「收足股款暨增資基準日」紀錄），增資可能改變持股基數，解讀董監持股比例時需考量。

## Ownership shifts
yf major_holders（快取/部分回傳）：
- insidersPercentHeld：22.31%
- institutionsPercentHeld：9.94%
- institutionsFloatPercentHeld：12.80%
- institutionsCount：9

機構持股趨勢（時間序列）：DATA_UNAVAILABLE。
法人買賣超最後可得資料為 2026-06-26：外資 -6 張、投信 0 張，屬於半年前的資料，無法代表 12 月狀態。
約 2026-06-12 前後一週：外資買超約 1,583 張、投信賣超約 40 張（來自注意股報導，僅供參考）。

## Net sentiment score
Composite: **neutral（信心：低）**

依據：
- 分析師面：樣本僅 1 家且為 strong buy，覆蓋極薄，偏正向但不具代表性。
- 散戶面：Reddit、StockTwits 全數不可得，無法判定散戶語調。新聞敘事偏正向（營收創高、題材），股價波動與可轉債、澄清公告則偏負向或不確定。
- 內部人面：無可靠資料。
- 機構面：最後可得資料已逾半年，且外資方向不一致，無法判定近期流向。

Divergence flag: **無法判定**。散戶語調資料缺失，無法比較與分析師傾向是否相反。

注意事項：
1. 信心低，主要來源是新聞與單一評等，不可視為完整情緒訊號。
2. 需補查：Reddit 與 StockTwits 可連線後重跑、Goodinfo 三大法人 12 月資料、12/07 澄清公告內容、可轉債條件與稀釋影響。
3. 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
