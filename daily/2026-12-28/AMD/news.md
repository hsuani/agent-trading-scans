# News — AMD as of 2026-12-28

> 資料說明: (1) `pipeline/tools/yf AMD news` 因 proxy 403 失敗, 公司新聞全部來自 WebSearch, 未能以 yfinance 交叉驗證, 列為 DATA_UNAVAILABLE 的部分已標註。(2) 系統當前日期為 2026-12-27, 2026-12-28 之後的資訊一律視為未知。(3) 搜尋來源之間的股價與利率數字互相矛盾, 下方已標註, 未做取捨。

## Top company-specific headlines (last 14d)
- 2026-12-08 — AMD 宣布 Mark Papermaster 升任 president & CTO; Dan McNamara 升任 EVP / 資料中心解決方案集團 (DCSG) GM, 2027 年 1 月接手營運; Forrest Norrod 規劃 2027-09 退休, David Wang 2027-03 退休; Fei-Fei Li 領導 AMD Research (AMD newsroom 為主, 次要來源 247wallst / unusualwhales 報導一致)。Impact: neutral。1 行理由: 管理層交接有序, 但 DCSG 主帥 (資料中心營收核心) 更替與 2027 年連續退休, 短期屬執行風險而非基本面變化。
- 2026-12-03 — 資料中心 AI 客戶面消息 (WSJ 報導 OpenAI 未達內部第四季營收目標, 日期為 2026-12-03, 超出 14d, 僅列為背景)。Impact: bearish (背景)。1 行理由: OpenAI 為 AMD MI450 首批 1 GW 部署的關鍵客戶, 其營收進度直接影響 AMD AI 加速器需求預期。來源: StockStory 轉述 WSJ, 單一來源, 未能於原文驗證。
- DATA_UNAVAILABLE — yfinance 新聞清單 (`pipeline/tools/yf AMD news --limit 30`) 無法取得, 公司級新聞覆蓋不完整, 可能遺漏 12-13 至 12-27 之間的財務 / 合約 / 法規事件。
- 已排除 (churn / 未能驗證): 12-09 單日 +4.4% 漲幅 (價格動作, 非新聞); 12-17 StockStory「股價大漲」但未說明原因; 12-15 journalarta「漲 102.5%」與 yfinance 52 週漲幅 123% 不一致, 來源品質低; 12-14 Motley Fool 價格 ~$123 與其他來源明顯衝突, 視為不可靠。

## Sector macro
- 2026-12-09 — FOMC 升息 25bp, 投票一致 (12-0), Chair Kevin Warsh 形容為移除第二劑寬鬆 (centralbanking.com / Fed 新聞稿)。點陣圖: 9 位官員預期 2027 年再升 2 次, 8 位預期升 3 次, 1 位預期降 2 次; 年底 2027 中位數 4.6% (Schwab 摘要)。Impact on 半導體: bearish。1 行理由: 高 beta (beta 2.57) 成長股對折現率敏感, 升息循環延長壓抑估值; 目標利率區間來源衝突 (4.00%–4.25% vs 由 3.50%–3.75% 升 25bp 推算的 3.75%–4.00%), 以 Fed 官方新聞稿為準, 本報告未確認最終數字。
- 2026-12-09 — 聯準會 2027 利率路徑預期 (承上); 若市場持續定價 2027 升息, 資料中心 capex 融資成本與超大規模雲端客戶資本支出預期為主要傳導管道。Impact on 半導體: bearish (偏向估值面)。
- DATA_UNAVAILABLE — 關稅、出口管制 (對中國 MI 系列), 供應鏈 (台積電 N2/N3 產能), 地緣事件於 12-13 至 12-27 期間的新聞未能於本次搜尋取得, 不列出推論。

## Peer signals
- NVDA — 12-07 據一篇分析報導, Nvidia 10-Q 延遲並揭露內控缺陷, 單一來源, 未能驗證; 若屬實則為 AI 加速器板塊的情緒性利空, 會連動 AMD 估值。
- AVGO — 12-11 標題「Broadcom 自研晶片放量, 測試 AMD 模式」(journalarta), 來源品質低, 僅列為方向性訊號: 客戶自研 ASIC 趨勢是 AMD 的中期競爭風險。
- OpenAI (非上市, 關鍵客戶) — 見上方背景條目。

## Forward calendar (next 14d)
- 2026-12-28 至 2027-01-10 — 無已確認的 AMD 財報日。yfinance 估計下一季財報約 2027-02 初 (`earningsTimestampStart` 推算 2027-02-02 附近, 標註為 estimate, 超出 14d 窗口)。
- 2027-01 初 — McNamara 正式接手 DCSG 營運領導 (AMD 12-08 公告所列), 屬管理層交接, 預期影響中性。
- DATA_UNAVAILABLE — 美國 CES 2027 (AMD 通常於 1 月初有產品發表) 日期與 AMD 出席資訊未於搜尋中確認, 不列為已知事件。
- 下次 FOMC 會議日期未於搜尋中確認, 不列為已知事件。

## Net read
近 14 天 (12-13 至 12-27) 的公司層級新聞以管理層重組為主, 屬中性偏謹慎, 未出現財報、併購、法規或重大合約的直接衝擊, 但新聞覆蓋因 yfinance 失敗而不完整。最重要的負面背景是 12-09 聯準會升息並釋出 2027 再升息的點陣圖, 對高 beta 半導體估值形成壓力, 且 OpenAI 營收進度不如預期 (12-03, 超出 14d) 削弱 MI450 需求能見度; 正面則為管理層交接有序且無重大負面事件揭露。yfinance 快照 (12-27 盤中 13:02 UTC 快取) 顯示收盤前價格 $481.10, 較前收 $487.62 下跌 1.34%, 距 2026-10-06 歷史高點 $658.52 約 -27%; 分析師共識目標價均值 $643.33 (49 位), forward P/E 27.3。新聞面淨傾向: 偏空 (bearish), 強度中等 (moderate)。信心程度: 低至中, 因公司級新聞來源不足且價格資料互相矛盾。

NEWS REPORT COMPLETE
