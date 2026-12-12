# Sentiment — HPE as of 2026-12-12

資料說明：分析師與內部人資料來自 `pipeline/tools/yf.py`（快取回退，屬正常狀況）。所有金額為 USD，以 M（百萬美元）表示。散戶情緒僅能透過 WebSearch 取得，Reddit 與 StockTwits 無法直接讀取，所得資料多數為 2026 年 10 月前後或無日期，可信度偏低。2026-12-12 之後的資料一律視為未知，本報告內未使用。

## Analyst consensus

| 評級 | 家數 | 占比 |
|---|---|---|
| Strong Buy | 5 | 20.8% |
| Buy | 10 | 41.7% |
| Hold | 9 | 37.5% |
| Sell | 0 | 0% |
| Strong Sell | 0 | 0% |
| 合計 | 24 | 100% |

買進側 (Strong Buy + Buy) 15 家，占 62.5%；持有 9 家，占 37.5%；賣出 0 家。

- 近三個月變化（-3m 至 0m）：Strong Buy 由 4 升至 5，Hold 由 10 降至 9，Buy 維持 10。整體屬小幅偏多移動，樣本仍穩定。
- 個別評級變動（升降級明細）：DATA_UNAVAILABLE。yf 的 `recommendations` 只回傳彙總數字，沒有券商層級的異動紀錄。
- 目標價共識：DATA_UNAVAILABLE。yf 未提供目標價彙總。
- 網路搜尋可見的零散紀錄（日期與來源不一致，僅供參考）：
  - Daiwa Capital 於 2026-10-02 由 Neutral 升為 Outperform，目標價由 $65 升至 $75（Benzinga 紀錄）。
  - 一則 Barron's 轉述的報導指出，某券商在股價 2026 年累計漲 159% 後降評，理由是上檔空間有限（券商名稱與日期未確認）。
  - Evercore ISI 將 HPE 移出 Tactical Outperform 清單，但維持 Outperform，目標價 $28（來源日期顯示為 2025 年 12 月，未驗證）。
  - Truist 首次評級為 Buy，目標價 $31（MarketBeat，日期不明）。
  - Argus 目標價 $30，評級 Buy（標註 12 月 10 日，年份不明）。
- 目標價可信度提醒：上述目標價散布於 $28 至 $75，多數無明確日期。其中 $28 至 $31 的目標價低於 2026 年內部人賣出成交價區間（$46 至 $68），很可能已過時。Benzinga 稱 25 家分析師，與 yf 的 24 家不一致，以 yf 為準。

## Institutional and insider flow

### 內部人交易（過去 6 個月，2026-06-12 至 2026-12-12）

| 日期 | 內部人 | 職稱 | 交易性質 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-06-22 | Karros Kirt P | Officer and Treasurer | 賣出 @ $48.50 | 18,785 | 0.91 |
| 2026-07-22 | Karros Kirt P | Officer and Treasurer | 賣出 @ $47.02 | 23,675 | 1.11 |
| 2026-09-11 | Antonio F. Neri | CEO | 賣出 @ $60.44 | 250,000 | 15.11 |
| 2026-09-14 | Gary M. Reiner | Director | 賣出 @ $56.91 | 17,000 | 0.97 |
| 2026-09-29 | Rami Rahim | Officer（間接持有） | 賣出 @ $61.42 | 34,456 | 2.12 |
| 2026-10-05 | Antonio F. Neri | CEO | 賣出 @ $68.31 | 250,000 | 17.08 |
| 2026-11-16 | Rami Rahim | Officer（間接持有） | 賣出 @ $46.34 | 25,555 | 1.18 |

- 公開市場買進：0 筆，金額 0 M。
- 公開市場賣出合計：7 筆，約 619,471 股，金額約 38.5 M。
- 淨額（不含 12 月 7 日一批未分類交易）：買進 0 M，賣出 38.5 M，淨賣出約 38.5 M。
- CEO 賣出合計 500,000 股，金額約 32.2 M，占賣出總額的 84%。
- 賣出價格走勢：9 月 11 日 $60.44 及 10 月 5 日 $68.31 為 CEO 出售價位，11 月 16 日 Rahim 以 $46.34 出售，賣價區間較 10 月高點下移約 32%。
- 是否屬 10b5-1 交易計畫：DATA_UNAVAILABLE。

其他非公開市場交易（不列入淨額）：
- Rahim 於 7 月 2 日執行選擇權轉換 1,122,365 股，履約價 $41.23；7 月 7 日贈與 655,427 股。
- Karros 於 7 月 20 日執行選擇權轉換 40,282 股。
- 董事股票獎勵（非買進）：6 月 30 日合計約 $0.08 M，9 月 30 日合計約 $0.11 M。

### 12 月 7 日未分類交易（需人工核對）

yf 回傳 7 筆 2026-12-07 的交易，交易代碼與價格皆空白，金額為 null，所有權皆為直接持有（D）。合計 479,151 股：

- Antonio F. Neri（CEO）170,792 股
- Cox Jeremy K.（CTO）77,538 股
- Schultz John F.（COO）72,053 股
- Russo Fidelma（CTO）66,461 股
- MacDonald Neil B.（Officer）52,983 股
- Karros Kirt P.（Officer and Treasurer）33,231 股
- Culloty Maeve C.（Officer）6,093 股

這批交易的買賣方向與金額：DATA_UNAVAILABLE。無法判定是買進、賣出、稅務扣繳或獎勵歸屬。此批交易若為賣出，會大幅改變上述淨額結論，需以 SEC Form 4 原文核對後再採信。

### 機構持股（13F，截至 2026-09-30）

- 機構持股比例：約 89.96%（流通股口徑 90.23%），機構數量 2,208 家。
- 內部人持股比例：約 0.29%。

| 機構 | 持股比例 | 持股數（M 股） | 季度變動（依 13F 欄位） |
|---|---|---|---|
| BlackRock | 10.20% | 135.4 | +0.97% |
| Vanguard Capital Management | 6.37% | 84.5 | -2.48% |
| Vanguard Portfolio Management | 5.18% | 68.7 | -5.46% |
| State Street | 5.13% | 68.1 | +0.03% |
| Capital World Investors | 4.05% | 53.8 | -9.68% |
| JPMorgan Chase | 3.79% | 50.4 | +25.72% |
| Geode Capital | 2.83% | 37.6 | +2.61% |
| Bank of America | 2.61% | 34.6 | -12.44% |
| Elliott Investment Management | 2.03% | 27.0 | -16.34% |
| Ameriprise Financial | 1.83% | 24.3 | +15.55% |

- 前十大機構合計淨變動約 -6.2M 股（由欄位反推估算），顯示小幅淨減碼，主要減持者為 Vanguard 兩個帳戶、Capital World、Bank of America 與 Elliott。增持者以 JPMorgan 與 BlackRock 為主。
- 解讀：整體屬中性，幅度有限。資料為 9 月底口徑，距今已約 2.5 個月，屬落後指標。

## Retail social sentiment

- Reddit：未找到近期 r/wallstreetbets 或 r/stocks 上與 HPE 相關的討論串，無法評估 2026 年 12 月的提及量與傾向。唯一找到的 Insider Monkey 文章「Redditors Think This Stock Will Go To The Moon」無日期，且摘要未附原文。結論：Reddit 情緒 DATA_UNAVAILABLE。
- StockTwits：AltIndex 的彙整分數為 92/100，標示為 Bullish，但頁面更新時間標示為 2026-10-15，屬快照而非即時值。另有 StockTwits 文章描述當日情緒由 bullish 轉為 "extremely bullish"，日期不明。直接讀取 StockTwits 未執行（依規定）。
- X / 新聞與論壇：Benzinga 頁面顯示 Buy 共識與 put/call ratio 0.49（來源解讀為偏多）。TradingView 論壇意見分歧，一則偏多留言稱「will become a super powerhouse after Juniper deal」，另一則質疑市場是否充斥短線炒手。
- 其他負面新聞：Barron's 轉述之降評報導，指股價 2026 年漲幅 159% 後估值已反映大部分利多。
- 散戶聲量：提及量 DATA_UNAVAILABLE（無可靠計數來源），只能定性判斷為中等偏低，沒有明顯的爆量事件。
- 散戶傾向：可取得的讀數偏多（AltIndex、Benzinga），但時間點集中於 2026 年 10 月前後或無日期，無法代表 12 月現況。綜合判斷為「偏多，但可信度低」。

主要主題：
1. Juniper 併購與整合效益，多數散戶視為估值支撐。
2. AI 與雲端基礎設施需求，是 2026 年股價上漲的主要敘事。
3. 估值是否已反映利多：有人認為前瞻本益比仍低、成長性高，也有人以 159% 漲幅認為空間有限。
4. 大宗商品成本（Morgan Stanley 曾列為主要風險）。
5. 內部人賣出：散戶與媒體會關注 CEO 大額賣出，但未見系統性討論。

## Net sentiment score

| 面向 | 傾向 | 信心 | 依據 |
|---|---|---|---|
| 分析師共識 | 偏多 | 中 | 62.5% Buy、0% Sell，近三個月小幅升評；目標價資料不可靠 |
| 內部人交易 | 偏空 | 中高（方向），低（完整性） | 6 個月公開市場賣出約 38.5 M、買進 0；12 月 7 日未分類交易待核對 |
| 機構持股 | 中性 | 中 | 前十大淨減碼約 6.2M 股，幅度有限，資料落後 |
| 散戶情緒 | 偏多 | 低 | 可取得讀數多為 2026 年 10 月前後或無日期，Reddit 無資料 |

綜合判斷：**中性**（信心：低至中）。分析師與散戶偏多，但內部人於 9 至 11 月大額賣出，且 CEO 在 9 月與 10 月共出售 500,000 股，是本期最明確的負面訊號。12 月 7 日的未分類交易若屬賣出，判斷會轉為偏空。

背離檢查：
- 散戶與分析師傾向是否相反：否（兩者皆偏多）。
- 內部人與分析師傾向是否相反：是（分析師偏多、內部人淨賣出）。此背離值得追蹤，但內部人賣出可能與個人資產配置、既定計畫有關，不必然代表公司基本面變壞。

資料缺口與後續核對：
1. 12 月 7 日 7 筆交易的性質與金額（需 SEC Form 4 原文）。
2. 分析師目標價彙總與 12 月的個別評級變動。
3. 機構持股 12 月 13F 更新（尚未公布）。
4. Reddit 與 StockTwits 的即時提及量與情緒讀數。

SENTIMENT REPORT COMPLETE
