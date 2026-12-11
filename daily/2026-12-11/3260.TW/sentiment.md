# Sentiment — 3260.TW（威剛）as of 2026-12-11

> 資料完整度：低。yf 工具全數回傳空值（代理 403 擋住 Yahoo 端點），Reddit 與 StockTwits 無法取得，僅 WebSearch 有新聞性資料。下列結論多來自媒體與投顧報告的摘要，未經原始資料驗證。
> 代號注意：威剛實際掛牌於櫃買中心（TPEx），Yahoo 代號為 3260.TWO。若下游以 3260.TW 查詢會失敗，建議確認代號。

## Analyst consensus

無法統計 N buy / N hold / N sell（rec_summary 無資料）。以下為媒體可查到的個別評等：

| 日期 | 機構 | 評等 | 目標價（元 TWD） | 重點 |
|---|---|---|---|---|
| 2026-12-01 | 本土投顧（記憶體族群報告） | 中立 | 未提 | DRAM 供需仍緊，但報價漲幅逐季收斂 |
| 2026-12（近期） | 玉山投顧 | 增持 | 420 | 2027E 營收約 1,789.4 億、毛利率 28.64%、EPS 84.15 |
| 2026-11（中） | 未具名（Chinatimes 報導） | accumulate | 360 | 2027 毛利率估約 27.6%，擔心利潤率下滑 |
| 近期（未具名民營金控投顧） | 未明 | 未明 | 未明 | 2027E EPS 約 89.79，較 2026E 約 132.12 下修約 32% |
| 2025-11 | 法人調評 | BUY 降為 Trading BUY | 297.5 降為 200 | 已過時，僅供參考 |
| 彙整（Investing.com） | 單一分析師 | 未明 | 平均 455 | 資料截至 2026-07，與近期評等落差大 |

Recent moves：方向是「獲利預估下修、評等分歧」。多數近期評等落在中立到增持之間，主要論點是 2027 年毛利率由 2026 年約 39% 回落至 27–29%。目標價分散於 200 至 420 元，但日期不一，不宜直接平均。

價格參考（非分析師資料）：約 282 元（2026-12-03，Wantgoo 報價，單日 +3.11%）；約 293.5 元（2026-11-12 收盤）。Wantgoo 頁面列示 trailing P/E 約 2.5、P/B 約 1.86。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：無法取得（WebFetch 被封鎖）。無法判斷提及量與多空傾向。
- StockTwits：無法取得（api.stocktwits.com 無法解析，需在 session 網路設定中放行）。
- X / 論壇：WebSearch 僅回傳新聞與投顧報告，未取得散戶貼文。散戶傾向：無資料，不做推論。
- 聲量（buzz volume）：無法量化。
- Themes（取自媒體報導，非散戶原文）：
  - 記憶體超級週期：美系外資估今年 NAND 價格上漲約 40%，媒體以「AI 記憶體超級周期」形容威剛的受惠角度。
  - 毛利率見頂疑慮：2027 年毛利率下滑是投顧下修獲利的主因。
  - 業績創高：2026 年第二季營收年增約 197%，上半年 EPS 約 62.46 元。
  - 股東回饋：2025 年度擬配息 17 元，且 2026-11 董事會決議買回 600 萬股轉讓員工。

## Insider activity

Net 6mo：無法取得（yf insider 無資料，且無法查到董監個人申報）。不提供數字。

公司層面（非 insider 個人交易，不計入上述淨額）：
- 2026-11-09 董事會決議買回庫藏股，預定 600 萬股，用途為轉讓員工；買回期間 115/11/10 至 116/01/08。
- 建議到公開資訊觀測站（MOPS）查「董監持股」與「內部人持股轉讓事前申報」，以補足個人交易資料。

## Ownership shifts

無資料（major_holders 無回傳）。未查到機構持股集中度趨勢，不做推論。

## 財務數字交叉檢查（TWD，以「億」計）

- 2026 年第二季合併營收 381.4 億，年增 197.4%；稅後淨利 107.7 億；EPS 32.39 元。
- 回推股數：107.7 億 ÷ 32.39 元 ≈ 3.3 億股，與上半年淨利約 200 億、上半年 EPS 62.46 元推得的股數一致，單位換算無誤。
- 2025 年全年營收「53 億」為英文摘要的轉述，以季度數回推應為約 530 億 TWD，本報告以 530 億記載，需與財報核對。
- 2026 年 EPS 估計值（約 132 元）出現在單一投顧報告中，尚未與其他來源交叉驗證。

## Net sentiment score

Composite：**中性（neutral）**，信心：**低**。

依據：
- 分析師面：分歧。中立居多，有一家增持（目標價 420 元），多數投顧下修 2027 獲利與毛利率。整體偏中性，不偏多。
- 新聞面：記憶體漲價、業績創高為正面；毛利率見頂、獲利下修為負面，互相抵銷。
- 散戶面：無資料。
- 內部人面：無個人交易資料；公司買回庫藏股給員工，屬中性偏正面的公司行為，但不等同 insider 買進。

Divergence flag：**無法判定**。缺少散戶資料，無法比較散戶與分析師傾向是否相反。若後續補到 Reddit 或 StockTwits 資料，應重新評估。

## 資料缺口與後續

1. yf 工具：query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com 被代理 403 擋住，需放行後重跑 rec_summary、recommendations、insider、major_holders。
2. Reddit（www.reddit.com）與 StockTwits（api.stocktwits.com）需在 session 網路設定中放行。
3. 代號需確認為 3260.TWO（TPEx）。
4. 個人董監申報需到 MOPS 查詢。

## 來源（WebSearch）

- [Wantgoo 3260 處置頁](https://www.wantgoo.com/stock/3260/disposition)
- [Chinatimes 威剛評等報導 2026-11](https://wantrich.chinatimes.com/news/20261113900009-420101)
- [Chinatimes 威剛 2026-11-19 報導](https://wantrich.chinatimes.com/news/20261119900005-420101)
- [UDN 美系外資估 NAND 價格](https://udn.com/news/story/7253/9290762)
- [UDN 威剛上半年獲利](https://udn.com/news/story/7240/9655956)
- [UDN 威剛財報 首季](https://udn.com/news/story/7254/9469396)
- [Nasdaq 威剛目標價上修（2025 年資料）](https://www.nasdaq.com/articles/adata-technology-co-tpex-3260-price-target-increased-9380-25500)

SENTIMENT REPORT COMPLETE
