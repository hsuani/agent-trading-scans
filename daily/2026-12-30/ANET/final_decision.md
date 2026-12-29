FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — ANET as of 2026-12-30

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
續抱

## Final trade card (if not REJECT)
ANET 在 held_tickers.txt 內（6/3 cooling picks），走持倉框架。

| Field | Value |
|---|---|
| Direction | LONG（既有部位，不加碼） |
| Entry zone | 不適用（不新增買進） |
| Stop | 收盤跌破 $217.41 出場 |
| Target 1 | $249.65（分析師平均目標價，僅作減碼參考） |
| Target 2 | 無 |
| Size | 上限 1% NAV；超過的部分先減（實際股數與 NAV 為 DATA_UNAVAILABLE） |
| Horizon | 數週，至 2027-02-09（估計）Q4'26 財報 |
| Conviction | M |
| R:R to T1 | 0.8（以 $235.65 計：上行 $14.00、下行 $18.24） |

$235.65 取自 12-29 未完整的盤中 bar，執行前須以完整收盤價更新。

不加碼的理由：investment_plan 立場為 NEUTRAL 而非 LONG；指不出應勝過的同業；R:R 0.8 低於 1.5。BUY 三項條件都不成立。

## 相對同業
無。同業表內沒有網路交換器公司，CSCO、NVDA 不在表內。VRT 的 forward P/E（18.9 對 38.9）與目標價空間（+65% 對 +6%）較優，但產品曝險不同，不足以判定孰優。

## Risk debate adjudication
- 採納的紅隊意見:
  - 「不高於基準」沒有定義，改為單一名稱上限 1% NAV，超過的部分先減。
  - 收盤停損擋不住跳空，另設盤中硬停損 $208.63（MA20），觸及即出場，不等收盤。
  - ANET 與 MOD、COHR、MRVL 同屬 AI capex 因子，風險應合併計算。
  - 財報前先核對 EPS 一致預期（1.29 或 1.14）。
- 不採納的紅隊意見與理由:
  - 財報前一律減半：暫不預先承諾。過去 24 季 EPS 全數超過預期，且 1 月下旬起的 hyperscaler 財報會先給出 capex 訊號，屆時再決定。若 capex 指引降溫，直接依失效條件處理，不只減半。
  - 以 put 保護：成本為 DATA_UNAVAILABLE，無法評估。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營收成長動能 | 營收年增維持高檔 | Q3'26 年增 58.5%，連續四季加速，營收 3.66B USD | 成立 |
| 獲利品質與財務體質 | 高營益率、無有息負債 | 營益率 44.9%（年增 2.5 個百分點）；現金 14.36B USD；但毛利率年減 1.0 個百分點，Q3 含 273.1M USD 來源不明的其他收益 | 成立 |
| 估值仍有空間 | 目標價高於現價具意義的幅度 | forward P/E 38.9x，平均目標價空間僅約 +6%；內部人 6 個月賣出約 1.60B USD | 觀察中 |
| 2027 年雲端 capex 延續 | hyperscaler 持續擴大支出 | TrendForce 預估 2027 年成長降溫；公司指引為 DATA_UNAVAILABLE | 觀察中 |

沒有任何支柱出現註明日期的失效事實。續抱的依據是前兩根支柱成立，加上 MA20 > MA50 > MA200 且斜率向上。估值支柱偏弱，所以只續抱、不加碼，並設權重上限。

## 論點失效條件
- 若 Q4'26 營收低於 Q3 實績 3.66B USD，或營收年增低於 40%，成長支柱失效 → 出場。
- 若 Q4'26 存貨年增率高於營收年增率，或毛利率低於 63.6%，獲利品質支柱失效 → 減碼一半。
- 若 2027-01 下旬至 02 上旬的財報中，兩家以上主要 hyperscaler 下修 2027 capex 指引，capex 支柱失效 → 出場，不等股價觸及 Stop。

## Monitoring trigger
若 MACD hist 縮減至零軸以下，或股價在 $237.46 附近出現放量長上影，在觸及 Stop 前重新評估。若回測 $217.41 並以收盤守住，且 capex 指引未降溫，才重新評估加碼，屆時須重算 R:R 並補上同業優勢。

## Catalyst calendar
- 2027-01-10 — 美中貿易休戰與中國稀土暫停措施到期
- 2027-01 下旬至 02 上旬 — hyperscaler Q4 財報與 2027 capex 指引
- 2027-01-27 至 28（約）— FOMC 會議
- 2027-02-09（估計）— ANET Q4'26 財報

FINAL DECISION COMPLETE
