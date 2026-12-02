# Sentiment — 3260.TW (威剛 ADATA) as of 2026-12-02

## 資料來源狀態
- `pipeline/tools/yf.py` 沒有 `ratings` 與 `holders` 子命令（會回報 invalid choice）。對應改用 `rec_summary`、`recommendations`、`insider`、`major_holders`、`inst_holders`。
- 即時 yf 呼叫全部回傳空陣列（Cookie/crumb 取得失敗，ConnectionError）。
- 快取 `prices/yf/3260.TW.json`（_refreshed_at 2026-12-02T01:59:32+00:00）的 recommendations、rec_summary、insider、major_holders、inst_holders 全部是空陣列，_misses 為空。快取本身是今天更新的，所以是 yfinance 對 3260.TW 就沒有這些資料，不是快取過期。
- Reddit（r/stocks 搜尋）：WebFetch 被拒（Claude Code 無法連線 www.reddit.com），無資料。
- StockTwits：api.stocktwits.com DNS 解析失敗，被判定為不在本 session 允許網域內。需要在 session 網路設定中允許該網域後才能重試，本次未重試。
- WebSearch 可用，但結果多為 2026 年 7 月至 10 月的資料，沒有 2026 年 12 月的討論。

## Analyst consensus
DATA_UNAVAILABLE。快取與即時 yf 皆無 rec_summary 與 recommendations 紀錄，無法得出 buy/hold/sell 分布，也無法確認近期升降評等與目標價變動。
- 僅有的外部參考來自 investing.com 共識頁（日期不明，約為 2026 年 7 月時的快照）：1 位分析師、評級 Buy、12 個月平均目標價 455 TWD。樣本只有 1 家、日期不明，未經核實，不採為正式共識。

## Retail social
- Reddit：DATA_UNAVAILABLE（連線被拒）。
- StockTwits：DATA_UNAVAILABLE（網域不可連線）。
- X / 新聞與論壇（WebSearch）：
  - CMoney 股市爆料同學：網友多認為投信已久未買超、機構偏向觀望，若投信回補可能支撐股價（以下為搜尋摘要的轉述，非原文）。
  - 同一批討論也有人看好 DRAM、DDR6 等高階記憶體的長期需求，並期待財報後回到 400 元附近。
  - HiStock 籌碼頁顯示的三大法人明細停留在 2026 年 7 月前後，外資與投信買賣方向反覆，無法定位到 12 月。
- 聲量：DATA_UNAVAILABLE。搜尋結果沒有可比較的日期分布，無法量化與平常相比的聲量。
- 散戶傾向：偏觀望、多空並存，沒有明確單邊情緒。
- Themes（重複出現的主題）：
  1. 投信是否回補買超（機構動向分歧）。
  2. 記憶體價格循環與獲利能否延續（多方看 DRAM 與 DDR6 需求，空方怕週期反轉）。
  3. 股價高波動與短期賣壓的不確定性。

## Insider activity
DATA_UNAVAILABLE。yf insider 回傳空陣列，無法計算近 6 個月淨買賣金額，也無法辨識 CEO / CFO 或其他人的交易。
- 淨買入 / 淨賣出：DATA_UNAVAILABLE。
- 關鍵人員：DATA_UNAVAILABLE。

## Ownership shifts
DATA_UNAVAILABLE。major_holders 與 inst_holders 皆為空陣列，無法判斷機構集中度趨勢。
- 搜尋摘要提到外資與投信的買賣方向在不同時段反覆，但沒有可核對的持股變化數字，只能當作定性背景，不作結論。

## 價格脈絡（僅供參考）
- 搜尋結果中的價位互相矛盾（10 月時有 346.5 至 350 TWD 與 383 至 457.5 TWD 等不同數字，日期不一），無法確認 12 月的基準價；market.md 顯示今日技術面快照收盤約 $285.50。

## Net sentiment score
- Composite：**neutral（信心：低）**。
  - 理由：分析師面、內部人與籌碼面（yf 與 HiStock 近期資料）皆無可用資料，Reddit 與 StockTwits 無法連線，只剩過時或日期不明的論壇片段與搜尋摘要，多空並存，沒有足夠證據支持偏多或偏空。
- Divergence flag：**無法判定**。缺乏近期分析師分布，無法與散戶傾向比較。

## 缺口與後續
1. 修正 yf 呼叫（`ratings` 與 `holders` 無效，應改為 `rec_summary` 與 `major_holders`）。
2. 3260.TW 的 yf 快取持續為空（2026-12-01 與 2026-12-02 皆然），應確認 refresh 流程是否對此 ticker 有特殊排除。
3. 需要 session 網路允許 api.stocktwits.com 與 Reddit 才能補抓社群資料；12 月論壇資料可改由 CMoney、HiStock 依日期篩選取得。

SENTIMENT REPORT COMPLETE
