FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — MOD as of 2026-12-09

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
續抱

框架說明：MOD 列於 held_tickers.txt（6/3 cooling picks），屬持倉，走 B 框架。trade_proposal.md 寫「目前無部位」與持倉清單不符，以持倉清單為準；該提案的 AVOID 在此解讀為「不加碼」，不等於「該賣」。

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG（既有部位） |
| Entry zone | 不加碼，無新進場區（加碼條件見 Monitoring trigger） |
| Stop | $183.73（收盤跌破） |
| Target 1 | $221.11 |
| Target 2 | $255.80 |
| Size | 維持現有部位，不增不減（實際 NAV 佔比與成本：輸入檔未提供，DATA_UNAVAILABLE） |
| Horizon | 技術面以天到週計；論點驗證至 2027-02-09 財報 |
| Conviction | L |
| R:R to T1 | 0.6（現價 $206.58） |

R:R 0.6 不足以支持新資金進場，所以不加碼；但它不是賣出既有部位的理由。

## Risk debate adjudication
- Aggressive's strongest point: info 口徑內部自洽，且與 FY2027 指引（淨銷售 3.1–3.2B）、上季 EPS 1.20 對 1.08 相符，不能因報表口徑被污染就把整個成長故事一併作廢。
- Conservative's strongest point: 這檔股票已證明單日可跳空 45.7%，現股停損可能被直接穿越；Aggressive 以 $203.23 緊停損算出的 4.3–14.7 倍不對稱，前提是停損一定成交，這個前提不成立。
- Net: I weight neutral more here because 兩個未解問題（12-07 跳空成因、基本面口徑）都是「資料不明」，不是「論點被證偽」。在不明資料上加碼（Aggressive）或因此清倉都是對雜訊下注。Neutral 的 call spread 因權利金 DATA_UNAVAILABLE 不採用。

## 論點支柱
「當初的預期」欄：6/3 建倉文件不在本次輸入內，以下依 cooling picks 主題與 investment_plan.md 推定，非原始紀錄。

| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| data center 冷卻需求 | 需求持續擴張，剝離後曝險更集中 | Carrier data center 訂單年增約 400%；FY2027 指引淨銷售 3.1–3.2B | 成立 |
| 獲利執行力 | 財報持續達標 | 上季 EPS 1.20 對預估 1.08；$500M 回購經 SEC 8-K 確認 | 成立 |
| 估值與趨勢 | 多頭趨勢延續 | 前瞻 EV/EBITDA 約 23–25×；價格在下彎的 MA200 $208.94 之下，死亡交叉未翻轉；RSI14 74.8 | 觀察中 |
| 資產負債表 | 資本配置可支應擴產 | 淨負債升 $210.9M 至 $573.7M，同時回購與資本支出 | 觀察中 |

續抱依據：前兩根核心支柱有外部來源佐證且仍成立；後兩根鬆動但未失效。被污染的報表數字（毛利率 63%、回購 $1.6B）不計入任何支柱。

## 論點失效條件
- 若 2027-02-09 財報將 FY2027 淨銷售指引下修至 3.1B 以下，或調整後 EBITDA 指引低於 470M，冷卻需求支柱失效 → 出場。
- 若 2027-02-09 財報 EPS 低於預估 1.29 且 data center 分部營收季減，獲利執行力支柱失效 → 減碼一半。
- 若核對 SEC 10-Q 後，營收規模不在約 3.6B、毛利率不在約 22% 量級，代表可信口徑也錯 → 出場並重建論點。
- 若 12-07 跳空被證實為價格序列錯誤（12-04 兩個來源報價 $142.59 與 $189.06 的落差），本卡所有價位作廢 → 當日重評，不等 Stop。

## Monitoring trigger
If 收盤連續 3 日站穩 $209.51／MA200 且查到 12-07 跳空的基本面公告（8-K、合約、指引上修），re-evaluate 是否加碼。
If 2026-12-19 前仍查無任何跳空成因公告，且收盤跌破 $203.23，re-evaluate 減碼，不必等 $183.73。

## Catalyst calendar
- 待確認 — 12-07 跳空的公告來源
- 持續 — SEC 10-Q 核對基本面口徑
- 2027-02-09 — 財報（EPS 預估 1.29）、FY2027 指引

FINAL DECISION COMPLETE
