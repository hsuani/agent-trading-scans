# Sentiment — 3289.TWO 宜特科技 (Integrated Service Technology) as of 2026-12-13

> 資料完整度：低。Yahoo 系列資料的即時抓取被代理阻擋（fc.yahoo.com、query2.finance.yahoo.com、guce.yahoo.com 回 403），repo 快取（2026-12-12 更新）只有 `major_holders` 有值，`rec_summary`、`recommendations`、`insider`、`inst_holders` 皆為空。Reddit 的 WebFetch 被拒，StockTwits 探測被權限系統拒絕，因此散戶情緒只能依賴網路搜尋的零星結果。本報告的情緒判斷信心偏低。

## Analyst consensus

**目前買 / 持有 / 賣分布：DATA_UNAVAILABLE**（`yf rec_summary` 回傳空值，快取亦為空）。

- 網路共識頁（Investing.com 聚合）顯示 **1 家券商、評等 Buy、目標價 205 TWD**，其他評等（Hold / Sell）均無資料。券商名稱與報告日期未能查到，快照亦未標註日期。
- 目標價 205 TWD 相對各快照股價（約 138–147.5 TWD）隱含約 39%–49% 上行空間，但這只是單一券商、來源不明的數字，不能視為市場共識。
- 近期升降評等與目標價變動：DATA_UNAVAILABLE（`yf recommendations` 無資料）。
- 單一覆蓋意味著目標價變動的統計意義極弱，不能推論分析師整體方向。

## Institutional ownership & flow

來源：`yf major_holders`（快取 2026-12-12，Yahoo 資料時點不明）

| 指標 | 數值 | 說明 |
|---|---|---|
| 內部人持股比例 (insidersPercentHeld) | 17.55% | 高度集中，與台股一般水準相比偏高 |
| 機構持股比例（占總股本） | 2.77% | Yahoo 對櫃買股的機構資料常偏低，需保留懷疑 |
| 機構持股比例（占流通股） | 3.35% | 同上 |
| 機構家數 | 6 | 與先前報告的 8 家不同，資料時點可能不一致 |

- 機構持股趨勢（增持 / 減持）：DATA_UNAVAILABLE。`inst_holders` 為空，無前後期比較。
- 機構家數由先前報告的 8 家降為本次的 6 家，但兩者來源與時點不同，不宜直接解讀為減持訊號。

## Insider transactions

- 近 6 個月淨買入 / 淨賣出金額：**DATA_UNAVAILABLE**（`yf insider` 回傳空值）。
- 具體交易人（CEO / CFO / 其他董監）與交易類型：DATA_UNAVAILABLE。
- 內部人持股 17.55% 為靜態持股比例，不代表近期交易方向。

## Retail / social sentiment

- **Reddit（r/wallstreetbets、r/stocks）**：DATA_UNAVAILABLE。WebFetch 回報無法連線，未取得任何討論串，無法估計聲量或傾向。
- **StockTwits**：DATA_UNAVAILABLE。探測請求被權限系統拒絕，未嘗試其他途徑繞過。
- **X / 新聞網路搜尋**：找到的文章多為財經媒體與研究平台（如 udn 財經、工商時報、鉅亨與 uanalyze），主題偏向基本面與產業題材，屬於媒體觀點而非散戶貼文，不能直接當作散戶情緒。
- **聲量（mention volume）**：無法估計，缺乏可比較的基準。
- **情緒傾向（tilt）**：無法判定散戶多空方向。

### 媒體與研究平台重點題材（非散戶貼文）

- **矽光子與 CPO 驗證**：多篇文章將其列為 2026 年成長動能，部分文章指 2027 年放量。
- **2 奈米與新材料（ALD）驗證**：被視為本業的第二條成長線。
- **宜錦（子公司）切割**：文章指公司已減持宜錦股權並於 2026 年 3 月中起不再併表，會降低申報營收；Q2 毛利率回升至 26.13%。
- **獲利與營收背離**：2026 年 3 月單月淨利年增約 2.14 倍，但同期合併營收年減約 11%；上半年合併營收 22.66 億元，年減約 2.93%。文章也提到 2026 年 Q2 EPS 1.03 元，年減約 31%。
- **股價區間參考**：2026 年 3 月盤中曾觸及漲停 149.5 元（2024 年 12 月以來高點）；另一快照顯示 52 週區間約 98.30–219.00 TWD。這些是價格資料，非情緒資料，且時點不一致。
- **樂觀預估**：部分法人曾預期 2026 年 EPS 挑戰 10 元，但文章亦指實際表現落後不少，屬於需要存疑的樂觀預估。

## Divergence flags

- **Analyst tilt**：僅一家 Buy（205 TWD，來源不明，時點不明）。
- **Retail tilt**：無資料，無法判定。
- **Insider tilt**：無資料，無法判定。
- **背離判定**：**無法判定**。散戶與內部人方向都缺資料，無法比較是否背離。

## Summary table

| 面向 | 指標 | 結果 | 狀態 |
|---|---|---|---|
| 分析師評等 | 買 / 持有 / 賣 | 單一聚合來源 1 Buy / 0 Hold / 0 Sell，來源與時點不明 | 低信心 |
| 分析師目標價 | 平均目標價 | 205 TWD（單一券商） | 低信心 |
| 評等變動 | 近期升降評等 | DATA_UNAVAILABLE | 缺資料 |
| 機構持股 | 占總股本 / 占流通股 | 2.77% / 3.35%，機構 6 家 | 資料時點不明 |
| 機構流向 | 增持 / 減持 | DATA_UNAVAILABLE | 缺資料 |
| 內部人交易 | 6 個月淨買賣金額 | DATA_UNAVAILABLE | 缺資料 |
| 內部人持股 | 占總股本 | 17.55% | 靜態持股 |
| 散戶 Reddit | 聲量 / 傾向 | DATA_UNAVAILABLE | 連線被拒 |
| 散戶 StockTwits | 聲量 / 傾向 | DATA_UNAVAILABLE | 權限拒絕 |
| 新聞與媒體 | 主要題材 | 矽光子 / CPO、2 奈米新材料、宜錦切割 | 媒體觀點 |
| 綜合情緒 | 方向 / 信心 | 中性偏正面（僅依據分析師單一 Buy），信心低 | 低信心 |
| 背離旗標 | 散戶 vs 分析師 | 無法判定 | 缺資料 |

## Net sentiment score

**綜合：中性（信心：低）**。唯一有數字的正向訊號是單一券商的 Buy 與 205 TWD 目標價，但來源不明、時點不明、覆蓋只有一家，不足以構成共識。散戶與內部人兩個面向都沒有可用資料，因此無法確認方向。

Divergence flag: **無法判定**。

### 資料時點注意

- 本報告依任務指定的分析日期 2026-12-13 撰寫；實際執行日期為 2026-12-12，快取更新時點為 2026-12-12。
- 網路搜尋結果的最新股價只到 2026 年 9 月（9 月 18 日收盤 136.5 元），未能取得 12 月行情。
- 先前 2026-12-06 報告同樣因 Yahoo 與 Reddit 無法連線而缺資料，本次狀況相同，未見改善。

### 後續建議（資料恢復後重跑）

1. 恢復 fc.yahoo.com 或 query2.finance.yahoo.com 的連線後，重跑 `yf rec_summary`、`yf recommendations`、`yf insider`、`yf inst_holders`。
2. 將 api.stocktwits.com 與 www.reddit.com 加入允許清單後，重試 StockTwits 與 Reddit 搜尋。
3. 以台灣來源補充：MoneyDJ 個股分析師評等、櫃買中心（TPEx）重大訊息與內部人持股申報、近期法說會紀錄。
4. 確認 205 TWD 目標價的券商名稱與報告日期，以判斷其時效性。

SENTIMENT REPORT COMPLETE
