FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — UUP as of 2026-12-05

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

持倉判定：UUP 不在 `pipeline/tools/held_tickers.txt`，依規則走 A 框架（新倉）。HOLD 在此代表「現在不進場、等待觸發」，不是續抱。上游報告多處假設「既有避險部位」，清單無此紀錄；若實際有部位，請先更新清單，並暫以收盤跌破 $29.74 作為減碼線。

## Final trade card（條件式，未觸發前不下單）
| Field | Value |
|---|---|
| Direction | LONG |
| Entry zone | $30.04 – $30.16（52 週高點至其上 1 ATR；超過即不追） |
| Stop | $29.74（收盤價基準；investment_plan 的 2 ATR 水位） |
| Target 1 | $30.76（前高） |
| Target 2 | PRICE_DATA_UNAVAILABLE（Phase-1 無 $30.76 以上水位，到 T1 全數了結） |
| Size | Small（1/8 倉，0.25%–0.5% NAV） |
| Horizon | 2–3 週，12 月中 CPI 後重新檢視，不跨年 |
| Conviction | M |
| R:R to T1 | 2.4（進場 $30.04）；區間上緣 $30.16 降至 1.4 |

進場條件三項全中才執行：(1) FOMC 升息且措辭或點陣圖偏鷹；(2) 會後首個交易日放量（>1.0x 10 日均量）收盤站上 $30.04；(3) 次日盤中未跌破 $30.04。

## Risk debate adjudication
- Aggressive's strongest point：避險工具應在事件前就位，會後確認才進場會讓出部分空間。此點成立，但其解法（事前加碼至半倉以上並把停損放寬到 $29.21）是擴大曝險又放寬防線，自相矛盾；Call 的權利金與執行價無 Phase-1 數據支持，不採納。
- Conservative's strongest point：五個二元事件擠在兩週內，單日收盤突破的假突破風險高，且跳空會讓實際虧損超過紙上停損，所以規模要小、確認要兩日。1 ATR 停損 $29.86 太緊，不採納。
- Net: I weight neutral more here because 它同時修正兩邊的過度：1/8 倉、兩日確認、2 ATR 停損。但我修正其 R:R：3.25 是用現價 $29.98 算的，而實際進場在 $30.04 以上，且 $30.04 是觸發價不是目標，真實 R:R 為 1.4–2.4。
- DXY 對沖：僅在組合另有做多美元曝險時才考慮，屬組合層級事項，不列入本交易卡。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 趨勢結構 | 價格 > MA20 > MA50 > MA200 | $29.98 > $29.60 > $29.21，排列完整 | 成立 |
| Fed 鷹派路徑 | 12 月升息且 2027 仍有升息空間 | FedWatch 各來源 69%–98%，12/4 NFP 實際值未取得 | 觀察中 |
| 放量突破 $30.04 | 量能 >1.0x 10 日均量 | 12-03 僅 0.68x，MACD histogram 由 +0.0299 縮至 +0.0247 | 觀察中 |
| 利差優勢 | 美元利差足以推升 DXY | ECB 存款利率 2.50%、通膨 4.0%，BoJ 預期升息，利差收斂 | 觀察中 |

## 論點失效條件
- 若 FOMC（12/8–9）按兵不動，或升息但點陣圖未顯示 2027 年有升息 → Fed 支柱失效 → 取消進場；已進場則出場。
- 若日本當局實際干預 USD/JPY → 利差支柱失效 → 出場，不等 Stop。
- 若 FOMC 後 5 個交易日內沒有任何一日以 >1.0x 10 日均量收在 $30.04 之上 → 突破支柱失效 → 本交易卡作廢。
- 若收盤跌破 MA50 $29.21 → 趨勢支柱失效 → 轉為迴避，不再等待做多觸發。

## Monitoring trigger
If 12/4 NFP 明顯疲弱，或 UUP 收盤跌破 MA20 $29.60，re-evaluate before stop is hit：未進場則取消待命，已進場則先減半。

## Catalyst calendar
- 2026-12-04 — 美國 11 月 NFP（實際值待補）
- 2026-12-08~09 — FOMC 利率決議
- 2026-12 月中 — 美國 CPI
- 2026-12 月 — BoJ 利率會議（留意 USD/JPY 干預）
- 2026-12 月 — ECB 會議

FINAL DECISION COMPLETE
