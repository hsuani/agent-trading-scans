FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — 6510.TWO as of 2026-12-21

## FINAL TRANSACTION PROPOSAL: **HOLD**

部位狀態：6510.TWO 不在 `held_tickers.txt`，屬新倉，適用 A 框架。HOLD 在此代表「不進場、維持觀望」，不是續抱。

## Verdict
REJECT

## Final trade card
目前不成立任何交易，下表僅為 trade_proposal.md 內既有的條件式參考價位，未觸發前不得執行。

| Field | Value |
|---|---|
| Direction | 無（AVOID）；觸發後才考慮 LONG |
| Entry zone | 未觸發。參考：收盤站回 MA20（約 NT$2,354）後的回測區 |
| Stop | 提案未量化（僅寫「站回失敗的新低點」）；進場前須以 1–2 倍 ATR（約 NT$226–453）換算為明確價位 |
| Target 1 | NT$2,570 |
| Target 2 | NT$3,100 |
| Size | 0% NAV；觸發後上限為一般部位的 1/4 |
| Horizon | 觀察期數日至 2–3 週；論點驗證至 2027 Q1–Q2 |
| Conviction | M（對「現在不進場」的把握約 65%，為本人判斷，非模型輸出） |
| R:R to T1 | 無法計算（Stop 未量化） |

## Dealbreaker
基本面偏多、價格行為偏空，兩者互相抵銷。股價下跌 55% 的原因仍無法解釋，ATR14 達價格 11.3%、20 日年化波動率 106.3%，NT$1,840 以下沒有結構性支撐，任何停損都可能被跳空穿越。在 FY27 EPS（80 或 110）未驗證前，沒有可靠的 R:R。

重新評估條件：MOPS 確認 11 月營收 8.01 億（YoY 約 +101%），且 12 月營收維持 YoY 正成長，且收盤站回約 NT$2,354、MACD histogram 翻正。

## Risk debate adjudication
- Aggressive's strongest point: 等站回 MA20 等於先讓出 17.7% 漲幅；11 月營收經內部交叉檢查已偏向多方，三條件同時到齊的門檻可能錯過 1 月營收公布的跳空。
- Conservative's strongest point: Stop 未量化在破百波動率下容易變成凹單；即使三條件齊備，也只驗證 Crux 2，Crux 3（三雄同步擴產、週期見頂）與 FY27 EPS 仍未驗證，半倉過大。
- Net: I weight conservative more here because 現在進場的停損必須落在 NT$1,840 下方的無支撐區，成交價無法保證，Aggressive 的 R:R 因此高估。採納兩項修正：觸發後首筆上限由半倉降為 1/4 倉；Stop 必須在進場前量化。Neutral 主張的「單一基本面觸發即進場」不採納，因為它未處理價格行為的疑慮；Conservative 的尾部機率數字沒有依據，不予採用。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營收成長動能 | 全年營收 +50%，11 月 YoY 約 +101% | Q3'26 YoY 約 +53%；11 月數字有來源衝突，MOPS 尚未確認 | 觀察中 |
| 獲利率擴張 | 毛利率維持 55% 以上 | Q2'26 毛利率 57.5%、營業利益率 34.7% | 成立 |
| FY27 獲利兌現 | FY27 EPS 80–110 | FY26 EPS 約 60（P/E 約 32x），FY27 未驗證 | 觀察中 |
| 價格結構止跌 | 站回 MA20、MACD 翻正 | 收盤 NT$2,000，位於三均線之下，death cross 成立 | 已失效 |

## 論點失效條件
- 若 12 月自結營收為 YoY 負成長，或 MOPS 證實 11 月營收為 3.99 億（YoY -11.9%），營收支柱失效 → 取消觀察，不再列為 LONG 候選。
- 若 Q4 財報毛利率低於 55%，獲利率支柱失效 → 轉為 SHORT_OR_AVOID。
- 若 2027-02 法說會下修 2027 年成長指引，FY27 獲利支柱失效 → 轉為 SHORT_OR_AVOID。

## Monitoring trigger
If 收盤跌破 NT$1,840 且成交量放大，空方確認，停止等待 LONG 訊號。If 收盤站回約 NT$2,354 且 MACD histogram 翻正，並有兩項營收確認，重新送審 LONG 提案。

## Catalyst calendar
- 2027-01 上旬 — 12 月自結營收公告（MOPS），核對 11 月營收衝突
- 2027-01 上旬 — 財政部 12 月出口統計
- 2027-01 下旬（日期未確認）— FOMC 會議
- 2027-02 中旬（推估）— 全年財報與 Q4 法說會

FINAL DECISION COMPLETE
