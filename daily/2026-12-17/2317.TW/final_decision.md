FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — 2317.TW as of 2026-12-17

## FINAL TRANSACTION PROPOSAL: **HOLD**

持倉判定：2317.TW 不在 `held_tickers.txt` 內，屬新倉，適用 A 框架。HOLD 在此代表「目前不進場、不追價」；下方交易卡僅為條件式試單，價格未回到進場區間前部位為零。

## Verdict
MODIFY

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG（條件式試單） |
| Entry zone | NT$204.00 – NT$208.00（須未破 NT$201 且出現止跌訊號；NT$212 不追） |
| Stop | NT$200.00（收盤）；另加時間停損：收盤跌破 NT$204 後連續 3 個交易日未收復即出場 |
| Target 1 | NT$216.33（MA20） |
| Target 2 | NT$226.50 |
| Size | Small（0.5% NAV，不設指數避險） |
| Horizon | 1–4 週（技術確認）；論點驗證 1–2 季 |
| Conviction | L |
| R:R to T1 | 1.7（以中值 NT$206 計；至 T2 約 3.4） |

升級規則：須「12 月營收 YoY ≥ 40%」與「收盤站穩 MA20 並收復 NT$226.50、MACD histogram 翻正」同時成立，才可升至半倉；單一條件成立不升級。若價格未拉回即直接突破 NT$226.50，視為錯過，不回頭追高。

## Risk debate adjudication
- Aggressive's strongest point：獲利動能有硬數據（2026Q3 淨利 775.2 億、YoY +34.4%，11 月營收 YoY 約 +49%），forward P/E 僅 8.7x；堅持等拉回確實可能讓部位為零。
- Conservative's strongest point：OCF 連兩季為負、TTM FCF -736.7 億尚未解除，單月營收達標不足以放大曝險；停損距離 2.9% 小於 1 倍 ATR14（NT$8.65），需時間停損輔助。
- Net：I weight neutral more here because 基本面與現金流、技術面訊號互相矛盾，應收／存貨明細又缺失，目前無法判定哪一方解讀正確。Aggressive 以來源不一致的分析師目標價（340.9 與約 313）計算 10.7x 不對稱，錨點不可靠，不採納現價進場與 1.0–1.5% NAV。Conservative 的時間停損與「不可僅憑營收升級」予以採納，但等到 Q4 財報才允許升級過於僵化。0.5% NAV 部位停損損失僅約 0.0145% NAV，另做指數避險的成本與複雜度不成比例，故不設避險。
- 已知弱點：停損窄於 1 倍 ATR，被雜訊洗出的機率不低；以極小部位承擔此風險，不放寬停損。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營收與獲利動能 | 月營收 YoY ≥ 40%，獲利續創高 | 11 月 YoY 約 +49%，但 MoM 約 -3.4%；Q3 淨利創紀錄 | 成立 |
| 估值折價 | 低於同業區間 | forward P/E 8.7x、EV/EBITDA 6.2–7.0x（同業中位數為估計值，非工具資料） | 觀察中 |
| 現金轉換 | OCF 轉負屬暫時性營運資金墊高 | Q2、Q3 OCF -723.4 億、-566.0 億；淨負債 9 個月 +155% | 觀察中（偏弱） |
| 技術支撐 | NT$201–204 守住並收復 MA20 | 價格 212 低於 MA20/MA50/MA200，MA50 < MA200；MACD histogram 收斂至 -0.31 | 觀察中 |

四根支柱僅一根明確成立，這是部位限於試單、信心為 L 的原因。

## 論點失效條件
與 Stop 分開；論點先壞即動作，不必等價格觸及停損。
- 若 12 月營收 YoY 低於 40%，或 MoM 衰退幅度大於 11 月的 -3.4%，營收動能支柱失效 → 試單出場，取消掛單。
- 若 2026Q4 財報 OCF 連續第三季為負，且淨負債較 Q3 續增，現金轉換支柱失效 → 出場，暫停新倉評估，改觀察 SHORT_OR_AVOID。
- 若 Q4 財報揭露應收帳款或存貨的季增率高於營收季增率，「暫時性墊高」解讀失效 → 出場。
- 若 forward EPS 共識遭下修，使 forward P/E 在現價下回到 12x 以上，估值折價支柱失效 → 不升級，試單減半。

## Monitoring trigger
If 外資單週賣超明顯擴大（累計賣超已約 24.34 萬張）且價格回測 NT$204 時成交量放大，或出現美國對台／對中出口管制新措施、新臺幣急貶，re-evaluate before stop is hit，未成交則撤單。

## Catalyst calendar
- 2027-01-05（估計）— 12 月營收公告
- 2027-03（估計）— 2026Q4 財報：OCF、應收／存貨明細、淨負債
- 持續 — 出口管制、新臺幣匯率、外資買賣超

本報告不構成投資建議。

FINAL DECISION COMPLETE
