# Sentiment — 4908.TWO (前鼎) as of 2026-12-14

資料可信度提醒：本次 yfinance 工具（rec_summary、recommendations、insider）回傳空陣列，Reddit / StockTwits 無法直接存取，社群與股價資料主要來自 WebSearch 摘要，且各來源日期與股價互有出入。下列結論信心偏低。

## Analyst consensus
- 買進 / 持有 / 賣出分布：DATA_UNAVAILABLE（yf rec_summary 回傳空陣列，無法取得 2026-12 的評等分布）。
- 近期升降評與目標價變動：DATA_UNAVAILABLE（yf recommendations 回傳空陣列）。
- 網路搜尋結果：未找到任何針對 4908 的 2026 年 12 月券商評等或目標價。Investing.com 繁中頁面表示分析師意見「目前不支援」。
- 注意：搜尋結果中的券商目標價（大和買進、摩根士丹利中立 200 元、目標價 440 元、290 元等）都是「全新（2455）」的資料，與本股無關，已排除。
- 唯一與本股有關的法人資訊：富果研究 2026-04-17 法說會摘要，內容為營運展望，未提評等。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：未取得可用資料。直接搜尋與網頁抓取受限，WebSearch 也未回傳任何 Reddit 貼文。
- StockTwits / X / Threads：未取得可用資料，同上。
- PTT 與論壇：WebSearch 僅回傳新聞與個股頁面，未找到可引用的 PTT 股版或 Dcard 討論串。
- 聲量：DATA_UNAVAILABLE（無法量化提及次數；從搜尋結果看，媒體與入口網站的主題文章有一定數量，但無法判斷是否高於平常水準）。
- 搜尋到的媒體與部落格偏向「長線有 CPO 題材、短線看營收」，屬於專業或半專業內容，不算散戶原始情緒。
- 代表性觀點（媒體摘要，非散戶原文）：
  - 偏多：「輝達推出支援 CPO 交換器後，前鼎最高價達 91.7 元」（uanalyze 文章）。
  - 偏保守：「營收大幅衰退與本益比偏高的雙重壓力」（2026-01 底文章）。
- 主題：
  1. CPO 外置光源（ELS / ELSFP）題材，市場以未來放量預期定價。
  2. 雷射 CoC 產線，預計 2026Q3 底完工。
  3. 營收年增率明顯轉正（10 月營收年增 47.42%，1–9 月年增 26.78%）。
  4. 本益比偏高，短線震盪大。
- 股價近期波動：12/08 收 139.0（+6.92%），12/11 盤中 129.5（-9.76%）。市值約 101.29 億 TWD（Wantgoo）。

## Insider activity
Net 6mo: DATA_UNAVAILABLE（yf insider 回傳空陣列，無法區分「無交易」與「資料缺漏」）。
- 持股資料：Yahoo（yf major_holders）顯示內部人持股 44.18%，機構持股 0.82%，機構家數 3。這些數字與 Goodinfo 的「董監持股約 13.1%」明顯不一致。內部人持股比例可能包含大股東或計算口徑不同，未確認，不採用為結論。
- 質押比例：Goodinfo 顯示 0%（搜尋摘要，未核實）。
- 千張大戶持股：Goodinfo 快照（2026/10/16）顯示千張以上大戶約 41%。該數字來自搜尋摘要，日期為 10 月，非 12 月資料。

## Ownership shifts
- 機構持股：yf major_holders 顯示機構持股 0.82%（占總股本），機構家數 3。TW 個股的 Yahoo 機構口徑通常偏低，此數字僅供參考，無法判斷趨勢。
- 趨勢：DATA_UNAVAILABLE（無歷史季度的機構持股變化）。
- 千張大戶持股：有一篇文章提到「千張大戶持股回升」，但日期與數字未能核實，此處僅記錄為待驗證。

## Net sentiment score
Composite: 中性（neutral），信心：低。
- 分析師面：DATA_UNAVAILABLE，無法判定。
- 散戶 / 媒體面：偏多題材與偏保守營運評論並存，未形成一致方向；近期股價由 139 跌至 129.5，短線情緒偏震盪。
- 內部人面：DATA_UNAVAILABLE。
- 主要依據是題材與營收數字，而非實際的情緒數據。若取得更完整的 PTT 或 Reddit 資料，結論可能改變。

Divergence flag: 無法判定（分析師資料缺漏，無法比較散戶與分析師的傾向）。

## 資料來源與缺口
- yf rec_summary / recommendations / insider：空陣列，視為 DATA_UNAVAILABLE（非 cache 錯誤，已依指示未捏造數字）。
- yf major_holders：有回傳，但與 Goodinfo 數字衝突，已標註。
- Reddit / StockTwits：直接存取受限（proxy 403，yahoo 與 cnyes 等主機亦被拒），未取得。
- 網路搜尋：股價資料衝突（例如 2025-04 約 70 元、11/20 收 125.50、10/25 約 197 元），僅採用日期最近且可交叉驗證的 12/08 與 12/11 數字。
- 所有數字依 TWD 單位表示：市值 101.29 億 TWD；10 月營收 0.93 億 TWD；1–9 月營收 8.01 億 TWD；7 月單月獲利約 0.24 億 TWD。以 EPS 約 2.8 與市值推算，股數約 7,800 萬股，與 0.79 元單季 EPS 相符，單位一致。

SENTIMENT REPORT COMPLETE
