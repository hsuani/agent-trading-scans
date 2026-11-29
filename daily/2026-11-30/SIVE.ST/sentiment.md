# SIVE.ST 情緒報告 (as of 2026-11-30)

資料可用性: Yahoo 相關 CLI 的 cookie/crumb 取得失敗，但 recommendations、rec_summary、insider、major_holders 仍有回傳。Reddit 與 StockTwits 皆失敗 (soft-fail)。

## 1. 分析師共識
- rec_summary (0m 與 -1m 相同): 1 buy / 0 hold / 0 sell / 0 strongBuy / 0 strongSell。覆蓋極薄，只有 1 位分析師。
- recommendations: 近期評等紀錄只有 1 筆 buy，未見升降評等事件。
- 網路搜尋出現的 TipRanks 頁面: 單一分析師 "moderate buy"，平均目標 kr8.03，對照約 kr3.24 的價格 (日期不明)。另一頁顯示 Northland Buy，目標 $0.84 (OTC 線 SIVEF，非斯德哥爾摩線)。兩者幣別與掛牌線不同，不可直接比較。
- TipRanks 技術面頁面標示 "Negative"，價格低於 50/100/200 日均線，RSI 約 38.7 (日期不明)。

## 2. 散戶社群聲量
- Reddit: 無法取得 (兩個 subreddit 皆失敗)。
- StockTwits: 無法取得 (網域未允許)。
- X / 新聞: 搜尋結果多為德文與財經聚合頁，偏空。主要敘事如下:
  - 11 月股價大跌: 一篇德文報導稱單日跌 6.4%，收 €1.32，並歸因於半導體指數約 6% 的回檔。
  - Longbridge 週報稱 OTC 線單週跌 27.62%，並提到第二季淨銷售額年減 12%。確切日期無法確認。
  - 第三季中報預定 11/26 發布。搜尋結果未能確認實際公布內容與市場反應。
- 聲量: 無法量化，定性判斷為低至中等，以新聞與財經聚合站為主。
- 主要主題: 半導體族群拖累、Q2 營收下滑、CPO (co-packaged optics) 題材與 CEO 訪談後的反應。
- 傾向: 偏空至中性，信心低。

## 3. 內部人交易 (6 個月)
- insider 工具回傳空陣列，6 個月內無可見內部人買賣紀錄。
- 淨額: $0 買 / $0 賣 (不代表確定無交易，可能是資料源缺漏)。

## 4. 股權結構
- insidersPercentHeld: 21.3%
- institutionsPercentHeld: 18.3%
- institutionsFloatPercentHeld: 23.2%
- institutionsCount: 58

## 綜合情緒分數
- **綜合: 中性偏空 (信心: 低)**
  - 分析師面: 只有 1 位 buy，樣本太小，權重低。
  - 價格與技術面: 11 月大幅下跌，技術面偏弱，偏空。
  - 內部人面: 無資料，中性。
  - 散戶面: 資料缺失，只能依新聞推估，偏空但證據弱。
- **背離旗標: 無法判定**。散戶資料缺失，無法比較散戶與分析師傾向。

## 資料品質警示
- 分析師樣本僅 1 人，結論幾乎不具統計意義。
- 網路搜尋的價格與目標價跨越不同日期與不同掛牌線 (斯德哥爾摩 SEK、OTC USD、法蘭克福 EUR)，未能統一換算，不宜直接比較。

SENTIMENT REPORT COMPLETE
