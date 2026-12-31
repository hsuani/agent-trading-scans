# Sector report — materials as of 2027-01-01

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | 應勝過 | Horizon | Trigger |
|------|--------|---------|------------|-----|--------|---------|---------|
| 1 | APD | HOLD(REJECT,新倉不進場) | M(取自 investment_plan) | 無 | 無(候選 LIN,尚未成立) | 約 4–5 週 | 2027-01-29(估計日)Q1:EPS ≥3.44 USD、單季 FCF 高於股息約 0.40B USD、全年指引不變,三項全達才重評 |
| 2 | LIN | HOLD(續抱,不加碼) | M | 無 | 無 | 約 5 週,至 2027-02-04(估計日) | 收盤跌破 $487.72 檢視;跌破 $473.05 減三分之一 |
| 3 | MP | HOLD(續抱,上限 2% NAV) | M | 1.9(僅供參考) | 無 | 數週至一季 | 約 2027-01-10 管制公告,或單日跌幅逾 $6.14;收盤跌破 $37.81 減半,跌破 $31.63 出清 |
| 4 | FCX | HOLD(REJECT,新倉不進場) | M(取自 investment_plan) | 無 | 無 | 數週 | 2027-01-21(估計日,另估 01-28)Q4:Block 1S 仍為 2027 年中、EPS ≥$0.97,且放量收盤站上 $54.75 |
| 5 | ALB | SELL(減碼至 0.5% NAV 以內) | L | 2.3(殘餘部位) | 無 | 至 2027-02-10(估計日) | 收盤跌破 $76.34 出清;鋰價續創新低即重評 |

四檔 HOLD 都沒有成立的同業優勢。APD 居首,只因它是唯一有同類同業且門檻可驗證的候選,不代表建議買進。LIN 的優勢屬已知且已反映在估值;MP 與 FCX 在表內沒有同類同業,MP 因有 R:R 排在前面。

## Consensus top pick
本期無首選。Why: 五檔沒有 BUY。APD、LIN、MP、FCX 的 investment_plan 立場都是 NEUTRAL,ALB 為 SHORT_OR_AVOID。

## Pairs trade idea
無。沒有任何一檔為 LONG。APD 對 LIN 是唯一值得追蹤的組合,須等 01-29 與 02-04(皆為估計日)兩份財報驗證。

## 被 gate 改為 HOLD
無

## 本次未掃描
- 無:peer_table 的五檔都已完成完整流程。

## Sector-wide observations
- **Common catalyst**:
  - 約 01-10:中美稀土管制暫停措施是否延長(MP,日期未獲官方確認)
  - 01-21:FCX 財報(估計日,另估 01-28)
  - 01-26/27:FOMC(LIN、FCX、ALB 的決策均列入)
  - 01-29:APD 財報(估計日)
  - 02-04:LIN 財報(估計日);MP 另有來源也估此日
  - 02-10:ALB 財報(估計日)
  - 02-25:MP 財報(估計日)
- **Common risk**:
  - 獲利分母未經證實:FCX 的 Forward EPS $4.07、ALB 的 $6.21 都還沒有證據支持;APD 的 15.52 高於 FY2027 指引上緣 14.50。低 P/E 不能直接視為便宜。
  - 現金流覆蓋不足:APD 全年 FCF 僅覆蓋股息 0.30 倍,LIN 股東回報為 FCF 的 146%,MP TTM FCF 為 -537.3M USD。
  - 財報與政策跳空:停損未必能以預定價成交,MP 風險最高(ATR 約 7.3%)。
- **Crowding**: MP 放空占流通股 22.3%,ALB 約 11%(單一來源),兩者都有軋空風險,不宜追空。LIN 空單僅 1.57%,但 forward P/E 25.9x、P/FCF 45.8x,風險在估值沒有容錯空間。
- **Correlation cluster**(依業務曝險判斷,未計算相關係數):
  - 工業氣體:LIN、APD。同業且財報窗口相鄰,應視為同一曝險。
  - 大宗商品週期:FCX(銅)、ALB(鋰)。驅動商品不同,但 3 月報酬為 -29% 與 -25%,同時走弱。
  - 政策題材:MP(稀土)。與本組其他名單連動較低,應與 USAR 等稀土題材合併計算。
- **資料警示**:
  - MP:peer_table 的營收 YoY +191% 與毛利率 47% 和 fundamentals 衝突,未採用。
  - APD:peer_table 的 FCF/營收 -2% 與 Phase-1 報告的 +3.7% 衝突(見 peer_screen.json),但 APD 的 final_decision.md 仍引用 -2%。其不進場結論另有立場、R:R 與同業優勢三項依據。
  - LIN:Q4 共識 4.67 與 FY2026 共識 17.91 隱含的約 4.49 矛盾,財報前須先查清。

## Sector risk budget
Recommended sector exposure cap given correlation: 6% NAV.

此上限為本報告的判斷值,不是由相關係數算出。其中 MP 上限 2% NAV、ALB 上限 0.5% NAV、APD 與 FCX 為 0%,其餘留給 LIN。LIN 的基準權重與各檔實際持股均未提供,須先核對;超出者依各檔決策先減 ALB 與 MP,LIN 若超配則在 2027-02-04 前降回基準。

SECTOR REPORT COMPLETE
