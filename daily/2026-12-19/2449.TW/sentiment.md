# Sentiment — 2449.TW 京元電 (KYEC) as of 2026-12-19

> 代號確認: 2449 為京元電子 (KYEC)，非力成 (6239)。首輪搜尋誤抓到 6239 的新聞，已全部排除。

## 資料來源狀態

| 來源 | 狀態 |
|---|---|
| yf recommendations / rec_summary | 可取得（yahoo cookie/crumb 失敗，使用 fallback/cache，屬正常。快照實際日期 DATA_UNAVAILABLE） |
| yf insider | 回傳空列表 []，無法分辨「確實無交易」或「資料缺漏」 |
| yf major_holders | 可取得（同上 fallback 說明） |
| Reddit r/wallstreetbets、r/stocks | DATA_UNAVAILABLE（WebFetch 被阻擋，host 不在允許清單） |
| StockTwits | DATA_UNAVAILABLE（api.stocktwits.com DNS 解析失敗，未重試；需於 session 網路設定允許該網域） |
| WebSearch（新聞、法人、社群摘要） | 可取得，但多為 mid-2026 以前資料，且各站股價互相矛盾 |

## Analyst consensus

目前 (period 0m): **17 家 = 5 Strong Buy + 12 Buy / 0 Hold / 0 Sell**。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m (當期) | 5 | 12 | 0 | 0 | 0 | 17 |
| -1m | 5 | 11 | 0 | 0 | 0 | 16 |
| -2m | 5 | 11 | 0 | 0 | 0 | 16 |
| -3m | 4 | 11 | 0 | 0 | 0 | 15 |

- 近三個月評等全數偏多，無 Hold 或 Sell。覆蓋家數從 15 增至 17，屬小幅增加。
- 近期升降評等: yf 僅提供彙總分布，無逐筆 upgrade/downgrade 明細。WebSearch 找到的個別券商評等: Goldman Sachs Buy，目標價 TWD 435 (2026-05)；Citi Buy，目標價 TWD 342 (2026-08)。這兩筆日期偏早，不代表 12 月狀態。
- 目標價共識: 某聚合站顯示平均目標價約 USD 368.67 (15 家)，但日期與幣別未可靠驗證，視為 **未確認**。

## Retail social

- **Reddit**: DATA_UNAVAILABLE。WebFetch 被阻擋，無法取得 r/wallstreetbets 或 r/stocks 的熱帖與語氣。
- **StockTwits / X**: StockTwits DATA_UNAVAILABLE（見上）。X 未有可用搜尋結果。
- **PTT / Dcard**: 未搜尋到實際留言。WebSearch 結果未涵蓋散戶論壇。
- **討論量**: DATA_UNAVAILABLE。無法與平時基準比較。
- **新聞與法人側的主題（代理指標，非散戶情緒）**:
  - 2026Q3 合併營收約 TWD 121 億，季增 9.0%、年增 30.7%；稀釋 EPS 2.06 元（富果法說會整理）。
  - 2026 資本支出由 TWD 393.72 億上修至約 TWD 500 億。
  - 測試業務佔總營收超過 98%。
  - 11 月營收 TWD 45 億創高（來源為媒體轉述）。
  - 風險面: 股價波動大（平均週波動約 7%，高於產業均值約 5.8%）；估值偏高（某來源 P/E 約 37x，另一來源約 24x，數字不一致）；Q1 2026 EPS 1.87 元低於預期；Q2 EPS 2.04 元低於預期 2.14 元。
- **Themes (新聞面)**: AI 晶片測試複雜度提升、自製 Burn-in 設備、先進封裝需求、資本支出擴張對產能與獲利的影響。
- **Retail tilt**: DATA_UNAVAILABLE。

## Insider activity

Net 6mo: **DATA_UNAVAILABLE**（yf insider 回傳空列表，無法判斷 0 筆或缺漏，不可解讀為「內部人無交易」）。
- Notable: 無。

## Ownership shifts

- 內部人持股 (insidersPercentHeld): 約 8.8%
- 機構持股 (institutionsPercentHeld): 約 35.7%；浮動股本口徑約 39.2%
- 機構家數 (institutionsCount): 226
- 趨勢（季度變化）: DATA_UNAVAILABLE（僅單一快照，無歷史比較）

## Net sentiment score

**Composite: bullish（信心: 低）**

- 分析師側: 強烈偏多（17 家中 17 家 Buy 或 Strong Buy，連續三個月無 Hold/Sell）。
- 散戶側: DATA_UNAVAILABLE，無法納入評分。
- 新聞/法人敘事: 偏正面（營收與資本支出成長），但附帶估值偏高與季度 EPS 未達預期的保留意見。
- 信心降低原因: 只有分析師一側的可靠資料；散戶來源全數不可用；WebSearch 的價格與日期互相矛盾，無法確認現價與近期股價走勢。

**Divergence flag: 無法判斷（DATA_UNAVAILABLE）**
- 分析師 tilt 為偏多，但散戶 tilt 未知，無法確認是否背離。

## 待補項目

1. 開放 api.stocktwits.com 網域後重跑 StockTwits。
2. Reddit 來源需另覓可用管道（目前 WebFetch 被阻擋）。
3. 確認 yf insider 空列表是否為真實無交易（可用其他來源交叉驗證，例如台灣公開資訊觀測站的董監事持股申報）。
4. 取得最新（2026-12）券商評等與目標價，以替換 mid-2026 資料。

SENTIMENT REPORT COMPLETE
