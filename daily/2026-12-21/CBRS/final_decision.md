FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — CBRS as of 2026-12-21

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

（框架 A：CBRS 不在 `held_tickers.txt`，屬新倉。現價 $142.52 不進場；僅保留下列一張條件式交易卡，觸發前部位為零。原提案情境 B 突破單不納入本卡，若收盤站穩 $162.35 須重新送審。）

## Final trade card (if not REJECT)
| Field | Value |
|---|---|
| Direction | LONG（條件式，未觸發前不建倉） |
| Entry zone | $116.81 – $120.44 |
| Stop | $105.00（收盤確認） |
| Target 1 | $144.91 |
| Target 2 | $162.35 |
| Size | Small (0.5% NAV) |
| Horizon | 戰術 1–4 週；Q4/FY2026 財報前須重新評估，不得未經審核抱過財報 |
| Conviction | L |
| R:R to T1 | 1.9（Entry 中值 $118.63；T2 約 3.2） |

執行條件：
- 股價拉回測試 $120.44 支撐，且連續 2 個收盤日守在 $120.44 以上，才以限價單在 Entry zone 內承接；未成交即放棄，不追價。
- Entry 下限 $116.81 = Stop $105 + 1 ATR（$11.81）。原提案 $108–$116 區段停損距離不足 1 ATR，予以刪除。
- 跳空條款：開盤低於停損 3% 以上（約 $101.85 以下）即出場，不等反彈。
- 停損觸發時損失約 0.06% NAV；跳空情境可能數倍於此，故部位鎖在 0.5% 不加碼。

## Risk debate adjudication
- Aggressive's strongest point: 原情境 A 下緣 $108 進場、停損 $105，風險僅 $3，不到四分之一個 ATR，正常波動就會洗出部位。此點採納，已上移 Entry 下限。
- Conservative's strongest point: 毛利率 44.6% → 14.2% → 20.0% 原因不明、TTM FCF −1.39B、SBC 佔營收 73.8%、內部人 6 個月淨賣出 456.0M 且零買進，皆為已實現數據；且財報、增資等盤後事件可跳空穿越停損。
- Net: I weight neutral more here because 研究經理信心為 LOW、三項關鍵分歧都要等 Q4 財報，放大到 2–3% NAV 或在 $150–$155 過熱區試單沒有依據；但保守方的尾部機率加總 90% 屬主觀賦值，不足以否決一張有收盤確認的小部位。部位大小則採保守方下限 0.5% NAV，並採納雙收盤確認與跳空條款。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營收動能與指引 | 高成長延續、指引上修 | Q3 YoY +55.3%、QoQ +17.1%；全年指引 940–960M、Q4 指引 310–330M | 成立 |
| 毛利率回升 | 回到明顯高於 30% | Q3 為 20.0%（Q1 44.6%、Q2 14.2%），原因不明 | 觀察中 |
| RPO 轉換品質 | 26.1B 可轉為可重複現金營收 | 高度集中 OpenAI，轉換時程未揭露；轉單 GPU 之報導未證實 | 觀察中 |
| 資金跑道 | 不需稀釋性融資 | 淨現金 5.91B、流動比率 5.27；但 TTM FCF −1.39B、706.5M 流動借款 12 個月內到期 | 觀察中 |

四根支柱僅一根成立，故信心 L、部位取最小。

## 論點失效條件
與 Stop 分開；以下任一成立，不論價格位置皆動作。
- 若 Q4/FY2026 毛利率仍低於 20%，毛利率支柱失效 → 出場
- 若 Q4 core revenue 低於指引下緣 310M，營收動能支柱失效 → 出場
- 若公司或 SEC 文件證實 OpenAI 將訂單分流至 GPU，或 RPO 低於 25.4B，RPO 支柱失效 → 出場
- 若公告新一輪股權融資，資金跑道支柱失效 → 出場
- 未進場期間上述任一發生 → 撤銷本交易卡，轉為 AVOID（空單佔流通股 16.1%，不主動放空）

## Monitoring trigger
If 進場後連續 2 個收盤日跌破 $120.44，或 Q4 財報日期確定，或空單佔流通股比率自 16.1% 明顯變動, re-evaluate before stop is hit.

## Catalyst calendar
- 2027 年 2–3 月（來源衝突：yfinance 估 2027-03-18，news.md 推估約 2 月）— Q4/FY2026 財報：毛利率、單季 FCF、資本支出高峰
- 持續 — OpenAI 合約轉換時程與分流報導之後續；706.5M 流動借款處理方式；內部人交易

FINAL DECISION COMPLETE
