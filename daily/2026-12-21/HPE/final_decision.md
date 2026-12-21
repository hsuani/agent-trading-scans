FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — HPE as of 2026-12-21

## Verdict
APPROVE

（步驟 0：HPE 不在 `held_tickers.txt`，屬新倉，走 A 框架。核准的對象是交易員「暫不進場、等觸發」的提案，因此目前實際部位為 0%，第一行為 HOLD。）

## Final trade card（條件式，觸發前不執行）
| Field | Value |
|---|---|
| Direction | LONG（僅在觸發後） |
| Entry zone | $50.09 – $51.00（收盤站穩 MA50 $50.09 且成交量高於 10 日均量約 20.0M 股） |
| Stop | $45.03（MA200，收盤跌破且無法收回） |
| Target 1 | $56.00（Morgan Stanley 下修後目標價，僅作參考） |
| Target 2 | 未設定（trade_proposal.md 無對應價位，待 2027-03-02 財報後另訂） |
| Size | 目前 0% NAV；觸發後 Small（試單，遠低於半倉） |
| Horizon | 戰術數週；論點驗證至 2027-03 初，約 1 季 |
| Conviction | M（約 60%，指「現在不進場」這個判斷） |
| R:R to T1 | 約 1.0–1.2（Entry $50.09–$51、Stop $45.03） |

所有價位取自 trade_proposal.md。觸發後 R:R 只有約 1 倍，本身就不吸引人，所以即使觸發也只給試單規模，並需依當時結構重新出具提案。

## Risk debate adjudication
- Aggressive's strongest point: 估值與去槓桿是現成事實（forward P/E 約 9.3x、TTM FCF 約 4.16B USD、淨負債 16.59B→14.03B USD），等 MA50 確認會讓出最早一段漲幅。
- Conservative's strongest point: Scenario B 的跳空風險。若 Q1 FY27 財報證實存貨滯銷，股價可能直接穿越 $45.03，實際虧損大於帳面停損，所以部位必須小。
- Net: I weight neutral more here because 現價 $48.30 距上方 MA50 壓力只有 3.6%，距 $41.08 結構支撐約 15%，此刻進場是「近端小賺、遠端大賠」。積極方用正在被下修的共識均價 $64.39 當目標，高估了報酬端；若改用 $56，它自己算出的比值只有 1.07。保守方的 1–1.5 倍 ATR 停損在日波動約 6% 的個股上太容易被雜訊洗出，且其 ATR 換算與 $47.2–47.7 區間對不上，不予採用。中立方的觸發條件（單日收盤加量增）採納，但它提出的停損與 T2 價位不在 trade_proposal.md 內，不寫入交易卡。Call spread 與指數 put 對沖均不採用：部位為 0% 時沒有需要對沖的曝險。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營運動能 | 伺服器與 Cloud & AI 維持高成長 | Q4 FY26 伺服器年增 94.7%、Cloud & AI 年增 68.6% | 成立 |
| 估值由指引支撐 | FY27 調整後 EPS 5.05–5.35 USD 可兌現 | 尚無季度數據驗證；GAAP 與調整後口徑差距大 | 觀察中 |
| 存貨為健康備貨 | 11.82B USD 存貨對應 7.6B USD 積壓訂單並轉為收入 | 年增約 65%，雙方皆無直接證據 | 觀察中 |
| 技術面反轉 | 收復 MA50 並形成多頭排列 | 站回 MA20／MA200，仍低於 MA50 $50.09；內部人於 $42–47 賣出 | 觀察中 |

四根支柱只有一根成立，三根待驗證，不足以支持現在建倉。

## 論點失效條件
以下任一發生，即使價格觸發也不進場；若屆時已持有試單則出場。
- 若 Q1 FY27 營收低於指引下緣 $14.0B，營運動能支柱失效 → 取消進場／出場
- 若公司將 FY27 調整後 EPS 指引下修至 5.05 USD 以下，估值支柱失效 → 取消進場／出場
- 若 Q1 FY27 存貨高於 11.82B USD 且當季 FCF 為負，存貨支柱失效 → 取消進場／出場
- 若 Q1 FY27 財報前 Form 4 再出現高管集中賣出且仍無任何公開市場買進，技術面支柱降為已失效 → 觸發後規模減半

## Monitoring trigger
If 2027 年 1 月 TrendForce 2027 Q1 記憶體／NAND 報價大幅上調，或收盤跌破 MA200 $45.03 且無法收回（進一步看 $41.08），re-evaluate before stop is hit，並將姿態轉為 SHORT_OR_AVOID 警示。

## Catalyst calendar
- 2027-01 初（約）— 季度股息 $0.17 發放
- 2027 年 1 月 — TrendForce 2027 Q1 記憶體／NAND 報價更新
- 2027-03-02（估）— Q1 FY27 財報（EPS 一致預估 $1.36），主要驗證點

FINAL DECISION COMPLETE
