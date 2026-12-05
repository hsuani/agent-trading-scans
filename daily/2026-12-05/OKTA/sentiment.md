# Sentiment — OKTA as of 2026-12-05

資料來源狀態：`yf.py` 無 `ratings` / `holders` 子命令，改用 `rec_summary`、`recommendations`、`major_holders`、`inst_holders`、`insider`。yf 多數資料為 repo cache（預期行為）。Reddit、StockTwits 無法直接抓取，零散內容來自 WebSearch 摘要。

## Analyst consensus

| 指標 (distribution) | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 | Buy 比例 (SB+B) | Hold 比例 | Sell 比例 |
|---|---|---|---|---|---|---|---|---|---|
| 0m（目前，rec_summary） | 9 | 24 | 10 | 0 | 0 | 43 | 76.7% | 23.3% | 0% |
| -3m（rec_summary 同源） | 9 | 25 | 10 | 0 | 0 | 44 | 77.3% | 22.7% | 0% |

- 目前分布為 **43 家中 33 家 Buy 類（76.7%）、10 家 Hold（23.3%）、0 家 Sell**。三個月內 Buy 類減 1 家，屬於持平。
- `recommendations` 端點回傳的內容與 `rec_summary` 相同，**沒有逐筆評等變動紀錄**，無法確認近期升降評等事件。
- 目標價（WebSearch 彙整，非 yf 原始資料，日期分散）：
  - Quiver Quantitative：近 6 個月 37 家給出目標價，中位數 $220。列出 JPMorgan $214（2026-11-25）、Wells Fargo $240（2026-11-23）、Cantor Fitzgerald $250（2026-11-17）。
  - 2026-09 Oktane 後，Barclays 升至 $215、Guggenheim $227、Jefferies $240、Oppenheimer $227、Stifel $215、Wells Fargo $230（24/7 Wall St. 整理）。
  - Fintel（約 2026-10 初）平均一年目標價 $216.95，區間 $128.27 – $262.50。
  - Investing.com 兩個頁面顯示平均目標 $212.25 與 $214.72，數字不一致，視為抓取時點差異。
- 另有舊資料仍被索引（例如 Cantor 2026-05-29 升 Buy、目標 $125；Raymond James 升 Outperform、目標 $85），屬於較早期的時點，不應與 11 月目標合併計算。

## Institutional and insider flow

### 機構持股（yf `major_holders` / `inst_holders`，最新 13F 為 2026-09-30）

- 機構持股比例 96.99%，持有機構數 1,373 家；內部人持股 0.53%。
- 前幾大持有人（季度變化）：

| 機構 | 持股比例 | 股數 (M) | 市值 (B USD) | 季度變化 |
|---|---|---|---|---|
| BlackRock | 12.40% | 20.72 | 4.73 | +10.9% |
| FMR (Fidelity) | 7.96% | 13.31 | 3.04 | -18.2% |
| Vanguard PM | 5.01% | 8.37 | 1.91 | -6.5% |
| Vanguard CM | 4.49% | 7.50 | 1.71 | -1.2% |
| State Street | 3.78% | 6.31 | 1.44 | +0.6% |
| First Trust | 2.73% | 4.57 | 1.04 | +1.5% |
| JPMorgan | 2.50% | 4.18 | 0.96 | +54.4% |
| Morgan Stanley | 1.69% | 2.82 | 0.65 | -17.9% |

- 方向：主動型基金（FMR、Morgan Stanley）減持明顯，被動與指數型持有人大致持平，JPMorgan 大幅加碼。**淨方向偏中性，主動基金有減碼跡象。** 僅有單一季度資料，無法判斷多季趨勢。

### 內部人交易（yf `insider`，6 個月窗口 2026-06-05 至 2026-12-05）

- 窗口內 28 筆，其中有成交價的賣出 8 筆，**買進 0 筆**。賣出合計約 **$42.4M**（USD，以 M 表示）。
- 依人員分列：

| 人員 | 職位 | 賣出筆數 | 賣出金額 (M USD) | 最近一筆 |
|---|---|---|---|---|
| Brett Tighe | CFO | 2 | 20.5 | 2026-09-02，80,000 股，約 $158–167 |
| Todd McKinnon | CEO | 2 | 19.6 | 2026-09-22，48,822 股，約 $189–198 |
| Eric Kelleher | President | 3 | 2.1 | 2026-09-18，6,395 股，約 $182–189 |
| Larissa Schwartz | Officer | 1 | 0.3 | 2026-06-22，2,463 股，$120 |

- 其餘為董事贈與（Jacques Kerrest，0 金額）與董事股票獎勵，性質偏例行。
- **注意**：cache 內最後一筆有成交價的交易是 2026-09-22，10 月至 11 月之間無資料。這可能是 cache 落後，也可能是實際無交易，無法從此來源判定。
- 解讀：高層集中在 9 月前後賣出，且無任何公開市場買進。這與分析師 Buy 傾向方向相反，但高層賣出常見於既有 RSU 歸屬或 10b5-1 計畫，此處無法確認動機。

## Retail social

- **Reddit**：WebSearch 未找到 r/wallstreetbets 或 r/stocks 上的 OKTA 近期討論串，無法估計提及量與多空傾向。
- **StockTwits**：未能直接取得串流資料。WebSearch 摘要顯示一則文章指出 Q4 財報超預期後，零售情緒「極度看多」（96/100），但該文日期未明，不能視為 12 月的狀態。
- **X / 論壇**：Motley Fool 討論板與 Teamblind 有零星貼文，內容偏混合，主要擔心 RSA 收購整合與銷售團隊表現。日期皆未明。
- **Retail buzz 量**：無法量化。從可見資料看，討論量屬低到中等，以論壇而非大型散戶社群為主。
- **主要主題**：
  - 多方：AI 驅動的身分安全（identity）題材、Macquarie 與 RBC 預期營收加速、Oktane 後的目標價上修。
  - 空方：收購整合（RSA）、銷售團隊執行、高層賣出。
  - 整體傾向：**混合，略偏多**，證據薄弱。

## Net sentiment score

- **分析師（Analyst）**：偏多（bullish）。Buy 類 76.7%、無 Sell，目標價中位數約 $220。信心：高（來源一致，但目標價來自不同時點）。
- **內部人（Insider）**：偏空（bearish）。6 個月內 $42.4M 賣出、0 買進，賣出集中於 CEO 與 CFO。信心：中（可能受例行性賣出與 cache 缺口影響）。
- **機構（Institutional）**：中性。前十大中主動基金減碼，被動與部分機構加碼。信心：中（僅單季資料）。
- **零售（Retail）**：中性偏多，證據不足。信心：低。
- **綜合評分**：**中性偏多（neutral-to-bullish），信心中低**。分析師面為主要多方支撐，內部人賣出是主要不確定因素。

**Divergence flag：是**
- 內部人賣出方向（偏空）與分析師 Buy 傾向（偏多）相反，這是本報告最需要注意的分歧。
- 零售傾向（混合偏多）與分析師方向大致一致，未見反向分歧。
- 缺口：yf insider 資料止於 2026-09-22；近期 10 至 11 月的內部人動向未知。

## 資料缺口與限制

1. `ratings`、`holders` 子命令不存在，已改用對應命令；`recommendations` 無歷史變動。
2. 內部人交易最後日期為 2026-09-22，無法確認 10 至 12 月情況。
3. 目標價與 Oktane 後評論來自 WebSearch 彙整，日期跨 2026-05 至 2026-11，未全部統一到 12-05。
4. Reddit、StockTwits 無法直接取得，零售判斷只能依賴摘要，信心低。

SENTIMENT REPORT COMPLETE
