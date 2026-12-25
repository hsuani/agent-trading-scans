# Sentiment — MOD as of 2026-12-25

資料範圍說明：Reddit 與 StockTwits 的直接 WebFetch 本次未執行（任務限定只用 WebSearch 與 yf 工具），因此散戶社群部分僅能以 WebSearch 摘要替代，覆蓋度低。Yahoo 端點在執行中出現多個 403 連線拒絕（guce / fc / query1 / query2），但 yf 指令本身仍回傳資料，故下列 yf 數字可用，惟未做交叉驗證。

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m（目前） | 0 | 1 | 8 | 0 | 0 | 9 |
| -1m | 1 | 9 | 0 | 0 | 0 | 10 |
| -2m | 1 | 9 | 0 | 0 | 0 | 10 |
| -3m | 1 | 7 | 0 | 0 | 0 | 8 |

目前分布：**1 buy / 8 hold / 0 sell**（yf rec_summary 與 recommendations 兩者一致）。

- 異常點：過去三個月幾乎全部 buy，但「0m」突然變成 8 hold。這可能是評等真的大量下調，也可能是 Yahoo 本期資料未完整更新。yf 工具只給計數，無法判斷是哪幾家改評。此差異需人工確認，本報告不採信單一數字下結論。
- 近期動作（WebSearch 摘要，非 yf 原始資料）：KeyBanc 於 2026-09-02 維持 Overweight、目標價 280 美元；B. Riley 於 2026-07-30 把目標價由 340 下調至 305 美元（維持 Buy）。
- 目標價：Webull 報導約 2026-11-12 分析師平均目標價下調約 27% 至 211 美元，並伴隨營收與 EPS 預估下修。各來源平均目標價差異大（約 162 至 319 美元），日期不一致，無法合併成單一數字。
- 2026-12 月內未找到明確評等升降級紀錄。

## Retail social

- **Reddit**：本次未直接抓取 r/wallstreetbets 與 r/stocks 搜尋結果（超出任務允許的來源）。WebSearch 也未找到 MOD 相關的 r/wallstreetbets 或 r/stocks 討論串，無法判定討論量與多空傾向。
- **StockTwits**：未抓取（同上限制），無資料。
- **X / 新聞聊天**：Quiver Quantitative（AI 生成摘要）描述 MOD 近期在 X 上是熱門話題，討論焦點為過去數月股價表現強勁。這是摘要而非原始貼文，只能當作方向性參考。TipRanks 的部落客情緒指標顯示 71% 偏多，但那是專業部落客而非散戶論壇，不列入散戶傾向。
- **討論量（定性）**：無可靠數量基準。X 端被描述為熱門，Reddit 端查無明顯討論串，整體推定為中低。
- **Themes（從摘要歸納）**：
  - 資料中心（data center）業務與 Trefis 所述「divestiture 後轉為資料中心純度較高」的重估敘事。
  - 股價在 2026 年大幅波動（52 週區間約 111 至 323 美元），多頭以動能與業績上修看待，空頭則關注估值與循環性需求。
  - 財報後回落：Q2 財報（2026-10-28）後股價下跌超過 4%，儘管營收成長且上調銷售預期。
- **Retail tilt**：無法可靠判定（資料不足）。以 X 摘要與部落客指標看偏多，但兩者都不是散戶主力平台。

## Insider activity

**6 個月窗口：2026-06-25 至 2026-12-25**（單位：USD M，1 M = 100 萬美元）

| 日期 | 人員 | 職稱 | 類型 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-09-10 | Brian Jon Agen | Officer | 公開市場賣出 @ 180.30 | 4,306 | 0.78 |
| 2026-09-10 | Brian Jon Agen | Officer | 選擇權行使（非公開市場） | 5,269 | 0.06 |
| 2026-12-18 | Neil David Brinker | CEO | 選擇權行使 @ 16.73（非公開市場，持股仍為 D） | 38,652 | 0.65 |

- 6 個月公開市場買進：**0.00 USD M**（無）
- 6 個月公開市場賣出：**0.78 USD M**
- 選擇權行使（非市場交易，金額僅供參考）：約 0.71 USD M
- 另有多筆獎勵股（grant）：CEO、董事、其他高階主管於 2026-08-20、2026-11-13、2026-12-18 等日期取得股票（無現金金額），不計入買賣淨額。
- 注意：CEO 2026-12-18 行使的股份是否隨後出售，資料中未見，無法判斷。

窗口外參考（不計入上表）：2026-06-01 至 06-18 期間，Agen、McGinnis、Ashleman 等人公開賣出合計約 27.1 USD M，股價區間約 280 至 300 美元。2026-02 與 2025 年亦有多筆賣出。整體長期模式為高階主管與董事持續賣出，尤其在股價高點附近。

Notable：Brian Jon Agen（Officer）與 Eric McGinnis（Officer）為窗口外大額賣出的主要人員；窗口內唯一公開市場賣出為 Agen 於 2026-09-10 的 4,306 股。

## Ownership shifts

- 內部人持股比例：2.02%
- 機構持股比例（Yahoo 回報）：100.71%，超過 100%，明顯為資料計算錯誤（重複計算），不可直接使用。
- 機構數量：750
- 時間序列：yf 工具只給當期快照，無法判斷機構持股趨勢。**趨勢資料：DATA_UNAVAILABLE**

## Net sentiment score

- **Analyst tilt**：偏多（過去三個月多為 buy），但最新快照轉為 hold 為主，且目標價平均下修約 27%，方向偏弱化。
- **Insider tilt**：偏空（窗口內無公開買進，僅 0.78 USD M 公開賣出；長期賣出模式明顯）。窗口內金額小，訊號強度有限。
- **Retail tilt**：無法可靠判定（Reddit / StockTwits 未取得；X 摘要與部落客指標偏多）。
- **Composite**：**中性（信心：低）**。分析師評等轉向 hold 與目標價下修偏空，內部人持續賣出偏空，散戶端資料缺失無法平衡。

**Divergence flag：無法判定**。散戶端資料不足，無法比較與分析師傾向的背離關係。若後續補足 Reddit / StockTwits 資料，應特別檢查 X 偏多敘事與分析師下修之間是否出現背離。

## Data gaps

- Reddit（r/wallstreetbets、r/stocks）：未抓取（工具限制）
- StockTwits：未抓取（工具限制）
- 目標價時間序列與個別改評明細：yf 未提供，只能依 WebSearch 摘要拼湊
- 機構持股趨勢：DATA_UNAVAILABLE
- 目前股價來源不一（約 188 至 253 美元），本報告未使用股價計算任何比率

## Sources (WebSearch)

- Quiver Quantitative（X 熱門話題與內部人交易摘要）：https://www.quiverquant.com/news/Modine+Manufacturing+Company+Stock+%28MOD%29+Opinions+on+Recent+Price+Gains+and+Facility+Expansion
- Webull（2026-11 目標價下修）：https://www.webull.com/news/15910544465970176
- Benzinga 分析師動作頁：https://www.benzinga.com/quote/MOD/price-targets
- TipRanks 部落客情緒：https://www.tipranks.com/stocks/mod/bloggers
- Trefis（divestiture 與資料中心重估）：https://www.trefis.com/articles/589150/modine-stock-20-divestiture-sparks-pure-play-data-center-re-rate/2026-01-30

SENTIMENT REPORT COMPLETE
