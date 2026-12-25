# Sector report — reit as of 2026-12-26

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | 應勝過 | Horizon | Trigger |
|------|--------|---------|------------|-----|--------|---------|---------|
| 1 | EQIX | HOLD(REJECT,不建新倉) | M(取自 investment_plan) | 約 0.4 | DLR(傾向,未證實) | 約 6–8 週(取自 investment_plan) | Q4 EPS 高於 4.28、2027 每股 AFFO 指引成長、年化股數增幅不高於 2%、揭露有機成長,且重算 R:R 達 1.5–3.0,才重新評估 |
| 2 | AMT | HOLD(續抱,不加碼) | M | 0.52 | 無 | 1–3 個月 | 收盤跌破 $188.20 減半,跌破 $178.21 清倉;Q4 財報(預估 2027-02-23)重估 |
| 3 | IRM | HOLD(Phase-1-only) | n/a | n/a | 無 | n/a | 未設定 |
| 4 | DLR | SELL(減碼,保留殘餘部位) | M | 0.62 | 無 | 約 6–8 週 | 財報前降至 ≤2% NAV;收盤跌破 $167.17 再減半,跌破 $160.65 出清 |

排序依 verdict、同業優勢證據、R:R。IRM 未經辯論,名次只反映缺少同業優勢與 R:R。

## Consensus top pick
本期無首選。Why: 沒有 BUY。
- **EQIX**:唯一有同業優勢論點的一檔。2026 年前 9 個月股數約 +0.8%,DLR 約 +9.1%;淨負債/EBITDA 約 4.3x 對 5.5x。但優勢尚未證實,推算 TTM FCF 約 USD -1.66B,R:R 也不足。
- **AMT**:表中沒有 CCI、SBAC,無法證明在通訊塔業者中較優。
- **IRM**:族群內沒有可直接比較的同業,且缺分部數據。
- **DLR**:營收 YoY +21%,但計入發股後每股成長與 EQIX 相近,同業優勢支柱已失效。

## Pairs trade idea
無。EQIX 立場為 NEUTRAL,不是 LONG,不符合配對條件。DLR 的決策也明確排除「EQIX 多單配 DLR 空單」:兩家財報可能只隔一天,雙邊跳空風險高。

## 被 gate 改為 HOLD
- 無。四檔的 gate 前後 verdict 相同,`fails` 皆為空。
- 註:DLR 的 gate.json 記錄 R:R 為 1.05,final_decision.md 為 0.62。本表採後者;兩者都低於 1.5,不影響結論。

## 本次未掃描
- 無已知項目。本次指定的四檔都有決策檔;輸入未附觀察名單的隔週或剔除紀錄,無法列出其他 ticker。

## Sector-wide observations
- **Common catalyst**:財報集中在 2 月。
  - EQIX:2027-02-10(未經公司確認,另有 01-27、02-16 兩種估計)
  - DLR:2027-02-11
  - IRM:2027-02-11(預估)
  - AMT:2027-02-23(預估)
  - 2027-01 另有 FOMC,日期待查。
- **Common risk**:利率與再融資。
  - DLR 現金降至 0.80B、流動比率 0.43。
  - AMT 短債 $5.36B 對現金 $1.87B。
  - IRM 淨負債/EBITDA 約 6.7x。
  - Fed 於 2026-12-09 升息至 4.00%–4.25% 的說法,各檔處理不一:DLR 決策當作事實,AMT 與 EQIX 視為未查證。本報告視為待查證,應先核對 Fed 原始聲明。
- **Crowding**:近期漲幅可能已反映部分利多。AMT 3 月報酬 +21%、RSI14 73.57,距分析師均價僅 +6.6%;EQIX forward P/E 52.7、BB %B 0.94。12-24 兩檔量能都偏低,可能受假期影響。
- **Correlation cluster**:以下依業務曝險判斷,未計算相關係數。
  - EQIX 與 DLR 同為資料中心 REIT,應視為同一組曝險。
  - AMT 以通訊塔為主,IRM 以資訊管理為主,但仍共同承受利率風險。
- **資料限制**:EQIX 的 FCF/營收 +31% 與現金流量表推算結果矛盾,未採用。DLR 的同業表 FCF/營收 +56% 幾乎未扣不動產投資,也不宜用來比較。

## Sector risk budget
Recommended sector exposure cap given correlation: 5% NAV。

此為本報告的判斷,由 AMT 上限 3% 加 DLR 上限 2% 得出;EQIX 新部位為 0%。IRM 沒有部位上限,若已持有,應一併計入 5%。輸入未提供實際權重,執行前須核對。DLR 減出的資金先留現金,不自動換入 EQIX。

SECTOR REPORT COMPLETE
