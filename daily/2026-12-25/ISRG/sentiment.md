# Sentiment — ISRG (Intuitive Surgical) as of 2026-12-25

> 資料時點注意：2026-12-25 為美股休市日（聖誕節），最新可用價格為 2026-12-17 收盤 $410.22（AskTraders 來源，未能以 yf 工具確認）。今日為 2026-12-24，超過 2026-12-25 的資料一律視為未來資料並排除。

## Analyst consensus

yf `rec_summary`（當期，period 0m）：

| 評等 | 家數 |
|---|---|
| Strong Buy | 8 |
| Buy | 20 |
| Hold | 7 |
| Sell | 1 |
| Strong Sell | 0 |
| 合計 | 36 |

買進側（Strong Buy + Buy）28 家，約佔 78%；Hold 7 家，約 19%；Sell 1 家，約 3%。

近四個月趨勢（yf `recommendations`，各期合計）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（當期） | 8 | 20 | 7 | 1 | 0 |
| -1m | 7 | 20 | 7 | 1 | 0 |
| -2m | 7 | 19 | 6 | 1 | 1 |
| -3m | 7 | 17 | 7 | 1 | 0 |

- 買進側家數自 -3m 的 24 家增至當期 28 家，淨增 4 家；Hold 與 Sell 大致持平。
- 個別評等升降級（upgrade/downgrade 逐筆紀錄）：DATA_UNAVAILABLE（yf `recommendations` 僅回傳彙總計數，未回傳逐筆券商紀錄）。
- 目標價變化：yf 未提供，DATA_UNAVAILABLE。來源搜尋結果提及的數字如下，但日期與券商組合彼此不一致，僅供參考：
  - 平均目標價約 $477（Simply Wall St 類來源）與約 $539（另一來源）並存。
  - Oppenheimer 於 2026-08 升至 Outperform，目標價 $500。
  - Evercore ISI 於 2026-10 重申 Hold，目標價 $450。
- 來源間的評等家數不一致：Earnings Whispers 於 2026-12-04 引述為 26 Buy / 4 Hold / 1 Sell（31 家）；Barchart 描述為 Strong Buy 共識（22 Strong Buy、2 Moderate Buy、6 Hold、1 Strong Sell）。以 yf 36 家計數為準，外部來源僅作佐證。

## Retail social

- Reddit：Reddit 網域遭網路封鎖，無法直接抓取 r/wallstreetbets、r/stocks 搜尋結果。改以第三方彙整資料（WebSearch）作為代理：
  - AltIndex 顯示 ISRG 在主要投資類 subreddit 約每日 4 則提及，較近期平均高約 53%；Reddit 情緒分數 87/100（偏多）；提及熱度在同業中位於第 5 百分位（偏低）。**注意：該頁面最後更新日為 2026-09-03，已非當期資料。**
  - Quiver Quantitative 的 AI 摘要指出討論重點為達文西系統的市佔與護城河，並有一批貼文提到雙底型態與前瞻本益比相對歷史偏高的爭論。摘要中提到的股價區間（約 $600 高點、中位數 $300 區）為舊資料，不可直接用於當前判斷。
- StockTwits：DATA_UNAVAILABLE（未嘗試直接抓取；依規則 WebFetch 不用於金融網站，且無法取得可核實的當期貼文樣本）。
- X / 新聞輿情：以 WebSearch 查得之文章多為財經媒體的分析師評等彙整與估值文章（Motley Fool、Barchart、Yahoo Finance 轉載），偏多但對估值有保留，不屬於散戶貼文。
- 聲量（相對基準）：定性判斷為**偏低**（AltIndex 百分位僅第 5 名）。無法取得 2026-12 當月的實際提及次數，此為 DATA_UNAVAILABLE 的定量版本。
- 主要主題（依來源彙整，屬定性歸納）：
  1. 市場地位與護城河：達文西系統在機器人手術領域的領先與競爭下的韌性（偏多）。
  2. 估值擔憂：股價自高點回落後，前瞻本益比相對歷史偏高（偏空／保留）。
  3. 技術面：雙底、反彈訊號的討論（中性）。
  4. 內部人減持：來源提到約 33 筆公開市場交易、0 筆買進（Quiver 彙整，期間定義不明；與下方本地計算不同，見 Insider 段）。
- 散戶整體傾向：**混合偏多（mixed-to-bullish），信心低**。依據為來源數量少、時效不一、且多為 AI 摘要。

## Insider activity

資料來源：yf `insider`，期間 2026-06-24 至 2026-12-24（6 個月，以 Start Date 計）。

| 項目 | 金額（USD M） | 筆數 |
|---|---|---|
| 公開市場買進（Purchase） | 0.0 | 0 |
| 公開市場賣出（Sale） | 27.2 | 24 |
| 淨額（買 − 賣） | −27.2 | — |

註：選權行使（Conversion of Exercise of derivative security）列為獨立類別，未計入上表賣出金額，屬選權行權後的持股變動，不等同於買進。若納入行權數量，實際股票處分規模會高於上表。

主要交易者（依金額排序）：

| 日期 | 姓名 | 職稱 | 交易 | 金額（USD M） |
|---|---|---|---|---|
| 2026-10-23 | GUTHART GARY S | Director（前任 CEO，以 Director 身分列示） | Sale @ $451.61 | 9.08 |
| 2026-11-04 | GUTHART GARY S | Director | Sale @ $457.34 | 4.57 |
| 2026-08-11 | GUTHART GARY S | Director | Sale @ $400.00 | 4.00 |
| 2026-12-15 | WIDMAN FREDRIK | Officer | Sale @ $414.34 | 2.37 |
| 2026-10-30 | WIDMAN FREDRIK | Officer | Sale @ $436.06 | 2.38 |
| 2026-10-23 | WIDMAN FREDRIK | Officer | Sale @ $453.21 | 1.83 |
| 2026-11-04 | BARRATT CRAIG H | Director | Sale @ $460.00 | 0.53 |

其他：BROSIUS MARK PRESTON（Officer）多筆小額賣出（約 $0.02–0.08M/筆，持續性），LOEB GARY（Officer）2026-11-10 賣出 $0.18M，LADD AMY L（Director）2026-08-11 賣出 $0.18M。

觀察：
- 6 個月內無任何公開市場買進紀錄；賣出集中於 2026-08 至 2026-12 的股價區間 $400–460。
- 大額賣出者為董事會成員（Guthart）與主要高階主管（Widman），部分交易可能屬 10b5-1 預定交易計畫，但資料中未標示，**無法確認**（DATA_UNAVAILABLE）。
- 低價位（$379–$414）亦有賣出，因此不能單純解讀為高點獲利了結。

## Ownership shifts

- yf `major_holders`（單一時點快照）：
  - 機構持股比例：88.7%（流通股口徑 89.2%）
  - 機構家數：3,151
  - 內部人持股：0.53%
- 機構持股比例的歷史趨勢（季度變化）：DATA_UNAVAILABLE（yf 僅回傳當期快照）。
- 集中度判斷：機構持股高度集中且為大型機構主導，但無法判斷近期加減碼方向。

## Net sentiment score

| 面向 | 傾向 | 信心 | 依據 |
|---|---|---|---|
| 分析師共識 | 偏多 | 高 | 36 家中 78% 買進側，近 3 個月買進側家數增加 |
| 散戶社群 | 混合偏多 | 低 | 第三方彙整、資料時效不一、聲量偏低 |
| 內部人 | 偏空 | 中 | 6 個月淨賣 $27.2M，0 筆買進；可能含預定計畫 |
| 機構持股 | 高（中性） | 低 | 僅單一快照，無趨勢資料 |

**綜合情緒：中性偏多（neutral-to-bullish），信心：中低。**
- 分析師面為主要多方支撐，但內部人持續淨賣壓抑了正向訊號的強度。
- 散戶面資料薄弱，不足以作為獨立判斷依據。

**Divergence flag：否（散戶與分析師方向一致，皆偏多或混合偏多）。**
- 另有一個值得注意的分歧：**分析師（偏多）與內部人（淨賣）方向相反**。此分歧在本報告中屬於「管理層／董事會不加碼買進」的訊號，與散戶−分析師的分歧定義不同，需由下游代理人自行權衡。

## 資料缺口與限制

- Reddit / StockTwits 直接抓取：DATA_UNAVAILABLE（網路封鎖）。
- 逐筆分析師評等升降級與目標價歷史：DATA_UNAVAILABLE。
- 內部人交易是否屬 10b5-1 計畫：DATA_UNAVAILABLE。
- 機構持股季度趨勢：DATA_UNAVAILABLE。
- 2026-12 當月散戶提及次數的實際計數：DATA_UNAVAILABLE（僅有定性判斷）。
- 當前股價與年初至今漲跌幅：來源互相矛盾（AskTraders 顯示 12-17 收盤 $410.22、YTD 約 −2.8%；Webull 無日期顯示 2026 年跌 33.9%；Motley Fool 10 月文章顯示 YTD 跌 25%）。本報告未採用任何單一價格作為結論依據，建議由價格模組以 repo cache 數據確認。
- 所有 WebSearch 來源均為第三方彙整，未直接驗證原始貼文。

SENTIMENT REPORT COMPLETE
