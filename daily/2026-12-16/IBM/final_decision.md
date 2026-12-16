FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — IBM as of 2026-12-16

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

新倉(IBM 不在 held_tickers.txt)。現價 $265.64 不進場;以下交易卡為條件式試探倉,未觸發前不持有任何部位。

## Final trade card (if not REJECT)
| Field | Value |
|---|---|
| Direction | LONG(條件式試探倉) |
| Entry zone | $250.00 – $254.00 |
| Stop | $244.80(收盤價基準,單一硬停損) |
| Target 1 | $271.10 |
| Target 2 | $276.35 |
| Size | Small (0.5% NAV),財報前不升級 |
| Horizon | 4–6 週;2027-01-22 前未觸發即撤單,財報前重新評估 |
| Conviction | L |
| R:R to T1 | 2.7(區間中點 $252;上緣 $254 為 1.9) |

進場條件:收盤價回落至區間內,且連續 2 日收在 $247 之上,才分 2–3 日建倉。若是單日跌幅超過 1 ATR($9.77)殺進區間,延後進場。

相對原提案的修改:
- Entry 下緣由 $247 上移至 $250。原本在 $247 進場的停損距離只有 $2.2,不到 1/4 ATR,會被正常波動洗出。
- 刪除 $222.74 寬鬆參考停損。
- 加入連續 2 日收盤確認。
- 不採用 Call Spread,也不設財報前加碼路徑。

## Risk debate adjudication
- Aggressive's strongest point: 原停損在區間下緣不到 1/4 ATR,設計上自相矛盾。這點成立,我以上移 Entry 下緣處理,不放寬停損。
- Conservative's strongest point: 51% 年化波動下,單日觸價不算確認;Q4 財報若不如預期會跳空越過停損,實際虧損會大於設定值。
- Net: I weight neutral more here because 現價 R:R 約 0.6 是已算出的事實,激進方的反駁只靠「目標價可能上修」這個尚未發生的假設;保守方的尾部機率則是主觀賦值。中立方案同時保住兩邊的有效論點:小倉位、單一硬停損、確認後才進場。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 利潤率擴張延續 | 毛利率維持年增(FY2022–25:54.0%→58.2%) | Q3 2026 為 56.8%,年減 0.5pt | 觀察中 |
| FCF 兌現與槓桿 | FY2026 FCF 增加 >1B | 指引已上修,但淨負債升至 54.58B(約 3.4x EBITDA) | 觀察中 |
| 中期上升趨勢 | MA20>MA50>MA200,高低點墊高 | 多頭排列完整,RSI 55.68 | 成立 |
| 估值在升息下可維持 | Forward P/E 約 20x 不被壓縮 | Fed 12-09 升息,點陣圖暗示 2027 再升兩次 | 觀察中 |

四根支柱只有技術面成立,其餘三根都要等 Q4 財報驗證,所以只給試探倉、Conviction L。

## 論點失效條件
以下任一發生,不論是否已進場、價格是否觸及 Stop:
- 若 Q4 2026 毛利率再度年減(連兩季年減),利潤率支柱失效 → 出場或撤單。
- 若 FY2026 FCF 年增幅低於 1B,現金流支柱失效 → 出場或撤單。
- 若 Q4 季末淨負債高於 54.58B 且 Software 成長低於 7%,槓桿支柱失效 → 出場。
- 若收盤跌破 MA200 $245.23 時尚未進場,趨勢支柱失效 → 撤單,轉為 AVOID。

## Monitoring trigger
If 收盤站上 $271.10 且成交量達 20 日均量 1.5 倍以上, re-evaluate before stop is hit:這只觸發重新評估是否改為突破進場,不自動追價。若股價在 $265 以上盤整而未拉回,維持空手。

## Catalyst calendar
- 2027-01-22 — 條件單到期,未成交即撤
- 2027-01-27(預估,日期待公司確認)— IBM Q4 2026 財報:毛利率、FY2026 FCF、Software 成長
- 2027-01 FOMC(日期待確認)— 利率路徑,影響估值倍數

FINAL DECISION COMPLETE
