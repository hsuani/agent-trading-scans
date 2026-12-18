# Sentiment — 5475.TWO (德宏) as of 2026-12-18

注意：本次資料覆蓋率很低。Yahoo Finance 與 TWSE 端點被代理以 403 擋下，Reddit 與 StockTwits 也無法存取，因此分析師共識、內部人交易與散戶社群三大項目都無法用結構化資料取得，以下結論主要來自網路搜尋的零散報導，可信度低。

## Analyst consensus
無法取得。`yf 5475.TWO rec_summary` 與 `recommendations` 皆回傳空陣列（Yahoo 端點遭代理擋下）。目前無法提供 buy/hold/sell 分布、近期升降評等或目標價變動。搜尋結果中沒有可確認的 2026 年券商目標價。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法存取（WebFetch 回傳無法連線 www.reddit.com）。散戶熱度量與語氣傾向皆無資料。
- StockTwits：無法解析 api.stocktwits.com（DNS 失敗），需要在 session 網路設定中允許該網域後才能重試。
- X / 新聞：一般網路搜尋未找到 2026 年 12 月的散戶情緒文章。可見的 2026 年報導多為股價劇烈波動與估值過高的描述，沒有明確的多空論述。
- 主題（僅依新聞與公司動態推斷，非社群原文）：
  - 中國「反內捲」政策帶動玻纖布報價與銷量回升，市場期待 2026 年轉虧為盈。
  - 董事長劉暉麟表示第 4 季獲利問題不大，2026 年可樂觀。
  - 現金增資與股價波動大、估值極高（TPEx 於 2026/08/27 將其列入注意股，報導引用本益比約 154 倍、股價淨值比約 23 倍）。

## Insider activity
無法取得 6 個月內部人買賣明細（`yf insider` 回傳空陣列）。Goodinfo 摘要（資料日期 2026/10/22）顯示全體董監持股約 10.2%，但未列出近期增減或申報轉讓細節。無法列出 CEO/CFO 或其他人的交易。
- 淨額：不明（0 筆可確認）。

## Ownership shifts
- `major_holders`：內部人持股約 27.9%（與上述董監 10.2% 的口徑不同，可能含大股東或定義差異，需核對）；機構持股約 2.7%（流通股口徑約 3.8%）；機構家數 6 家。
- 機構集中度偏低，但目前沒有時間序列，無法判斷趨勢。

## 股價與公司動態（背景，非情緒指標）
- 股價波動極大：投資網站顯示 52 週區間約 34.05 至 404.50 TWD；多個日期的報價落在 100 至 180 TWD 之間，單日漲跌幅達 ±10% 以上。
- 2026/11/20 Goodinfo 顯示連 2 跌 -31.5 元（-18.86%）。
- 現金增資：董事會於 2026/07/02 通過現金增資發行新股案。money.udn 引述認購價 140 TWD，增資張數約 1.2 萬張（即 12,000 張，約 1,200 萬股）。依此推算金額約 16.8 億 TWD（1.68B TWD），此為自行換算，未經公司公告核對。
- 技術面訊號相互矛盾：2026/10/01 投資網站顯示技術分析為「強力賣出」，均線面為「強力買入」。

## Net sentiment score
- Composite：**neutral（信心：低）**。
  - 分析師面：無資料，無法評估。
  - 散戶面：無資料，只能從公司動態推斷。董事長與產業報導偏正面，但高估值、注意股處置與現金增資稀釋疑慮偏負面。
  - 內部人面：無資料。
- Divergence flag：**無法判定**。缺少分析師與社群的可比資料，不能比較 retail 與 analyst 的方向。
- 解除限制的條件：(1) 允許 Yahoo 相關網域（query2.finance.yahoo.com、guce.yahoo.com）或提供替代來源以取得 rec_summary 與 insider；(2) 允許 www.reddit.com 與 api.stocktwits.com；(3) 補充 TWSE 公開資訊觀測站董監持股申報資料。

## Sources (search)
- goodinfo.tw 德宏 5475
- money.udn.com 德宏
- wantrich.chinatimes.com 2026/08/28 報導
- ctee.com.tw 2026/02/25 報導
- investing.com glotech-industrial

SENTIMENT REPORT COMPLETE
