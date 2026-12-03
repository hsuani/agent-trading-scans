FINAL TRANSACTION PROPOSAL: **SELL**

# Final decision — ALB as of 2026-12-04

## FINAL TRANSACTION PROPOSAL: **SELL**

## Verdict
減碼

> 框架說明：ALB 列於 `pipeline/tools/held_tickers.txt`（5/29 materials picks），依規則走持倉框架。上游 trade_proposal 與 investment_plan 以「未持有」為前提撰寫，與持倉清單矛盾；本決策以持倉清單為準。實際成本與部位大小不在輸入資料內，因此減碼以「原部位比例」表示。若該筆實為尚未成交的掛單，則改為撤單，不新建倉。

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG（減碼後保留部位） |
| Entry zone | 不加碼；減碼執行區 $82.50 – $86.00 |
| Stop | $79.70（收盤跌破，剩餘部位全數出場） |
| Target 1 | $89.77 |
| Target 2 | $95.28 |
| Size | Small（減至原部位的 50%，且不超過 1% NAV） |
| Horizon | 事件層數日（智利調解至約 12-12）；論點驗證至 2027-02 財報 |
| Conviction | M |
| R:R to T1 | 1.5（以 $83.71 計：上行 $6.06 / 下行 $4.01） |

## Risk debate adjudication
- Aggressive's strongest point：淨負債僅 USD 35.4M、P/FCF 6.8x、股利覆蓋 4.0x，下檔韌性具體，全數出清等於在估值低檔放棄選擇權。
- Conservative's strongest point：方向未明時，不承擔風險本身就是最佳倉位；智利罷工或宏觀拋售可能跳空穿越 $79.70，實際損失會高於紙面估計；Q4 下修是基準情境（60-70%）。
- Net：I weight conservative more here because 持倉的問題是「該不該續抱」，而近期獲利與鋰價這根支柱已經失效，剩下的支柱只能支撐下檔、不能驅動上行。但不採納其 $85 軟止損（過緊），止損沿用 neutral 的 $79.70 結構位；也不採納 aggressive 的 $76.34 放寬止損與事件前卡位。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 鋰價築底、高成本產能退出 | 鋰價止跌回升 | 碳酸鋰 84,350 CNY/噸（YTD -28.8%），CATL Jianxiawo 復產仍在增加供給 | 已失效 |
| 盈餘動能 | 獲利隨鋰價回升 | Q3 營業利益 QoQ -66%，毛利率 33.9% → 19.4%，Q4 已預告環比下滑 | 已失效 |
| 資產負債表韌性 | 無財務困境風險 | 淨負債 USD 35.4M，流動比率 2.34x，利息保障 6.7x | 成立 |
| 估值與 FCF 安全邊際 | 低估值提供支撐 | P/FCF 6.8x、EV/EBITDA 7.4x，但 TTM 含 Q1–Q2 高價季度，且有約 15% 可轉換稀釋 | 觀察中 |

註：輸入資料未附 5/29 建倉時的原始論點文件，上表「當初的預期」為依 investment_plan 的多方論點重建。

兩根驅動上行的支柱已失效，依規則預設減碼。不直接出場的理由：資產負債表支柱完整成立，現價已大致反映空方基本情境（極端情境 $68.9），研究結論為 NEUTRAL 而非看空，保留半倉可在鋰價反轉時參與，且風險已由 $79.70 界定。

## 論點失效條件
- 若中國電池級碳酸鋰現貨跌破 80,000 CNY/噸，估值支柱失效 → 出場
- 若智利工會實際開始罷工，→ 出場，不等 Stop
- 若 2027-02 財報 Q4 毛利率低於 15%，或 FY27 EPS 指引／共識低於 $7.66，→ 出場
- 若淨負債回升至 USD 500M 以上，或 JV 股息較前一年減少逾 30%，資產負債表支柱失效 → 出場

## Monitoring trigger
If 連續兩個交易日收盤站上 $89.77 且兩日量能皆 >1.1x 十日均量，並且智利調解達成協議或碳酸鋰連續兩週止跌，re-evaluate 是否回補至原部位；在此之前不加碼。避開 12-18 除息日前後 3 個交易日做判斷。

## Catalyst calendar
- 2026-12-04 至約 12-08（可延長至 12-12）— 智利工會調解結果
- 每日 — SMM / Mysteel 碳酸鋰現貨報價
- 2026-12-18 — 除息（USD 0.41/股）
- 2027-02-10（估計）— Q4'26 / FY26 財報、FY27 指引、JV 股息

FINAL DECISION COMPLETE
