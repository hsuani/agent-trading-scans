FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — UUP as of 2026-12-20

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

框架判定：UUP 不在 `held_tickers.txt`，依規則走 A 框架（新倉）。提案與研究計畫所稱「既有避險部位」在持倉清單中查無紀錄，本決策不承認該部位。第一行為 HOLD，因為現價 $30.49 沒有可執行的進場點；本交易只以拉回限價單形式存在。

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG |
| Entry zone | $29.48 – $30.01（僅限價，現價不進場） |
| Stop | $28.84（收盤價） |
| Target 1 | $31.60 |
| Target 2 | $31.70 |
| Size | Small (0.5% NAV) |
| Horizon | 掛單有效至 2027-01 下旬 FOMC；成交後持有 1–3 個月 |
| Conviction | L |
| R:R to T1 | 2.0（以區間中位 $29.75 計；區間上緣 $30.01 約 1.4；現價 0.67，不可執行） |

修改項目：
- 刪除「突破 $30.53 小量試單」條款：該路徑 R:R 約 0.67，低於門檻。
- 不採用 call spread：權利金為估計值、未經報價驗證，且本卡只容許單一交易。
- 不採用 MA50 $29.48 軟性減碼：該價位即進場區下緣，與進場邏輯衝突。
- FOMC 前未成交即撤單，不延展。

## Risk debate adjudication
- Aggressive's strongest point：均線多頭排列完整，拉回可能不出現，等待有機會成本。
- Conservative's strongest point：現價 R:R 0.67；做多美元為擁擠交易（BofA 調查約 25%），CFTC 部位資料缺失；日本財務省 12-11 已發出干預警告。
- Net: I weight conservative more here because 信心為 LOW、目標價方法論偏弱，且進場位置的 R:R 是已算出的事實，踏空只是假設性成本。Neutral 的 0.75% 與衛星選擇權沒有額外證據支持，不採納。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| Fed 利差敘事 | 市場計價 2027 再升息 2 次 | 研究引 Fed 12-09 升息至 4.00–4.25%；ING 僅看 1 次 | 觀察中 |
| EUR 弱勢（DXY 權重約 57.6%） | ECB 週期終點、EUR/USD 續弱 | 連跌 9 週 | 成立 |
| 趨勢結構 | 價格站穩 MA20/MA50/MA200 | 多頭排列；但 12-17 跌日量 3.55M、12-18 漲日量 1.74M | 觀察中 |
| 進場 R:R ≥ 2 | 拉回至 $29.48–$30.01 | 現價 $30.49，R:R 0.67 | 觀察中（未達成） |

## 論點失效條件
- 若 2027-01 FOMC 後聯邦基金期貨計價的 2027 升息次數降至 1 次或以下，利差支柱失效 → 未成交撤單；已成交出場。
- 若日本財務省實際進場干預（非口頭警告） → 撤單；已成交減碼一半。
- 若 EUR/USD 連續三週週線收漲，EUR 弱勢支柱失效 → 撤單；已成交出場。
- 若拉回至進場區時單日成交量超過 3.55M 且收盤低於 $29.48 → 視為派發而非健康回測，不進場。

## Monitoring trigger
If 收盤跌破 MA20 $30.01 且量能高於 10 日均量 2.70M，re-evaluate before stop is hit：先確認是回測還是派發，再決定是否讓限價單成交。

## Catalyst calendar
- 2027-01-13 — 美國 CPI（日期未經官方日曆確認）
- 2027-01-22 — BOJ 政策會議（單一來源）
- 2027-01-27 — FOMC（單一來源，未經 Fed 官方確認）；本卡掛單到期日

FINAL DECISION COMPLETE
