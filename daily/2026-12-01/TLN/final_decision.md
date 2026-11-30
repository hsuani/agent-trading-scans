FINAL TRANSACTION PROPOSAL: **BUY**

# Final decision — TLN as of 2026-12-01

部位狀態：TLN 不在 `held_tickers.txt`，屬新倉，採 A 框架。BUY 為條件式進場，條件未成立前不下單。

## Verdict
MODIFY

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG |
| Entry zone | $356.95 – $365.00（僅在 PJM 拍賣結果公布後，且價格回測此區才進場；現價 $371.57 不追） |
| Stop | $344.00（連續 2 日收盤跌破） |
| Target 1 | $392.20 |
| Target 2 | $414.79 |
| Size | Small（0.5% NAV，定義為持股市值，非風險金額） |
| Horizon | 1–3 個月 |
| Conviction | L |
| R:R to T1 | 1.8（entry 中值 $361） |

修改重點：
1. Size 明確定為「資金配置 0.5% NAV」。若以風險金額解讀，持股市值會膨脹到約 NAV 10%，與低信心定調矛盾。
2. Stop 價位不變，觸發改為連續 2 日收盤，因 $17 的停損距離不到 1 個 ATR14（$20.09）。
3. 第二批不在本卡內。拍賣結果確認且站穩 $373.97 後重新評估，屆時停損須同步上移。
4. 不採用 call spread，一張交易卡只做現股。
5. 拍賣結果公布後若未回測進場區，本次不成交，不追價。

## Risk debate adjudication
- Aggressive 最強論點：停損距 entry 中值僅 $17，在 20 日年化波動 79.5% 下容易被事件日雜訊洗出，與論點對錯無關。
- Conservative 最強論點：sizing 定義不清，誤讀為風險金額時集中度約達 NAV 10%；且現價已高於整個進場區，有追價風險。
- Net：我偏重 conservative，並採納 neutral 的停損觸發調整。信心低、2027 指引尚未核對 8-K 原文、12-02 前後為二元事件，不支持 aggressive 主張的 1–1.5% NAV 與事件前建倉；其「alpha 已被定價」沒有證據支持。Neutral 的 0.6% 風險金額會使持股市值高於 NAV 10%，同樣不採。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| PJM 容量稀缺定價權 | 出清價維持接近上限 | 2028/29 BRA 以上限 USD 325/MW-day 出清，短缺 6,831 MW；backstop 與 2029/30 BRA 未公布 | 觀察中 |
| 前瞻現金流改善 | EBITDA、FCF 較去年同期上升 | Q3 調整後 EBITDA 669M、FCF 433M（去年同期 363M／223M） | 成立 |
| 2027 指引去槓桿 | EBITDA USD 25–28.5 億、FCF USD 15–17.5 億，淨槓桿降至約 3.5x | 數字來自二手摘要，未核對 8-K；TTM 淨槓桿 11.5–13.7x | 觀察中 |
| 執行力 | 調整後 EPS 符合預期 | 連兩季 miss（-30%、-21%） | 觀察中（偏弱） |

## 論點失效條件
- 若 backstop 或 2029/30 BRA 出清價低於該次拍賣價格上限，或 FERC／PJM 正式調降上限 → 容量支柱失效 → 未進場則取消，已進場則出場，不等 Stop。
- 若 2027 調整後 EBITDA 指引下緣下修至 USD 25 億以下，或 8-K 原文與上述指引區間不符 → 去槓桿支柱失效 → 出場。
- 若 2027-02-25 財報調整後 EPS 低於預估 USD 12.48 達 20% 以上（連續第三季大幅 miss）→ 執行力支柱失效 → 出場。
- 若 Q4 財報利息保障仍低於 1.0x 且淨負債較前季上升 → 減碼。
- 收盤失守 $306.09 視為趨勢反轉，不得攤平。

## Monitoring trigger
若拍賣結果公布當日成交量仍低於 10 日均量 939,400 股，且價格未能站上 $373.97，則在觸及 Stop 前重新評估。

## Catalyst calendar
- 2026-12-02（前後）— PJM backstop 拍賣結果
- 2026-12 初 — PJM 2029/30 BRA 出清價格與 TLN 清算量
- 2027-02-25 — Q4 財報（預估 EPS USD 12.48），驗證 2027 指引

FINAL TRANSACTION PROPOSAL: **BUY**

FINAL DECISION COMPLETE
