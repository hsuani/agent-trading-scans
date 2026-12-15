FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — IPGP as of 2026-12-16

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

部位狀態：新倉（IPGP 不在 held_tickers.txt），走 A 框架。核准交易員「現在不建倉」的結論；修改的是觸發後的進場區、停損與部位大小。現在部位 0%，下表為條件單，未觸發前不執行。

## Final trade card (if not REJECT)
| Field | Value |
|---|---|
| Direction | LONG（條件觸發，目前空手） |
| Entry zone | $69.86 – $70.20（收盤站上 MA50，且當日量 ≥ 20 日均量） |
| Stop | $65.73（MA20，收盤跌破即出） |
| Target 1 | $76.90 |
| Target 2 | $81.82 |
| Size | Small（0.5% NAV；觸發前 0%） |
| Horizon | 數日至數週；2027-01-28 後不新建倉 |
| Conviction | L |
| R:R to T1 | 1.7（$69.86 進場）；$70.20 為 1.5 下限 |

進場上限 $70.20 是算出來的：停損 $65.73 之下，高於此價 R:R 即跌破 1.5 門檻，不追。若改用結構停損 $63.08，進場價須 ≤ $68.61 才合格，已低於 MA50，與突破觸發矛盾，故不採用。均線價位為 12-16 數值，觸發當日須重算。

## Risk debate adjudication
- Aggressive's strongest point: 等突破會墊高進場價而停損不變，R:R 惡化。算術正確（$67.48 進場、$63.08 停損，R:R 為 2.14）。但這只是報酬比，不是勝率；多空證據相當時，區間內搶進等同押方向，且停損僅 1.24 倍 ATR，容易被雜訊洗出。
- Conservative's strongest point: 交易員自估 R:R 1.0–1.8，下緣已不合格，「站上即進」不能成立；12 月量能僅十日均量 74%，假突破風險高。但其「等 $73.66 放量」的要求使 R:R 降到 0.3，等於永遠不交易。
- Net: I weight neutral more here because 它是唯一讓觸發計畫在 R:R 規則下仍可執行的方案。我比 neutral 更保守兩處：部位取 0.5% 下緣、不預先核准加碼至 1.5%（$73.66 上方 R:R 不合格），也不採 call spread 置換，改為財報前兩週直接不新建倉。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 利潤率回升延續 | FQ4 毛利率 ≥ 39% | FQ3 為 40.7%；FQ4 指引 37%–40%，下緣回吐全部改善 | 觀察中 |
| 淨現金下檔保護 | 淨現金約 $21.4/股 | 成立，但 Lumibird 交割後估降至約 $13/股 | 成立 |
| 技術結構轉強 | 收盤站上 MA50 $69.86 | 現價 $67.48，MA50 < MA200，反彈量縮 | 觀察中 |
| 新業務抵銷中國放緩 | Advanced Solutions 與 Lumibird 補足缺口 | Advanced Solutions YoY +33%，但各業務營收占比未量化 | 觀察中 |

四根支柱僅一根成立，且該支柱只提供下檔保護，不提供上漲理由，這是現在不建倉的依據。

## 論點失效條件
必須可證偽, 且與 Stop 分開 (Stop 是價格紀律, 這裡是論點紀律)。
- 若 FQ4 毛利率低於 37%（指引下緣），利潤率支柱失效 → 出場，並取消多單觸發。
- 若 FQ4 Adjusted EPS 低於 $0.40，或管理層再度下修中國需求展望 → 出場，轉為迴避（不放空，空頭比率 25.3% 未經驗證，軋空風險無法排除）。
- 若 Lumibird 交割後淨現金低於 $13/股，現金支柱失效 → 減碼，估值重算。
- 若 FQ4 book-to-bill 低於 0.9（FQ3 約 1.0），新業務抵銷支柱失效 → 出場。

## Monitoring trigger
If 收盤跌破 $63.08，取消多單觸發計畫並重新評估；If 收盤站上 $69.86 但量能低於 20 日均量，視為未觸發，不進場。

## Catalyst calendar
- 2027-01-28 — 財報前兩週，新建倉截止
- 2027-02-11 — FQ4 FY26 財報（毛利率、book-to-bill、Lumibird 交割現金）
- 2027-03-02 — Investor Day（2027 年指引）

FINAL DECISION COMPLETE
