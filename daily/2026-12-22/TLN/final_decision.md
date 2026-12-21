FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — TLN as of 2026-12-22

## Verdict
MODIFY

TLN 不在 held_tickers.txt,屬新倉 (A 框架)。今日不進場;將 trader 的 AVOID 改寫為下方的條件式掛單計畫,條件未成立前維持零部位。

## Final trade card
| Field | Value |
|---|---|
| Direction | LONG (條件式,今日不執行) |
| Entry zone | $392.00 – $401.00 (回測後收盤守穩才進場) |
| Stop | $390.54 (收盤確認) |
| Target 1 | $429.00 |
| Target 2 | $458.90 (低信心,僅供參考) |
| Size | Small (0.3% NAV,名目部位) |
| Horizon | 至 2027-02-25 財報前;拍賣公布後 48 小時內強制重估 |
| Conviction | L |
| R:R to T1 | 6.0 (以 $396 進場計;區間上緣 $401 進場為 2.7) |

執行規則:
- PJM 拍賣公布當日不掛市價單。
- 拍賣以上限出清只提高信心,不放寬 Entry zone;跳空離開區間就放棄,不追價。
- R:R 為帳面值。跳空時收盤停損可能落在 MA50 $361.48 附近,實際損失約為帳面的 6 倍,因此規模以名目部位計。

## Risk debate adjudication
- Aggressive's strongest point: 拍賣可能在任何回檔前公布,若以上限出清,等回測的進場條件可能永遠等不到。
- Conservative's strongest point: 設定價停損在跳空時無效;若以 0.25–0.3% NAV 當「風險預算」反推股數,名目曝險達 18–22% NAV,跳空實損 1.4–1.9% NAV。
- Net: I weight neutral more here because 它保留收盤確認停損與小倉紀律,又否決了 aggressive 在 BB %B 1.04 位階搶進、以及把停損放寬到 MA50 的做法。
- 我對 neutral 的兩處修正:
  - Size 改以名目部位計。neutral 的 549 股算法等於 21.7% NAV 名目曝險,與 L 信心不相稱。
  - 不採 $420/$460 call spread。一張交易卡只放一個結構,且權利金數字未經報價驗證。
- 踏空的代價我接受:investment_plan 估現價已貼近 $304–$429 合理區間上緣。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| PJM 容量價格 | 拍賣持續以上限出清 | 2028/2029 以 $325/MW-day 上限出清;2029/2030 未公布 | 觀察中 |
| 獲利兌現 | forward EPS 32.18 | 近四季合計約 17.0,近兩季不及預期 30%、21% | 觀察中 (偏弱) |
| 去槓桿 | 淨債務/EBITDA 持續下降 | 10.5x 降至 6.9x;利息覆蓋 2.3x、流動比率 0.89 | 觀察中 |
| 趨勢結構 | 均線多頭排列 | 站上 MA20/MA50/MA200,12-18 以 2.4 倍均量突破,但已延伸 | 成立 |

## 論點失效條件
- 若 PJM 2029/2030 出清價低於該次價格上限 10% 以上,容量價格支柱失效 → 取消進場計畫;已進場則出場。
- 若 2027-02-25 (估計) 財報 EPS 低於 8.99,為連續第三季不及預期,獲利支柱失效 → 出場。
- 若季報顯示利息覆蓋低於 2.0x,或淨債務/EBITDA 回升至 6.9x 以上,去槓桿支柱失效 → 出場。

## Monitoring trigger
If 收盤跌破 MA20 $375.08,或拍賣結果公布 (不論方向),re-evaluate before stop is hit;未進場時同樣重估整份計畫。

## Catalyst calendar
- 2026-12-22 至 2027-01-04 (估計,未確認) — PJM 2029/2030 容量拍賣結果
- 2027-02-25 (估計,未確認) — 財報,EPS 門檻 8.99

FINAL DECISION COMPLETE
