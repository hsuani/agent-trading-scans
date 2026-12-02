# Sentiment — 2376.TW（技嘉）as of 2026-12-03

> 資料完整度注意：Reddit、StockTwits 本次皆無法存取（見下方），散戶情緒部分僅能以新聞與公開報導的定性觀察替代，信心度下調。yf 的 `insider` 回傳空陣列，且 `recommendations` 三期數字完全相同，疑似 Yahoo cookie/crumb 取得失敗後的快取或過期資料，需再確認。

## Analyst consensus
yf `rec_summary`（0m）：**9 buy（含 3 strongBuy + 6 buy）/ 3 hold / 0 sell**，共 12 家。
- 與 `recommendations` 的 -1m、-2m 完全相同，無法從 yf 判讀近期評等變化，這點屬資料缺口。
- 新聞面補充（非 yf）：
  - 統一投顧於 2026-11 法說後把目標價上調至 435 元，原因為前 3 季 EPS 達 30.52 元。
  - 富邦同期把目標價由 500 元下修至 420 元，理由為 Neoclouds 客戶算力擴展不確定、數據中心電力限制與供應鏈疑慮；同時把 2027 EPS 預估由 38.63 元上調至 42.26 元。
  - 2026-06 美系外資（Computex 後）把目標價由 299 元上調至 487 元，評等維持「中立」，並上修 2026–2028 淨利預估 36% / 26% / 29%。
  - 大和、大摩先前分別給出 422 元、375 元目標價（時間點早於 11 月，非本次最新）。
- 評等分布與新聞報導存在不一致：新聞彙整頁顯示 7 buy / 3 hold / 0 sell（11 家），yf 為 9 buy / 3 hold / 0 sell（12 家）。以 yf 為主，但需標註來源差異。
- 目標價分歧大：新聞可見的目標價落在約 375 至 500 元區間，分歧來自 Neoclouds 需求假設與電力、供應鏈風險的看法不同。

## Retail social
- Reddit（r/stocks、r/wallstreetbets）：**無法存取**（WebFetch 回報 unable to fetch from www.reddit.com）。本次無法量測提及次數，亦無法取得代表性貼文。
- StockTwits：**無法存取**（api.stocktwits.com DNS 解析失敗，疑似未列入 session 允許網域）。需在 session 網路設定中允許該網域後才能重試。
- X / 新聞討論（WebSearch）：未找到 2026-12 的直接散戶情緒報導。可用的定性材料以法說與法人報告為主，屬機構觀點而非散戶聲音。
- 聲量（定性）：無法量化，因主要社群來源皆缺失。
- 情緒傾向（定性）：以媒體敘述看，市場對 AI 伺服器能見度的敘事偏正面（法說稱訂單能見度延續至 2027 年底），但對 Neoclouds 客戶與電力限制的疑慮是主要反向論點。
- Themes（由新聞歸納）：
  1. AI 伺服器訂單能見度與 GB 系列占比（法說：GB 系列占比將達 20%）。
  2. 2026/2027 毛利率：記憶體缺貨與 PC 成本上升下，靠漲價與縮減促銷維持毛利率持平。
  3. Neoclouds 客戶需求與數據中心電力限制。
  4. 估值：董事長曾表示本益比不到 13 倍，認為估值偏低。（時間點不明，需視為公司自述）

## Insider activity
Net 6mo：**資料缺失**。yf `insider` 回傳空陣列，無法判定 6 個月內淨買賣金額，亦無法指出 CEO/CFO 等身分。空陣列也可能代表 Yahoo 端對台股內部人交易覆蓋不足，不能直接解讀為「無內部人交易」。建議改查 MOPS 董事持股申報資料。

## Ownership shifts
yf `major_holders`（時點未標註）：
- insidersPercentHeld：18.9%
- institutionsPercentHeld：37.5%
- institutionsFloatPercentHeld：46.2%
- institutionsCount：180

注意：只有單一時點快照，無法判定機構持股的增減趨勢，因此「ownership shifts」一項無法判讀。

## Net sentiment score
Composite：**neutral（信心度：低）**。
- 分析師面偏多：9 buy / 3 hold / 0 sell，目標價區間普遍高於多數價位，但 yf 資料疑似過期。
- 散戶面無資料：Reddit 與 StockTwits 皆缺。
- 內部人面無資料：insider 為空。
- 機構面：只有持股比率快照，無趨勢。
- 因此綜合評分僅能依分析師面給出偏多的訊號，但在資料缺口下不足以定調，整體標為 neutral，信心度低。

Divergence flag：**無法判定**。散戶側無資料，無法比較是否與分析師傾向相反。若 StockTwits 或 Reddit 之後可用，應重新評估此欄。

## 資料來源與限制
- yf：`rec_summary`、`recommendations` 可取得；`insider` 為空；`major_holders` 有資料。Yahoo cookie/crumb 取得失敗。
- WebSearch：提供新聞型的法人報告與目標價變化；多數來自 2026 年中至 11 月，非 12 月即時資料。
- 日期：DATE 為 2026-12-03，本機時間為 2026-12-02 UTC 晚間，因此 12-03 當日資料不可能完整，本報告以 12-02 前可取得的資訊為準，12-03 之後的資料一律視為未知。

SENTIMENT REPORT COMPLETE
