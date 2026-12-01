# Sentiment — 3260.TW (威剛 ADATA) as of 2026-12-01

## 資料來源狀態
- `pipeline/tools/yf.py` 不支援 `ratings` 與 `holders` 這兩個子命令，可用的是 `rec_summary`、`recommendations`、`insider`、`major_holders`、`inst_holders`。
- 即時 yf 呼叫全部回傳空陣列（Cookie/crumb 取得失敗，ConnectionError）。
- 退回快取 `prices/yf/3260.TW.json`（_refreshed_at 2026-12-01T10:13:16+00:00）：recommendations、rec_summary、insider、major_holders、inst_holders 全部為空陣列，_misses 為空。同批次其他股票（如 2330.TW）快取內容完整，故此為 3260.TW 專屬的空資料，不是整體快取失效。
- Reddit / StockTwits：依任務指示改用 WebSearch，本次未直接請求這兩個來源。

## Analyst consensus
DATA_UNAVAILABLE。快取中無 rec_summary、recommendations 紀錄，無法得出 buy/hold/sell 分布，也無法確認近期升降評等與目標價變動。
- 僅有的一則外部搜尋結果（investing.com 共識頁）顯示「Buy」，且只根據 1 位分析師，12 個月平均目標價 455 TWD。此資訊日期不明、樣本僅 1 家，未經驗證，不採為正式共識。

## Retail social
- 網路搜尋未能取得 2026 年 12 月的網友討論，最新可見內容停在 2026 年 10 月底，屬於過時資料。
- CMoney 股市爆料同學討論區：有網友觀察投信long時間未買超、機構偏向觀望；也有「威剛上1000」之類的樂觀喊法。整體偏觀望與謹慎。
- histock 個股討論區（2026 年 7–8 月）：標題多為「可以買進？」「買被殺」「是不是壓力很大？」，多空並存。
- 引述（搜尋摘要，非原文全文）：「投信久未看到買超」類觀察。
- 聲量：無法量化與平常的比較，搜尋結果無足夠日期資料，只能定性為「資料不足」。
- 主題：投信與外資動向分歧、高本益比與股價波動、獲利創高（前三季 EPS 約 101.47 TWD，搜尋摘要標題稱「第二家百元獲利」，尚未用財報核對）。
- StockTwits / X：未取得可用資料。

## Insider activity
DATA_UNAVAILABLE。快取 insider 為空陣列，無法計算近 6 個月淨買賣金額，也無法辨識 CEO / CFO 等人的交易。

## Ownership shifts
DATA_UNAVAILABLE。快取 major_holders、inst_holders 為空，無法判斷機構集中度趨勢。
- 搜尋摘要提到 2026 年 8 月外資轉為買超、投信連續賣超，屬片段資訊，未經籌碼資料核對，僅供參考。

## 價格脈絡（僅供參考，非本報告核心）
- 搜尋結果出現的價位互相矛盾：10/15 收 350 TWD、10/30 收 346.5 TWD（Statementdog、nstock），但英文頁面另有 383、400.5、457.5 TWD（日期不明）。52 週區間 88.9–525 TWD。
- 因價格基準無法確認，本報告不據此推估估值或情緒溫度。Statementdog 的 P/E 約 4.39 與英文頁面的 trailing P/E 約 19–20x 差距甚大，兩者不可同時採信。

## Net sentiment score
- Composite：**neutral（信心：低）**。理由：分析師面與內部人、籌碼面皆無資料，只剩過時的論壇片段，多空並存。
- Divergence flag：**無法判定**。缺乏近期分析師分布，無法與散戶傾向比較。

## 缺口與後續
1. 修正 yf 呼叫：`ratings` / `holders` 非有效子命令，應改用 `rec_summary` 與 `major_holders`。
2. 3260.TW 快取為空，需確認其 refresh 流程（2026-11-30 的 PRICE_DATA_UNAVAILABLE 是否與 yf 快取同源），並重新抓取 rec_summary、insider、holders。
3. 12 月論壇資料需另行取得（CMoney、histock 依日期篩選），或在 Reddit / StockTwits 可連線時補抓。

SENTIMENT REPORT COMPLETE
