# Sentiment — 3289.TWO (宜特 iST) as of 2026-12-22

資料品質總結：本次大部分即時來源不可用。yf 的 recommendations、rec_summary、insider 回傳空值（Yahoo cookie/crumb 與 guce/query 主機遭 proxy 403 阻擋）；Reddit 與 StockTwits 無法存取；WebSearch 找到的最新股價與分析師資料停留在 2026 年 7 月至 9 月。下列數字多數為過期快照，請勿當作 12 月底的現況使用。2026-07-21 的舊版 sentiment.md 寫的「1 BUY / 100% 買進」與 205 TWD 目標價已超過五個月，本次不沿用其結論。

## Analyst consensus

**DATA_UNAVAILABLE（當期評級分布）**：yf rec_summary 與 recommendations 回傳空值，無法確認最新 buy / hold / sell 家數。

網路快照（時點不一，均早於 2026-12）：
- Investing.com：12 個月平均目標價 205 TWD，標示 1 位分析師給予買進（PT 205）。
- TradingView：列出 1 位分析師目標價 161 TWD，註明近三個月僅 1 位給出評級。
- 兩個來源的目標價差距約 27%，可能是不同分析師或不同時點，無法調和。
- 近期評級變動：無可驗證的升評或降評紀錄。

估值與股價參考（非分析師資料）：StatementDog 9 月初資料顯示 PE 約 30.2x、PB 約 2.6x；MONEY LINK 9/18 報價 136.5 TWD；Investing.com 52 週區間約 98.3 至 219 TWD。

## Retail social

- **Reddit**：無法存取（WebFetch 回報 unable to fetch www.reddit.com）。r/wallstreetbets 與 r/stocks 的 3289 搜尋未取得任何樣本，無法評估提及量或多空傾向。
- **StockTwits**：api.stocktwits.com DNS 解析失敗（需在 session 網路設定中允許該網域）。依規則軟失敗，不估算。
- **X / 新聞社群**：WebSearch 找不到 2026 年 12 月的零售或社群情緒文章。搜尋結果只有月營收報導與舊股價頁。
- **提及量**：無法量化，標示 DATA_UNAVAILABLE。
- **Themes**：無新的可驗證主題。2026 年 7 月舊報告提到的 CPO 矽光子、次 2 奈米 ALD 材料驗證、AI ASIC 驗證等題材，僅能作為歷史敘事參考，本次未在 12 月來源中找到佐證。
- **Retail tilt**：無法判定（mixed / unknown）。

基本面新聞（影響零售情緒的背景，非社群資料）：
- 11 月合併營收約 4.31 億 TWD，月增 19.5%，年增 7.5%；1–11 月累計約 41.89 億 TWD，年減 4.9%。
- 2026 Q2 EPS 約 1.03 TWD，季減約 50%、年減約 31%。
- 2026 年 3 月自結合併營收約 3.49 億 TWD，歸屬母公司淨利約 1.95 億 TWD，年增約 2.14 倍。
- 公司曾因股票交易達公告注意標準而公布自結財報，並完成現金增資（發行新股約 1.2 萬張，屬稀釋事件）。

## Insider activity

**DATA_UNAVAILABLE（6 個月淨買賣金額）**：yf insider 回傳空值，無法計算 6 個月內董監與經理人買賣金額。

搜尋所得的唯一申報紀錄來自 wearn 申報轉讓表：114/04/17（2025 年 4 月）經理人林榆桑申報轉讓 10 張。該紀錄已超過 6 個月，且頁面未顯示 2026 年資料，不納入淨額計算。

建議以公開資訊觀測站（MOPS）「董監事持股轉讓事前申報／事後申報」查詢 2026 年 6 月至 12 月的紀錄，才能補足此項。

## Ownership shifts

來源：yf major_holders（快取回傳，可信度低）。
- 內部人持股比例：約 17.5%（insidersPercentHeld 0.1755）
- 機構持股比例：約 2.8%（institutionsPercentHeld 0.0277）
- 機構家數：6
- 無歷史季度比較，無法判斷集中度趨勢。
- 機構持股比例偏低可能反映 TPEx 小型股的持股結構，或快取資料的欄位定義與實際不一致，需以 MOPS 大股東與外資持股資料交叉確認。

## Net sentiment score

Composite：**neutral（中性）**，信心度 **低**（約 25/100）

理由：
- 分析師面：無法驗證當期評級；最近可見的網路快照僅 1 位分析師且目標價有分歧，樣本太小，不足以定調。
- 零售面：Reddit、StockTwits 皆不可用，無樣本。
- 內部人面：6 個月淨買賣無資料，無法判斷有無減持或增持訊號。
- 基本面背景：11 月月營收回升，但 Q2 EPS 大幅下滑，1–11 月營收年減，正負訊號並存。

Divergence flag：**無法判定（DATA_UNAVAILABLE）**。分析師與零售傾向兩側都缺少 12 月資料，無法確認兩者是否背離。

後續需補充的資料：
1. 2026 年 12 月的券商評級與目標價（需 Yahoo 或 Bloomberg 可存取）。
2. Reddit 與 StockTwits 的 3289 相關樣本（需 session 網路設定允許）。
3. MOPS 2026 年董監事持股轉讓申報。
4. 外資與投信近 6 個月買賣超（TWSE/TPEx 公開資料）。

SENTIMENT REPORT COMPLETE
