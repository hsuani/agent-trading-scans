FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — IRM as of 2026-12-19

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
REJECT

## 部位判定（步驟 0）
IRM 不在 `pipeline/tools/held_tickers.txt` 內，依規則視為新倉，走 A 框架。上游文件中「既有持倉維持半倉」的處置在帳上沒有對應部位，本決策不對其裁決。若實際持有 IRM，請先更新清單並重跑 B 框架。

## Final trade card
REJECT，不出具 trade card。現價 $111.31 不建立任何部位，包含 0.5% NAV 戰術試單。

## Dealbreaker
- **估值分母未經驗證。** 試單的 R:R 2.4–3.8 建立在 FY2026 AFFO 指引 $5.94–6.00/股上，此數字僅來自二手彙整，官方 FFO/AFFO 為 DATA_UNAVAILABLE。若 AFFO 不成立，真實位置是 P/FFO 28–39x。
- **再融資風險無法用停損管理。** 短期債務單季由 $0.22B 升至 $1.23B，到期時程與加權平均利率均為 DATA_UNAVAILABLE；interest coverage 1.7x、淨負債/EBITDA 6.7x（含租賃 7.6x）、股東權益 -$1.39B、FCF 連三年為負、股利實質由舉債支應。信用事件可能跳空，價格停損失效。
- **試單結構本身不成立。** 停損距離 $2.18 小於 ATR14 $3.60，被雜訊掃出的機率高，帳面 R:R 不可信；即使到 T2，貢獻也僅約 0.04% NAV。
- **無優勢。** investment_plan 自身結論為 NEUTRAL：上檔至 $116.60 約 +4.8%，下檔至 $101.50 約 -8.8%，價格仍在 MA200 之下、死亡交叉延續、BB %B 1.06 短線過度延伸。

## Risk debate adjudication
- Aggressive's strongest point：Q3'26 營收 YoY +13.5%、超預期並上修全年指引，OCF TTM $1.70B 雙位數成長，屬一手事實；等 MA200 確認會放棄 $111.31→$116.60 這段。
- Conservative's strongest point：$1.23B 短債的到期與利率未揭露，是資訊缺口而非可用技術停損控制的風險；信用事件會先於價格停損發生。
- Net：I weight conservative more here because 空方證據為一手財報計算，多方估值證據為未驗證的二手數字。Aggressive 把「停損緊」當成「風險低」是錯的。Neutral 主張 0.5% NAV 探路倉代價極小，這點屬實，但代價小不等於有正期望值；追蹤這檔不需要持倉。

## 論點支柱
| 支柱 | 進場所需的預期 | 現況 | 判定 |
|---|---|---|---|
| 營運動能 | 營收與 OCF 雙位數成長 | Q3'26 營收 YoY +13.5%，OCF TTM $1.70B | 成立 |
| AFFO 估值框架 | 官方確認 FY2026 AFFO $5.94–6.00/股 | 僅二手來源，官方值 DATA_UNAVAILABLE | 觀察中 |
| 槓桿與再融資可控 | 淨負債/EBITDA 持平或下降，短債以不高於既有成本再融資 | 6.7x，短債升至 $1.23B，條件未揭露 | 觀察中（偏弱） |
| 中期趨勢翻多 | 放量收於 MA200 $116.60 之上 | $111.31，低於 MA200 | 已失效 |

四根支柱僅一根成立，不足以支撐新倉。

## 論點失效條件
與價格無關；任一發生即把 IRM 由「觀察」降為「不再考慮做多」。
- 若官方（新聞稿 / 10-Q）確認的 FY2026 AFFO 低於 $5.94/股，AFFO 支柱失效 → 取消重新評估。
- 若 $1.23B 短期債務以高於既有成本之利率再融資，或信評展望下調，槓桿支柱失效 → 轉為 SHORT_OR_AVOID。
- 若 Q4'26 淨負債/EBITDA 高於 6.7x，或 FY2027 AFFO 成長指引低於 10%，槓桿與成長支柱失效 → 維持不進場。

## Monitoring trigger
If 官方確認 AFFO 指引、10-Q 揭露 $1.23B 短債到期時程與加權平均利率，且價格放量收於 $116.60 之上（三者同時成立），重新送件評估做多。If 收盤跌破 $101.50 或 FOMC 確認升息循環，改評估 SHORT_OR_AVOID。

## Catalyst calendar
- 2027-01 — FOMC 利率決議
- 2027-02-11（約）— Q4'26 財報，FY2027 AFFO 與槓桿指引
- 待定 — 10-Q 揭露債務到期時程與加權平均利率

FINAL TRANSACTION PROPOSAL: **HOLD** — Conviction: M（不進場的把握度為中等）

FINAL DECISION COMPLETE
