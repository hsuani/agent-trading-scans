FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — 6510.TWO as of 2026-12-05

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

6510.TWO 不在 `held_tickers.txt`，屬新倉（A 框架）。今日不下單；交易員的 AVOID 改為下列條件式試單，三項條件未全數成立前部位為 0% NAV。所有價位取自 market.md（2026-12-04 收盤快取資料，非 12-05 報價）。

## Final trade card (if not REJECT)
| Field | Value |
|---|---|
| Direction | LONG（條件式，三項同時成立才進場：11 月營收 ≥ NT$700M；收盤站回 MA20；當日量 ≥ 10 日均量 1.1 倍） |
| Entry zone | $2,698 – $2,765（MA20 至 MA20 + 0.25 ATR，超過不追） |
| Stop | $2,365（現價 $2,635 減 1x ATR $269.56，收盤價認定） |
| Target 1 | $2,985（12-04 盤中高點、區間上緣） |
| Target 2 | $3,211（MA200） |
| Size | Small（0.5% NAV） |
| Horizon | 戰術數週；營收公告後 5 個交易日內條件未齊則本卡失效 |
| Conviction | L |
| R:R to T1 | 0.9（進場 $2,698：風險 $333、報酬 $287；至 T2 為 1.5） |

## Risk debate adjudication
- Aggressive's strongest point: 等突破 $2,985 才進場，會放棄 MA20 到區間上緣這一段；營收動能已是可查證的月資料，不必要求股價重複確認。
- Conservative's strongest point: 12-10 營收與 12 月 FOMC 同週，跳空時停損未必成交在掛單價；OCF/NI 0.52、存貨週轉 138→172 天尚未反映在部位規模上。
- Net: I weight neutral more here because 其進場結構（營收 + MA20 + 輕量能確認）與 1x ATR 停損，同時避開 $2,250 過寬與硬性 MA20 過窄兩個問題。但有兩處我不採納：
  - 規模採 0.5% 而非 0.75% NAV。R:R 至 T1 僅 0.9，死亡交叉仍在，Crux 2 未驗證，沒有理由高於交易員原訂試單。停損成交時損失約 0.06% NAV。
  - 不做 call spread。Phase-1 報告沒有任何選擇權鏈、權利金或流動性資料，無法定價也無法確認可交易；另 neutral.md 寫的是 $2,700/$3,000，與交辦訊息的 $2,700/$2,800 不一致，更不宜列入。
  - 加碼至 1.0% NAV 以上不在本卡範圍，須另行送審。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營收動能延續 | 月營收維持 ≥ NT$700M | 10 月首破 7 億；2026Q3 YoY +53%；11 月未公告 | 觀察中 |
| 營運槓桿與毛利率 | 毛利率約 57%、營業利益率續擴 | 2026Q2 營業利益率 34.7%，毛利率持平 | 成立 |
| 盈餘轉現金品質 | 存貨為擴產備料、OCF 回升 | OCF/NI 0.52、存貨 YoY +91%、週轉 172 天；2026Q3 細項未取得 | 觀察中 |
| 估值可兌現 | 2027E EPS 約 109 TWD | trailing P/E 62x；2026Q3 EPS 低於預期 1.8% | 觀察中 |

## 論點失效條件
- 若 11 月營收 < NT$700M，營收動能支柱未獲確認 → 不進場；若 < NT$600M，該支柱失效 → 本卡作廢，轉 AVOID。
- 進場後，若任一單月營收 < NT$600M → 出場，不等 Stop。
- 若 FY2026 年報顯示存貨週轉天數高於 172 天，或 OCF/NI 仍低於 0.52 → 現金品質支柱失效 → 出場。
- 若單季毛利率跌破 50% → 營運槓桿支柱失效 → 出場。
- 若 2026Q4 EPS 低於隱含值 20.2 元達 10% 以上 → 估值支柱失效 → 減碼一半。

## Monitoring trigger
If 進場後收盤重新跌破 $2,630（12-04 盤中低點，視為假突破），或 TSMC 下修 2027 年資本支出、FOMC 偏鷹，re-evaluate before stop is hit。未進場期間若收盤跌破 $2,250，本卡直接作廢。

## Catalyst calendar
- 2026-12-10 前後 — 11 月營收公告（進場條件之一）
- 2026-12 — FOMC 會議
- 2027-01-10 前後 — 12 月營收公告
- 2027-02 前後 — FY2026 年報（存貨、應收、OCF 細項）
- 2027-04 前 — 產能擴增 50% 是否轉化為營收

FINAL DECISION COMPLETE
