# Sentiment — 000660.KS (SK hynix) as of 2026-12-23

資料限制先說明: yfinance 對 000660.KS 的分析師覆蓋與 SKHY (美國 ADR, 2026-07-10 於 Nasdaq 掛牌) 的覆蓋高度相似, 數字很可能混用 ADR 口徑, 不能當成韓股本地券商共識。Yahoo 連線在 proxy 端遭 403 (guce / query1 / query2 / fc.yahoo.com), 部分 cookie/crumb 取得失敗, 但 rec_summary、major_holders 仍有回傳。Reddit 公開 JSON 未在本次抓取 (依指示改以 WebSearch 查詢), 故 Reddit 部分為間接線索而非直接貼文樣本。搜尋結果的日期分散, 最新可用資訊約到 12 月 18 日前後, 12 月 18 日之後的資料未覆蓋。

## Analyst consensus

41 家 (12 Strong Buy / 28 Buy / 1 Hold / 0 Sell / 0 Strong Sell), 買進比例約 98%。

四個月快照 (0m / -1m / -2m / -3m) 幾乎持平, 只有 Strong Buy 由 11 變 12 一次, 本工具回傳沒有逐筆升降評等紀錄, 因此無法確認近期 upgrade / downgrade 事件。

Recent moves (WebSearch 摘要, 需以原始報導確認):
- JPMorgan 於 12 月 12 日把 12 月 2027 目標價由 290 萬韓元下修至 195 萬韓元, 維持 Overweight。
- 多份 12 月報導指出分析師普遍調降目標價, 但評等仍以 Buy / Overweight 為主。
- BNK Investment & Securities 分析師 (11 月底發言) 質疑現有獲利可持續性, 是少數看空聲音。

## Retail social

- Reddit: 本次未抓到 r/wallstreetbets 或 r/stocks 的 000660 / SKHY 直接貼文樣本。WebSearch 摘要顯示, 散戶討論集中在 "如何在美國買到 SK hynix" (ADR 掛牌前的不便)、SKHY 選擇權交易熱絡, 以及急跌後持有者 "不賣" 的情緒性喊話。傾向: 偏多但情緒波動大。
- StockTwits / X: 有 SKHY 相關 StockTwits 文章, 摘要描述留言情緒在看多與看空之間來回擺盪, 未取得完整貼文計數。
- 韓國散戶社群: 12 月搜尋未找到可靠的留言區統計。依 NH 投資證券與韓國媒體的資金流資料, 散戶並未在 12 月明顯承接外資賣壓 (見 Institutional flow)。
- Buzz volume: 相較 7 月掛牌與 6 月 "散戶 FOMO 買入" 報導的高峰, 12 月討論量屬回落, 但沒有可量化的提及次數, 這部分只能定性判斷。
- Themes:
  - 2027 年記憶體價格與 HBM 供給是否仍吃緊 (IDC 預估短缺到 2027)。
  - 估值: 有文章稱前瞻 P/E 接近上市以來低點 (約 2.5x, 日期不明, 可能過時)。
  - 公司 (CEO) 承諾 "提高股東回報", 加上自家股買回規模擴大, 被視為支撐。
  - 12 月 17 日 Micron 財報被視為 2027 記憶體價格的下一個檢驗點。
  - OpenAI 營收目標未達、中國雲端廠商減單、Kioxia 美股上市等負面新聞會引發單日 5% 至 6% 的回檔。

## Insider activity

Net 6mo: 資料不足, 無法判斷。yfinance insider 回傳空陣列, 這代表工具無資料, 不代表沒有內部人交易。韓國本地的 임원·주요주주 지분變動 (DART) 本次未查證。

Holders (major_holders): insidersPercentHeld 20.8% (大股東/內部人持股比, 含 SK 集團相關股權的口徑需確認); institutionsPercentHeld 40.2%; institutionsFloatPercentHeld 50.8%; institutionsCount 751。本次只有單一時點快照, 無法判斷機構持股趨勢是增加還是減少。

Notable (未經核實的新聞線索): 媒體報導 SK 集團會長崔泰源 (Chey Tae-won) 首次買進 SKHY 股票, 但此為 ADR 相關新聞, 交易金額與日期需以申報資料確認。

## Institutional flow (韓股本地)

- NH 投資證券統計 12 月 3 至 9 日, 外資、機構、個人合計對 SK hynix 淨賣出約 44,113 億韓元, 三類投資人同時淨賣, 這點與三星電子 (Samsung) 形成反差 (三星的賣壓較多被機構與個人承接)。
- 12 月 4 至 18 日: 媒體報導外資在韓國股市 (全市場) 淨賣超約 12 兆 1,300 億韓元; 其中半導體雙雄 (三星、SK hynix) 外資賣超合計約 5 兆 3,000 億韓元 (媒體標題口徑), 與 "三星加 SK hynix 合計超過 8 兆" 的另一標題存在數字差異, 本報告採保守的 "外資持續淨賣" 結論, 不採單一數字。
- 自社股買回: 公司將買回規模擴大一倍, 支撐 12 月初股價 (約一週上漲 20%); 另一則報導指出買回接近尾聲, 外資賣壓的緩衝力可能減弱。
- 價格參考 (每股, 韓元): 12 月 1 日收盤約 127.5 萬; 12 月 11 日約 116.6 萬; 12 月 15 日收盤 115.5 萬 (日跌 3.02%)。每股價格不是總額, 本段不換算為億元。

## Net sentiment score

Composite: **neutral** (信心: 中等偏低)。

- 分析師面: 偏多 (98% Buy 以上, 但 JPM 等大行下修目標價, 動能不再強化)。
- 機構資金面: 偏空 (外資 12 月淨賣, 機構與個人同向賣出)。
- 散戶 / 社群面: 混合, 偏多但情緒波動大, 缺乏可量化樣本。

Divergence flag: **yes**。分析師評等高度偏多, 但外資與整體資金流在 12 月偏向賣出, 方向相反。這種 "評等偏多、資金流偏空" 的分歧通常代表市場正在等待 2027 記憶體價格與 HBM 訊號的確認, 不應解讀為明確看空或看多。

注意: 本報告為情緒描述, 不構成交易建議。

| 面向 | 指標 / 來源 | 結論 | 信心 |
|---|---|---|---|
| Analyst consensus | 41 家: 12 Strong Buy / 28 Buy / 1 Hold / 0 Sell; 需留意可能為 SKHY 口徑 | 偏多 (買進約 98%) | 中 (覆蓋來源不確定) |
| Institutional flow | 外資 12 月淨賣; NH 統計 12/3–9 三類合計淨賣約 44,113 億韓元; 機構持股 40.2% (單一快照) | 偏空 | 中 |
| Retail sentiment | 社群情緒偏多但波動大; 無可量化的貼文樣本; 韓國散戶未明顯承接外資賣壓 | 混合 | 低 |

SENTIMENT REPORT COMPLETE
