# Sentiment — 6257.TW (矽格) as of 2026-12-19

> 資料完整度: 低。Yahoo Finance 端點於本次執行遭代理 403 阻擋，yf 工具多數回傳快取或空值；Reddit 與 StockTwits 無法取得。下列結論信心偏低。

## Analyst consensus

| 評級 | 家數 | 期間 |
|---|---|---|
| Strong Buy | 1 | 0m (本期) |
| Buy | 0 | 0m |
| Hold | 0 | 0m |
| Sell | 0 | 0m |
| Strong Sell | 0 | 0m |

- 0m、-1m、-2m 三期數字完全相同 (皆為 1 家 Strong Buy)，疑似單一分析師資料或快取值，樣本數不足以代表市場共識。
- Recent moves (升降評、目標價變動): DATA_UNAVAILABLE。yf recommendations 無歷史評等變化紀錄。
- 網路搜尋 (非 yf) 提到 2025 年底有本地券商調升至買進並上修 2026 年營運預估，但未取得原始報告，且屬 2025 年資料，僅作背景參考。另一來源列出 Investing.com 共識 Buy、平均目標價 328，但其股價欄位 (217) 與其他來源不符，目標價幣別與日期皆無法確認，視為 unverified。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE。WebFetch 對 www.reddit.com 回傳封鎖，無法取樣討論串，無法判斷 tilt 與聲量。
- StockTwits / X: StockTwits 主機於本次環境無法解析 (api.stocktwits.com not in session allowed domains)，DATA_UNAVAILABLE。X 無直接取得之貼文。
- 網路搜尋替代訊號 (非社群原文，僅作參考):
  - 股價與籌碼: 一則 Goodinfo 快照顯示 12/11 收 137，單日跌約 9.57%；融資餘額自 13,773 張降至 10,944 張，融券僅剩 48 張，籌碼相對清淡。
  - 散戶留言區有人詢問成本 62.2 元之後的走勢，屬個人留言，不代表市場共識。
  - 聲量 (mention count vs typical): DATA_UNAVAILABLE，無法量化。
- Themes (由新聞與法人敘述歸納，非散戶原文): AI 伺服器測試、光通訊 (CPO)、224G 高速傳輸測試、HPC 訂單、母公司 ASE 集團相關長期訂單。
- Quote sample: 本次無可核對之散戶原文可引用。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。yf insider 回傳空陣列，無法區分「無申報」與「資料缺漏」(Yahoo 端點被阻)。
- 無 CEO / CFO / 其他董監 買賣紀錄可引用。
- 幣別單位: 本節無金額，不涉及 億 / B 換算。

## Ownership shifts

| 指標 | 數值 |
|---|---|
| Insiders % held | 7.87% |
| Institutions % held | 18.95% |
| Institutions % of float | 20.57% |
| Institutional holder count | 82 |

- 趨勢 (季度變化): DATA_UNAVAILABLE。僅單期快照，無法判斷法人集中度是增加或減少。

## 基本面背景 (供交叉參照，非 sentiment 核心)

- 2026/12 營收: 約 18.03 億 TWD (依網路搜尋來源 1.803 B NTD 換算)，YoY 約 +11.9%。
- 2025 全年累計營收: 約 195.87 億 TWD (19.587 B)，YoY 約 +7.5%。
- 上述為網路搜尋彙整，未經 yf 或財報原文核對，單位換算已自行檢查 (1 B = 10 億)。
- 2026/12/16 公告: 代子公司矽格聯測公告 116 年度 (2027) 預算案；代子公司現金增資發行新股。

## Net sentiment score

- **Analyst tilt**: 偏多，但樣本僅 1 家，且資料疑似過期 (信心低)。
- **Retail tilt**: 無法判定 (Reddit / StockTwits 皆不可得)。替代訊號 (股價單日重挫、融資減少、融券極低) 偏中性至偏弱，不足以視為散戶情緒結論。
- **Insider tilt**: 無法判定 (資料缺漏)。
- **Composite**: **neutral (信心: 低)**。分析師端微偏多，散戶與內部人端皆為 DATA_UNAVAILABLE，無法形成可靠合成分數。

**Divergence flag**: **無法判定 (no)**。缺乏散戶 tilt 原始資料，無法確認是否與分析師 tilt 相反。若後續取得 PTT / Reddit / StockTwits 資料，應優先重新檢驗此欄位。

## 資料來源與限制

- yf recommendations / rec_summary: 回傳 Yahoo 快取值，cookie/crumb 取得失敗。
- yf insider: 空陣列 (DATA_UNAVAILABLE)。
- yf major_holders: 可用，為單期值。
- Reddit: WebFetch 封鎖 (DATA_UNAVAILABLE)。
- StockTwits: 主機無法解析 (DATA_UNAVAILABLE)。需於 session network settings 允許 api.stocktwits.com 後方可重試。
- WebSearch: 多為 2025 年底至 2026 年初資料，2026/12 近期散戶討論未能取得；部分股價數字來源之間不一致 (137 vs 217)，未採信為定論。
- 日期紀律: 所有資料以 2026-12-19 為準，未使用之後日期資料。

SENTIMENT REPORT COMPLETE
