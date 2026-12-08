FINAL TRANSACTION PROPOSAL: **HOLD**

# Final decision — WDC as of 2026-12-09

## FINAL TRANSACTION PROPOSAL: **HOLD**

## Verdict
MODIFY

新倉框架（WDC 不在 held_tickers.txt）。今日不進場、部位 0%。修改之處：把 trader 的兩條觀察路徑收斂成一張條件式交易卡，觸發前不下單。

## Final trade card (if not REJECT)
條件式：須先出現「連續兩日收盤高於 $304.43，且第二日成交量高於 10 日均量 6.80M 股」，之後才在回測時掛限價單。未觸發則此卡不生效。

| Field | Value |
|---|---|
| Direction | LONG（條件式，現在不進場） |
| Entry zone | $300.00 – $304.50（確認後回測承接，不追高） |
| Stop | $278.55（收盤價跌破即出） |
| Target 1 | $343.03（MA50） |
| Target 2 | $402.23 |
| Size | Small（0.5% NAV） |
| Horizon | 觸發等待數週；持有至 2027-01-28 財報驗證 |
| Conviction | M |
| R:R to T1 | 1.7（以區間中點 $302.25 計；風險 $23.70、報酬 $40.78） |

- 進場上限訂在 $304.50 是算出來的：在 $304.43 進場的 R:R 只有 1.49，低於 1.5 門檻，追高就不合格。
- 刪除 trader 的「$278.55–$244.77 止穩布局」路徑：「止穩」無客觀定義，且等於在毛利率錨點未解時接刀。
- 不採用 call spread：未取得選擇權報價，無法定價。
- 收盤停損在跳空時實際損失會大於 $23.70，0.5% NAV 的規模已反映這一點。

## Risk debate adjudication
- Aggressive's strongest point：報表數字可驗證（營收 YoY +55.5%、毛利率 57.8%、季 FCF 1,377M、淨現金 525M），以 run-rate 計 P/E 約 12–16x 不貴；等到收復 MA50 才動手會讓出大段漲幅。
- Conservative's strongest point：CEO 於 2026-11-13 在 $305–312 賣出，與突破觸發價重疊；death cross 與 lower high 結構未逆轉，單日突破的假訊號風險高。
- Net：I weight neutral more here because 激進方在 $296 立即建倉的 R:R 2.7 是把停損放在 5.9% 處算出來的，而 ATR 是 8.6%，停損小於一日正常波動，等於預設被洗出；保守方把規模壓到 0.25% NAV 並延到財報後，則在損失已可忽略時再放棄期望值。雙日確認加小倉位是兩者中唯一自洽的組合。

## 論點支柱
| 支柱 | 當初的預期 | 現況 | 判定 |
|---|---|---|---|
| 營收與 FCF 動能 | 雙位數 QoQ 延續 | YoY +55.5%、QoQ +16.9%；季 FCF 653M→1,377M | 成立 |
| 毛利率可持續性 | 維持 55% 以上（合約鎖價） | 57.8%，但合約或現貨性質無法證實；guidance 為 DATA_UNAVAILABLE | 觀察中 |
| 資產負債表韌性 | 淨現金、低槓桿 | 淨現金 525M、D/E 約 0.08x | 成立 |
| 價格趨勢與基本面接軌 | 站回 $304.43、收復 MA50 | $296.03，低於 MA50 13.7%，death cross 成立 | 觀察中（未成立，故不進場） |

## 論點失效條件
與 Stop 分開；以下任一成立，不論價格位置都動作。
- 若 2027-01-28 財報毛利率低於 55%，毛利率支柱失效 → 已進場則出場，未進場則撤銷此卡。
- 若下季營收 guidance 隱含 QoQ 成長低於 10%，動能支柱失效 → 出場。
- 若 STX 公告 nearline 合約價下調，或任一超大規模客戶公開下修 HDD 採購，供給吃緊論點失效 → 出場。
- 若股本較 2025-06 的增幅由 7.9% 擴大至 10% 以上且無說明，或進場後內部人再度在 $305 以下賣出 → 減碼一半。

## Monitoring trigger
If 收盤跌破 $288.91，或在進場觸發前先收破 $278.55，撤銷此交易卡並重新評估，不等待其他訊號。另：52 週高點 $799.87 與 sentiment.md 的 6 月高點約 $545 互相矛盾，「自高點 -63%」不得作為低估依據，須於下次掃描釐清。

## Catalyst calendar
- 2026-12-17 — 股利發放日（季配息 $0.175）
- 2027-01-28（估計，未確認）— FQ2 2027 財報；EPS 共識 5.87，看毛利率是否守住 55% 與營收 guidance
- 持續 — STX nearline 定價與超大規模客戶訂單；FOMC 利率路徑

FINAL DECISION COMPLETE

FINAL_DECISION: HOLD
