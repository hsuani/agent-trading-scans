# Sentiment — TLN as of 2026-12-01

資料說明：yf 即時欄位部分可取得（recommendations / insider / major_holders 有回傳），info 與 targetMean 取自 repo 快取 prices/yf/TLN.json（2026-11-30 19:01 UTC 更新）。Reddit、StockTwits 依指示未直接存取；WebSearch 結果多為 2025 年或 2026 年 8–11 月的舊頁面，無 12/01 以後資料。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| 目前分布（0m） | 20 家：Strong Buy 6 / Buy 12 / Hold 2 / Sell 0 / Strong Sell 0 | yf rec_summary |
| 一個月前（-1m） | 6 / 12 / 2 / 0 / 0 | 無變化 |
| 兩個月前（-2m） | 6 / 9 / 2 / 0 / 0 | Buy 在 -2m → -1m 增加 3 家 |
| 三個月前（-3m） | 6 / 10 / 2 / 0 / 0 | |
| 目標價（快取 info） | 平均 $452.65 / 中位數 $456.5 / 高 $560 / 低 $307 | 現價 $372，平均目標隱含約 +21.7% 上行空間（僅為數學換算，非建議） |
| 推薦均值 | 1.5（strong_buy 區間） | |

Recent moves：yf 歷史只給分布計數，無法辨識個別券商的升降評。WebSearch 找到的個別事件（來源為二手彙整頁，未經一手確認）：
- 2026-06-23 Jefferies 由 Buy 調為 Hold，目標 $453（Cerbat Gem 彙整）。
- 2026-08-18 Raymond James 目標降至 $449，Oppenheimer 目標降至 $400（Weiss Ratings 文章）。
- 2026-10-22 HSBC 首次覆蓋，Buy，目標 $444.30。
- 2026-10-28 CIBC 目標由 $499 降至 $493，維持 Outperform。

注意：不同來源的分析師數與目標價互相矛盾（TipRanks 近三月 11 Buy / 1 Hold / 0 Sell，平均 $451.09；Benzinga 曾列 $386），本節以 yf 計數為準，個別事件僅供參考。

## Retail social

- Reddit：本次未取得可用樣本。WebSearch 未回傳 r/wallstreetbets 或 r/stocks 的 TLN 討論串，無法量化提及次數與多空傾向。
- StockTwits / X：StockTwits 僅見 2025 年 6 月 Amazon 購電協議新聞的舊文，標題描述散戶情緒「極度看多」，已超過一年，不代表當前。X 端僅見 Quiver 彙整的財報後討論，樣本量不足以判定語氣。
- 整體聲量：無法與歷史基準比較，標記為「無法量化」。
- Themes（來自 WebSearch 的多源彙整，屬一般性敘述）：
  - 多方論點集中在資料中心電力需求與無碳穩定供電，強調與超大規模雲端客戶的購電協議。
  - 空方或保守論點集中在 GAAP 獲利波動與 2026 年 Q2、Q3 EPS 低於預估（yf 顯示 Q2 surprise -30%、Q3 surprise -21%）、PJM 容量價格與 FERC 監管不確定性、對利率與資料中心情緒的敏感度。
  - Weiss Ratings 給予 D+（Sell），屬量化評等，非賣方建議，應與分析師共識分開看待。
- 散戶傾向：無法可靠判定（樣本不足）。

## Insider activity

統計區間：2026-06-01 至 2026-12-01（6 個月）。金額以 USD 計，原始值除以 1 M 換算。

Net 6mo：約 $0 買入（區間內無公開市場買進），賣出合計約 $24.04M（5 筆有價格的賣出）。非現金轉讓（Gift）合計 7,745 股，無金額。

| 日期 | 內部人 | 職稱 | 類型 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-11-17 | BERRYMAN BRAD | Chief Operating Officer | 賣出 @ $345–365 | 56,091 | 19.83 |
| 2026-11-23 | PLAGENS ANTHONY J. | Officer | 賣出 @ $366.02 | 1,874 | 0.69 |
| 2026-11-17 | CASULLI EDWARD T. | Officer | 賣出 @ $354.52 | 3,602 | 1.28 |
| 2026-11-11 | CASULLI EDWARD T. | Officer | 賣出 @ $382.74 | 3,303 | 1.26 |
| 2026-06-15 | ABBAS GIZMAN I. | Director | 賣出 @ $380.00 | 2,600 | 0.99 |
| 2026-11-23 | MULLER COLE | Chief Financial Officer | 贈與 | 7,445 | 0 |
| 2026-11-11 | CASULLI EDWARD T. | Officer | 贈與 | 300 | 0 |

Notable：
- 11 月中至下旬出現賣出集中，COO Brad Berryman 單筆約 $19.8M 為最大一筆，屬財報（11/03）之後的窗口期賣出。
- CFO Cole Muller 與 Edward Casulli 的贈與無金額，性質不屬於市場交易。
- 2026-05-22 有大量內部人（含 CEO Mark McFarland 354,865 股、多位董事）的紀錄，但無價格與金額，推測為年度獎勵或既得股，無法確認，未計入買賣。2026-07-15 Terry Nutt（President）8,312 股同樣無金額。
- 2025 年 6 月 Rubric Capital（10% 以上持有人）有大額賣出，超出 6 個月區間，僅供參考。
- 2025 年 3 月唯一的公開市場買進為 Director Anthony Horton 1,000 股（約 $0.19M），亦超出區間。

## Ownership shifts

- 機構持股計數：809 家（yf institutionsCount）。
- 資料異常：yf 回傳 institutionsPercentHeld = 1.139（即 113.9%），超過 100%，明顯為來源重複計算或單位問題，本報告不採用此數字。
- 前幾大持股（2026-09-30 13F，據 yf inst_holders）：
  - BlackRock 7.3%，較上季 -1.0%
  - Rubric Capital 6.1%，持平
  - MFN Partners 5.5%，+8.3%
  - ECP ControlCo 4.07%，持平
  - Vanguard（PM / CM）合計約 7.4%，各 +3.1%
  - Fred Alger 3.0%，+14.9%
- 內部人持股比例：1.34%（yf insidersPercentHeld）。
- 趨勢：前幾大機構多為持平或小幅增持，無明顯大規模減碼。Fred Alger 與 MFN 為增持方向。

## Net sentiment score

Composite：中性（信心低）。分項：
- 分析師：偏多（20 家中 18 家買進級，0 家賣出；信心中，因部分個別事件來自二手來源）。
- 內部人：偏空（6 個月內約 $24.0M 賣出、無買進；但多為財報後例行窗口賣出，且集中於單一高層，信心中）。
- 機構：中性偏多（前幾大持股多持平或增持）。
- 散戶：無法判定（Reddit 無樣本，StockTwits 與 X 資料過舊或不足）。
- 量化評等：Weiss D+（Sell），與分析師方向相反，應獨立看待。

Divergence flag：無法判定。分析師偏多，但散戶語氣未能取得可靠樣本，因此無法確認是否背離。若日後取得 12/01 當日的 Reddit 或 StockTwits 樣本，需再次檢查此項。

資料缺口摘要：Reddit / StockTwits 直接存取受限；WebSearch 無 12/01 當日的分析師動態；yf 無個別評等變動與目標價歷史序列；institutionsPercentHeld 數值異常。

SENTIMENT REPORT COMPLETE
