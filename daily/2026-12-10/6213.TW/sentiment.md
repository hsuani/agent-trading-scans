# Sentiment — 6213.TW（聯茂 ITEQ）as of 2026-12-10

資料註記：yf 工具為 cache 來源（live feed 被封鎖，屬正常）；散戶社群平台（Reddit / StockTwits / PTT）無法直接存取，散戶面僅能由 WebSearch 的新聞與媒體轉載推估，信心偏低。部分價格資料源互相矛盾，本報告不採用任何單一股價作為現價。

## Analyst consensus

rec_summary（yf cache）當前分布：**8 buy-side / 1 hold / 1 sell**（strongBuy 3 + buy 5 ｜ hold 1 ｜ sell 1 ｜ strongSell 0，共 10 家）。

| 期間 | strongBuy | buy | hold | sell | strongSell | 買方合計 |
|---|---|---|---|---|---|---|
| 當月 (0m) | 3 | 5 | 1 | 1 | 0 | 8 |
| -1m | 3 | 5 | 1 | 1 | 0 | 8 |
| -2m | 3 | 4 | 1 | 1 | 0 | 7 |
| -3m | 3 | 4 | 1 | 1 | 0 | 7 |

評等趨勢：近三個月買方家數由 7 增至 8，無降評跡象。yf `recommendations` 端點回傳與 rec_summary 相同的彙總數字，沒有逐家評等變動明細，因此個別升降評以下列新聞為準（需注意是媒體轉載，非券商原文）：

- 2026-08-25：民營金控旗下投顧將評等調升至「買進」，目標價 785 元（PE x15）。
- 2026-10-15：日系外資與大和資本，目標價皆由 600 元調升至 1,110 元，維持「買進」。
- 2026-11-24：歐系外資首次納入追蹤，給予「買進」，目標價 650 元。

目標價共識：來源之間差異極大，無法整合為單一數字。
- Investing.com 頁面（11 月快照）平均 12 個月目標價約 NT$880，區間約 NT$134 至 NT$1,465，最高值為 Nomura/Instinet（2026-11-09）。
- 7–8 月快照的共識目標價約 NT$294–300；StockAnalysis（8/5）評等為 Hold。
- Stockopedia 引用共識目標價 NT$237，低於其所列收盤價。

解讀：評等面偏多且近期無降評，但目標價分散度極高，且 7–8 月與 11 月的快照數字落差大，可能反映不同分析師組合與日期差異，或資料源錯誤。不宜把任一目標價當成可靠錨點。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（平台封鎖）。
- StockTwits：DATA_UNAVAILABLE（平台封鎖）。
- PTT 股板 / Dcard：WebSearch 未取得可引用的原文討論，DATA_UNAVAILABLE。
- 新聞層級的散戶情緒代理（以媒體報導推估，非直接社群資料）：
  - 2026 年 2 月至 9 月多次出現「漲停」「CCL 漲價題材」等報導，顯示題材熱度高。
  - 6/26 因六個營業日累積漲幅 27.80% 被列為注意股；8 月有報導指近 7 個交易日漲幅達 78.4%，並提及隔日可能進入分盤處置。
  - 11 月初有報導提及處置股措施後股價大跌；另一篇 11 月報導稱一個月內股價下跌約 53%。
  - 9 月有報導指某分析師點名放空後股價反而上漲，網友留言成為討論焦點。
- 聲量（buzz volume）：以新聞密度判斷，2026 全年聲量屬高檔；與典型水準的量化比較 DATA_UNAVAILABLE（無社群提及計數）。
- 散戶傾向：由新聞推估，2026 年中偏多、熱度高且波動大；11 月後情緒似已降溫。近期（12 月）散戶傾向無法確認，標示為「不明／偏中性，信心低」。

Themes（依新聞歸納）：
1. 高階 CCL（銅箔基板）漲價與 AI 伺服器需求。
2. CPO 降規傳言的風險，外資（摩根士丹利）認為短期不足以顛覆高階 CCL 需求。
3. 處置股、注意股等短線交易風險，以及大幅回檔後的資金去留。
4. 空單與逆勢軋空的敘事。

## Insider activity

- yf insider（cache）：回傳空陣列，**6 個月淨買賣金額 DATA_UNAVAILABLE**，無法判定 CEO / CFO 或其他董監事的交易方向與金額。
- 持股結構（yf major_holders）：insidersPercentHeld 約 37.6%（內部人持有比例高，屬大股東結構，非當期交易資料）；institutionsPercentHeld 約 8.5%；institutionsFloatPercentHeld 約 13.7%；機構家數 53。
- WebSearch 未能取得 2026 年董監事申報轉讓的具體數字。正式資料應查公開資訊觀測站（MOPS）董監事持股申報。
- 淨 6mo：DATA_UNAVAILABLE。Notable：無可引用的交易紀錄。

## Ownership shifts

- 機構持股比例偏低（約 8.5%），流通股中機構占比約 13.7%，籌碼集中於內部人。
- 機構家數的時間序列與季度變化：DATA_UNAVAILABLE（cache 僅提供當期快照）。
- 結論：無法判定機構集中度趨勢。

## Fundamental context（僅供情緒判讀的背景，非本報告核心）

- 2026-11 合併營收 NT$63.90 億，月增 5.9%，年增 113.2%。
- 2026 年 1–11 月累計合併營收 NT$487.17 億，年增 62.8%。
- 單位換算核對：487.17 億 ÷ 11 個月 ≈ 44.3 億／月；11 月 63.90 億約為月均 1.44 倍，符合近期營收加速的敘述。

## Net sentiment score

- **Analyst 面：偏多（bullish），信心中等。** 8/10 買方、近三月買方家數增加、近期皆為升評或新買進覆蓋；但目標價來源分歧大，故信心不高於中等。
- **Retail 面：中性偏不明（neutral / unclear），信心低。** 無直接社群資料，僅能由新聞推估；2026 年中熱度高、11 月後降溫，12 月傾向無法確認。
- **Insider 面：無法判定（DATA_UNAVAILABLE）。** 內部人持股高，但交易方向未知。
- **綜合（Composite）：偏多（bullish），信心中低。** 主要依據分析師面，散戶與內部人面皆缺乏可靠資料支撐。

Divergence flag：**否（無法確認）**。目前可得資料顯示分析師面偏多，散戶面無明確反向訊號（新聞層級未見明確看空社群共識），因此不構成「散戶與分析師方向相反」的警示。若日後取得 PTT 或 StockTwits 資料證實散戶轉空，再重新評估。

## 資料來源

- yf（cache）：rec_summary、recommendations、insider、major_holders（6213.TW）。
- WebSearch 新聞與媒體：
  - 聯茂 2026-11 月營收與股價、處置相關報導（finance.technews.tw、goodinfo.tw、nstock.tw、wantgoo.com）。
  - Investing.com / StockAnalysis / Stockopedia / Simply Wall St 目標價與評等快照。
  - 8/25、10/15、11/24 投顧與外資評等報導（money.udn.com、ec.ltn.com.tw、wantrich.chinatimes.com）。
  - 注意股、分盤處置與漲停相關報導（setn.com、wantrich.chinatimes.com）。

SENTIMENT REPORT COMPLETE
